# Xylolabs/Qwen3-VL-8B-Thinking-QC

## Resumen

Xylolabs/Qwen3-VL-8B-Thinking-QC es una cuantizacion especifica para NPU de Qualcomm del modelo multimodal Qwen3-VL-8B-Thinking, desarrollado originalmente por Qwen (Alibaba). El modelo base procesa imagenes y texto, y esta variante "QC" convierte el modelo en binarios de contexto QNN ejecutables sobre el acelerador Hexagon de Qualcomm mediante ONNX Runtime QNN.

La relevancia de esta publicacion radica en que lleva un modelo vision-lenguaje de 8.000 millones de parametros a hardware de borde (edge) basado en NPU, reduciendo el consumo energetico y la latencia frente a inferencia en CPU o GPU. Incluye un codificador visual cuantizado W8A16 a 384x384 y un decodificador de texto cuantizado W4A16 con una longitud de contexto de 1024 tokens.

El repositorio pesa 10 GB y esta pensado para despliegue en dispositivos con NPU Hexagon, como la placa QCS6490 DragonWing, con tiempos medidos de aproximadamente 924 ms para el codificador visual y 2,91 tokens/s en generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) sobre Qwen3-VL-8B-Thinking; convertido a binarios QNN para Hexagon NPU |
| Parametros totales | 8.000 millones (modelo base); el repo ocupa 10,0 GB |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 (codificador visual), W4A16 (decodificador de texto), KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) via ONNX Runtime QNN; codificador visual de 760,7 MB y decodificador de texto de 4.293,5 MB (AR=1) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Thinking, un transformer multimodal de 8.000 millones de parametros que combina un codificador visual con un decodificador de lenguaje. La variante QC de Xylolabs no reentrena el modelo, sino que cuantiza y empaqueta sus componentes en binarios de contexto compatibles con el motor QNN de Qualcomm, de modo que la inferencia se ejecuta en la unidad de procesamiento neuronal Hexagon en lugar de CPU o GPU.

El proceso de cuantizacion aplica W8A16 al codificador visual y W4A16 al decodificador de texto, con una cache KV en UINT8, lo que reduce drasticamente la huella de memoria (decodificador de 4.293,5 MB) a costa de una precision menor. No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens o si hubo RLHF/DPO, ya que esta model card solo documenta la conversion y el despliegue.

## Capacidades

- Generacion de texto a partir de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal con modo de pensamiento (modelo base "Thinking"; la model card menciona etiquetas think en el modelo original, no detalladas aqui).
- Comprension de imagenes a resolucion 384x384 en el codificador visual.
- Generacion de descripciones de imagenes mediante prompt en ingles ("Describe this image.").
- Soporte multilingue en ingles, chino y coreano (segun los metadatos del modelo base).
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN.
- Capacidades de tool calling, agentes o vision avanzada: no disponibles en la informacion proporcionada para esta variante cuantizada.

## Casos de uso

- Descripcion de imagenes en dispositivos de borde: el modelo puede ejecutar "Describe this image." sobre una imagen 384x384 y generar texto en la NPU Hexagon, adecuado para camaras o terminales industriales con QCS6490.
- Asistentes locales sin conexion: al ejecutarse en NPU, permite conversaciones imagen-texto en dispositivos sin GPU y con bajo consumo (temperatura medida de 52,0 °C en vision y 49,3 °C en texto).
- Automatizacion industrial con inspeccion visual: con un contexto de 1024 tokens y W4A16, puede generar informes breves a partir de imagenes en lineas de produccion donde no hay conexion a la nube.
- Prototipado en placas DragonWing: util para desarrolladores que quieran validar pipelines QNN con ONNX Runtime y el runner `run_qwen3_vl_qc.py` antes de portar a produccion.
- Integracion en agentes de desarrollo: la model card incluye un prompt para agentes que ejecutan la descarga e inferencia via Hugging Face Hub, util para entornos automatizados de prueba.
- Evaluacion de cuantizacion QNN: sirve como referencia para medir impacto de W4A16/W8A16 en un modelo multimodal de 8B sobre hardware Qualcomm.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 760,7 MB | 924,3 ms | 639 MB / 52,0 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 4.293,5 MB (`AR=1`) | pp128 70,81 tokens/s / tg32 2,91 tokens/s | 659 MB / 49,3 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria: el modelo se ejecuta en NPU Hexagon; en el benchmark se reportan 639 MB (vision) y 659 MB (texto) de RSS.
- GPU recomendadas: no aplica; el objetivo es NPU Hexagon de Qualcomm (HTP v68 en QCS6490).
- Compatibilidad con consumer GPU: no; los binarios QNN estan orientados a NPU Hexagon.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, runner incluido `run_qwen3_vl_qc.py` y `qnn_multipd.py`, e instalacion via `pip install onnxruntime onnxruntime-qnn` y `fastrpc-dev` (con fastrpc 1.0.7 en placa).
- Latencia y throughput estimados: 924,3 ms por imagen en codificador visual; prefill `pp128` 70,81 tokens/s y decode `tg32` 2,91 tokens/s en decodificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Thinking-QC | 8B (cuantizado QNN) | 1024 | Apache-2.0 | Hugging Face, ONNX Runtime QNN |
| Qwen/Qwen3-VL-8B-Thinking (base) | 8B | no disponible | Apache-2.0 | Hugging Face |
| Alternativas edge multimodal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta variante cuantizada y otras alternativas edge en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens), lo que limita conversaciones largas y documentos extensos.
- Cuantizacion agresiva (W4A16 texto, W8A16 vision, KV UINT8) puede degradar precision frente al modelo base; no hay valores de evaluacion de calidad.
- Idiomas limitados a ingles, chino y coreano; no incluye castellano.
- Vision a 384x384, insuficiente para detalles finos de imagenes grandes.
- Rendimiento de generacion lento (2,91 tokens/s), poco adecuado para aplicaciones interactivas exigentes.
- Dependencia de hardware Qualcomm Hexagon (HTP v68); no portable directamente a otras NPU o GPU.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta variante.
- Proyecto comunitario no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Para uso comercial, la licencia Apache-2.0 heredada del modelo base exige cumplimiento de sus terminos y del NOTICE incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking/tree/92f3c4b4feadd3a016ef468d103bb5f58b2a2c6b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-8b-thinking-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en el repositorio del modelo)
