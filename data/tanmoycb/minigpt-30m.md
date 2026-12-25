# tanmoycb/MiniGPT-30M

## Resumen

MiniGPT-30M es un modelo de lenguaje de tipo transformer decoder-only de apenas 30 millones de parametros, publicado por el usuario tanmoycb en Hugging Face bajo licencia MIT. Segun la informacion disponible, forma parte de un proyecto de implementacion desde cero ("from first principles") de un GPT autoregresivo compacto, orientado a fines educativos y de experimentacion mas que a uso en produccion.

El modelo no cuenta con model card descriptiva: el README solo declara la licencia MIT, sin informacion sobre arquitectura detallada, datos de entrenamiento, tokenizador o capacidades. Tampoco registra descargas ni likes en el momento de la consulta (0 y 0), lo que sugiere un artefacto recien publicado.

Su relevancia es limitada pero clara: sirve como referencia minima para estudiar el ciclo completo de entrenamiento e inferencia de un GPT (tokenizacion, atencion causal, decodificacion autoregresiva) en hardware muy modesto. No debe confundirse con el modelo multimodal MiniGPT-4 de KAIST, con el que solo comparte nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT autoregresivo), segun la descripcion del proyecto |
| Parametros totales | 30 millones (aproximadamente, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La unica referencia tecnica disponible indica que MiniGPT se implementa como un transformer decoder-only de pequeno tamano, con decodificacion autoregresiva propia de la familia GPT. No se especifican numero de capas, dimension de embeddings, cabezas de atencion, tipo de normalizacion, funcion de activacion ni tokenizador empleado.

Tampoco hay datos sobre el corpus de entrenamiento: se desconoce el numero de tokens, la composicion del dataset, si se aplico ajuste supervisado, RLHF o DPO, y si el entrenamiento se realizo desde cero o mediante destilacion. La ausencia de detalles en la model card impide evaluar la calidad y la trazabilidad del proceso.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada a la arquitectura GPT descrita en el proyecto.
- No hay evidencia en la informacion disponible de soporte de tool calling ni de function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modos especiales (thinking, vision, audio).

## Casos de uso

- Docencia y estudio de transformers: el modelo permite inspeccionar un GPT completo con solo 30 millones de parametros, util para explicar atencion causal y decodificacion en asignaturas de aprendizaje profundo.
- Prototipado de pipelines de inferencia: sirve para probar integraciones con llama.cpp, ONNX Runtime o servidores propios antes de escalar a modelos mayores.
- Experimentos de tokenizacion: al ser pequeno, permite entrenar y evaluar tokenizadores propios en minutos y medir su efecto en la perplejidad.
- Pruebas de cuantizacion y despliegue en CPU: su tamano facilita comparar tecnicas de compresion y medir latencias en entornos sin GPU.
- Benchmarking de infraestructura: puede usarse como carga de trabajo sintetica para validar servidores de inferencia (vLLM, TGI) con un modelo trivial de gestionar.
- Generacion de texto de baja exigencia en entornos educativos o demos offline, siempre que el usuario acepte la ausencia de garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 120 MB solo para pesos (30 M x 4 bytes), mas overhead de activaciones y cache KV; en FP16 o BF16 baja a unos 60 MB.
- Cabe sin dificultad en cualquier GPU consumer, incluidas GTX 1050 Ti, RTX 2060, RTX 3060 o superiores, y tambien en CPU.
- GPU recomendadas: ninguna en particular; el modelo es demasiado pequeno para necesitar A100, H100 o incluso una RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama, Transformers con PyTorch o cualquier runtime que soporte el formato de pesos, que no se especifica en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniGPT-30M (tanmoycb) | 30 M | no disponible | MIT | Hugging Face |
| GPT-2 (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face |
| TinyStories-1M (roneneldan) | 1 M | no disponible en la informacion | MIT | Hugging Face |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa es aproximada: no hay datos publicados de rendimiento de MiniGPT-30M, por lo que solo puede contrastarse por tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, por lo que no puede evaluarse el riesgo de sesgos ni de contaminacion del corpus.
- Un modelo de 30 millones de parametros tiene una capacidad de modelado del lenguaje muy limitada: es esperable una alta tasa de alucinacion y de incoherencias en generaciones largas.
- Se desconoce la longitud de contexto soportada y los idiomas cubiertos; no debe asumirse buen rendimiento en castellano.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, siempre que se conserve el aviso de copyright, aunque la ausencia de informacion sobre el origen de los datos de entrenamiento es un riesgo legal a considerar.
- No hay evidencia de evaluaciones de seguridad, filtros de contenido ni alineacion; no se recomienda su uso en produccion orientada al usuario final.
- El proyecto comparte nombre con MiniGPT-4 (KAIST); hay que verificar la URL al referenciarlo para evitar confusiones.

## Enlaces

- Hugging Face: https://huggingface.co/tanmoycb/MiniGPT-30M
- Proyecto "MiniGPT: Rebuilding GPT from First Principles": referencia en resultados de busqueda web (URL no verificable en la informacion disponible)
