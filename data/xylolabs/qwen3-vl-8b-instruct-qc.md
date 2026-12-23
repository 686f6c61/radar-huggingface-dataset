# Xylolabs/Qwen3-VL-8B-Instruct-QC

## Resumen

Qwen3-VL-8B-Instruct-QC es una cuantizacion y empaquetado en binarios de contexto QNN del modelo multimodal Qwen3-VL-8B-Instruct de Qwen, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN. No es un modelo nuevo: es una distribucion optimizada del modelo base, con el codificador de vision en W8A16 a resolucion 384x384 y el decodificador de texto en W4A16 con KV cache en UINT8 y una longitud de contexto de 1024 tokens.

Su relevancia radica en que permite ejecutar un modelo vision-lenguaje de 8.000 millones de parametros en hardware de borde con NPU (el benchmark publicado se midio en un QCS6490 DragonWing con Hexagon HTP v68), algo que en GPU consumer o CPU resultaria inviable en terminos de consumo y latencia. El repositorio ocupa 10,0 GB e incluye los binarios ya compilados para QNN, de modo que el despliegue se reduce a descargar y lanzar un script de inferencia.

La licencia es Apache-2.0, heredada del modelo base, y el proyecto se declara como iniciativa comunitaria independiente, sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + decodificador de texto) del modelo base Qwen3-VL-8B-Instruct, empaquetado en binarios de contexto QNN para Hexagon NPU |
| Parametros totales | 8B (modelo base); el desglose exacto de parametros de la torre de vision no esta disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) en esta cuantizacion |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (`.bin`) consumidos via `onnxruntime-qnn`; tamano de repo 10,0 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento del modelo Qwen3-VL-8B-Instruct (revision `0c351dd01ed8`). El pipeline es `image-text-to-text`: una torre de vision procesa la imagen a 384x384 y el decodificador de texto genera la respuesta condicionada por los tokens visuales. El empaquetado de Xylolabs separa ambos componentes en binarios QNN independientes: la torre de vision ocupa 760,7 MB en W8A16 y el decodificador de texto 4.293,6 MB en W4A16 con `AR=1`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; esos datos pertenecen a la model card de Qwen y no se reproducen aqui. La innovacion tecnica de esta distribucion es el propio flujo de cuantizacion y compilacion para Hexagon HTP v68 en modo `burst`, con KV cache cuantizada a UINT8 para reducir la huella de memoria en el dispositivo.

## Capacidades

- Generacion de texto a partir de imagen y texto (image-text-to-text).
- Comprension de imagenes y descripcion de contenido visual, limitada a la resolucion de entrada de 384x384.
- Razonamiento multimodal y respuesta a preguntas sobre imagenes.
- Capacidades multilingues en ingles, chino y coreano.
- Ejecucion en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`, con bajo consumo energetico.
- Soporte de tool calling, function calling, modo thinking o agentes multi-paso: no disponible en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Inspeccion visual en dispositivos de borde: el modelo puede clasificar o describir imagenes capturadas por una camara en un dispositivo con NPU Hexagon, sin depender de la nube, gracias a que la torre de vision cabe en 760,7 MB y el decodificador en 4,3 GB.
- Asistencia a personas con discapacidad visual en hardware portatil: descripcion de escenas en tiempo real con latencia de vision de 920,8 ms en QCS6490, adecuada para aplicaciones de accesibilidad que no requieren respuesta instantanea.
- Automatizacion industrial con camaras: verificacion de piezas o lectura de etiquetas en lineas de produccion donde se embebe un SoC Qualcomm y se necesita inferencia local con consumo contenido.
- Documentacion y extraccion de texto de imagenes en entornos sin conectividad: el modelo puede responder preguntas sobre capturas o fotos de documentos dentro de la ventana de 1024 tokens.
- Prototipado de aplicaciones VLM en NPU: el repositorio incluye un script (`run_qwen3_vl_qc.py`) que permite validar el pipeline imagen-prompt-respuesta antes de integrarlo en una aplicacion mayor.
- Evaluacion comparativa de cuantizacion en hardware Qualcomm: los benchmarks publicados (vision 920,8 ms; texto `pp128` 62,73 tokens/s y `tg32` 2,55 tokens/s) sirven como referencia para medir el impacto de W4A16 y UINT8 KV frente a otras configuraciones.
- Despliegue en robotica o drones con SoC Qualcomm: el modelo cabe en memoria del dispositivo (RSS de 609 MB en el decodificador y 650 MB en la torre de vision) y permite interaccion visual basica sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 760,7 MB | 920,8 ms | 650 MB / 52,4 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 4.293,6 MB (`AR=1`) | `pp128` 62,73 tokens/s; `tg32` 2,55 tokens/s | 609 MB / 52,4 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM equivalente en NPU: la torre de vision ocupa 760,7 MB y el decodificador 4.293,6 MB en disco; el RSS medido en ejecucion es de 650 MB y 609 MB respectivamente en QCS6490.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon (HTP v68 en el benchmark publicado) mediante `onnxruntime-qnn`. No se proporcionan datos para GPU A100, H100 o RTX 4090.
- Compatibilidad con GPU consumer: no disponible; el formato de pesos son binarios QNN, no safetensors ni GGUF, por lo que no se puede cargar directamente en llama.cpp, Ollama, vLLM o TGI.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers<1`, `pillow` y `huggingface-hub`. El script incluido es `run_qwen3_vl_qc.py`.
- Latencia y throughput estimados: 920,8 ms por imagen en vision; 62,73 tokens/s en prefill de 128 tokens (`pp128`) y 2,55 tokens/s en generacion de 32 tokens (`tg32`) sobre QCS6490 DragonWing.
- Consumo termico: 52,4 °C medidos en ambos componentes durante el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-QC | 8B | 1024 tokens | Binarios QNN para Hexagon NPU | Apache-2.0 | Hugging Face (32 descargas, 1 like) |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible en esta ficha | Safetensors para GPU/CPU | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 8B | depende de la cuantizacion | GGUF / safetensors | Apache-2.0 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo; no se dispone de datos de benchmarks de terceros para comparar rendimiento frente a alternativas en NPU.

## Limitaciones y advertencias

- La ventana de contexto esta recortada a 1024 tokens, muy por debajo de la del modelo base; las conversaciones multi-turno o documentos largos quedaran truncados.
- La resolucion de vision esta fijada en 384x384, lo que penaliza tareas que requieren leer texto pequeno o detalles finos.
- La cuantizacion W4A16 en el decodificador y W8A16 en la torre de vision puede degradar la calidad respecto al modelo base en tareas de razonamiento o generacion precisa; no se han publicado evaluaciones de calidad tras la cuantizacion.
- El modelo esta restringido a ingles, chino y coreano; no hay soporte declarado de castellano.
- Los binarios QNN solo son ejecutables en hardware Qualcomm compatible con el HTP objetivo; no son portables a GPU ni a CPU convencional.
- Riesgo de alucinacion inherente a los modelos de 8B en tareas visuales y de generacion abierta; no se documentan mitigaciones especificas.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario y no cuenta con respaldo de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El numero de descargas (32) y likes (1) indica una adopcion muy baja; no hay evidencia de validacion en produccion por terceros.
- No se proporcionan datos sobre sesgos conocidos del modelo base en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC/blob/main/NOTICE
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC/blob/main/LICENSE
