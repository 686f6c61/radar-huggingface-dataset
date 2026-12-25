# Xylolabs/Ling-3.0-tiny-DEEPX

## Resumen

Ling-3.0-tiny-DEEPX es un paquete de grafos DXNN (formato propietario de DEEPX) que cuantiza el modelo inclusionAI/Ling-3.0-tiny para su ejecución sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime (v0.7.0 o superior) en un host Linux. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y resuelve el problema de llevar un modelo MoE de lingüística y razonamiento a aceleradores de borde de bajo consumo en lugar de a GPUs.

El modelo base Ling-3.0-tiny es un transformer MoE de inclusionAI; las capas 1 a 23 contienen 128 expertos enrutados cada una, cuantizados en GPTQ de 4 bits, mientras que el resto de pesos de la NPU son de 6 bits con algunas filas en 8 bits. Los embeddings, el enrutamiento, las normalizaciones y la atención se ejecutan en el host. El contexto máximo no se especifica en la ficha; los ejemplos de arranque usan `--ctx 1024`.

Es relevante como ejemplo temprano y reproducible de despliegue MoE cuantizado sobre NPU de borde con verificación frente a simulador y métricas de fidelidad numérica frente a FP32. El repositorio ocupa 4,7 GB y se distribuye bajo licencia MIT, igual que el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE; capas 1 a 23 con 128 expertos enrutados; enrutamiento, atención, normas y embeddings en host |
| Parámetros totales | No disponible (no indicado en la model card) |
| Parámetros activos | No disponible (no indicado en la model card) |
| Longitud de contexto | No disponible como límite oficial; los ejemplos usan `--ctx 1024` |
| Tipos de cuantización | GPTQ 4 bits en expertos enrutados; 6 bits en el resto de pesos NPU; algunas filas en 8 bits |
| Idiomas soportados | Inglés y coreano (etiqueta de idioma: en, ko) |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN para NPU DX-M1 y tensores en safetensors en el subdirectorio `hf/`; runtime dx-open-runtime |
| Modelo base | inclusionAI/Ling-3.0-tiny (revisión 9a98e35fe1c9ee255f78dd64771c7ae15a799481) |
| Tamaño del repositorio | 4,7 GB (4,12 GB de grafos y escalas; 566 MB de `hf/`) |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2), firmware 2.8.1, driver dxm1-open 3.2.3 |
| Requisitos de software | Linux, Rust 1.100+, dx-open-runtime v0.7.0, `transformers`, `jinja2` |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo base (volumen de tokens, composición del dataset ni si hubo RLHF o DPO); toda esa información pertenece a la documentación de inclusionAI/Ling-3.0-tiny. Lo que sí describe el autor del paquete es la partición de la inferencia: las capas MoE 1 a 23, con 128 expertos enrutados por capa, se ejecutan en la NPU en GPTQ de 4 bits, mientras que el resto de pesos de la NPU se cuantizan a 6 bits y algunas filas a 8 bits. Los embeddings, la lógica de enrutamiento, las normalizaciones y la atención residen en el host y se procesan con CPU y software convencional.

El paquete se ejecuta con dx-open-runtime v0.7.0 sobre el driver dxm1-open, con la opción `--ling3-plan` para planificar memoria y la opción `--ling3` para inferencia, admitiendo `--ids` para prompts tokenizados, `--batch-packed`, `--batch-tails`, `--threads` y `--ctx`. El modo de razonamiento se controla con el parámetro de plantilla de chat `enable_thinking` (desactivado en los ejemplos de arranque). La verificación de fidelidad numérica se realizó en el simulador de dx-open-compiler, que coincide con la tarjeta en las 3.060 llamadas NPU de una ejecución completa.

## Capacidades

- Generación de texto en inglés y coreano, con plantilla de chat Jinja2 para prompts de usuario/asistente.
- Modo de razonamiento opcional mediante el parámetro `enable_thinking` de la plantilla de chat: respuestas directas con el modo desactivado y cadenas de razonamiento con el modo activado.
- Razonamiento de múltiples pasos sobre preguntas estructuradas: en la prueba de razonamiento con el modo activado de la model card se obtienen 7 de 7 aciertos, igual que el modelo en BF16 sobre GPU.
- Ejecución de MoE con 128 expertos enrutados por capa sobre hardware de borde, sin GPU ni servidor con memoria de gran capacidad.
- Inferencia por lotes empaquetados (`--batch-packed`, `--batch-tails`) y con cola de tokens para controlar el uso de memoria de la NPU.
- Capacidades de tool calling, function calling, agentes, visión o audio: no documentadas en la información disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo corre en una NPU DX-M1 M.2 con 3,84 GiB en tarjeta y decodifica a 29,3 tok/s, lo que permite atender preguntas cortas en inglés o coreano en un equipo sin GPU dedicada.
- Razonamiento en el dispositivo para tareas de cualificación/verificación: con `enable_thinking` activado el paquete mantiene el mismo resultado que la versión BF16 en GPU en la batería de 7 preguntas de razonamiento, útil para clasificación o resolución de problemas en local.
- Puntos de atención con privacidad de datos: al ejecutarse íntegramente en host + NPU local, los prompts no salen del dispositivo, apto para entornos donde no se permite enviar información a servicios en la nube.
- Integración en pipelines Linux automatizados: el runtime es un binario Rust (`dx_open_llm`) con entrada por archivo de IDs (`--ids prompt.ids`), fácil de orquestar desde scripts, cron o agentes de código.
- Validación de despliegues MoE cuantizados antes de llevarlos a producción: el paquete incluye escalas de entrada y un simulador que reproduce las 3.060 llamadas NPU de una ejecución, lo que permite reproducir resultados sin cubierta física.
- Pruebas de fidelidad de cuantización GPTQ sobre NPU: las métricas publicadas (91,5 a 99,3 % de coincidencia con el primer token FP32 en siete prompts, divergencia KL 0,0574 y 89,1 % de mismo top token sobre 16.276 tokens) sirven como referencia para comparar esquemas de cuantización.
- Evaluación de MoE sobre hardware de consumo: con 4,7 GB de repositorio y 3,84 GiB en tarjeta, sirve para prototipar modelos de lengua en equipos compactos con una NPU M.2 y un Ryzen 5 9600X como host.

## Benchmarks y rendimiento

| Prueba | Este paquete | BF16 (GPU) |
|---|---:|---:|
| Preguntas cortas, razonamiento desactivado | 24 de 33 | 25 de 33 |
| Preguntas de razonamiento, razonamiento activado | 7 de 7 | 7 de 7 |

| Métrica del simulador | Valor |
|---|---:|
| Primer token siguiente de FP32 clasificado en primer lugar (siete prompts) | 91,5 a 99,3 % |
| Divergencia KL respecto a FP32 (16.276 tokens) | 0,0574 |
| Mismo top token que FP32 (16.276 tokens) | 89,1 % |

Además, los tokens generados coinciden con los del simulador en las pruebas en tarjeta y en tres prompts más largos, y el simulador iguala a la tarjeta en las 3.060 llamadas NPU de una ejecución. En la prueba de rendimiento, con DX-M1 M.2, firmware 2.8.1, host Ryzen 5 9600X y decodificación greedy, se obtienen 29,3 tok/s, 4,4 s para leer un prompt de 128 tokens y 3,84 GiB de memoria en tarjeta. La model card advierte que una de las respuestas aprobadas del patrón de comprobación llama erróneamente "luz azul" a la longitud de onda más larga, y que las dos filas ligadas a la emulación GPU pueden diferir en el último bit.

## Requisitos de hardware

- Memoria en tarjeta: 3,84 GiB en la NPU DX-M1 M.2 (grafos y escalas ocupan 4,12 GB en disco), más 566 MB en el host para embeddings, tensores host, tokenizador y configuración.
- Acelerador: NPU DEEPX DX-M1; no está pensado para GPU como acelerador principal, aunque las métricas de BF16 se tomaron en GPU como referencia.
- Host probado: Ryzen 5 9600X; el runtime exige Linux, Rust 1.100+ y el driver dxm1-open 3.2.3.
- Cabe en hardware de consumo: sí, en un equipo con ranura M.2 y una NPU DX-M1; no se documenta soporte en GPUs de consumo como RTX 4090 porque el runtime objetivo es la NPU.
- Despliegue: dx-open-runtime v0.7.0 (`dx_open_llm --ling3-plan` y `dx_open_llm --ling3`), con opciones `--ids`, `--batch-packed`, `--batch-tails`, `--steps`, `--ctx` y `--threads`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento: 29,3 tok/s en decodificación, 4,4 s para procesar un prompt de 128 tokens y 3,84 GiB en tarjeta, en el hardware citado.

## Comparativa con modelos similares

No hay en la información proporcionada modelos comparables de otro proveedor con el mismo formato (grafos DXNN para DX-M1). La única referencia contrastada es el propio modelo base en precisión completa:

| Modelo | Precisión / formato | Razonamiento corto | Razonamiento activado | Licencia |
|---|---|---:|---:|---|
| Ling-3.0-tiny-DEEPX (este paquete) | GPTQ 4 bits en MoE, 6 bits resto, DXNN en DX-M1 | 24 de 33 | 7 de 7 | MIT |
| inclusionAI/Ling-3.0-tiny | BF16 sobre GPU | 25 de 33 | 7 de 7 | MIT |

Otras alternativas de modelos MoE cuantizados para borde no están identificadas en la información disponible.

## Limitaciones y advertencias

- Solo funciona en NPU DEEPX DX-M1 con driver dxm1-open y runtime dx-open-runtime v0.7.0 o superior; no es directamente portable a otras NPU o GPUs.
- Requiere Linux y compilación del runtime con Rust 1.100+; el proceso de puesta en marcha incluye clonar y compilar el runtime y descargar el paquete de 4,7 GB.
- Idiomas limitados a inglés y coreano; no se documenta soporte de castellano.
- El límite de contexto oficial no está publicado; los ejemplos usan 1024 tokens de contexto.
- Riesgo de alucinación: la propia model card señala que una respuesta correcta de la batería de pruebas afirma erróneamente que la luz azul es la longitud de onda más larga, y no se publican métricas de alucinación.
- La fidelidad frente a FP32 no es total: 89,1 % de coincidencia del top token sobre 16.276 tokens y divergencia KL de 0,0574; las métricas de emulación GPU pueden diferir en el último bit.
- El rendimiento del paquete (24 de 33 en preguntas cortas) queda un punto por debajo de la versión BF16 sobre GPU (25 de 33).
- Licencia MIT, sin restricciones para uso comercial, pero el NOTICE debe revisarse por atribuciones de terceros; la marca DEEPX y DX-M1 son de DEEPX Co., Ltd. y el proyecto no está respaldado por dicha empresa.
- Repositorio recién creado (22 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-DEEPX
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Compilador y simulador dx-open-compiler: https://github.com/XylolabsInc/dx-open-compiler
- Repositorio tensix-bfp-gptq (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks: BENCHMARKS.md en el repositorio del modelo
