# Xylolabs/ETA0-27B-MLX-3bit

## Resumen

ETA0-27B-MLX-3bit es una cuantización en 3 bits, en formato MLX, del modelo multimodal OpenMOSS-Team/ETA0-27B, publicada por Xylolabs. El modelo base es un agente encarnado ("embodied agent") de 27.000 millones de parámetros desarrollado por el equipo OpenETA del Shanghai Innovation Institute, derivado mediante ajuste fino de Qwen3.8-27B. Su función es leer múltiples vistas de cámara y el estado del robot, razonar sobre el siguiente paso y emitir llamadas a herramientas estructuradas que el entorno OpenETA ejecuta para devolver observaciones.

La relevancia de esta variante concreta es práctica: reduce el checkpoint BF16 a 14,57 GB (3 bits, cuantización OBS con `group_size=64`) manteniendo los pesos de visión, embeddings, normas y `lm_head` en BF16, lo que permite ejecutar un modelo de 27B con capacidades de visión en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`. El contexto máximo del modelo base es de 262.144 tokens (configuración `Qwen3_5ForConditionalGeneration`).

La ficha se centra en la versión cuantizada MLX, pero incluye los datos de evaluación del modelo base proporcionados por el autor, así como las métricas de degradación por cuantización publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (configuracion `Qwen3_5ForConditionalGeneration`), derivado de Qwen3.8-27B; incluye pesos de prediccion multi-token (`model-mtp.safetensors`) |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (maximo de configuracion del modelo base) |
| Tipos de cuantizacion | 3 bits (OBS, `group_size=64`) en esta variante; existen versiones 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); repo de 14,6 GB; el checkpoint base cuenta con 19 archivos safetensors |
| Libreria de inferencia | mlx / mlx-lm / mlx-vlm |
| Pipeline | image-text-to-text |
| Precision de componentes no cuantizados | BF16 (pesos de vision `model.visual.*`, embeddings, normas y `lm_head`) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo *conditional generation* (`Qwen3_5ForConditionalGeneration`), con un codificador de visión que procesa múltiples vistas de cámara y una torre de lenguaje que recibe además el estado del robot. Incluye pesos entrenados de predicción multi-token (MTP), lo que habilita decodificación especulativa; la model card base menciona el uso de DFlash2 (K=7) durante la evaluación. El modelo base es un ajuste fino de Qwen3.8-27B realizado por el equipo OpenETA en el Shanghai Innovation Institute, orientado a razonamiento de siguiente paso y emisión de llamadas a herramientas estructuradas que un bucle de control externo (OpenETA) ejecuta.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon RLHF o DPO. La cuantización a 3 bits se realizó con el método OBS (group_size=64) sobre los pesos del checkpoint `00420b36a47d`; el resto de componentes críticos (visión, embeddings, normas y cabeza de salida) permanecen en BF16 para limitar la degradación.

## Capacidades

- Modelado multimodal de tipo image-text-to-text: procesa múltiples vistas de cámara junto con texto y estado estructurado.
- Razonamiento de siguiente paso en tareas de manipulación robótica de horizonte largo.
- Emisión de llamadas a herramientas estructuradas (tool calling) para el bucle de ejecución de OpenETA.
- Razonamiento en varios pasos con reincorporación de observaciones tras cada acción ejecutada.
- Generación de texto conversacional (pipeline etiquetado como `conversational`).
- Predicción multi-token (MTP) entrenada, utilizable para decodificación especulativa.
- Soporte multilingüe: no disponible.
- Modos especiales (thinking, audio): no disponibles en la información proporcionada.

## Casos de uso

- Control de robots manipuladores en simulación: el modelo lee varias cámaras y el estado articular y emite llamadas a herramientas que OpenETA ejecuta; su contexto de 262.144 tokens permite retener historiales largos de episodios y observaciones sucesivas.
- Evaluación de políticas en entornos LIBERO, LIBERO-Pro y RoboCasa Cosmos: el modelo base reporta tasas de éxito del 89,75 %, 82,38 % y 52,30 % respectivamente, por lo que sirve como referencia de política para comparar nuevas variantes o configuraciones de inferencia.
- Prototipado en Apple Silicon: la versión 3-bit MLX (14,6 GB) permite ejecutar el modelo en equipos Mac con memoria unificada suficiente usando `mlx-lm`/`mlx-vlm`, sin GPU dedicada.
- Investigación en agentes encarnados con decodificación especulativa: al conservar los pesos MTP, se puede medir el impacto de técnicas de borrador (por ejemplo, DFlash2 con K=7) sobre la latencia del bucle de control.
- Análisis de degradación por cuantización: la serie 3/4/6/8 bits del mismo autor, con métricas KL y top-1 frente a BF16 en tres conjuntos, permite cuantificar el coste de precisión de cada tamaño de archivo antes de decidir una configuración de despliegue.
- Experimentos de visión-lenguaje fuera del ámbito robótico: el pipeline `image-text-to-text` y los pesos de visión en BF16 permiten usar el modelo como VLM genérico dentro de las capacidades reportadas del base.
- Integración en pipelines de agente con herramientas: el formato de emisión estructurada de llamadas a herramientas facilita envolverlo en un orquestador propio (por ejemplo, con un ejecutor de acciones y validación de esquemas).

## Benchmarks y rendimiento

Evaluación del modelo base ETA0-27B en simulación (modo CPU, inferencia TP2, DFlash2 con K=7; los tiempos de espera incluyen simulación e inferencia; los timeouts cuentan como fallo):

| Benchmark | Episodios validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79 % | no disponible |

Desglose en LIBERO: Spatial 100/100, Object 98/100, Goal 96/100 y LIBERO-10 65/100.

Evaluación de la cuantizacion (medida en NVIDIA H200 con MLX CUDA frente a BF16, en WikiText-2, chat y texto retenido):

| Version | Tamano | KL WikiText-2 | top-1 | KL chat | top-1 | KL retenido | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 14,57 GB | 0,063745 | 89,20 % | 0,332308 | 88,61 % | 0,108564 | 88,83 % | 0,168206 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48 % | 0,165136 | 93,16 % | 0,034248 | 93,95 % | 0,072102 | 38/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81 % | 0,050398 | 97,08 % | 0,002776 | 98,05 % | 0,018302 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39 % | 0,031664 | 98,08 % | 0,000685 | 98,81 % | 0,011014 | 39/40 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos de la variante 3-bit: 14,57 GB (repo de 14,6 GB); requiere memoria para KV cache y overhead de ejecucion, que crece con la longitud de contexto.
- Ejecucion principal via MLX: Apple Silicon con memoria unificada de al menos ~16 GB para contexto corto; para contextos largos (hasta 262.144 tokens) se necesita un Mac Studio/Mac Pro con 64 GB o mas, dado que los pesos BF16 de vision, embeddings, normas y `lm_head` se suman a los pesos cuantizados.
- Inferencia CUDA: las metricas del autor se obtuvieron en NVIDIA H200 con MLX CUDA (`mlx-lm`), de modo que se conoce la viabilidad en esa GPU, pero no hay cifras de throughput publicadas. No hay datos de VRAM para A100, RTX 4090 ni otras consumer GPUs.
- Los repositorios `mlx-lm` y `mlx-vlm` son las vias de despliegue documentadas. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles para esta variante cuantizada. Como referencia, el bucle de evaluacion del modelo base reporta tiempos medios por episodio de 6 min 13 s (LIBERO) a 19 min 20 s (RoboCasa Cosmos), incluyendo simulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-MLX-3bit (esta ficha) | 27B (segun nombre) | 262.144 | 3 bits MLX (14,57 GB) | Apache 2.0 | Hugging Face, MLX |
| ETA0-27B-MLX-4bit | 27B (segun nombre) | 262.144 | 4 bits MLX (17,382 GB) | Apache 2.0 | Hugging Face, MLX; KL medio 0,072 frente a 0,168 de 3 bits |
| ETA0-27B-MLX-6bit | 27B (segun nombre) | 262.144 | 6 bits MLX (23,419 GB) | Apache 2.0 | Hugging Face, MLX; KL medio 0,0183 |
| ETA0-27B-MLX-8bit | 27B (segun nombre) | 262.144 | 8 bits MLX (29,704 GB) | Apache 2.0 | Hugging Face, MLX; KL medio 0,0110 |
| OpenMOSS-Team/ETA0-27B | 27B (segun nombre) | 262.144 | BF16 | Apache 2.0 | Hugging Face; referencia de calidad para todas las cuantizaciones |

No hay modelos alternativos de terceros comparable en la informacion disponible; las comparaciones se limitan a las variantes del mismo autor.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion medible: KL medio de 0,168 y 89,20 % de top-1 en WikiText-2, con un KL en dominio de chat de 0,332 y 88,61 % de top-1. Si la tarea exige fidelidad alta, las variantes 6 y 8 bits reducen el KL en un orden de magnitud, a cambio de 23,4 y 29,7 GB.
- Las metricas de exito en simulacion (79,79 % global) corresponden al checkpoint base BF16 y al protocolo del equipo; la model card advierte explicitamente de que no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- La manipulacion de horizonte largo sigue siendo dificil, en particular en LIBERO-10 (65/100). Es imprescindible validar las llamadas a herramientas y el comportamiento en simulacion antes de usar hardware fisico, y mantener limites de movimiento independientes y supervision humana.
- La tasa de exito en RoboCasa Cosmos (52,30 %) es sustancialmente menor que en LIBERO, lo que indica sensibilidad al entorno y a tareas mas largas.
- Sesgos conocidos: no disponibles. Riesgo de alucinacion en llamadas a herramientas: no cuantificado; se recomienda validar esquemas y rangos de accion antes de ejecutar.
- Idiomas soportados: no disponibles. No conviene asumir un soporte multilingue mas alla de lo que el modelo base Qwen3.8 aporte.
- Licencia Apache 2.0, sin restricciones de uso comercial indicadas en la model card; conservar el archivo LICENSE del repositorio.
- Todos los artefactos del checkpoint base (19 archivos safetensors, incluidos los pesos MTP) deben mantenerse juntos; los pesos DFlash2 y NVFP4 son artefactos separados.
- Contexto: aunque la configuracion declara 262.144 tokens, el contexto usable depende del runtime y de la memoria disponible.
- La longitud de contexto efectiva en la variante 3-bit puede verse afectada por el overhead de un KV cache a precision completa, no documentado en la model card.
- El recuento de parametros no esta verificado en la ficha del repositorio; debe tratarse como dato derivado del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-mlx-3bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Archivo de benchmarks del repo: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit/resolve/main/BENCHMARKS.md
- Proyecto y demos de OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
