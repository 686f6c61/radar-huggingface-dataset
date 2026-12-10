# onecanvas/OneCanvas-Qwen3-VL-2B

## Resumen

OneCanvas-Qwen3-VL-2B es un modelo de vision-lenguaje especializado en comprension de escenas 3D, desarrollado por Bartłomiej Baranowski (TU Munich), Dave Zhenyu Chen (Huawei) y Matthias Nießner (TU Munich). Se construye sobre el backbone Qwen3-VL-2B-Instruct mediante ajuste fino con LoRA, y resuelve el problema de responder preguntas sobre una escena 3D a partir de vistas RGB-D con pose conocida. En lugar de fusionar o remuestrear las observaciones, el metodo proyecta cada parche de imagen al punto 3D donde fue observado y los distribuye sobre un unico lienzo panoramico equirectangular visto desde un punto de vista elegido, que el VLM lee junto a la pregunta.

La innovacion central es que cada parche proyectado conserva su longitud y latitud continuas en el lienzo, de modo que las observaciones solapadas permanecen como tokens separados sin perdida de informacion. La posicion angular y el indice de fotograma de origen entran al modelo a traves del MRoPE, y un pequeno embedding aprendido aporta coordenadas metricas 3D. Solo se entrenan los adaptadores LoRA y ese embedding, sobre un backbone congelado.

Esta es la variante de 2B pensada para GPUs mas pequenas, entrenada con el mismo procedimiento de dos etapas que la version de 8B. Es relevante porque demuestra que la comprension de escenas 3D de interiores puede lograrse con un modelo de 2.127 millones de parametros, manteniendo un rendimiento cercano al de su hermano mayor en benchmarks como SQA3D, VSI-Bench y SPBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) con LoRA y embedding de posicion 3D; lienzo panoramico equirectangular |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 5.0 GB, incluye `depth_embedding.pt`, `lineage.json`, `resolved_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct congelado. Un extractor de caracteristicas congelado codifica cada vista de entrada; la profundidad y la pose de camara elevan cada parche a 3D, y cada parche elevado conserva su longitud y latitud continuas sobre un lienzo equirectangular construido alrededor del origen elegido. Las observaciones solapadas se mantienen como tokens separados, sin fusion ni remuestreo. La posicion angular y el indice de fotograma de origen se inyectan mediante el MRoPE del backbone, y un embedding aprendido aporta las coordenadas metricas 3D. Solo se entrenan los adaptadores LoRA y dicho embedding.

El entrenamiento sigue dos etapas: una etapa 1 de curriculum (paso 30.000) y una etapa 2 de QA (paso 3.500), ejecutadas sobre Qwen3-VL-2B-Instruct. La etapa 2 se selecciono por precision en VSI-Bench sobre una muestra fija de 1.500 preguntas, plana desde el paso 2.500. Un ajuste especifico del backbone: al inicio de la etapa 2 la compuerta de geometria se reescala una vez contra la norma tipica de caracteristicas visuales del backbone; para el 2B ese valor es 28.2 (frente a 20.3 del 8B), y este modelo se entreno con el. El modelo indexa los fotogramas de origen por su indice bruto en el eje temporal del MRoPE (`temporal_raw_frame_index: true`), a diferencia del 8B que usa el indice normalizado.

## Capacidades

- Comprension de escenas 3D de interiores a partir de vistas RGB-D con pose (respuesta a preguntas sobre objetos, recuento, relaciones espaciales).
- Razonamiento espacial y metrico sobre el lienzo panoramico.
- Visual question answering sobre multiples vistas de una misma escena.
- Proyeccion de parches a un lienzo equirectangular con preservacion de observaciones solapadas.
- Integracion de profundidad metrica (en milimetros, convencion de PNG de sensor) e intrinsecos de camara.
- Capacidades heredadas del backbone Qwen3-VL-2B-Instruct (generacion de texto, comprension visual general), aunque el ajuste esta orientado a escenas 3D.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada para este ajuste.

## Casos de uso

- Recorrido virtual con preguntas: dado un conjunto de fotogramas RGB-D capturados en una habitacion, el modelo responde cuantas sillas hay o que objeto esta a la izquierda de la mesa, usando la proyeccion al lienzo para razonar sobre la geometria real.
- Robotica de interior: un agente movil equipado con camara RGB-D puede consultar al modelo sobre la distribucion espacial de obstaculos y objetos antes de planificar una trayectoria, gracias a las coordenadas metricas 3D.
- Digitalizacion de interiores y modelado: a partir de capturas de escaneo (estilo ScanNet/ARKitScenes) el modelo puede responder preguntas de inventario y disposicion de mobiliario para generar descripciones o etiquetas.
- Asistencia a personas con discapacidad visual: el modelo puede describir la escena capturada por un dispositivo con profundidad, indicando posiciones relativas y distancias de objetos relevantes.
- Evaluacion de escenas sinteticas: en pipelines de simulacion 3D, el modelo sirve para validar que la escena generada contiene los objetos esperados y en la disposicion correcta.
- Investigacion en comprension 3D: como baseline reproducible de 2B para experimentos de razonamiento espacial, con codigo y scripts de evaluacion publicados (SQA3D, VSI-Bench, SPBench).
- Analisis de capturas de ARKitScenes: procesamiento de escenas de interior con entradas gravity-upright a 640x480 para tareas de QA espacial.

## Benchmarks y rendimiento

| Benchmark | Metrica | OneCanvas-Qwen3-VL-2B | OneCanvas-Qwen3-VL-8B |
|---|---|---:|---:|
| SQA3D | EM@1 | 59.76 | 65.53 |
| VSI-Bench | Media de ocho categorias | 64.85 | 71.16 |
| SPBench (zero-shot) | Media de SI y MV | 73.41 | 74.41 |

Los resultados corresponden al modelo descargable sobre los conjuntos de test completos, medidos con los comandos de evaluacion del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.127 millones de parametros, en precision completa (fp16/bf16) los pesos ocupan aproximadamente 4,3 GB, a los que se suma el estado de geometria y las activaciones del procesamiento de multiples vistas.
- GPU recomendadas: el modelo esta pensado para GPUs mas pequenas que la version de 8B; una RTX 4090 o A100 permiten ejecutarlo con holgura, y cabe en GPUs consumer con suficiente VRAM.
- Cabe en GPU consumer: si, dado el tamano del backbone de 2B; se requiere ademas cargar el codigo de OneCanvas y el estado de geometria.
- Opciones de despliegue: no es compatible con una carga estandar `AutoModel`; requiere el paquete `onecanvas` (`pip install -e .`) y las funciones `load_onecanvas_model` y `process_vision_and_generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SQA3D (EM@1) | VSI-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OneCanvas-Qwen3-VL-2B | 2.127 M | no disponible | 59.76 | 64.85 | MIT | Hugging Face |
| OneCanvas-Qwen3-VL-8B | no disponible | no disponible | 65.53 | 71.16 | MIT (segun repo) | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con otros modelos de comprension de escenas 3D fuera de la familia OneCanvas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere cargar el estado de geometria completo (`depth_embedding.pt`, `lineage.json`, `resolved_config.json`); cargar solo los pesos produce un canal de geometria inicializado aleatoriamente y respuestas metricas silenciosamente incorrectas.
- No funciona con una carga estandar de transformers; depende del codigo de OneCanvas y de que el nombre del directorio contenga `Qwen3-VL`.
- El modelo esta especializado en escenas 3D de interiores con vistas RGB-D y pose; su rendimiento fuera de ese dominio no esta documentado.
- Usa indice bruto de fotograma en el eje temporal del MRoPE (`temporal_raw_frame_index: true`), distinto del 8B; mezclar configuraciones entre variantes produce errores.
- El ajuste de la compuerta de geometria es especifico del backbone (28.2 para el 2B); reentrenar con el valor del 8B daria resultados distintos.
- Riesgo de alucinacion en recuentos y relaciones espaciales no documentado explicitamente, pero inherente a los VLM.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el ajuste esta orientado a preguntas en el formato de los benchmarks (presumiblemente ingles).
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3-VL-2B-Instruct subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/onecanvas/OneCanvas-Qwen3-VL-2B
- Modelo de 8B: https://huggingface.co/onecanvas/OneCanvas-Qwen3-VL-8B
- Paper: https://arxiv.org/abs/2606.19253
- Pagina del proyecto: https://baranowskibrt.github.io/onecanvas/
- Video: https://www.youtube.com/watch?v=NIaHLB9gA7s
- Codigo: https://github.com/baranowskibrt/onecanvas
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
