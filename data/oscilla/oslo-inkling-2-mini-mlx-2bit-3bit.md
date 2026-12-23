# Oscilla/OSLO-Inkling-2-Mini-MLX-2bit-3bit

## Resumen

OSLO-Inkling-2-Mini-MLX-2bit-3bit es una adaptación experimental de solo texto del modelo Inkling-2-Mini de Thinking Machines Lab, publicada por Oscilla bajo licencia Apache 2.0. Se trata de una cuantización mixta (2 y 3 bits) en formato MLX, diseñada específicamente para ejecutarse en Apple Silicon con memoria unificada, reduciendo el peso de los pesos de 18,93 GB del modelo original a 8,90 GB.

El modelo emplea una arquitectura de mezcla de expertos (MoE) y se distribuye como un paquete de dos shards de pesos en safetensors con metadatos MLX. Requiere un runtime MLX-LM con soporte para el formato Inkling, ya que versiones anteriores de workers de Oscilla rechazaban este formato de solo texto.

Su relevancia radica en que permite ejecutar un modelo MoE de tamaño medio en equipos Mac con memoria unificada moderada, aunque el propio autor advierte que la evaluación realizada es pequeña y no establece equivalencia general con el modelo original ni preparación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), formato inkling2_loop |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la demo limita la entrada a 4096 tokens descartando turnos antiguos) |
| Tipos de cuantizacion | 2 bits y 3 bits (cuantizacion mixta MLX); tambien existe una variante 4-bit del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), dos shards, 8,90 GB de payload |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines Lab, una arquitectura de mezcla de expertos (MoE) publicada bajo Apache 2.0. Oscilla realiza una adaptación independiente denominada OSLO (OS Forge), cuantizando los pesos a una combinación de 2 y 3 bits para MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original o en la adaptación.

La innovación técnica principal de esta ficha es la compresión de pesos: el payload de texto pasa de 18,93 GB en el modelo original a 8,90 GB en la versión OSLO. El autor reporta una concordancia del 88,48% en next-token agreement con el modelo original sobre 5.189 posiciones en 12 continuaciones, y una puntuación de 279/300 en ARC-Challenge forzado frente a 282/300 del original. El paquete requiere un runtime MLX-LM con soporte Inkling; se ha probado con mlx 0.32.5, transformers 5.24.1 y una revisión experimental de mlx-lm.

## Capacidades

- Generación de texto en modo conversacional (pipeline text-generation).
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge).
- Decodificación greedy en la demo incluida, con límite de 512 tokens por respuesta.
- Soporte de conversaciones multi-turno con gestión de contexto por descarte de turnos antiguos (límite de 4096 tokens de entrada en la demo).
- No soporta imágenes, audio ni herramientas (tool calling) según la model card.
- Capacidades multilingües: no disponibles.
- No se documentan modos de pensamiento ni etiquetas think en la información proporcionada.

## Casos de uso

- Experimentación local en Apple Silicon: el modelo permite probar un MoE cuantizado en un Mac con memoria unificada suficiente (el autor reporta picos de 12,16 GB de asignaciones MLX en benchmarks cortos), ideal para desarrolladores que quieren evaluar arquitecturas MoE sin GPU dedicada.
- Prototipado de asistentes conversacionales de solo texto: la demo incluida (chat.py) gestiona conversaciones multi-turno con contexto de hasta 4096 tokens, adecuada para validar flujos de chat antes de pasar a producción.
- Evaluación comparativa de cuantizaciones: al existir variantes 2/3-bit y 4-bit del mismo modelo base, sirve para estudiar el compromiso entre tamaño de pesos (8,90 GB frente a 18,93 GB) y calidad (88,48% de concordancia next-token, 279/300 en ARC-Challenge).
- Investigación sobre compresión de modelos MoE: el paquete documenta el proceso de adaptación (MODIFICATIONS.md) y permite reproducir experimentos de cuantización mixta 2/3 bits en formato MLX.
- Benchmarking de runtimes MLX: el autor compara Debug frente a Release de OscillaEngine (7,76 frente a 49,02 tokens/s en M5 Pro), por lo que el modelo sirve como carga de prueba para medir mejoras de compilación y optimización de motores de inferencia.
- Educación y demostraciones: al ser Apache 2.0 y de solo texto, es adecuado para talleres sobre cuantización, MoE y despliegue local en Mac sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Prueba local | Modelo original de texto | OSLO |
|---|---:|---:|
| Payload de pesos de texto | 18,93 GB | 8,90 GB |
| ARC-Challenge (elección forzada) | 282/300 | 279/300 |
| Respuestas cortas en 128 tokens | 12/12 | 12/12 |
| Concordancia next-token con el original | 100% | 88,48% |

En 200 casos adicionales de ARC, el original obtuvo 190 y OSLO 188. La concordancia se midió sobre 5.189 posiciones en 12 continuaciones.

Rendimiento de generación en un Apple M5 Pro con macOS 27.2 (OscillaEngine, temperatura cero, sin herramientas):

| Generación de texto | Debug tok/s | Release tok/s | Ejecuciones Release |
|---|---:|---:|---|
| OSLO 8,90 GB | 7,76 | 49,02 | 46,24; 51,88 |
| Inkling-2-Mini-MLX-4bit | 8,73 | 49,37 | 54,07; 45,60 |

El tiempo medio de seis peticiones en caliente bajó de 57,76 a 9,85 segundos con la build Release. El autor indica que no hay una ventaja clara de velocidad atribuible a la compresión, ya que ambos modelos Release intercambiaron posiciones entre ejecuciones.

## Requisitos de hardware

- VRAM/memoria unificada: el autor reporta picos de 12,16 GB de asignaciones MLX en benchmarks cortos; prompts más largos pueden requerir más. El payload de pesos es de 8,90 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (probado en Apple M5 Pro). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: diseñado para Apple Silicon (MLX), no para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX-LM con revisión experimental que soporte Inkling (probado con mlx 0.32.5, transformers 5.24.1 y mlx-lm git e2b5bbd3), o OscillaEngine en build Release. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49,02 tokens/s en Release y 7,76 tokens/s en Debug sobre M5 Pro; 9,85 segundos de media para seis peticiones en caliente en Release.
- Entorno probado: Python 3.13 en un entorno virtual limpio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSLO-Inkling-2-Mini-MLX-2bit-3bit | no disponible (MoE, recuento sin verificar) | no disponible (demo: 4096 tokens) | ARC-Challenge 279/300; 88,48% concordancia next-token | Apache 2.0 | Hugging Face, formato MLX |
| Inkling-2-Mini (original, texto) | no disponible | no disponible | ARC-Challenge 282/300; payload 18,93 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-MLX-4bit | no disponible | no disponible | 49,37 tok/s Release en M5 Pro | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La evaluación es pequeña y el propio autor advierte que no establece equivalencia general, seguridad, uso de herramientas, fiabilidad en contexto largo ni preparación para producción.
- La concordancia next-token con el original es del 88,48%, lo que implica divergencias en la generación respecto al modelo sin cuantizar.
- En una prueba de velocidad, una respuesta de ordenación añadió espacios no deseados.
- El modelo es de solo texto: no soporta imágenes, audio ni herramientas.
- La demo limita la entrada a 4096 tokens descartando turnos antiguos y las respuestas a 512 tokens.
- Requiere un runtime MLX-LM con soporte Inkling; un worker anterior de Oscilla rechazó este formato.
- El comparador 4-bit instalado difiere de la referencia de texto original.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero la adaptación es independiente y experimental; conviene revisar LICENSE y MODIFICATIONS.md antes de desplegar.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Oscilla/OSLO-Inkling-2-Mini-MLX-2bit-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Repositorio mlx-lm (revisión experimental): https://github.com/jundot/mlx-lm.git@e2b5bbd3bd9d186dea895e60802aa765e70b9d93
