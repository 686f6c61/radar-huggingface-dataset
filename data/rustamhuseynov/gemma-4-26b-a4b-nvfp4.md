# RustamHuseynov/Gemma-4-26B-A4B-NVFP4

## Resumen

Gemma-4-26B-A4B-NVFP4 es una version cuantizada en formato NVFP4 del modelo multimodal Gemma 4 26B A4B IT desarrollado por Google DeepMind. La cuantizacion la ha llevado a cabo RustamHuseynov empleando NVIDIA Model Optimizer (nvidia-modelopt v0.43.0), con el objetivo de reducir el peso del modelo y acelerar la inferencia en hardware NVIDIA Blackwell. El modelo base es una arquitectura transformer de tipo Mixture of Experts (MoE) con 25,2 mil millones de parametros totales y 3,8 mil millones de parametros activos por token, disenada para cargas de razonamiento, agentes, codigo y comprension multimodal.

El modelo procesa entradas de texto e imagen (y video como secuencias de fotogramas) y genera texto. Su ventana de contexto alcanza los 256K tokens y soporta mas de 140 idiomas. La innovacion arquitectonica principal del modelo base es un mecanismo de atencion hibrido que intercala atencion local de ventana deslizante (1024 tokens) con atencion global completa, usando claves y valores unificados en las capas globales y Proportional RoPE (p-RoPE) para preservar el rendimiento en contextos largos.

Esta version cuantizada resulta relevante porque permite desplegar un modelo de 25,2B parametros con contexto de 256K en GPUs de consumo y estaciones de trabajo con soporte NVFP4, manteniendo licencia Apache 2.0 para uso comercial y no comercial. El repositorio tiene 18,8 GB y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atencion hibrida (sliding-window local + global) |
| Parametros totales | 25,2B (modelo base); 14.386.941.232 en safetensors del repo cuantizado |
| Parametros activos | 3,8B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NVFP4 (cuantizacion de 4 bits en formato NVIDIA FP4); tag adicional "8-bit" en el repo |
| Idiomas soportados | Mas de 140 idiomas (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado con NVIDIA Model Optimizer) |
| Capas | 30 |
| Ventana deslizante | 1024 tokens |
| Vocabulario | 262K tokens |
| Expertos | 8 activos / 128 totales + 1 compartido |
| Parametros del codificador de vision | ~550M |
| Modalidades de entrada | Texto, imagen (aspect ratio y resolucion variables), video (MP4/WebM) |
| Modalidades de salida | Texto |
| Runtime soportado | vLLM |
| Hardware compatible | NVIDIA Blackwell |
| Sistema operativo | Linux |
| Version de cuantizacion | nvidia-modelopt v0.43.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 30 capas, 128 expertos totales de los que se activan 8 por token mas un experto compartido, lo que resulta en 3,8B parametros activos sobre 25,2B totales. La atencion es hibrida: intercala capas de atencion local con ventana deslizante de 1024 tokens y capas de atencion global completa, con claves y valores unificados en las capas globales. Incorpora Proportional RoPE (p-RoPE) para sostener el rendimiento en la ventana de 256K tokens. El codificador de vision anade aproximadamente 550M parametros y admite resoluciones y relaciones de aspecto variables, con presupuestos de tokens visuales configurables de 70, 140, 280, 560 y 1120, y video de hasta 60 segundos a un fotograma por segundo.

El modelo base fue preentrenado por Google DeepMind con datos multimodales a gran escala (documentos web, codigo, imagenes y audio) con fecha de corte en enero de 2025 y cobertura de mas de 140 idiomas, con filtrado de CSAM, datos sensibles, calidad y seguridad. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Esta version concreta no se ha reentrenado: solo se ha cuantizado con NVIDIA Model Optimizer v0.43.0, usando como dataset de calibracion `cnn_dailymail` y `Nemotron-Post-Training-Dataset-v2` (ambos de recoleccion y etiquetado automatizados).

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 256K tokens.
- Razonamiento con modo thinking: cuando se activa, el modelo emite tokens de razonamiento (etiquetas think) ademas de la respuesta final.
- Generacion de codigo y asistencia en tareas de programacion.
- Comprension multimodal de imagenes con relacion de aspecto y resolucion variables y presupuestos de tokens visuales ajustables.
- Procesamiento de video como secuencias de fotogramas (hasta 60 segundos a 1 fps).
- Function calling / tool calling para integracion en flujos con herramientas externas.
- Flujos agenticos y razonamiento multi-paso (declarado en la model card del modelo base).
- Extraccion de datos de imagenes y resumen de texto.
- Capacidades multilingues en mas de 140 idiomas.
- Soporte de despliegue en vLLM sobre GPUs NVIDIA Blackwell.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial largo gracias a los 256K tokens de contexto, y el modo thinking permite respuestas razonadas en consultas complejas.
- Extraccion de datos de documentos e imagenes: con el codificador de vision y presupuestos de tokens visuales configurables (70 a 1120), se puede ajustar el coste por imagen para tareas de extraccion estructurada en facturas, formularios o capturas.
- Generacion de codigo en produccion: el soporte de function calling permite integrarlo en pipelines de CI/CD y asistentes de IDE que invocan herramientas de compilacion, tests o busqueda de codigo.
- Analisis de video de vigilancia o monitorizacion: procesa hasta 60 segundos de video a 1 fps para resumir eventos o detectar contenido relevante en flujos automatizados.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento con etiquetas think y contexto largo lo hace adecuado para agentes que mantienen estado a lo largo de tareas extensas.
- Resumen de documentos largos: articulos, informes o transcripciones que superan la ventana de modelos convencionales caben en los 256K tokens sin necesidad de troceado.
- Asistencia multilingue: atencion y generacion en mas de 140 idiomas para plataformas con usuarios internacionales.
- Investigacion y educacion: experimentacion con modelos MoE cuantizados en entornos academicos con GPUs Blackwell.

## Benchmarks y rendimiento

La model card menciona que se evaluo el modelo en benchmarks de razonamiento y codigo (cita MMLU Pro como benchmark de comprension multilingue multitarea), pero no incluye los resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 18,8 GB en safetensors cuantizados en NVFP4; se necesita VRAM adicional para cache KV (contexto de 256K) y buffers de activacion.
- GPU recomendadas: NVIDIA Blackwell (arquitectura declarada como compatible); el formato NVFP4 requiere soporte de hardware para FP4.
- Cabe en GPU de consumo: si, en GPUs Blackwell de gama alta con suficiente VRAM para pesos mas cache KV; no se especifica el modelo exacto en la informacion disponible.
- Opciones de despliegue: vLLM es el unico runtime declarado en la model card; no se mencionan llama.cpp, Ollama ni TGI.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-NVFP4 (este) | 25,2B / 3,8B | 256K | Apache 2.0 | safetensors NVFP4 | Hugging Face (RustamHuseynov) |
| google/gemma-4-26B-A4B-it (base) | 25,2B / 3,8B | 256K | Apache 2.0 | safetensors sin cuantizar | Hugging Face (Google) |
| nvidia/Gemma-4-26B-A4B-NVFP4 | 25,2B / 3,8B | 256K | Apache 2.0 | safetensors NVFP4 | Hugging Face (NVIDIA) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede introducir degradacion de calidad respecto al modelo base en FP16/BF16; no se aportan metricas de esa perdida en la informacion disponible.
- El formato NVFP4 esta atado a hardware NVIDIA Blackwell: no es desplegable en GPUs Ampere, Hopper ni en CPU segun la informacion disponible.
- Solo se declara vLLM como runtime soportado; otras herramientas de inferencia no estan validadas.
- Riesgo de alucinacion inherente a los modelos generativos; la model card no documenta mitigaciones especificas para esta version cuantizada.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base se filtro por seguridad y calidad, pero no se detallan evaluaciones de sesgo.
- El modelo base tiene fecha de corte de enero de 2025: no conoce eventos posteriores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google DeepMind y la model card enlaza los terminos de Gemma; conviene revisar ambas condiciones antes de produccion.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad en el momento de la consulta.
- El autor de la cuantizacion no es NVIDIA ni Google; la model card original de NVIDIA indica que el modelo no es propiedad de NVIDIA y se desarrollo para requisitos de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RustamHuseynov/Gemma-4-26B-A4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version oficial de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Licencia Apache 2.0 de Gemma: https://ai.google.dev/gemma/apache_2
- Dataset de calibracion cnn_dailymail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset de calibracion Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
