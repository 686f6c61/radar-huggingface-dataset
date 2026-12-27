# Xylolabs/gemma-4-E4B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-8bit` es una cuantizacion en 8 bits, publicada en formato MLX safetensors por Xylolabs, del modelo multimodal `google/gemma-4-E4B-it` de Google. Su proposito es ofrecer una version comprimida del modelo base para su ejecucion en Apple Silicon mediante `mlx-lm`, manteniendo una fidelidad alta respecto a los pesos originales en BF16: segun la model card, alcanza de media un 97,1 % de coincidencia Top-1 con BF16.

El modelo base es de tipo image-text-to-text (entrada de imagen y texto, salida de texto) y esta etiquetado como `gemma4`, con un sufijo "E4B" asociado al segmento de tamano del modelo base; no obstante, la informacion proporcionada no detalla parametros totales, parametros activos ni longitud de contexto. La relevancia de esta publicacion radica en que permite desplegar el modelo en equipos Apple de memoria unificada: los pesos ocupan 7,930 GB y, segun el autor, un Mac de 128 GB puede alojar un contexto de 32K.

Se distribuye bajo licencia Apache 2.0 declarada en los metadatos, heredada del modelo base, aunque la model card remite a `NOTICE` para los cambios introducidos por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text del modelo base Gemma 4 (detalles de arquitectura no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma oficial; el autor indica que un Mac de 128 GB aloja 32K de contexto con estos pesos |
| Tipos de cuantizacion | 8-bit (MLX); variantes publicadas del mismo autor en 3-bit y 4-bit, por debajo de 4,5 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (segun metadatos; misma licencia que el modelo base, con cambios documentados en `NOTICE`) |
| Formato de pesos | MLX safetensors; tamano de pesos 7,930 GB; tamano del repositorio 8,0 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un modelo entrenado desde cero. El modelo base `google/gemma-4-E4B-it` pertenece a la familia Gemma 4 y acepta texto e imagen para generar texto (pipeline `image-text-to-text`). Xylolabs genera los pesos en 8 bits compatibles con MLX y `mlx-lm`, con una relacion de cuantizacion del modelo base documentada como `quantized`. No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, mecanismos MoE, decodificacion especulativa, datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de ajuste como RLHF o DPO).

El dato cuantitativo disponible sobre el proceso de compresion es el de fidelidad frente a BF16, medido con divergencia KL y coincidencia Top-1 sobre WikiText-2, chat y texto reservado: los 8-bit obtienen un KL medio de 0,0064 y una coincidencia Top-1 del 97,1 %, frente a 0,0342 y 92,9 % del 4-bit y 0,2570 y 80,5 % del 3-bit. No se indica el algoritmo de cuantizacion exacto (por ejemplo, calibracion, granularidad de grupo o clipping) en la informacion disponible.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen, dada la tarea `image-text-to-text` del pipeline.
- Conversacion multiturno: el repositorio incluye la etiqueta `conversational` y el sufijo `-it` del modelo base indica ajuste para instrucciones.
- Razonamiento y comprension visual: se infieren de la modalidad image-text-to-text, sin datos adicionales de la model card.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, tanto en modo generacion (`mlx_lm.generate`) como en modo chat interactivo (`mlx_lm.chat`).
- Integracion con agentes: la model card facilita un prompt de inicio rapido para que un agente de codigo ejecute el modelo en `mlx-lm`, aunque no se documenta soporte explicito de tool calling o function calling.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido, vision detallada, audio u otras capacidades especiales: no documentadas en la informacion disponible.

## Casos de uso

- Prototipado multimodal en local: un desarrollador puede describir una imagen y obtener una respuesta de texto sin salir de su Mac, usando los 8-bit MLX como sustituto cuantizado del modelo BF16 con un 97,1 % de coincidencia Top-1.
- Automatizacion documental con imagenes: transcripcion y resumen de capturas, graficos o paginas escaneadas en un portatil Apple, aprovechando que la cuantizacion reduce los pesos a 7,930 GB para caber en memoria unificada.
- Asistentes conversacionales en escritorio: uso de `mlx_lm.chat` para sesiones interactivas con conversacion multiturno en maquinas Apple sin GPU dedicada.
- Evaluacion rapida de calidad de cuantizacion: los ficheros de metricas KL y Top-1 permiten a investigadores comparar el impacto de la cuantizacion en un caso propio antes de decidir entre 3, 4 u 8 bits.
- Herramientas de accesibilidad: descripcion de imagenes mediante un modelo de vision-lenguaje ejecutado localmente, con coste marginal nulo y sin enviar datos a la nube.
- Flujos de agentes de codigo asistido: la model card incluye un prompt `Slowstart for humans` con instrucciones para que un agente configure `mlx-lm` y ejecute el modelo, lo que facilita su inclusion en entornos automatizados de desarrollo en macOS.
- Analisis de imagenes en investigacion con privacidad: al ejecutarse en dispositivo, el modelo permite procesar imagenes sensibles sin salida a servicios externos, siempre que las capacidades reales del modelo base lo permitan.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar de tareas (MMLU, HumanEval, GSM8K u otros). Solo ofrece metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | MLX 3-bit | MLX 4-bit | MLX 8-bit |
|---|---:|---:|---:|
| Tamano de pesos (GB) | 3,715 | 5,282 | 7,930 |
| Divergencia KL media | 0,2570 | 0,0342 | 0,0064 |
| Coincidencia Top-1 media | 80,5 % | 92,9 % | 97,1 % |

Las metricas de KL y Top-1 se midieron sobre WikiText-2, chat y texto reservado, comparando la salida de cada cuantizacion con los pesos BF16. No se han publicado resultados de benchmarks de calidad de tarea en la informacion disponible.

## Requisitos de hardware

- Huella de pesos: 7,930 GB en disco y en memoria, segun la model card (el repositorio ocupa 8,0 GB).
- Capacidad de contexto: el autor indica que un Mac de 128 GB puede alojar un contexto de 32K con estos pesos; no se publican cifras para Macs de menor memoria.
- Entorno de ejecucion: al estar en formato MLX, el requisito es Apple Silicon con frameworks de Apple (MLX y `mlx-lm`); no se ofrece version GGUF para llama.cpp, Ollama o TGI en este repositorio.
- GPU NVIDIA o de escritorio: no aplica directamente con MLX; para despliegue en esas plataformas haria falta el modelo base o una conversion adicional no publicada en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Variantes ligeras: existen repositorios del mismo autor en 4-bit (5,282 GB) y 3-bit (3,715 GB) que reducen la memoria necesaria, con la perdida de fidelidad indicada en la tabla de la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-E4B-it MLX 8-bit | MLX safetensors 8-bit | 7,930 GB | KL 0,0064; Top-1 97,1 % | Apache 2.0 (segun metadatos) | Hugging Face |
| Xylolabs gemma-4-E4B-it MLX 4-bit | MLX safetensors 4-bit (<4,5 bpw) | 5,282 GB | KL 0,0342; Top-1 92,9 % | Apache 2.0 (misma licencia base) | Hugging Face |
| Xylolabs gemma-4-E4B-it MLX 3-bit | MLX safetensors 3-bit (<4,5 bpw) | 3,715 GB | KL 0,2570; Top-1 80,5 % | Apache 2.0 (misma licencia base) | Hugging Face |
| google/gemma-4-E4B-it (modelo base) | Safetensors BF16 (presumible) | No disponible | Referencia | Licencia del modelo base (la ficha indica Apache 2.0) | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre cuantizaciones de otros publicadores ni de modelos comparables de otras familias; la model card remite a su fichero `BENCHMARKS.md` para archivos y metodos de terceros, pero no se incluye su contenido.

## Limitaciones y advertencias

- Es una cuantizacion y no un modelo autentico: hereda todas las limitaciones, sesgos y riesgos de alucinacion del modelo base `google/gemma-4-E4B-it`, sobre cuyo entrenamiento no se aporta informacion en esta ficha.
- La cuantizacion introduce una divergencia inevitable frente a BF16 (KL 0,0064 y 2,9 puntos porcentuales de Top-1 no coincidente en el caso de 8 bits), que puede amplificarse en tareas de razonamiento o generacion de codigo de crear precision.
- Los datos de fidelidad se midieron sobre WikiText-2, chat y texto reservado; no son benchmarks de tarea y no garantizan el rendimiento en vision, matematicas o codigo.
- Idiomas soportados no disponibles: la ficha no confirma que el cuantizado preserve adecuadamente todos los idiomas del modelo base, algo especialmente relevante para castellano.
- Requiere Apple Silicon y `mlx-lm`: no es directamente utilizable en infraestructura NVIDIA ni en herramientas como llama.cpp, Ollama o TGI, salvo que se convierta o se use el modelo base.
- Longitud de contexto no documentada de forma oficial: la referencia a 32K en un Mac de 128 GB es una guia del autor, no una especificacion maxima verificada.
- Uso comercial: los metadatos declaran Apache 2.0 y remiten a `NOTICE` para los cambios de la cuantizacion; conviene revisar `NOTICE` y la licencia del modelo base antes de uso comercial, ya que la informacion proporcionada no detalla restricciones adicionales.
- Popularidad y soporte limitados: el repositorio acumula 387 descargas y 0 "likes" en la fecha de actualizacion, lo que no permite suponer una comunidad amplia de usuarios o mantenimiento a largo plazo.
- No se documenta soporte explicito de tool calling ni de modos de razonamiento; no deben asumirse en produccion sin validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md (relativo al repositorio): https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit/blob/main/BENCHMARKS.md
- Fichero NOTICE (relativo al repositorio): https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit/blob/main/NOTICE
