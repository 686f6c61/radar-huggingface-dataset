# Xylolabs/LFM2.5-1.2B-Thinking-QC

## Resumen

LFM2.5-1.2B-Thinking-QC es una distribucion cuantizada del modelo LiquidAI/LFM2.5-1.2B-Thinking preparada por Xylolabs para ejecutarse en las NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. No es un modelo entrenado desde cero, sino un empaquetado de binarios de contexto QNN del checkpoint `fa4681e33c27` del modelo base, pensado para inferencia local en dispositivos con acelerador Hexagon (por ejemplo, QCS6490 DragonWing).

El modelo base es un decodificador hibrido de razonamiento de 1.200 millones de parametros y 16 capas, con una ventana de contexto configurada en esta version a 1024 tokens. La cuantizacion aplicada es W4A16 (pesos de 4 bits, activaciones de 16 bits) con cache KV en UINT8, lo que reduce el binario a 658 MB con `AR=1` o 526 MB con `AR=64`.

Su relevancia practica esta en ser una de las pocas conversiones publicas de un modelo de razonamiento de LiquidAI lista para NPU Qualcomm, con un runner de referencia y mediciones de rendimiento en hardware de placa. El repositorio acumula 222 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador hibrido de 16 capas (transformer hibrido segun el modelo base; detalles de la mezcla no disponibles en la informacion proporcionada) |
| Parametros totales | 1,2 mil millones (modelo base LFM2.5-1.2B-Thinking) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens en esta conversion (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con cache KV UINT8; binarios de contexto QNN |
| Idiomas soportados | Ingles, coreano, chino y japones (etiqueta `multilingual` en el modelo base) |
| Licencia | LFM Open License v1.0 (`other`, `lfm1.0`) |
| Formato de pesos | ONNX / binarios de contexto QNN para ONNX Runtime QNN (tamano del repo: 1,5 GB) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Thinking es un decodificador hibrido de 16 capas con capacidad de razonamiento (la model card del autor del original lo describe asi). La conversion de Xylolabs conserva esa estructura y la empaqueta como binarios de contexto QNN ejecutables en la NPU Hexagon, con cuantizacion de pesos a 4 bits y activaciones en 16 bits (W4A16), mas una cache KV en UINT8. El modelo expone etiquetas think propias de un modo de razonamiento, aunque en esta ficha no se transcriben sus literales.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones de inferencia especificas del modelo base. La contribucion tecnica atribuible a esta publicacion es el proceso de conversion y cuantizacion para QNN, documentado en el repositorio `XylolabsInc/tensix-bfp-gptq` y en el runner `run_lfm25_qc.py`.

## Capacidades

- Generacion de texto autoregresiva en dispositivos con NPU Hexagon mediante ONNX Runtime QNN.
- Modo de razonamiento del modelo base, indicado en su nombre y por el uso de etiquetas think en la familia LFM2.5-Thinking.
- Soporte multilingue limitado a ingles, coreano, chino y japones.
- Inferencia local de baja latencia con contexto corto (1024 tokens).
- Ejecucion en placa con `fastrpc` (requiere `fastrpc` 1.0.7 y, segun la card, `sudo apt install fastrpc-dev` en algunos entornos).
- Runner CLI incluido (`run_lfm25_qc.py`) con prompt por linea de comandos.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Asistentes de voz o chat en dispositivos de borde: el modelo cabe en 526-658 MB y se ejecuta integramente en la NPU Hexagon, lo que permite atender peticiones locales sin conexion a la nube con respuestas de baja latencia (19,33 tokens/s en QCS6490).
- Clasificacion y enrutado de solicitudes en robots o camaras inteligentes: con 1024 tokens de contexto, sirve para interpretar comandos breves y decidir la accion siguiente dentro de un flujo embebido.
- Traduccion o respuesta multilingue basica en kioscos y terminales industriales: el modelo cubre ingles, coreano, chino y japones, idiomas habituales en equipos exportados a mercados asiaticos.
- Copiloto de texto corto en aplicaciones de movilidad o logistica: redaccion de notas, resumenes de menos de 1024 tokens y respuestas plantilla directamente en el dispositivo.
- Prototipado de aplicaciones de razonamiento en NPU: util para desarrolladores que quieren evaluar un modelo con modo thinking en hardware Qualcomm antes de integrar su propio modelo o ajustar el runner.
- Validacion y benchmark de NPU: el repositorio incluye mediciones y un comando de inicio rapido, por lo que sirve como referencia para comparar el rendimiento de otras conversiones QNN.

## Benchmarks y rendimiento

El autor publica mediciones de la conversion ejecutando en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 456,47 | 19,33 | 126 MB / 51,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La card remite a `BENCHMARKS.md` para el desglose completo de precision y rendimiento.

## Requisitos de hardware

- VRAM/RAM del dispositivo: 126 MB de RSS en ejecucion segun la medicion del autor; el binario ocupa 658 MB con `AR=1` y 526 MB con `AR=64`.
- Plataforma recomendada: NPU Hexagon de Qualcomm con HTP v68 o superior; la medicion de referencia es sobre QCS6490 DragonWing.
- GPU convencionales: no aplica; esta conversion esta pensada para QNN. No se indican resultados en A100, H100 ni RTX 4090.
- Consumer GPU: no disponible para esta conversion concreta; el modelo base podria ejecutarse en GPU con otros formatos, pero no se detalla en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), `fastrpc` 1.0.7 y el runner `run_lfm25_qc.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 456,47 tokens/s en `pp128` y 19,33 tokens/s en `tg32` en QCS6490 con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Thinking-QC | 1,2 B (W4A16) | 1024 | ONNX / binarios QNN | LFM Open License v1.0 | Hugging Face, 222 descargas |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,2 B | no disponible en la informacion proporcionada | safetensors / GGUF (segun modelo base; no confirmado) | LFM Open License v1.0 | Hugging Face |
| Modelos QNN de otros autores | no disponible | no disponible | ONNX / binarios QNN | variable | no disponible |

No se dispone de datos suficientes para comparar rendimiento con otras conversiones QNN de tamano similar.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos del modelo base ni de la conversion.
- Riesgo de alucinacion: presente como en todo modelo de 1,2 B; la card no proporciona evaluaciones de fiabilidad.
- Contexto muy limitado: 1024 tokens, inferior al contexto que suele ofrecer el modelo base sin cuantizar; no apto para conversaciones o documentos largos.
- Cobertura idiomatica reducida: solo ingles, coreano, chino y japones; el espanol no figura entre los idiomas soportados.
- Licencia: LFM Open License v1.0 con restricciones; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Dependencia de hardware Qualcomm: los binarios QNN solo son utiles en NPU Hexagon; no hay ruta de ejecucion en CPU o GPU documentada.
- Riesgo de cuelgue: la card advierte que la version antigua de `run_lfm25_qc.py` podia colgar la placa si la NPU rechazaba un peso; actualizar al runner del 2026-12-29.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces

- [Hugging Face: Xylolabs/LFM2.5-1.2B-Thinking-QC](https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-QC)
- [Modelo base: LiquidAI/LFM2.5-1.2B-Thinking](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-qc/)
- [Repositorio XylolabsInc/npu-benchmarks](https://github.com/XylolabsInc/npu-benchmarks)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
