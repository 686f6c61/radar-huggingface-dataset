# Tomoali/d1-2B-ryzen-ai-npu

## Resumen
d1-2B-ryzen-ai-npu es una conversion a ONNX Runtime del modelo LiquidAI/d1-2B, orientada a ejecucion en la NPU (unidad de procesamiento neuronal) de los procesadores AMD Ryzen AI. Lo publica el usuario Tomoali y se distribuye bajo la licencia LFM Open License v1.0, con un pipeline image-text-to-text que combina procesamiento de imagen y texto en un modelo de 2.000 millones de parametros de la familia LFM3 de Liquid AI.

El modelo esta pensado para cargas de "decision" sobre plataformas Ryzen AI, aprovechando la aceleracion NPU via ONNX Runtime en lugar de GPU o CPU. Su relevancia practica es acotada: el propio autor lo marca como obsoleto y remite a una alternativa independiente mas rapida (Artlite). El repositorio ocupa 2,4 GB e incluye codigo personalizado y pesos cuantizados.

La ficha refleja la informacion disponible: al tratarse de una conversion comunitaria de un checkpoint base, los datos de entrenamiento, benchmarks y cuantizaciones concretas no estan publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo de la familia LFM3 (Liquid) con capacidad de vision, exportado a ONNX |
| Parametros totales | 2B (segun el nombre del modelo y el checkpoint base LiquidAI/d1-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizado (base_model_relation: quantized); esquema exacto no disponible |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | LFM Open License v1.0 (licencia "other" en HF) |
| Formato de pesos | ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia LFM3 de Liquid AI y su naturaleza multimodal (image-text-to-text). El modelo base es LiquidAI/d1-2B, y esta variante deriva de una relacion de cuantizacion respecto a LiquidAI/d1-2B-ONNX. Los archivos convertidos y reestructurados se identifican en el fichero NOTICE, y la libreria de ejecucion es ONNX Runtime integrandose con la NPU de Ryzen AI.

No se publican en la model card datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas. Tampoco se documentan detalles como decodificacion especulativa o mecanismos de atencion. Cualquier afirmacion sobre estos puntos seria especulativa y no se incluye.

## Capacidades
- Generacion de texto conversacional en ingles y japones.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): admite entrada de imagen junto con instrucciones textuales.
- Orientado a tareas de "decision" segun el etiquetado del propio modelo (tag decision).
- Ejecucion acelerada en NPU de procesadores AMD Ryzen AI mediante ONNX Runtime.
- Requiere o depende de codigo personalizado (tag custom_code), lo que implica gestion de contexto de ejecucion propio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking, audio u otras funciones avanzadas.

## Casos de uso
- Clasificacion y decision local en portatiles Ryzen AI: el modelo podria emplearse para tareas de interpretacion de imagenes y decisiones sencillas sin depender de la nube, aprovechando la NPU del equipo.
- Asistentes de escritorio acotados: al ejecutarse en ONNX Runtime sobre NPU, encaja en aplicaciones de escritorio que necesitan capacidad texto-imagen con bajo consumo energetico.
- Procesamiento de imagenes con instrucciones en japones o ingles: util para escenarios bilingues en entornos de desarrollo locales.
- Prototipado de pipelines ONNX/NPU: sirve como referencia tecnica para entender como empaquetar un modelo Liquid LFM3 sobre Ryzen AI.
- Experimentacion con cuantizacion de modelos multimodales de 2B: el repositorio ofrece un punto de partida para evaluar el impacto de la cuantizacion en tareas imagen-texto.
- Educacion e investigacion en despliegue edge/NPU: util como ejemplo didactico de conversion y ejecucion de modelos en aceleradores locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia orientada a la NPU integrada en procesadores AMD Ryzen AI; el modelo no declara requisitos de GPU convencional.
- VRAM estimada: no disponible como dato de GPU; el repositorio pesa 2,4 GB en disco, lo que da una referencia del espacio de almacenamiento necesario para los pesos ONNX cuantizados.
- Compatibilidad con tarjetas graficas (A100, H100, RTX 4090) no documentada; el objetivo declarado es la NPU Ryzen AI.
- No se confirma compatibilidad con GPU de consumo, ya que la libreria es onnxruntime y el foco es la NPU.
- Opciones de despliegue: ONNX Runtime (libreria declarada) sobre AMD Ryzen AI; no se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor indica ademas que la implementacion no es competitiva frente a una alternativa independiente ("Artlite").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomoali/d1-2B-ryzen-ai-npu | 2B (nombre) | No disponible | No disponible; marcado como obsoleto por el autor | LFM Open License v1.0 | Hugging Face (70 descargas) |
| Artlite (alternativa citada por el autor) | No disponible | No disponible | Descrito por el autor como mas rapido | Posee wrapper MIT; modelo sujeto a licencia LFM | GitHub (artlite-project) |
| LiquidAI/d1-2B (base) | 2B (nombre) | No disponible | No disponible en la informacion | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias
- El autor marca explicitamente el modelo como OBSOLETO y no recomendado; recomienda usar la alternativa Artlite.
- Licencia LFM Open License v1.0: restringe el uso comercial a entidades legales con ingresos anuales de 10 millones de USD o superiores; es necesario leer la licencia completa antes de un uso comercial.
- Idiomas limitados: solo ingles y japones (en, ja); sin soporte documentado para castellano.
- Riesgo de alucinacion: no documentado por el autor, pero es inherente a los modelos de 2B parametros en tareas generativas; debe validarse en produccion.
- Sesgos conocidos: no documentados.
- Limitacion de contexto: no disponible.
- Depende de codigo personalizado (custom_code) y del SDK de AMD Ryzen AI; las DLL del SDK de AMD no se redistribuyen, lo que anade requisitos de entorno.
- Proyecto comunitario no afiliado a Liquid AI ni a AMD, lo que reduce garantias de mantenimiento.
- La unica licencia de ejecucion (MIT) aplica al wrapper independiente, no al modelo ni a los ficheros derivados.

## Enlaces
- Hugging Face: https://huggingface.co/Tomoali/d1-2B-ryzen-ai-npu
- Modelo base: LiquidAI/d1-2B (referenciado en la model card, sin URL explicita)
- Modelo base ONNX: LiquidAI/d1-2B-ONNX (referenciado en la model card, sin URL explicita)
- Alternativa recomendada: https://github.com/artlite-project/artlite/blob/main/docs/models/lfm3.md#d1-2b-decision-model
- Licencia LFM Open License v1.0: fichero `LICENSE` en el repositorio de Hugging Face
- Atribucion de ficheros convertidos: fichero `NOTICE` en el repositorio de Hugging Face
