# Xylolabs/Qwen3-4B-Thinking-2507-QC

## Resumen

Qwen3-4B-Thinking-2507-QC es una cuantizacion lista para despliegue en NPU de Qualcomm Hexagon del modelo Qwen3-4B-Thinking-2507 de Qwen, publicada por Xylolabs. Se distribuye como binarios de contexto QNN en formato ONNX, pensados para ejecutarse con `onnxruntime-qnn` sobre aceleradores Hexagon HTP, y no como un checkpoint de pesos en safetensors o GGUF.

El modelo base es un decoder de razonamiento de 4.000 millones de parametros y 36 capas, con atencion de consultas agrupadas (GQA) y capacidad de modo thinking. La version QC aplica cuantizacion W4A16 con cache KV en UINT8 y fija el contexto en 1.024 tokens, buscando que un modelo de razonamiento quepa y funcione en hardware de borde con memoria limitada.

Su relevancia actual esta en que permite ejecutar un modelo de la familia Qwen3 Thinking en placas como QCS6490 DragonWing sin GPU dedicada. El repositorio ocupa unos 5,0 GB, la licencia es Apache-2.0 y la model card declara 141 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de razonamiento con GQA, 36 capas |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos de 4 bits, activaciones de 16 bits) y cache KV en UINT8 |
| Idiomas soportados | Ingles, chino y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN en ONNX para Qualcomm Hexagon (`onnxruntime-qnn`) |
| Tamano del repositorio | 5.0 GB |
| Libreria | onnxruntime |
| Modelo base | Qwen/Qwen3-4B-Thinking-2507 |
| Relacion con el modelo base | Cuantizado |
| Pipeline | text-generation |
| Etiquetas | onnxruntime, onnx, qualcomm, hexagon, qnn, onnxruntime-qnn, region:us |
| Binarios evaluados | 2.27 GB (AR=1) y 1.89 GB (AR=64) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-4B-Thinking-2507: un decoder transformer de 36 capas con atencion de consultas agrupadas (GQA), orientado a razonamiento explicito mediante etiquetas think y a generacion de texto. Xylolabs no aplica un nuevo entrenamiento, sino que convierte y cuantiza el checkpoint original a binarios de contexto ejecutables en el Hexagon NPU de Qualcomm mediante el backend QNN de ONNX Runtime.

La cuantizacion documentada es W4A16 para pesos y activaciones, con cache KV en UINT8. El contexto de los binarios QNN esta fijado en 1.024 tokens. El repositorio incluye scripts de ejecucion (`run_qnn_llm.py` y `qnn_multipd.py`); segun el changelog del 29 de diciembre de 2026, estos scripts se reemplazaron para terminar con un error explicito cuando la NPU rechaza un fichero de pesos y para informar de los ficheros omitidos, sin cambios en los pesos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Razonamiento explicito en modo thinking, con etiquetas think en la salida intermedia; la model card no detalla el presupuesto maximo de razonamiento en esta version cuantizada.
- Resolucion de problemas matematicos y de logica de corto alcance, dentro del limite de 1.024 tokens de contexto.
- Ejecucion local en NPU de Qualcomm Hexagon mediante `onnxruntime-qnn`, sin GPU dedicada.
- Prompt de agente incluido en la model card para automatizar la descarga y la puesta en marcha.
- Capacidades de tool calling, function calling, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo se ejecuta en la NPU Hexagon de placas como QCS6490 DragonWing con unos 386 MB de RSS medidos en inferencia, lo que permite atender consultas de texto en un dispositivo sin GPU y con presupuesto termico reducido.
- Razonamiento matematico ligero en campo: el quickstart de la model card usa como ejemplo la multiplicacion 23 * 17 con respuesta breve, un escenario tipico de calculos rapidos sin conexion en herramientas o terminales industriales.
- Automatizacion de baterias de pruebas sobre NPU: el repositorio ofrece binarios separados para AR=1 y AR=64, util para validar generacion token a token frente a generacion por lotes en pipelines de CI sobre hardware Qualcomm.
- Evaluacion de latencia y consumo en prototipos: con 80,45 tokens/s en prefill (`pp128`) y 4,08 tokens/s en generacion (`tg32`) a 52,4 °C, el modelo sirve para dimensionar requisitos de prompt y longitud de salida en un producto embebido antes de pasar a un modelo mayor.
- Generacion de texto multilingue acotada: con soporte declarado de ingles, chino y coreano y contexto de 1.024 tokens, encaja en tareas como clasificacion de mensajes, resumen de notas cortas o respuestas predefinidas en interfaces de usuario de kiosco.
- Integracion en asistentes de programacion mediante agentes: la model card incluye un prompt de arranque que el agente utiliza para descargar el repo e invocar `run_qnn_llm.py`, lo que facilita la incorporacion del modelo en flujos de trabajo automatizados de desarrollo.
- Inferencia en entornos con restricciones de memoria: el binario AR=64 ocupa 1,89 GB y el AR=1 ocupa 2,27 GB, ambos por debajo del tamano del repositorio completo, lo que permite desplegar solo la variante necesaria en sistemas con almacenamiento limitado.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`), segun la model card:

| Hardware | Precision | Binario (AR=1 / AR=64) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 80,45 | 4,08 | 386 MB / 52,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, con HTP v68 documentado en las pruebas (QCS6490 DragonWing).
- Memoria del sistema: aproximadamente 386 MB de RSS medidos durante la inferencia en el caso anterior.
- GPU recomendadas para alternativas fuera de NPU: no disponible; el paquete esta pensado para `onnxruntime-qnn`, no para CUDA.
- Compatibilidad con GPU de consumo: no se ha documentado ejecucion en GPU; los binarios QNN no son directamente utilizables en RTX o A100 sin una reconversion al modelo base.
- Opciones de despliegue: `onnxruntime` y `onnxruntime-qnn`, con los scripts `run_qnn_llm.py` y `qnn_multipd.py` incluidos en el repositorio. vLLM, llama.cpp, Ollama y TGI no estan documentados para esta distribucion.
- Latencia y throughput: 80,45 tokens/s en `pp128` y 4,08 tokens/s en `tg32` en QCS6490 DragonWing con AR=64; estos valores dependen del hardware y del contexto fijado en 1.024 tokens.
- Dependencias de software indicadas en la model card: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-QC (este modelo) | 4.000 millones | 1.024 tokens | QNN ONNX para Hexagon, W4A16 + UINT8 KV | Apache-2.0 | Cuantizacion para NPU Qualcomm |
| Qwen/Qwen3-4B-Thinking-2507 | 4.000 millones | no disponible en la informacion proporcionada | safetensors (modelo original) | Apache-2.0 | Modelo base sin cuantizar; no ejecuta en NPU Hexagon sin conversion |
| Otros modelos de razonamiento de 4B cuantizados | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables documentadas en la informacion disponible |

La comparativa directa con otras distribuciones QNN de modelos de la misma categoria no esta disponible en la informacion proporcionada. La unica comparacion documentada es la relacion con el modelo base Qwen3-4B-Thinking-2507, del que esta version hereda arquitectura y licencia.

## Limitaciones y advertencias

- Contexto muy reducido: 1.024 tokens frente al contexto del modelo base, lo que limita conversaciones multi-turno largas y documentos extensos.
- Cuantizacion agresiva: los pesos W4A16 y la cache KV en UINT8 pueden degradar la precision frente a la version original, especialmente en tareas de razonamiento matemático de mas de un paso.
- Benchmark de calidad no publicado: solo hay metricas de velocidad y consumo en un dispositivo concreto; no hay evidencia de rendimiento en MMLU, HumanEval ni GSM8K para esta version cuantizada.
- Rendimiento dependiente del hardware: los datos de `pp128` y `tg32` corresponden a QCS6490 DragonWing en modo `burst`; otros SoC Hexagon o modos de frecuencia pueden variar.
- Idiomas limitados: solo ingles, chino y coreano; el castellano no esta declarado como idioma soportado.
- Ejecucion ligada a QNN: requiere `onnxruntime-qnn` y una NPU Qualcomm compatible; no es un checkpoint portable a CUDA, Metal o CPU convencional sin conversion.
- Riesgo de alucinacion: no se documenta en la informacion disponible el grado de alineacion del modelo base ni las tasas de alucinacion en tareas abiertas.
- Riesgo operativo documentado: el changelog indica que las versiones anteriores de `run_qnn_llm.py` y `qnn_multipd.py` podian colgar la placa si la NPU rechazaba un fichero de pesos; es necesario actualizar a los scripts del 29 de diciembre de 2026.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el NOTICE del repositorio por las atribuciones asociadas al modelo base.
- Proyecto comunitario independiente: la model card aclara que no esta afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Revision concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/tree/768f209d9ea81521153ed38c47d515654e938aea
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmarks detallados en el repositorio: BENCHMARKS.md
- Licencia en el repositorio: LICENSE
- Avisos de atribucion: NOTICE
