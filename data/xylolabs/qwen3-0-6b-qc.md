# Xylolabs/Qwen3-0.6B-QC

## Resumen

Qwen3-0.6B-QC es una version cuantizada del modelo Qwen/Qwen3-0.6B, publicada por Xylolabs, lista para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecucion QNN. El modelo base es un transformer causal denso de 0,6 mil millones de parametros (0,44 B sin embeddings) con 28 capas, atencion GQA (16 cabezas de consulta, 8 de clave/valor) y una ventana de contexto original de 32.768 tokens. Esta variante reduce el contexto efectivo a 1.024 tokens y empaqueta los pesos en binarios de contexto QNN.

La propuesta es llevar un modelo de generacion de texto de la familia Qwen3 a hardware movil o embebido con aceleracion NPU (Hexagon HTP v68), con precisiones mixtas W4A16 y un cache KV en UINT8. En una placa QCS6490 DragonWing mide 239,31 tokens/s de prefilling (pp128) y 13,38 tokens/s de generacion (tg32), con mas de 70 de 96 respuestas correctas en su bateria de evaluacion. Es relevante para desarrolladores que quieren inferencia local en dispositivos Qualcomm sin GPU dedicada, con licencia Apache-2.0 y formato ONNX directamente consumible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con atencion GQA, 28 capas |
| Parametros totales | 0,6 B (0,44 B excluyendo embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens en esta cuantizacion QNN (32.768 en el modelo base) |
| Tipos de cuantizacion | W4A16 con W8 en `down_proj` (capas 2, 26 y 27); cache KV UINT8; `lm_head` W8A16; binarios compartidos `AR=64`/`AR=1` |
| Idiomas soportados | Ingles, coreano y chino (etiquetas de la model card); el modelo base declara soporte de mas de 100 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX QNN context binaries (ejecucion via `onnxruntime-qnn`); tamano del repositorio 0,7 GB (binarios QNN de 395,6 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B: decoder autoregresivo de 28 capas con atencion grouped-query, 16 cabezas de consulta y 8 de clave/valor. Sobre ese base, Xylolabs aplica una cuantizacion asimetrica para NPU: pesos en 4 bits con activaciones en 16 bits (W4A16), con excepcion de las proyecciones `down_proj` de las capas 2, 26 y 27 en W8, y una cabeza de salida (`lm_head`) en W8A16. El cache KV se almacena en UINT8 y los binarios se compilan en dos configuraciones de razon de aspecto (AR=64 y AR=1) con `ctx_len=1024`, lo que permite reutilizar grafos precompilados para distintas longitudes de secuencia.

No se documentan en la informacion disponible los datos exactos de entrenamiento ni el proceso de post-entrenamiento de la variante cuantizada; el modelo base Qwen3-0.6B fue entrenado por Qwen (Alibaba) con preentrenamiento y post-entrenamiento, e incluye soporte de modo "thinking" y modo conversacional no-thinking mediante etiquetas think. La cuantizacion de Xylolabs no incluye reentrenamiento documentado (no se indica recuperacion de precision ni calibracion detallada).

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento en modo thinking y respuesta directa en modo no-thinking, herencia de Qwen3 (etiquetas think en la plantilla del modelo base).
- Instrucciones conversacionales y generacion de codigo basica asociada al modelo base.
- Inferencia local en NPU Qualcomm Hexagon via ONNX Runtime QNN.
- Ejecucion con cache KV en UINT8 y ventana de 1.024 tokens optimizada para memoria y latencia en dispositivo.
- No se documenta soporte explicito de tool calling, agentes, vision o audio en esta cuantizacion especifica, aunque el modelo base Qwen3 si declara capacidades de agente y tool calling.

## Casos de uso

- Asistentes en dispositivos moviles con NPU Qualcomm: integracion como generador local de respuestas cortas (chat de hasta 1.024 tokens de contexto) usando `onnxruntime-qnn` sin conexion a la nube.
- Automatizacion embebida en placas QCS6490 u otros SoC con Hexagon HTP v68: generacion de respuestas por voz o texto en kioscos, terminales de punto de venta o dispositivos industriales con memoria limitada (RSS medido de 219 MB).
- Clasificacion y resumen de textos cortos en el dispositivo: dado el contexto de 1.024 tokens, procesamiento de entradas breves (correos, notas, notificaciones) sin enviar datos fuera del dispositivo.
- Prototipado rapido de aplicaciones de IA generativa en edge: el repositorio incluye `run_qnn_llm.py`, que facilita pruebas de inferencia en hardware Qualcomm con pocos comandos.
- Evaluacion comparativa de precisiones W4A16 frente a BF16 en NPU: los binarios y benchmarks publicados sirven para medir perdidas de exactitud (71/96 frente a 73/96 en BF16) y coste de memoria.
- Aplicaciones multilingues basicas en ingles, chino y coreano en entornos sin GPU, como traduccion de frases cortas o respuestas comandadas en idiomas asiaticos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`, `taskset -c 4`):

| Hardware | Precision | Binarios QNN | pp128 (tokens/s) | tg32 (tokens/s) | Precision (96q) | RSS / Temp. maxima |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + KV UINT8 + lm_head W8 | 395,6 MB | 239,31 | 13,38 | 71/96 (BF16: 73/96) | 219 MB / 45,7 °C |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion especifica.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); requiere soporte de `onnxruntime-qnn`.
- Memoria: binarios QNN de 395,6 MB; RSS medido de 219 MB durante la evaluacion.
- VRAM/GPU: no aplica; el modelo esta disenado para NPU integrada, no para GPU dedicada. No hay datos de ejecucion en GPU en la informacion proporcionada.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 239,31 tokens/s de prefilling (pp128) y 13,38 tokens/s de generacion (tg32) en QCS6490 con `ctx_len=1024`.
- Temperatura maxima registrada: 45,7 °C en la placa de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-QC | 0,6 B | 1.024 (QNN) / 32.768 base | ONNX QNN | Apache-2.0 | Optimizado para NPU Hexagon; 71/96 en evaluacion propia |
| Qwen/Qwen3-0.6B | 0,6 B | 32.768 | Safetensors | Apache-2.0 | Modelo base sin cuantizar, orientado a GPU/CPU |
| Otras cuantizaciones de Qwen3-0.6B (p. ej. GGUF) | 0,6 B | Hasta 32.768 segun configuracion | GGUF | Apache-2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos publicados en la informacion disponible para comparar rendimiento frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Contexto reducido a 1.024 tokens: no apto para documentos largos, conversaciones extensas ni tareas de razonamiento que requieran mas ventana.
- Perdida de precision por cuantizacion: 71/96 aciertos frente a 73/96 en BF16 en la evaluacion del autor.
- Idiomas: la model card etiqueta solo ingles, coreano y chino; el soporte multilingue amplio de Qwen3 no esta garantizado tras la cuantizacion.
- Riesgo de alucinacion inherente a un modelo de 0,6 B parametros; no se recomienda su uso en tareas criticas sin verificacion.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Requiere hardware Qualcomm con NPU Hexagon y el runtime `onnxruntime-qnn`; no es portable directamente a otros backends sin reconversion.
- No se documentan garantias de soporte de tool calling ni de modo thinking en esta variante cuantizada.
- El modelo base presenta tendencia a repeticiones infinitas segun el propio aviso de Qwen; se recomienda `presence_penalty` de 1,5 y parametros de muestreo adecuados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
