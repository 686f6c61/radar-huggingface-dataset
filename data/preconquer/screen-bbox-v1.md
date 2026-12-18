# preconquer/screen-bbox-v1

## Resumen

`screen-bbox-v1` es un detector de regiones de interfaz (object detection sobre capturas de pantalla) publicado por el usuario `preconquer` dentro del proyecto Self-Improving Computer Use. Su funcion es leer una captura de pantalla en formato PNG, JPEG o WebP y proponer cajas candidatas `[x1,y1,x2,y2]` en coordenadas 0-1000, que despues consume un modelo de decision (`computer-use-2b-v1`) para elegir la accion a ejecutar. El detector opera exclusivamente desde pixeles, sin depender de arboles de accesibilidad (AX) ni de un subproceso de OCR.

El modelo se distribuye como pesos `safetensors` y se ejecuta mediante una CLI en Rust construida sobre Candle, con backends CPU, Metal (Apple Silicon) y CUDA. Es un modelo agnostico de clase: las cajas de texto son regiones de pixeles y la transcripcion de cadenas queda fuera de su alcance, delegada a un reconocedor OCR independiente. La relevancia practica esta en que permite construir agentes de computer use que localizan elementos de interfaz de forma reproducible y verificable, con huellas SHA-256 de checkpoint y trazabilidad de procedencia.

El checkpoint tiene un SHA-256 documentado (`fe56a324455acaeea727da7d3b6dbf52abe7a08c4666f7adce03f3d8bc9ba83f`) y se publica bajo licencia Apache 2.0. No se han publicado datos de parametros totales, longitud de contexto ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional en Rust sobre Candle; stem inicializado con los primeros 24 filtros convolucionales fusionados de PP-OCRv6 Small ONNX detector, mas cabeza de objectness y offsets de caja entrenados desde cero |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos y las operaciones del detector usan F32 en todos los backends |
| Idiomas soportados | no disponible (modelo agnostico de clase, sin capacidad de reconocimiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con manifiesto de paquete verificable mediante `verify-package` |

## Arquitectura y entrenamiento

El detector es una red convolucional implementada en Rust y ejecutada con Candle. El stem reutiliza los primeros 24 filtros convolucionales fusionados y sus sesgos del detector oficial PP-OCRv6 Small ONNX (Apache 2.0), que operan sobre parches generados por las propuestas de borde multiescala ya existentes en el motor Rust. La cabeza de objectness y los offsets de caja se inicializan desde cero. La misma red aprende el stem, la capa oculta, las puntuaciones de ranking y los offsets de coordenadas mediante retropropagacion de Candle y el optimizador AdamW del motor. La cabeza DB de PP-OCRv6 y el reconocedor OCR quedan fuera de este modelo.

El entrenamiento adicional se realiza con el comando `sicu screen_bbox train` a partir de un manifiesto JSON con esquema `sicu-screen-bbox/1`, que declara imagenes y cajas anotadas en coordenadas 0-1000. El campo `coverage` admite `partial` (elementos visibles sin etiquetar, cuyas propuestas no emparejadas no generan gradiente) y `exhaustive` (todos los elementos anotados; los anclajes de bajo solapamiento se usan como fondo y los solapamientos ambiguos se ignoran). Los registros exhaustivos vacios son validos para imagenes de fondo verificado. El entrenamiento es explicito y no lee la coleccion MCP, las trazas ni el almacen de experiencia local.

## Capacidades

- Deteccion de regiones de interfaz sobre capturas de pantalla PNG, JPEG y WebP, con salida de cajas `[x1,y1,x2,y2]` en coordenadas 0-1000 y puntuacion `confidence` en [0,1] ordenada de forma descendente.
- Operacion agnostica de clase: propone regiones sin etiquetarlas semanticamente.
- Modo `locate`: devuelve la caja de la propuesta seleccionada, su centro como `result.point`, las huellas del detector y del checkpoint de decision, y probabilidades de decision separadas.
- Traza diagnostica de candidatos conforme al esquema `cu_locate`, con esquinas de caja en unidades 0-1.
- Ejecucion autonoma desde una captura y una instruccion, sin necesidad de AX ni de subproceso OCR.
- Integracion con servidor MCP mediante `sicu mcp_serve` y llamada `cu_locate` con `proposal_strategy: "bbox"`; el procedimiento de bbox es diagnostico y reporta `act: false`.
- Ajuste fino supervisado con cajas aprobadas mediante manifiestos `sicu-screen-bbox/1`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general ni tool calling propios: esas funciones corresponden al modelo de decision `computer-use-2b-v1`.

## Casos de uso

- Agentes de computer use en escritorio: el detector propone regiones candidatas sobre la captura y el modelo de decision elige entre ellas; es adecuado porque separa la localizacion visual de la seleccion semantica y reduce el espacio de acciones a evaluar.
- Automatizacion de formularios y dialogos: con `locate` y una instruccion como "Click Save", el modelo devuelve la caja y el punto central del elemento seleccionado, lo que permite emitir clics en coordenadas normalizadas sin depender del arbol de accesibilidad.
- Pipelines de pruebas GUI en CI: al ejecutarse como CLI Rust con backend CPU, puede integrarse en entornos de integracion continua para verificar que elementos de interfaz aparecen en capturas de regresion.
- Diagnostico de agentes: la traza de candidatos con esquinas en 0-1 y las probabilidades de decision separadas permiten auditar por que un agente eligio una region concreta.
- Ajuste fino con datos propios: equipos que anotan cajas aprobadas en sus propias capturas pueden entrenar variantes con `sicu screen_bbox train` y mantener los checkpoints derivados fuera del paquete publico.
- Servidores MCP para asistentes: la exposicion via `sicu mcp_serve` permite que un asistente externo solicite propuestas de regiones sobre una imagen en base64 o una ruta de fichero.
- Verificacion de cadena de suministro de modelos: el comando `verify-package` y el SHA-256 documentado permiten validar que el checkpoint ejecutado es el esperado antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `BENCHMARK.json` y a un procedimiento de reproduccion en el repositorio del proyecto, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos y las operaciones del detector usan F32 en todos los backends, pero no se indica el numero de parametros ni el consumo medido.
- GPU recomendadas: no disponible. El proyecto documenta backends CPU, Metal (Apple Silicon, `--features metal`) y CUDA (`--features cuda`).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la ejecucion en CPU esta soportada de forma explicita en macOS, Windows y Linux.
- Opciones de despliegue: CLI `sicu` compilada con `cargo build --release -p sicu-cli`, con subcomandos `screen_bbox verify-package`, `predict`, `locate`, `init` y `train`, ademas de servidor MCP mediante `sicu mcp_serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Ajuste de dispositivo: `--device auto` y `--bbox-device auto` habilitan el sondeo de dispositivo para el detector.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `preconquer/screen-bbox-v1` | Detector de regiones UI (CNN en Rust/Candle) | no disponible | no aplica | Apache 2.0 | Pesos en repositorio del proyecto, tarjeta en Hugging Face |
| `preconquer/computer-use-2b-v1` | Modelo de decision para computer use | 2B (segun el nombre) | no disponible | no disponible | Hugging Face |
| PP-OCRv6 Small ONNX detector | Detector de texto en escenas | no disponible | no aplica | Apache 2.0 | Hugging Face (PaddlePaddle) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. `screen-bbox-v1` no es un detector de texto: reutiliza el stem de PP-OCRv6 pero sustituye la cabeza DB por una cabeza de objectness y offsets de caja orientada a regiones de interfaz. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El score `confidence` ordena propuestas de objeto, pero no tiene calibracion de confianza; no debe interpretarse como probabilidad de acierto.
- El modelo es agnostico de clase y no transcribe texto: las cajas de texto son regiones de pixeles y requieren un reconocedor OCR independiente para obtener cadenas.
- No se han publicado datos de sesgos, idiomas ni evaluaciones cuantitativas en la informacion disponible.
- El procedimiento de bbox en MCP es diagnostico y reporta `act: false`, por lo que no ejecuta acciones por si mismo.
- Las anotaciones `partial` no generan gradiente para propuestas no emparejadas; un uso incorrecto de `exhaustive` con elementos sin anotar introduce ruido en el entrenamiento.
- Los registros solo de clic necesitan anotaciones reales de caja antes de incluirse en el entrenamiento.
- Las capturas privadas, los manifiestos de anotacion y los checkpoints derivados de imagenes privadas deben mantenerse fuera del paquete publico.
- La procedencia del stem esta verificada contra el repositorio ONNX con licencia Apache 2.0; la descarga de entrenamiento de Paddle fue revisada y su fichero externo tiene digest de contenido pero no revision fijada ni copia con licencia coincidente en el repositorio del Hub.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de aviso y atribucion recogidas en `LICENSE`, `NOTICE` y `PROVENANCE.json`.

## Enlaces

- Tarjeta del modelo en Hugging Face: https://huggingface.co/preconquer/screen-bbox-v1
- Modelo de decision asociado: https://huggingface.co/preconquer/computer-use-2b-v1
- Repositorio del proyecto (rama `preconquer-gogoymh`): https://github.com/gogoymh/self-improving-computer-use/tree/preconquer-gogoymh
- Artefactos del checkpoint: https://github.com/gogoymh/self-improving-computer-use/tree/preconquer-gogoymh/artifacts/screen-bbox-v1
- Procedencia: https://github.com/gogoymh/self-improving-computer-use/blob/preconquer-gogoymh/artifacts/screen-bbox-v1/PROVENANCE.json
- Licencia: https://github.com/gogoymh/self-improving-computer-use/blob/preconquer-gogoymh/artifacts/screen-bbox-v1/LICENSE
- Aviso legal: https://github.com/gogoymh/self-improving-computer-use/blob/preconquer-gogoymh/artifacts/screen-bbox-v1/NOTICE
- Benchmarks: https://github.com/gogoymh/self-improving-computer-use/blob/preconquer-gogoymh/artifacts/screen-bbox-v1/BENCHMARK.json
- Procedimiento de reproduccion: https://github.com/gogoymh/self-improving-computer-use/tree/preconquer-gogoymh/reports/locat
- Detector PP-OCRv6 Small ONNX (origen del stem): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx/tree/28fe5895c24fd108c19eb3e8479f4ab385fbfc62
