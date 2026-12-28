# SGEthan/Stream3D-VLM-4B

## Resumen

Stream3D-VLM-4B es un modelo vision-lenguaje (VLM) orientado a comprension espacial 3D en linea sobre video en streaming. Lo desarrolla el equipo de Stream3D-VLM (repositorio hanxunyu/Stream3D-VLM) y esta distribuido en el Hub de Hugging Face bajo el identificador `SGEthan/Stream3D-VLM-4B`, que segun la propia model card es un archivo independiente y byte a byte del checkpoint `JonnyYu828/Stream3D-VLM-4B` en la revision `28a5245b13391c22fe474fa8e874db44a594c7cf`.

El modelo parte de `Qwen/Qwen2.5-VL-3B-Instruct` y le anade un modulo de inyeccion de priors geometricos incrementales (VSFI) alimentado por StreamVGGT, de modo que el modelo razona sobre geometria 3D a medida que llega el video, sin esperar a una reconstruccion completa de la escena. Incorpora ademas un mecanismo de control de streaming que decide cuando responder y cuando permanecer en silencio.

Su relevancia actual es doble. Por un lado, propone un enfoque en linea frente a los modelos 3D multimodales offline; por otro, la model card documenta una evaluacion independiente en Stream3D-Bench con resultados muy dispares entre los modos Forward, Backward y Realtime, y una discrepancia sobre posibles contaminaciones de datos que el propio autor del modelo reconocio estar revisando. El checkpoint tiene 5.373.881.880 parametros en los metadatos del Hub y un tamano de repositorio de 10,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL (transformer decoder-only con encoder visual) mas modulo VSFI de inyeccion de priors geometricos 3D incrementales |
| Parametros totales | 5.373.881.880 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 en el repo, con componentes (Qwen2.5-VL-3B-Instruct y StreamVGGT) sujetos a terminos separados no comerciales segun NOTICE |
| Formato de pesos | safetensors (tres shards, index, config y tokenizer) |

## Arquitectura y entrenamiento

El modelo hereda el backbone de Qwen2.5-VL-3B-Instruct y le incorpora dos componentes propios. El primero es VSFI (visual stream feature injection), un modulo que inyecta caracteristicas geometricas temporalmente alineadas procedentes de StreamVGGT en el flujo visual conforme avanza el video; StreamVGGT actua como estimador de geometria 3D incremental con cache habilitado durante la evaluacion. El segundo es un mecanismo de control de streaming que modela explicitamente cuando debe emitir respuesta el modelo y cuando debe callar, mediante optimizacion conjunta de una perdida de control de streaming y la perdida estandar de modelado de lenguaje. La model card menciona tambien inferencia eficiente de contexto largo con un componente "plug-and-...", aunque el texto se corta en la informacion disponible.

En cuanto a datos, el equipo construyo un pipeline escalable de generacion de datos que produjo Stream3D-1M, con mas de 1 millon de pares de pregunta-respuesta espacio-temporales 3D en linea, y un benchmark asociado, Stream3D-Bench, con 10.000 muestras de QA repartidas en 29 subtareas, 5 competencias cognitivas y 3 modos de interaccion temporal. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Si documenta la correccion local de los indices de posicion visual M-RoPE durante la evaluacion y la activacion de cache de geometria de StreamVGGT.

## Capacidades

- Comprension 3D de escenas a partir de video en streaming, con razonamiento espacial en linea sin reconstruccion previa completa.
- Inyeccion incremental de priors geometricos 3D (VSFI) con alineacion temporal.
- Control de streaming: el modelo decide cuando responder y cuando permanecer en silencio.
- Generacion de texto en conversaciones multimodales (pipeline `image-text-to-text`, tarea `text-generation-inference`, endpoints compatibles).
- Entrada multimodal de imagen y video, con texto como salida.
- Idiomas: solo ingles declarado (`en`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-step: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Robotica movil con vision en lazo cerrado: el modelo puede consumir el flujo de video de una camara y responder sobre obstaculos, distancias o superficies libres mientras se desplaza, gracias a la inyeccion incremental de geometria 3D sin esperar reconstruccion completa de la escena.
- Asistencia a personas con discapacidad visual: la capacidad de control de streaming permite que el modelo decida cuando intervenir y cuando callar, emitiendo avisos puntuales sobre la escena en lugar de descripciones continuas.
- Analisis de vigilancia y seguridad en tiempo real: sobre flujos de camaras IP, el modelo puede evaluar la ocupacion espacial de zonas, trayectorias y eventos temporales; requiere validar antes el comportamiento en los modos Backward y Realtime, dado el bajo porcentaje de aciertos documentado.
- Vehiculos y ADAS (prototipado de investigacion): comprension de la estructura 3D del entorno a partir de video secuencial, util en estudios academicos de percepcion espacial en linea.
- Datos sinteticos y anotacion automatica de video: usar el modelo para generar QA espacio-temporales de video existente, aprovechando el mismo tipo de formato que Stream3D-1M.
- Investigacion en VLM 3D: base para reproducir o extender el benchmark Stream3D-Bench y estudiar el efecto de la geometria incremental frente a modelos offline.
- Interaccion conversacional con video en directo: el soporte conversacional y el pipeline `image-text-to-text` permiten preguntas multi-turno sobre un video que sigue llegando, siempre en ingles.

## Benchmarks y rendimiento

La model card incluye mediciones de evaluacion independiente a 1 Hz sobre Stream3D-Bench, con correccion local de los indices visuales M-RoPE y cache de geometria StreamVGGT activada:

| Metrica | Resultado |
|---|---|
| Preguntas numericas Forward: coincidencia exacta con la referencia | 1.090 de 1.102 (98,91 %) |
| Preguntas numericas Backward: coincidencia exacta | 18,92 % |
| Preguntas numericas Realtime: coincidencia exacta | 16,30 % |
| Test emparejado de 288 preguntas numericas Forward (mismo video, prompt y duracion; intervalo desplazado y respuesta recomputada) | de 283 aciertos a 32 |

La model card no publica resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K, etc.). El contraste entre 98,91 % en Forward y 18,92 % / 16,30 % en Backward y Realtime, junto con el descenso de 283 a 32 en el test emparejado al mover el intervalo, sugiere que el rendimiento depende fuertemente de la formulacion Forward. La evaluacion independiente pregunto si ejemplos Forward o supervision relacionada entraron en entrenamiento o seleccion de checkpoint; los autores respondieron que podria haber habido una confusion de version durante la preparacion o publicacion y que revisarian checkpoint y datasets. Estas observaciones no establecen por si solas que ejemplos se usaron en entrenamiento.

## Requisitos de hardware

- VRAM para inferencia: no disponible como dato publicado. Como referencia, el checkpoint tiene 5.373.881.880 parametros y 10,7 GB de repo, por lo que en fp16/bf16 se situa por encima de los 10 GB de pesos, mas overhead del encoder visual y del modulo de geometria StreamVGGT.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en GPUs de centro de datos tipo A100/H100 o en consumer de gama alta con suficiente memoria; no hay cifras oficiales.
- Encaje en GPU consumer: no confirmado; el modelo base Qwen2.5-VL-3B-Instruct cabe en consumer, pero este checkpoint declara mas de 5,3 mil millones de parametros y usa StreamVGGT adicional.
- Opciones de despliegue: transformers y text-generation-inference (TGI) declarados en los tags; endpoints compatibles. vLLM, llama.cpp u Ollama no constan en la informacion proporcionada, y los tags no incluyen GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stream3D-VLM-4B | 5.373.881.880 | no disponible | VLM 3D en linea sobre Qwen2.5-VL + VSFI/StreamVGGT | apache-2.0 con componentes no comerciales | Hugging Face (`SGEthan/Stream3D-VLM-4B`, `JonnyYu828/Stream3D-VLM-4B`) |
| Qwen2.5-VL-3B-Instruct | ~3B (modelo base) | no disponible en la informacion recibida | VLM 2D/3D generico, offline | Qwen Research License (no comercial segun NOTICE) | Hugging Face (`Qwen/Qwen2.5-VL-3B-Instruct`) |
| Otros VLM 3D offline | no disponible | no disponible | Requieren observacion completa o clip predefinido | no disponible | no disponible |

La model card situa a Stream3D-VLM frente a "3D Large Multimodal Models existentes que operan en entornos offline", pero no nombra ni cifra modelos concretos, por lo que no hay datos comparativos cuantitativos disponibles.

## Limitaciones y advertencias

- Dependencia critica de la formulacion Forward: en Stream3D-Bench, Forward alcanza 98,91 % de coincidencia exacta en preguntas numericas frente a 18,92 % en Backward y 16,30 % en Realtime.
- Sensibilidad al intervalo de evaluacion: en el test emparejado, mover el intervalo manteniendo video, prompt y duracion redujo los aciertos de 283 a 32, lo que indica atajos o dependencia de la referencia.
- Riesgo de contaminacion no aclarado: existe una discusion publica (issue #11 de Stream3D-VLM) en la que los autores contemplan una posible confusion de version; la model card advierte de que se desconoce que ejemplos se usaron en entrenamiento.
- Solo ingles: el tag de idioma del Hub y el campo `language` de la model card declaran unicamente `en`.
- Licencia no uniforme: aunque el repo figura como apache-2.0, el script de entrenamiento identifica Qwen2.5-VL-3B-Instruct y StreamVGGT como componentes con terminos separados no comerciales (Qwen Research License y CC BY-NC 4.0 en los avisos incluidos). Debe revisarse aplicacion por aplicacion antes de cualquier uso comercial.
- Longitud de contexto, cuantizaciones, latencia y throughput no estan documentados.
- La model card original menciona un componente de inferencia de contexto largo que aparece truncado, por lo que no puede confirmarse su funcionamiento ni su descripcion completa.
- Riesgo de alucinacion: no hay datos especificos publicados; el bajo rendimiento en modos no Forward sugiere respuestas inestables fuera del regimen evaluado.
- Uso practico recomendado por el propio archivo: investigacion y evaluacion, no produccion directa con caracter general.

## Enlaces

- Hugging Face: https://huggingface.co/SGEthan/Stream3D-VLM-4B
- Checkpoint original: https://huggingface.co/JonnyYu828/Stream3D-VLM-4B/tree/28a5245b13391c22fe474fa8e874db44a594c7cf
- Proyecto: https://stream3d-vlm.github.io/
- GitHub: https://github.com/hanxunyu/Stream3D-VLM
- Fork con codigo de inferencia en la evaluacion: https://github.com/SGEthan/Stream3D-VLM/tree/8f05fabc9780b3004b6f3b0ccad0aa6c57dcd6c7
- Issue de evaluacion: https://github.com/hanxunyu/Stream3D-VLM/issues/11
- Discusion archivada: https://github.com/SGEthan/Stream3D-VLM/blob/db39580b3ac0e47f9a66b7ff18f230a8ee222f7a/archive/issues/011.md
- Paper: https://arxiv.org/abs/2606.06891
- Dataset Stream3D-1M: https://huggingface.co/datasets/JonnyYu828/Stream3D-1M-Dataset
- Benchmark Stream3D-Bench: https://huggingface.co/datasets/JonnyYu828/Stream3D-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
