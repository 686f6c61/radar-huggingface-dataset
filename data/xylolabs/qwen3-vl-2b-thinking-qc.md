# Xylolabs/Qwen3-VL-2B-Thinking-QC

## Resumen

Qwen3-VL-2B-Thinking-QC es una cuantizacion y conversion de Qwen/Qwen3-VL-2B-Thinking, el modelo multimodal de vision-lenguaje de 2B parametros de Qwen, publicada por Xylolabs para ejecutarse en la NPU Hexagon de los SoC Qualcomm mediante ONNX Runtime con el proveedor QNN. El paquete incluye un codificador visual cuantizado W8A16 a resolucion 384x384 y un decodificador de texto W4A16 con longitud de contexto fija de 1024 tokens, distribuidos como context binaries QNN.

El modelo resuelve el problema de llevar un modelo vision-lenguaje con modo de razonamiento ("thinking") a hardware de borde sin GPU dedicada, un escenario habitual en dispositivos embebidos, automocion, industria o IoT con SoC Qualcomm. Es relevante ahora porque el modelo base incorpora la familia Qwen3-VL con decodificacion autoregresiva y etiquetas think, y esta conversion permite ejecutarlo en procesadores QCS6490 con un consumo y una huella de memoria medidos (unos 268 MB de RSS en la torre de vision y 261 MB en el decodificador).

El repositorio ocupa 3,0 GB y se publica bajo licencia Apache-2.0. La model card documenta un aviso de calidad conocido: respuestas largas en coreano pueden repetir frases hasta el limite de tokens y los digitos de las imagenes a veces se leen mal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + decodificador de lenguaje) con modo "thinking"; convertido a grafo ONNX para QNN |
| Parametros totales | 2B en el modelo base (no se detalla el desglose tras cuantizacion) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision W8A16; texto W4A16 con KV cache en UINT8; precision mixta |
| Idiomas soportados | en, zh, ko y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN (ONNX Runtime onnxruntime-qnn); tamano de repo 3,0 GB |
| Entrada multimodal | Imagen 384x384 + texto |
| Pipeline | image-text-to-text |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing), modo `burst` |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Thinking es un transformer multimodal que combina un codificador visual con un decodificador de lenguaje autorregresivo de 2B parametros y un modo de razonamiento extendido. La contribucion de Xylolabs es el pipeline de cuantizacion y exportacion a ONNX Runtime QNN: la torre de vision se cuantiza a W8A16 (binario de 551,7 MB) y el decodificador a W4A16 con la cache de claves mas finamente cuantizada en UINT8 (binario de 1076 MB con `AR=1`), recompilado el 2026-12-23 para mejorar la precision de la KV cache.

No se dispone en la informacion proporcionada de los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni de innovaciones adicionales mas alla del modo de razonamiento y la cuantizacion optimizada para la NPU Hexagon. Los binarios QNN se ejecutan en modo `burst` en HTP v68.

## Capacidades

- Generacion de texto y razonamiento multimodal con modo "thinking" (etiquetas think).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales, lectura de contenido visual (con la caveat conocida sobre digitos).
- Conversacion multimodal multi-turno limitada a 1024 tokens de contexto, incluyendo imagen y texto.
- Capacidad multilingue: ingles, chino, coreano y otros idiomas (tag `multilingual`).
- Ejecucion en NPU Hexagon Qualcomm sin GPU dedicada, con proveedor QNN de ONNX Runtime.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion proporcionada.
- No se documenta soporte de audio ni video.

## Casos de uso

- Inspeccion visual en dispositivos de borde: analisis de imagenes capturadas por camaras en un SoC QCS6490 (industria, retail, automocion) con descripcion y respuesta a preguntas sobre la escena, aprovechando que el modelo corre en la NPU Hexagon sin GPU.
- Asistencia a personas con discapacidad visual en movil o wearable: el decodificador W4A16 cabe en 1076 MB y responde a prompts de voz/ texto sobre la imagen de la camara, con latencia de primera palabra documentada en `pp128` 197 tokens/s.
- Automatizacion de procesos con OCR asistido: extraccion de texto de etiquetas o documentos en el dispositivo; es adecuado para entornos sin conectividad, pero debe validarse frente a la caveat de digitos mal leidos.
- Chat visual offline en electrodomesticos o terminales con SoC Qualcomm: conversaciones multilingues cortas (ingles, chino, coreano) con contexto de 1024 tokens; el coreano requiere contenidos breves por el problema de repeticion.
- Prototipado y evaluacion de modelos VLM cuantizados: el repo incluye `run_qwen3_vl_qc.py`, benchmarks y unModel Zoo run guide, utiles para medir throughput y precision de una cuantizacion W4A16/W8A16 en hardware real.
- Despliegue industrial embebido con restricciones termicas: con temperatura de 63,7 °C y RSS en torno a 260 MB por componente, es viable en dispositivos con presupuesto de memoria limitado.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 551,7 MB | 719,4 ms | 268 MB / 63,7 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + UINT8 KV | 1076 MB (`AR=1`) | `pp128` 197,03 tokens/s; `tg32` 8,79 tokens/s | 261 MB / 63,7 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes multimodales) para esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM: el ejecutable descarga 3,0 GB; en ejecucion, 268 MB de RSS para la torre de vision y 261 MB para el decodificador, mas la KV cache en UINT8.
- Hardware objetivo: NPU Qualcomm Hexagon, probado en QCS6490 DragonWing (HTP v68). No se declara soporte en GPU de consumo ni en NPU de otras plataformas.
- GPU recomendadas: no aplica; el repo esta pensado para `onnxruntime-qnn` y no proporciona binarios para CUDA, ROCm o Metal.
- Cabida en consumer GPU: no disponible (no hay variante GGUF ni safetensors en el repo).
- Despliegue: ONNX Runtime con proveedor QNN (`pip install onnxruntime onnxruntime-qnn`), script `run_qwen3_vl_qc.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `pp128` 197,03 tokens/s, `tg32` 8,79 tokens/s y 719,4 ms de torre visual; tasa de generacion suficiente para respuestas cortas pero no para streaming largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Thinking-QC | 2B (base) | 1024 | W8A16 vision / W4A16 texto | NPU Hexagon Qualcomm | Apache-2.0 |
| Qwen/Qwen3-VL-2B-Thinking | 2B | No especificado | Original (no cuantizado) | GPU / CPU | Apache-2.0 |
| Otras cuantizaciones Qwen3-VL-2B | 2B | No disponible | No disponible | No disponible | Apache-2.0 (base) |

La comparativa directa de rendimiento con alternativas cuantizadas en NPU no esta disponible en la informacion proporcionada; la diferencia frente al modelo base es la precision W4A16/W8A16 y la ejecucion en QNN frente a pesos sin cuantizar.

## Limitaciones y advertencias

- Aviso conocido (2026-12-23): en coreano las respuestas largas pueden repetir las mismas frases hasta agotar el limite de tokens; existe un build con pesos de decodificador a 8 bits en curso.
- Errores de lectura de digitos en imagenes: no fiable para tareas de OCR numerico sin validacion posterior.
- Contexto muy corto (1024 tokens), lo que limita conversaciones multi-turno y prompts con imagenes de elevada resolucion (entrada fija 384x384).
- La cuantizacion W4A16 del decodificador puede degradar la calidad respecto al modelo original; no se han publicado benchmarks de calidad.
- Licencia Apache-2.0 del modelo base: se permite uso comercial con atribucion, pero Xylolabs no ofrece garantias y el proyecto se declara independiente, sin afiliacion con Qualcomm.
- Dependencia de un ecosistema especifico: `onnxruntime-qnn`, versiones de `tokenizers<1` y hardware Hexagon concreta; no hay binarios para otras plataformas.
- Riesgo de alucinacion habitual en modelos de 2B con modo de razonamiento y contexto reducido; la salida debe supervisarse en produccion.
- La informacion disponible no detalla sesgos especificos ni composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking/tree/33e0ad94c327808ebc7d3bbc97e78e600f1eeecd
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-2b-thinking-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta de cuantizacion (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
