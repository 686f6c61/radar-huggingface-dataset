# Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit

## Resumen

Llama-3.2-3B-Instruct-MLX-8bit es una cuantizacion en 8 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo base es un transformer decoder-only de 3.212.749.824 parametros desarrollado por Meta, afinado para instrucciones y conversacion. Esta version no modifica la arquitectura ni el entrenamiento: aplica cuantizacion afina de 8 bits (grupo de 64, normas/escalas/sesgos en BF16) sobre los pesos originales y los serializa en safetensors para su uso con mlx_lm.

Su relevancia es practica: permite ejecutar un modelo de 3B con una fidelidad respecto al BF16 de referencia muy alta (divergencia KL media de 0,000925 en WikiText-2 y 98,02 % de acuerdo top-1) ocupando 3,41 GB en disco, lo que lo hace viable en Mac con 16 GB de memoria unificada y contexto de hasta 32K. Es una pieza util para prototipado local en Apple Silicon, no para despliegue en servidores GPU convencionales.

La ficha se centra en las caracteristicas verificables del artefacto publicado (cuantizacion, tamano, metricas de fidelidad, requisitos de hardware) y en las del modelo base, ya que la model card del autor es muy escueta y no documenta datos de entrenamiento ni benchmarks de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado en 8 bits para MLX |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la model card del autor) |
| Tipos de cuantizacion | 8-bit affine, group size 64, normas/escalas/sesgos en BF16; existe variante 4-bit (OBS) del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria mlx); no se publica GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Llama 3.2, con atencion causal estandar y 3.212.749.824 parametros. Meta lo entreno y afino para instrucciones (SFT y preferencias) antes de su publicacion; esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineamiento, por lo que se indican como no disponibles.

La aportacion de Xylolabs es exclusivamente de compresion: cuantizacion afina de 8 bits con tamano de grupo 64 y parametros de escala, sesgo y normalizacion mantenidos en BF16 para preservar precision. La model card reporta la fidelidad frente a la referencia BF16 (commit 0cb88a4f) medida como divergencia KL y acuerdo top-1. El mismo autor publica una variante de 4 bits calibrada con OBS (Optimal Brain Surgeon basado en Hessiano), que sirve como alternativa de menor huella. No se documentan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en el estilo instruct del modelo base.
- Razonamiento basico y respuesta a instrucciones; sin modo de razonamiento explicito documentado ni etiquetas think.
- Generacion de codigo y tareas de matematicas sencillas, limitadas por el tamano de 3B del modelo base.
- Soporte de tool calling y function calling heredado del formato instruct de Llama 3.2 (no verificado en esta cuantizacion).
- Capacidades multilingues del modelo base (ocho idiomas oficiales en Llama 3.2), aunque la model card no las enumera.
- Ejecucion local en Apple Silicon mediante mlx_lm, con contexto de hasta 32K tokens.
- No incluye vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Prototipado local en Mac: desarrollar y probar prompts, plantillas de chat y flujos conversacionales en un portatil con 16 GB de memoria unificada, sin depender de servicios en la nube.
- Asistentes de escritorio y herramientas CLI: integrar el modelo en utilidades de linea de comandos o apps nativas de macOS mediante mlx_lm, aprovechando su baja huella (3,41 GB) y su contexto de 32K.
- Generacion de codigo asistida en el editor: autocompletado, explicacion de fragmentos y generacion de tests para proyectos pequenos, con la ventaja de que el codigo no sale del equipo.
- Resumen y extraccion de informacion de documentos: procesar articulos, informes o transcripciones de hasta 32K tokens en local para obtener resumenes y entidades, util en entornos con requisitos de privacidad.
- Clasificacion y etiquetado de texto por lotes: tareas de moderacion, categorizacion de tickets o análisis de sentimiento ejecutadas en local, donde el throughput no es critico y prima el coste cero por token.
- Educacion e investigacion: banco de pruebas para estudiar el efecto de la cuantizacion (8 bits frente a 4 bits) sobre la calidad, gracias a las metricas KL y top-1 publicadas por el autor.
- Chatbot de soporte de bajo volumen: atender consultas frecuentes en una pequena web o herramienta interna, con la salvedad de que la calidad de un 3B limita la complejidad de las respuestas.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano en disco | 3,41 GB | 1,85 GB |
| WikiText-2 KL | 0,000925 | 0,034749 |
| WikiText-2 top-1 | 98,02 % | 90,04 % |
| Held-out KL | 0,001348 | 0,042642 |
| Held-out top-1 | 97,90 % | 89,80 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en Apple Silicon (MLX); no es compatible con CUDA ni con GPUs NVIDIA.
- Memoria unificada: la model card indica que funciona con 16 GB (MacBook Air, Mac mini) y con configuraciones superiores de 24, 36, 48, 64, 128 y 256 GB, todas con contexto de 32K.
- Huella en disco: 3,41 GB para los pesos en 8 bits; el repo ocupa 3,4 GB.
- Cabe en cualquier Mac con chip de la serie M y 16 GB o mas de memoria unificada; no aplica a GPUs de consumo tipo RTX 4090.
- Despliegue mediante mlx_lm (comando mlx_lm.generate); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 32K | safetensors / MLX | llama3.2 | 3,41 GB, KL 0,000925 |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 32K | safetensors / MLX | llama3.2 | 1,85 GB, KL 0,034749 |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128K (modelo base) | safetensors / transformers | llama3.2 | Referencia sin cuantizar |
| Otros modelos de 3B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de 3B: capacidad de razonamiento y conocimiento factual limitada frente a modelos de 7B o superiores; propenso a errores en tareas complejas.
- Riesgo de alucinacion inherente al modelo base, no corregido por la cuantizacion.
- La cuantizacion introduce una degradacion medible, aunque pequena en 8 bits (KL 0,000925, top-1 98,02 %); en 4 bits la degradacion es mucho mayor (top-1 90,04 %).
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon; no desplegable en infraestructura GPU estandar.
- La model card no documenta idiomas, sesgos ni evaluaciones de seguridad; se heredan los del modelo base, que no se detallan aqui.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (umbral de usuarios activos mensuales, obligaciones de atribucion y restricciones de uso); conviene revisar el texto completo antes de produccion.
- El contexto declarado de 32K en la model card debe validarse en la practica; el modelo base soporta 128K, pero esta version no documenta esa extension.
- Fecha de creacion y actualizacion del repo (diciembre de 2026) y bajo numero de descargas (59): artefacto poco contrastado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face (enlace relativo, no se dispone de URL absoluta)
