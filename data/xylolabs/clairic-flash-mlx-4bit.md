# Xylolabs/clairic-flash-MLX-4bit

## Resumen

clairic-flash-MLX-4bit es una cuantizacion en 4 bits de los pesos del modelo multimodal clairic-flash de Cloudflare, publicada por Xylolabs en formato MLX para ejecutarse con mlx-lm sobre Apple Silicon. Su proposito es reducir el peso del modelo hasta 5,14 GB (aproximadamente un 46% menos que la version de 8 bits del mismo autor) manteniendo una fidelidad alta respecto a los pesos BF16 originales.

El modelo trabaja en la tarea image-text-to-text, es decir, recibe imagenes y texto y genera texto conversacional. Al estar cuantizado en 4 bits sobre MLX, esta orientado a inferencia local en Macs con memoria unificada: segun la model card, un contexto de 32K cabe con 16 GB de memoria unificada.

Su relevancia practica reside en que permite ejecutar un modelo multimodal de la familia qwen3_5 con hardware consumer de Apple sin recurrir a GPU dedicadas ni a APIs externas, con licencia Apache 2.0. La arquitectura exacta, el numero de parametros y la longitud de contexto maxima del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia qwen3_5; multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la model card (con 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

Datos adicionales del repositorio: tamano del repo 5,2 GB (archivo de pesos de 5,14 GB), pipeline image-text-to-text, 468 descargas y 1 like en el momento de la consulta, base model Cloudflare/clairic-flash, relacion base_model_relation: quantized.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio indican la familia qwen3_5 y la tarea image-text-to-text, lo que apunta a un modelo multimodal con codificador de imagen y decodificador de texto, pero no se especifican capas, atencion, ni si existen componentes MoE, SSM o hibridos. El modelo no es entrenado por Xylolabs: es una cuantizacion post-entrenamiento de Cloudflare/clairic-flash.

El metodo de cuantizacion se apoya en la libreria mlx y en la infraestructura del autor (repositorio tensix-bfp-gptq). La fidelidad respecto a BF16 se evalua con divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada: para el archivo de 4 bits, KL en WikiText-2 de 0,0281 y acuerdo top-1 del 92,7%; KL en held-out de 0,0291 y acuerdo top-1 del 92,5%. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modalidad multimodal imagen-texto.
- Comprension de imagenes combinadas con instrucciones en texto (pipeline image-text-to-text).
- Ejecucion local en Apple Silicon mediante mlx-lm.
- Contexto de hasta 32K tokens segun la model card.
- Soporte de tool calling, function calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo razonamiento o thinking explicito: no disponible.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo recibe una imagen y una instruccion de texto y genera una descripcion o etiquetas, util para catalogos personales o pipelines de archivado que no pueden enviar datos a APIs externas.
- Asistente multimodal en un Mac: integrado con mlx-lm, permite conversaciones que alternan texto e imagenes con hasta 32K tokens de contexto, adecuado para trabajo individual con 16 GB de memoria unificada.
- Extraccion de informacion de documentos escaneados: dado el soporte imagen-texto, se puede pedir al modelo que transcriba o resuma el contenido de capturas y fotografias de documentos.
- Prototipado de aplicaciones multimodales: el formato MLX y la licencia Apache 2.0 facilitan iterar sobre prototipos de vision-lenguaje sin coste de inferencia en la nube.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten usar este checkpoint como referencia de calidad de cuantizacion frente a BF16 y 8-bit en tareas de generacion.
- Automatizacion de agentes de codigo en local: la model card incluye un prompt para que un agente de programacion ejecute el modelo en mlx-lm, lo que sirve para entornos de desarrollo con privacidad de datos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano del archivo | 5,14 GB |
| WikiText-2 KL | 0,0281 |
| WikiText-2 top-1 | 92,7% |
| Held-out KL | 0,0291 |
| Held-out top-1 | 92,5% |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: los pesos ocupan 5,14 GB; la model card indica que un contexto de 32K cabe con 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con mlx-lm; no se indican GPU NVIDIA o AMD como plataforma soportada.
- Cabe en equipos consumer de Apple con al menos 16 GB de memoria unificada para contexto de 32K; para contextos menores el margen de memoria es mayor (no se especifica la cifra minima).
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion disponible para este formato.
- Latencia y throughput: no disponibles.
- Existe una variante de 8 bits del mismo autor, aproximadamente el 46% mas grande que la de 4 bits, para casos donde se prefiera mayor fidelidad.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano de pesos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs clairic-flash-MLX-4bit | 4-bit | 5,14 GB | 32K | apache-2.0 | MLX safetensors |
| Xylolabs clairic-flash-MLX-8bit | 8-bit | no disponible (aprox. 46% mayor que 4-bit) | no disponible | apache-2.0 | MLX safetensors |
| Cloudflare/clairic-flash (BF16) | sin cuantizar | no disponible | no disponible | apache-2.0 (segun modelo base) | no disponible |

No se dispone de datos sobre otros modelos multimodales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion en 4 bits introduce degradacion respecto a BF16: acuerdo top-1 del 92,7% en WikiText-2 y 92,5% en held-out, con KL de 0,0281 y 0,0291 respectivamente.
- No se han publicado idiomas soportados, por lo que el rendimiento en castellano no esta documentado.
- No se dispone de evaluaciones de sesgos, alucinacion ni robustez en tareas de vision.
- El despliegue esta restringido al ecosistema MLX de Apple Silicon; no se documenta compatibilidad con herramientas de inferencia de GPU NVIDIA.
- Aunque la licencia es Apache 2.0, deben respetarse las condiciones del modelo base Cloudflare/clairic-flash al redistribuir o usar los pesos en produccion.
- El contexto de 32K esta condicionado a disponer de 16 GB de memoria unificada; con menos memoria sera necesario reducir la longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Variante 8-bit: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-mlx-4bit/
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: BENCHMARKS.md en el repositorio del modelo
