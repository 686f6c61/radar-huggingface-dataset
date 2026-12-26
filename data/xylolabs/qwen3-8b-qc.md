# Xylolabs/Qwen3-8B-QC

## Resumen

Xylolabs/Qwen3-8B-QC es una version cuantizada e instrumentalizada del modelo Qwen/Qwen3-8B, preparada por Xylolabs para ejecutarse sobre la NPU Qualcomm Hexagon mediante ONNX Runtime con el proveedor de ejecucion QNN (onnxruntime-qnn). No es un modelo nuevo: reutiliza los pesos del checkpoint original de Qwen3-8B (commit `b968826d9c46`) y los convierte a binarios de contexto QNN con precision W4A16 (pesos de 4 bits, activaciones de 16 bits) y cache KV en UINT8.

El modelo resuelve un problema muy concreto de despliegue: llevar un LLM de 8B parametros a hardware movil o de borde con NPU Hexagon sin recompilar el grafo desde cero. El repositorio ocupa 9,2 GB y contiene los binarios QNN junto a un script de arranque (`run_qnn_llm.py`) que permite generar texto localmente en pocos pasos.

Su relevancia ahora es experimental pero util: la comunidad dispone de muy pocos checkpoints de modelos abiertos con binarios QNN listos para usar en placas como la QCS6490 DragonWing. Conviene tener presente que esta compilacion limita la longitud de contexto a 1024 tokens, muy por debajo de la ventana nativa de Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA (36 capas), derivado de Qwen3-8B |
| Parametros totales | 8B (heredados de Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en el binario QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV UINT8 |
| Idiomas soportados | Ingles, chino, coreano (segun metadatos de la tarjeta del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon NPU; ejecucion via ONNX Runtime (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un decoder transformer denso de 36 capas con atencion grouped-query (GQA). Xylolabs no reentrena el modelo; cuantiza los pesos a 4 bits (W4A16), mantiene las activaciones en precision FP16 y almacena la cache de atencion en UINT8. El artefacto resultante son binarios de contexto QNN compilados para el Hexagon HTP, lo que significa que el grafo esta precompilado para una arquitectura NPU concreta y no se puede reutilizar en otro hardware sin recompilacion.

El repositorio incluye un script de inferencia (`run_qnn_llm.py`) que carga los binarios a traves de onnxruntime-qnn, tokeniza con la libreria `tokenizers` (version <1) y devuelve texto generado. No hay informacion disponible sobre datos de entrenamiento, procesos de alineacion (RLHF/DPO) o innovaciones tecnicas propias de Qwen3-8B, ya que la tarjeta se centra exclusivamente en el proceso de cuantizacion y empaquetado para NPU.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-8B.
- Ejecucion local en NPU Hexagon con latencia reducida y consumo moderado.
- Inferencia por lotes mediante el modo `burst` del HTP de Qualcomm.
- Dos modos de decodificacion observados en los artefactos: `AR=1` (token a token) y `AR=64` (procesamiento en ventana).
- Integracion con ONNX Runtime via `onnxruntime-qnn` y utilidades de Hugging Face (`huggingface-hub`).
- Soporte de preguntas y respuestas en contexto corto (hasta 1024 tokens).
- No se han documentado capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Preguntas y respuestas en dispositivos de borde: el modelo permite ejecutar un LLM de 8B en placas con NPU Hexagon (por ejemplo, QCS6490 DragonWing), con un consumo de memoria RSS de 530 MB y temperatura de 52 °C segun las mediciones del autor, lo que habilita asistentes locales sin conexion.
- Asistentes embebidos para vehiculos o electrodomesticos: al ejecutarse enteramente en la NPU, el modelo puede gestionar dialogos cortos en un contexto controlado (hasta 1024 tokens), adecuado para comandos y preguntas frecuentes.
- Clasificacion y resumen de texto breve en chino o coreano: los idiomas soportados permiten desplegar en mercados asiaticos sin depender de la nube.
- Prototipado rapido de agentes de codigo en movil: el script `run_qnn_llm.py` permite probar generacion de codigo en dispositivo con muy poca configuracion, util para demos y validacion de conceptos.
- Generacion de texto en entornos sin conectividad: el modelo alojado localmente puede alimentar sistemas de fichas o mensajes predefinidos en aplicaciones de campo.
- Evaluacion de pipelines ONNX Runtime + QNN: el repositorio sirve como punto de partida para quienes quieren integrar LLMs en aplicaciones con onnxruntime-qnn y necesitan un ejemplo funcional.
- Investigacion sobre cuantizacion W4A16 en NPU: al mantener los binarios y scripts de medicion, el paquete permite reproducir benchmarks (`pp128`, `tg32`) y analizar trade-offs de precision.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4.27 GB / 3.66 GB | 57.12 | 2.54 | 530 MB / 52.0 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano de modelo: binario de 4,27 GB en modo `AR=1` y 3,66 GB en modo `AR=64`; el repositorio completo ocupa 9,2 GB en disco.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68) presente en la placa QCS6490 DragonWing; se requiere `onnxruntime-qnn` para cargar los binarios.
- GPU convencional: no disponible para esta build; los binarios QNN estan compilados para Hexagon y no se ejecutan en GPU NVIDIA/AMD sin recompilacion.
- Memoria del sistema: la ejecucion completa en la placa de referencia consume aproximadamente 530 MB de RSS.
- Despliegue: ejecucion via script Python `run_qnn_llm.py` y dependencias `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput: 57,12 tokens/s en prefill (`pp128`) y 2,54 tokens/s en generacion (`tg32`) sobre QCS6490 DragonWing.
- Compatibilidad con Ollama, vLLM, llama.cpp o TGI: no disponible para estos binarios QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-QC | 8B | 1024 | QNN / Hexagon NPU | Apache-2.0 | W4A16, cache KV UINT8, binario 4,27 GB |
| Qwen/Qwen3-8B (original) | 8B | No disponible aqui (modelo base) | Safetensors / GPU o CPU | Apache-2.0 | Military/base sin cuantizacion para NPU |
| Otras builds Qwen3-8B cuantizadas (GGUF/AWQ) | 8B | Depende de la build | GGUF, AWQ, etc. | Apache-2.0 | No disponibles en la informacion proporcionada |

No se han proporcionado comparativas con otros modelos cuyo nombre y datos concretos se puedan citar en esta ficha.

## Limitaciones y advertencias

- Contexto muy reducido: `ctx_len=1024` frente a la ventana nativa de Qwen3-8B; no es apto para documentos largos ni conversaciones extensas.
- Acoplamiento al hardware: los binarios estan compilados para Hexagon HTP v68; no funcionan en GPU generica ni en otras arquitecturas sin recompilar.
- Cobertura idiomatica limitada a ingles, chino y coreano segun la tarjeta; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion propio de modelos cuantizados a 4 bits: la precision W4A16 puede degradar ligeramente la calidad frente al Qwen3-8B original.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad en la tarjeta del modelo.
- Requiere versiones concretas de dependencias (`tokenizers<1`), lo que puede complicar la integracion en entornos con restricciones.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es de comunidad y no esta afiliado ni respaldado por Qualcomm; el uso de marcas Qualcomm, Dragonwing y Hexagon requiere respetar las condiciones de Qualcomm.
- No se describen capacidades de tool calling, agentes o multimodalidad; asumir que no estan presentes salvo verificacion.
- El rendimiento de generacion (2,54 tokens/s en `tg32`) es bajo para aplicaciones interactivas exigentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto original: https://github.com/XylolabsInc/tensix-bfp-gptq
