# Xylolabs/LFM2.5-VL-1.6B-QC

## Resumen

LFM2.5-VL-1.6B-QC es una distribucion cuantizada del modelo multimodal LiquidAI/LFM2.5-VL-1.6B, empaquetada en forma de context binaries de QNN para acelerar la inferencia en las NPU Hexagon de Qualcomm. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su proposito es llevar un modelo vision-lenguaje de 1.600 millones de parametros a hardware de borde con aceleracion NPU mediante ONNX Runtime y el execution provider QNN.

El paquete incluye dos componentes separados: un codificador de vision a resolucion 384x384 en precision W8A16 y un decodificador de texto en W4A16 con KV cache en UINT8 y una longitud de contexto limitada a 1.024 tokens. El modelo base es multilingue, con etiquetas de idioma en ingles, coreano y multilingue general, y la licencia heredada es LFM Open License v1.0.

Su relevancia actual es practica: demuestra la viabilidad de ejecutar inferencia multimodal en plataformas como QCS6490 DragonWing (Hexagon HTP v68) con latencias y consumo de memoria medidos y reproducibles, algo poco habitual en el ecosistema de modelos abiertos orientados a NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje del base LFM2.5-VL (detalle de capas no disponible); distribucion en grafo QNN con codificador de vision y decodificador de texto separados |
| Parametros totales | 1.600 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | LFM Open License v1.0 (`lfm1.0`), heredada del modelo base |
| Formato de pesos | Context binaries QNN para ONNX Runtime QNN (tamano del repo: 2,1 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del modelo LiquidAI/LFM2.5-VL-1.6B en la revision `919fde3d022e`. La distribucion separa el pipeline en dos grafos ejecutables sobre Hexagon NPU: el torre de vision, compilado a 384x384 en W8A16 (binario de 596,6 MB), y el decodificador de texto en W4A16 con KV cache UINT8 y `AR=1` (binario de 658,2 MB). El runtime de referencia es ONNX Runtime con el execution provider QNN.

No se ha publicado en la informacion disponible detalle sobre la arquitectura interna del modelo base (tipo de bloques, atencion lineal, datos de entrenamiento, numero de tokens, fases de RLHF o DPO). Tampoco se documenta el metodo de cuantizacion mas alla de las precisiones empleadas y el autor del repositorio asociado (`tensix-bfp-gptq`), que sugiere un enfoque de cuantizacion tipo GPTQ/BFP; el detalle exacto no esta confirmado en la model card.

## Capacidades

- Generacion de texto a partir de imagen (pipeline `image-text-to-text`), con entrada visual a 384x384.
- Descripcion de imagenes y respuesta a preguntas sobre contenido visual.
- Conversacion de un solo turno o multi-turno muy acotada: la ventana de 1.024 tokens limita el historial.
- Soporte multilingue segun etiquetas del modelo base (ingles, coreano y multilingue), sin nivel de calidad documentado.
- Ejecucion local en NPU Hexagon via ONNX Runtime QNN, con script de inferencia incluido (`run_lfm2_vl_qc.py`).
- No se documenta soporte de tool calling, agentes, modo thinking, audio u otras modalidades.

## Casos de uso

- Vision asistida en dispositivos de borde: el modelo se ejecuta sobre NPU Hexagon (por ejemplo, QCS6490) con 121 MB de RSS, lo que permite clasificar o describir imagenes en tiempo real en camaras y terminales sin GPU dedicada.
- Kioscos o terminales de atencion: con 1.024 tokens de contexto, puede responder preguntas cortas sobre una imagen capturada por el usuario en entornos con conectividad limitada, manteniendo los datos en local.
- Preprocesado de documentos escaneados: descripcion y etiquetado preliminar de imagenes antes de un pipeline OCR, aprovechando la latencia de 761,9 ms del torre de vision.
- Moderacion visual en dispositivos: analisis de frames para detectar contenido relevante con un throughput de generacion de 20,70 tokens/s (`tg32`) y prefill de 121,32 tokens/s (`pp128`).
- Prototipado de aplicaciones on-device: el script de inicio y el run guide de Model Zoo permiten integrar un VLM en prototipos de robotica o IoT sobre hardware Qualcomm.
- Evaluacion comparativa de cuantizacion en NPU: el repositorio `npu-benchmarks` y `BENCHMARKS.md` lo convierten en una referencia reproducible para medir impacto de W4A16/W8A16 en latencia y consumo.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Rendimiento | RSS / Temperatura |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 596,6 MB | 761,9 ms | 121 MB / 47,7 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 658,2 MB (`AR=1`) | `pp128` 121,32 tokens/s; `tg32` 20,70 tokens/s | 121 MB / 47,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon (HTP v68 validado en QCS6490 DragonWing; otras NPU Qualcomm con soporte QNN no estan verificadas en la informacion disponible).
- Memoria de proceso medida: 121 MB de RSS durante la ejecucion de ambos componentes.
- Tamano en disco de los binarios: 596,6 MB (vision) y 658,2 MB (texto); repositorio completo de 2,1 GB.
- GPU dedicada: no aplica a esta distribucion, orientada a NPU QNN.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_lfm2_vl_qc.py`; vLLM, llama.cpp, Ollama o TGI no son compatibles con el formato QNN.
- Latencia y throughput medidos: 761,9 ms por codificacion de imagen; 121,32 tokens/s en prefill de 128 tokens; 20,70 tokens/s en generacion de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs LFM2.5-VL-1.6B-QC | 1,6 B | 1.024 tokens | W8A16 vision, W4A16 texto, QNN | NPU Hexagon Qualcomm | LFM Open License v1.0 |
| LiquidAI/LFM2.5-VL-1.6B (base) | 1,6 B | no disponible en esta ficha | Pesos sin cuantizar (formato no detallado) | GPU/CPU | LFM Open License v1.0 |
| Alternativas de igual tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, cuya revision `919fde3d022e` es la fuente de esta cuantizacion; no se dispone de datos de calidad comparada entre ambas distribuciones.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1.024 tokens: no admite conversaciones largas ni documentos extensos.
- Resolucion de vision fija a 384x384, lo que degrada la lectura de texto pequeno o detalles finos.
- La cuantizacion W4A16/W8A16 puede introducir perdida de calidad frente al modelo base; no hay evaluacion de calidad publicada.
- Dependencia de hardware Qualcomm: requiere NPU Hexagon y el execution provider QNN; no es portable a GPU o CPU sin reconversion.
- Sesgos y riesgo de alucinacion: no documentados especificamente en la model card; deben asumirse los del modelo base.
- Licencia LFM Open License v1.0: contiene condiciones especificas para uso comercial que deben revisarse en `LICENSE` y `NOTICE` antes de desplegar.
- Proyecto comunitario no afiliado a Qualcomm; el soporte y las actualizaciones dependen de Xylolabs.
- Uso de marcas: Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-1.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B/tree/919fde3d022e3f90a4716006f993938ee8c2eb97
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-vl-1.6b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio del modelo)
- Licencia y avisos: LICENSE y NOTICE (incluidos en el repositorio del modelo)
