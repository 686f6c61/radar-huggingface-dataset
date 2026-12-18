# Xylolabs/Qwen3-VL-8B-Instruct-QC

## Resumen

Qwen3-VL-8B-Instruct-QC es una distribucion cuantizada y empaquetada para NPU de Qualcomm del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, publicada por Xylolabs. El repositorio no contiene pesos en formato convencional, sino binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre el Hexagon NPU mediante onnxruntime-qnn. Incluye un codificador visual de 384x384 en precision W8A16 y un decodificador de texto en W4A16 con KV cache UINT8 y longitud de contexto de 1024 tokens.

El modelo resuelve el problema de desplegar un VLM de 8.000 millones de parametros en hardware Qualcomm de bajo consumo, como el SoC QCS6490 DragonWing (Hexagon HTP v68), donde una ejecucion en precision completa resultaria inviable. La relevancia actual esta en la inferencia en el borde (edge AI): permite vision-lenguaje local sin GPU dedicada ni conexion a la nube.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 10,0 GB. El proyecto es una iniciativa comunitaria independiente, sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (base Qwen3-VL-8B-Instruct): vision tower + text decoder |
| Parametros totales | 8B (modelo base); tamano de binarios: 760,7 MB (vision) + 4.293,6 MB (texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en el binario) |
| Tipos de cuantizacion | W8A16 (vision tower), W4A16 + KV cache UINT8 (text decoder) |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-VL-8B-Instruct: un transformer multimodal con torre de vision y decodificador de lenguaje. Esta distribucion no reentrena el modelo; aplica cuantizacion post-entrenamiento (W8A16 en el encoder visual, W4A16 con KV cache en UINT8 en el decodificador) y compila los grafos a binarios de contexto QNN para el Hexagon NPU de Qualcomm.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, ya que la model card no los incluye. La innovacion tecnica destacable es el empaquetado especifico para NPU con onnxruntime-qnn, que permite ejecutar el modelo en el SoC QCS6490 con un consumo de memoria RSS de aproximadamente 650 MB (vision) y 609 MB (texto).

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal: descripcion de imagenes, respuesta a preguntas visuales.
- Capacidades multilingues limitadas a ingles, chino y coreano.
- Ejecucion local en NPU Qualcomm sin GPU dedicada.
- Inferencia en el borde con bajo consumo de memoria.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, thinking mode, audio ni otras modalidades.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo puede describir imagenes y responder preguntas sobre ellas en un SoC QCS6490, adecuado para camaras inteligentes o terminales industriales sin conexion a la nube.
- Clasificacion y etiquetado de imagenes en produccion: con 920,8 ms de latencia en el vision tower, es viable para inspeccion visual en linea de fabricacion donde la latencia subsegundo es aceptable.
- Accesibilidad en dispositivos moviles: generacion de descripciones de imagenes para usuarios con discapacidad visual, ejecutandose localmente en hardware Qualcomm.
- Documentacion de campo: transcripcion y descripcion de fotografias en entornos sin conectividad, gracias a la inferencia local en NPU.
- Prototipado de VLM en edge: base para desarrolladores que quieran validar flujos multimodal en Hexagon antes de escalar a soluciones mayores.
- Sistemas de vigilancia o monitorizacion con privacidad: el procesamiento local evita enviar imagenes a servidores externos, relevante para cumplimiento de privacidad.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, vision 384x384 + texto ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 760,7 MB | 920,8 ms | 650 MB / 52,4 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 4.293,6 MB (AR=1) | pp128 62,73 / tg32 2,55 tokens/s | 609 MB / 52,4 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 760,7 MB para el vision tower y 4.293,6 MB para el text decoder (RSS medido: 650 MB y 609 MB respectivamente).
- GPU/NPU recomendadas: Qualcomm Hexagon NPU (HTP v68), probado en QCS6490 DragonWing.
- No es compatible con GPU NVIDIA/AMD convencionales; requiere onnxruntime-qnn y hardware Qualcomm.
- Despliegue: onnxruntime + onnxruntime-qnn, con script run_qwen3_vl_qc.py incluido.
- Latencia medida: 920,8 ms en vision tower; 62,73 tokens/s en prefill (pp128) y 2,55 tokens/s en generacion (tg32) con AR=1.
- Temperatura medida: 52,4 °C en ambos componentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-QC (este) | 8B | 1024 | QNN/ONNX (NPU Qualcomm) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible en la info | safetensors (base) | Apache-2.0 | Hugging Face |
| Otros VLM de 8B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas equivalentes empaquetadas para NPU Qualcomm en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo soporta ingles, chino y coreano; no hay soporte documentado de castellano.
- Dependencia exclusiva de hardware Qualcomm Hexagon; no ejecutable en GPU convencional.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en precision completa.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario y no esta respaldado por Qualcomm.
- No se documentan capacidades de tool calling ni agentes.
- El repositorio tiene 0 descargas y 1 like, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de assets/benchmarks: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio de Hugging Face (ruta relativa BENCHMARKS.md)
- Script de ejecucion: run_qwen3_vl_qc.py (incluido en el repositorio)
