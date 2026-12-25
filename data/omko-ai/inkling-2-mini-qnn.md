# omko-ai/Inkling-2-Mini-QNN

## Resumen

Inkling-2-Mini-QNN es una distribucion cuantizada a 2 bits (denominada omko-2bit) del modelo Inkling-2-Mini de Thinking Machines Lab, un modelo MoE de 26.000 millones de parametros totales. La receta la publica omko-ai y esta optimizada para ejecutarse en la NPU Hexagon del SoC Snapdragon 8 Elite Gen 5 (SM8850), presente en telefonos moviles Android de gama alta.

El problema que resuelve es el de llevar un modelo de 26B a un dispositivo movil con unas limitaciones severas de memoria y sin GPU dedicada, manteniendo una calidad util: el paquete ocupa 9,2 GB en disco y alcanza un pico de 10,5 GB de memoria en uso, con una tasa de generacion de 21,8 tokens por segundo sobre la NPU del Xiaomi 17 Ultra y 1,68 segundos hasta el primer token con un prompt de 512 tokens. Segun la model card, la precision media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT Febrero 2025, HMMT Febrero 2026 y LiveCodeBench v6) es del 82,4 %, frente al 86,9 % del modelo original y muy por encima de las otras cuantizaciones de 2 bits comparadas (72,7 % a 81,4 %).

Es relevante ahora porque demuestra que la inferencia local en NPU movil puede competir en velocidad con las alternativas GGUF sobre CPU (6,8 tok/s frente a 21,8 tok/s) con un peso de archivo equivalente. Esta limitada a texto: la variante original admite imagenes, pero esta build no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base |
| Parametros totales | 26.000 millones (modelo base); cuantizado a 2 bits en esta build |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); el repo ocupa 9,2 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | OOML (license: other, license_name: ooml) |
| Formato de pesos | Contenedor propio de la libreria qnn para la NPU Hexagon (no safetensors ni GGUF) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Runtime | QAIRT 2.50.40 (no redistribuido en el repo) |
| Memoria pico | 10,5 GB |
| Primera token | 1,68 s con prompt de 512 tokens |
| Velocidad de generacion | 21,8 tokens/s en Xiaomi 17 Ultra (NPU) |
| Sistema | Android, con ordenador Linux, macOS o Windows y adb |
| Entrada | Solo texto (el original admite imagenes) |
| Tamano del repo | 9,2 GB |
| Descargas | 1.131 |
| Likes | 0 |
| Creado | 2026-11-29 |
| Actualizado | 2026-12-23 |

## Arquitectura y entrenamiento

La ficha describe la build como cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, un MoE de 26B de Thinking Machines Lab. El repositorio no detalla el numero de parametros activos, el numero de expertos, la ventana de atencion ni otros detalles de la arquitectura interna. Tampoco se documenta en la informacion disponible el proceso de entrenamiento del modelo original (tokens utilizados, composicion del dataset, ajuste por instrucciones o RLHF).

La innovacion tecnica visible es la receta de cuantizacion Omko Fit v1, que produce un artefacto de 2 bits adaptado a la NPU Hexagon y al runtime QAIRT 2.50.40. Segun la tabla comparativa publicada, la receta consigue 82,4 % de precision media con 9,2 GB, por delante de Unsloth UD-Q2_K_XL (9,1 GB, 75,7 %), AtomicChat AD-IQ2_M (8,7 GB, 72,7 %) y bartowski IQ2_XXS (10,3 GB, 81,4 %), y a distancia moderada del original (20,2 GB, 86,9 %). El repo incluye el modelo, el runtime Omko para el telefono, el paquete pip `omko` (version 0.5.2), los ficheros de licencia y un `config.json` con el sha256 de cada fichero.

No se documenta en la model card si la build aplica decodificacion especulativa, atencion lineal u otra optimizacion adicional mas alla de la propia cuantizacion y del backend QNN.

## Capacidades

- Generacion de texto conversacional en ingles con pipeline `text-generation`.
- Razonamiento y matematicas competitivas: los seis benchmarks que reporta el autor (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT Febrero 2025, HMMT Febrero 2026 y LiveCodeBench v6) apuntan a capacidades de razonamiento cientifico y matematico de nivel alto para un modelo de 2 bits.
- Generacion de codigo, evidenciada por LiveCodeBench v6 en el promedio de evaluacion.
- Ventana de contexto de 32.768 tokens, adecuada para conversaciones multi-turno largas y prompts extensos.
- Entrada solo texto: no procesa imagenes en esta build, aunque el modelo original si lo hace.
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Capacidad multilingue: limitada al ingles (idiomas: en).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en telefono Android: el modelo se instala en `/data/local/tmp/omko` y ejecuta conversaciones multi-turno sin conexion ni servidores en la nube, apoyandose en los 32.768 tokens de contexto y en la tasa de 21,8 tokens/s, superior a la lectura humana.
- Resolucion de problemas matematicos y cientificos en movilidad: un estudiante o un investigador puede plantear problemas de fisica, estadistica o algebra y obtener explicaciones con capacidades cercanas al 82,4 % de su puntuacion de referencia, incluso en un entorno sin cobertura.
- Revision de codigo puntual sobre diffs de tamano medio: el modelo admite prompts largos (512 tokens de entrada en el orden de 1,68 s hasta la primera token) y su entrenamiento base con LiveCodeBench lo hace util para identificar errores en fragmentos de codigo que no quepan en modelos de bolsillo de 3B a 7B.
- Dictado y post-procesado de notas en local: transcribir y estructurar notas largas en ingles desde una aplicacion Android que envie los prompts mediante `omko chat`, manteniendo los datos en el dispositivo.
- Soporte en campo con conectividad intermitente: tecnicos que necesiten consultar documentacion tecnica extensa (manuales, protocolos) dentro de la ventana de 32K tokens sin depender de la red.
- Integracion en pipelines de automatizacion de laboratorio: un script en el ordenador conectado por `adb` puede orquestar prompts y recoger salidas para pruebas de regresion de lenguaje natural o generacion masiva de borradores en ingles.
- Prototipado de agentes antes de migrar a infraestructura: sirve para validar prompts y flujos conversacionales de la familia Inkling-2-Mini con una inversion de 9,2 GB de almacenamiento en telefono, evitando coste de GPU en la fase exploratoria.

## Benchmarks y rendimiento

La model card publica un indice de precision media sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT Febrero 2025, HMMT Febrero 2026 y LiveCodeBench v6), no desglosados por tarea:

| Build | Tamano (GB) | Velocidad (tok/s) | Precision media |
|---|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 6,8 | 72,7 % |
| Unsloth UD-Q2_K_XL | 9,1 | 6,5 | 75,7 % |
| omko-2bit (esta build) | 9,2 | 21,8 | 82,4 % |
| bartowski IQ2_XXS | 10,3 | 5,3 | 81,4 % |
| Modelo original | 20,2 | – | 86,9 % |

La velocidad se midio en un Xiaomi 17 Ultra: las builds GGUF en llama.cpp sobre CPU y esta build sobre la NPU Hexagon. No hay resultados por benchmark individual ni comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Telefono Android con Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon; el repositorio solo esta soportado en esa plataforma.
- Memoria en uso pico: 10,5 GB, incluido el modelo de 9,2 GB.
- Ordenador Linux, macOS o Windows con `adb`, `pipx` y el CLI de Hugging Face para la instalacion inicial.
- Runtime Qualcomm QAIRT 2.50.40 obligatorio, descargable desde softwarecenter.qualcomm.com; no se incluye en el repo por restricciones de la licencia de Qualcomm.
- No cabe en GPU de consumo en este formato: el contenedor es especifico para QNN/Hexagon. Para RTX 4090, A100, H100 o Apple Silicon hay builds alternativas listadas mas abajo.
- Opciones de despliegue: `omko chat` (runtime Omko 0.5.2 + QAIRT) sobre el telefono, con diagnostico mediante `omko doctor`. Para llama.cpp, vLLM, Ollama o TGI hay que recurrir a la build GGUF `omko-ai/Inkling-2-Mini-llama_cpp-GGUF` (9,1 a 14,5 GB), no a este repo.
- Prestaciones medidas: 1,68 s hasta la primera token con 512 tokens de prompt y 21,8 tokens/s de generacion sobre la NPU del Xiaomi 17 Ultra.

## Comparativa con modelos similares

| Build / modelo | Parametros | Contexto | Precision media | Tamano | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| omko-ai/Inkling-2-Mini-QNN (esta build) | 26B MoE (base) | 32.768 | 82,4 % | 9,2 GB | OOML | NPU Hexagon, Snapdragon 8 Elite Gen 5 |
| Unsloth UD-Q2_K_XL (Inkling-2-Mini) | 26B MoE (base) | no disponible | 75,7 % | 9,1 GB | no disponible | llama.cpp sobre CPU en el mismo telefono |
| bartowski IQ2_XXS (Inkling-2-Mini) | 26B MoE (base) | no disponible | 81,4 % | 10,3 GB | no disponible | llama.cpp sobre CPU en el mismo telefono |
| thinkingmachines/Inkling-2-Mini (original) | 26B MoE | no disponible | 86,9 % | 20,2 GB | no disponible | Servidor/GPU (admis imagenes) |
| omko-ai/Inkling-2-Mini-AppleSilicon-MLX | 26B MoE (base) | no disponible | no disponible | no disponible | no disponible | Macs con Apple silicon, en oMLX |
| omko-ai/Inkling-2-Mini-llama_cpp-GGUF | 26B MoE (base) | no disponible | no disponible | 9,1 a 14,5 GB | no disponible | llama.cpp en GPU o CPU soportados |

No se dispone en la informacion proporcionada de modelos de otra familia con los que establecer una comparativa cruzada.

## Limitaciones y advertencias

- El artefacto depende de QAIRT 2.50.40 y de un telefono concreto (Snapdragon 8 Elite Gen 5); en cualquier otro dispositivo no funciona y el autor remite a las builds alternativas.
- La licencia QAIRT de Qualcomm no permite redistribuir el runtime, por lo que el usuario debe descargarlo por su cuenta.
- Licencia OOML (license: other): no se detallan en la informacion disponible las condiciones de uso comercial; conviene revisar el fichero LICENSE del repo antes de desplegar en produccion.
- Idioma: solo ingles, lo que limita su uso directo con usuarios hispanohablantes sin traduccion intermedia.
- Modalidad: esta build no acepta imagenes, aunque el modelo base si lo hace.
- Cuantizacion a 2 bits: se degrada respecto al original (82,4 % frente a 86,9 % en el promedio de seis benchmarks), con mayor riesgo de errores en tareas que exijan precision numerica o codigo complejo.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se documenta ninguna mitigacion especifica en la model card.
- Sesgos conocidos y composicion del entrenamiento: no disponible.
- El paquete `omko` reemplaza lo que hubiera en `/data/local/tmp/omko` del telefono en cada instalacion, salvo que se indique otro directorio con `--device-dir`.
- La primera ejecucion descarga 9,2 GB desde el Hub al cache local y los instala en el dispositivo; conviene planificar espacio en disco y en el telefono.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor del modelo base (Thinking Machines Lab en Hugging Face): https://huggingface.co/thinkingmachines
- Build para Apple silicon (MLX): https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Build para Intel Panther Lake (OpenVINO): https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Qualcomm Software Center (QAIRT 2.50.40): https://softwarecenter.qualcomm.com/
