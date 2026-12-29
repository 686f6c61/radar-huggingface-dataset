# Xylolabs/Qwen3-VL-2B-Thinking-QC

## Resumen

Qwen3-VL-2B-Thinking-QC es una cuantizacion del modelo multimodal Qwen/Qwen3-VL-2B-Thinking publicada por Xylolabs, empaquetada como binarios de contexto QNN para aceleracion en la NPU Hexagon de Qualcomm. El modelo resuelve el problema de ejecutar un VLM de 2 mil millones de parametros con razonamiento en modo thinking sobre hardware movil y de borde con NPU, un escenario en el que los formatos habituales (GGUF, safetensors) no aprovechan la aceleracion del HTP.

La publicacion combina un codificador visual cuantizado a W8A16 a resolucion 384x384 con un decodificador de texto W4A16 y clave/valor en UINT8 con longitud de contexto de 1024 tokens. El repositorio pesa 3.0 GB e incluye el script `run_qwen3_vl_qc.py` para inferencia con `onnxruntime-qnn`. Resulta relevante porque demuestra inferencia multimodal funcional en NPU integrada (QCS6490 DragonWing, Hexagon HTP v68) con latencias de centenas de milisegundos, un perfil hasta ahora reservado a servidores GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion (modelo base multimodal Qwen3-VL, cuantizado a binarios de contexto QNN) |
| Parametros totales | 2B (segun el nombre del modelo base Qwen3-VL-2B-Thinking) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Codificador visual W8A16; decodificador de texto W4A16 con KV en UINT8 |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para `onnxruntime` / `onnxruntime-qnn` (no se distribuyen safetensors ni GGUF) |

## Arquitectura y entrenamiento

La liberacion es una transformacion de despliegue, no un entrenamiento nuevo: se parte del checkpoint `Qwen/Qwen3-VL-2B-Thinking` (revision `33e0ad94c327`) y se convierte a binarios de contexto QNN ejecutables sobre la NPU Hexagon. La arquitectura interna corresponde por tanto a la del modelo base, cuyos detalles de capas, atencion y datos de entrenamiento no se especifican en la informacion disponible.

Los unicos datos tecnicos explicitos son la separacion en dos componentes: un torre de vision de 551.7 MB en W8A16 a 384x384, y un decodificador de texto de 1076 MB en W4A16 (`AR=1`) con KV en UINT8. El modelo mantiene el modo de razonamiento del original: el runner anade la apertura de la etiqueta think del template de Qwen a los prompts. No se documentan datos de entrenamiento, proceso de RLHF/DPO ni innovaciones de arquitectura propias de Xylolabs.

## Capacidades

- Generacion de texto a partir de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento en modo thinking, con la etiqueta think de apertura inyectada por el runner.
- Comprension de imagenes a resolucion 384x384: descripcion, lectura de texto y deteccion de elementos visuales.
- Capacidades multilingues nominales en ingles, chino y coreano, con soporte multilingue general.
- Inferencia local en NPU Hexagon mediante ONNX Runtime QNN, sin GPU dedicada.
- Ejecucion en un unico prompt por turno sobre ventana de 1024 tokens; no se documenta tool calling, function calling ni uso como agente.

## Casos de uso

- Descripcion de imagenes en dispositivos moviles o camaras IP: el modelo procesa una imagen 384x384 en 719.4 ms sobre QCS6490 y devuelve texto en ejecucion local, sin enviar datos a la nube.
- Lectura de etiquetas y formularios en campo: con un decodificador que genera a 8.79 tokens/s, es viable extraer campos cortos de tickets, carteles o etiquetas en un terminal portatil con NPU.
- Asistente de accesibilidad en dispositivos de borde: descripcion de escenas o documentos para personas con discapacidad visual, aprovechando la latencia subsegundo del codificador visual y el bajo consumo del HTP.
- Clasificacion y triaje de fotos en robots o drones: el modelo puede etiquetar lo que ve en una imagen antes de decidir una accion, con un presupuesto de memoria de 268 MB para la torre de vision.
- Analisis de capturas de pantalla en asistentes de escritorio embebidos: preguntas concretas sobre una captura (por ejemplo, "Describe this image") caben en la ventana de 1024 tokens.
- Prototipado de VLM en hardware Qualcomm sin GPU: el script `run_qwen3_vl_qc.py` permite validar el pipeline completo (descarga, carga de binarios, prompt multimodal) en un solo comando, util para evaluar viabilidad antes de portar a produccion.
- Razonamiento visual de un solo paso con salida corta: el modo thinking del modelo es aprovechable en tareas con respuesta breve, donde el limite de 1024 tokens y de 8.79 tokens/s no penaliza el tiempo total.

## Benchmarks y rendimiento

Mediciones publicadas sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 551.7 MB | 719.4 ms | 268 MB / 63.7 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 1076 MB (`AR=1`) | `pp128` 197.03 tok/s / `tg32` 8.79 tok/s | 261 MB / 63.7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing); los binarios QNN son especificos de esta arquitectura y no se ejecutan en GPU o CPU convencionales sin reconversion.
- Memoria: 268 MB RSS para la torre de vision y 261 MB RSS para el decodificador de texto, ademas de los 551.7 MB y 1076 MB de los binarios.
- No cabe en GPU consumer en este formato: los ficheros son binarios de contexto QNN, no pesos ONNX genericos.
- Despliegue: `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" pillow huggingface-hub`, descarga con `hf download` y ejecucion con `python3 qwen3-vl-2b-thinking-qc/run_qwen3_vl_qc.py --image sample.jpg --prompt "..."`.
- Throughput medido: 197.03 tokens/s en prefill de 128 tokens y 8.79 tokens/s en generacion de 32 tokens; temperatura estable de 63.7 °C durante ambas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Thinking-QC | 2B | 1024 tokens | Binarios QNN para NPU Hexagon | Apache-2.0 | 719.4 ms vision; 8.79 tok/s generacion en QCS6490 |
| Qwen/Qwen3-VL-2B-Thinking (base) | 2B | No disponible | Pesos originales del modelo base | Apache-2.0 | No disponible en la informacion |
| Otras cuantizaciones QNN de VLMs de 2B | No disponible | No disponible | Binarios QNN | No disponible | No disponible |

La comparativa se limita al modelo base, del que esta liberacion es una version cuantizada para NPU; no se han proporcionado datos de alternativas equivalentes.

## Limitaciones y advertencias

- Problema conocido documentado el 2026-12-23: las respuestas largas en coreano pueden repetir las mismas frases hasta agotar el limite de tokens, y en ocasiones se lee mal un digito de una imagen. El autor indica que hay una build en progreso con pesos del decodificador a 8 bits.
- Ventana de contexto de solo 1024 tokens: no apta para conversaciones largas, documentos extensos ni cadenas de razonamiento prolongadas.
- Resolucion visual fija de 384x384: detalles finos, texto pequeno o imagenes de alta resolucion pueden degradarse.
- Al ser una cuantizacion W4A16/W8A16 del modelo base, se anaden errores de cuantizacion no medidos en la informacion disponible.
- Dependencia estricta de hardware Qualcomm: sin NPU Hexagon compatible no hay via de ejecucion documentada.
- El changelog del 2026-12-29 advierte de que el runner anterior podia colgar la placa si la NPU rechazaba un fichero de pesos; es imprescindible usar la version nueva de `run_qwen3_vl_qc.py`.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-VL-2B-Thinking; revisar `NOTICE` para atribuciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- Riesgo de alucinacion propio de un VLM de 2B: las descripciones de imagenes deben validarse en usos criticos.
- Descargas muy bajas (130) y 0 likes en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking/tree/33e0ad94c327808ebc7d3bbc97e78e600f1eeecd
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-thinking-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Thinking-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Thinking-QC/blob/main/NOTICE
