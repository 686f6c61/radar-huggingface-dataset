# Xylolabs/LFM2-350M-Math-QC

## Resumen
LFM2-350M-Math-QC es una distribucion cuantizada del modelo LiquidAI/LFM2-350M-Math, preparada por el proyecto comunitario Xylolabs para ejecucion sobre la NPU Hexagon de Qualcomm. El paquete contiene binarios de contexto QNN (Qualcomm AI Engine Direct) con pesos en precision W8A16 y cache KV en UINT8, con una longitud de contexto configurada de 1024 tokens. El modelo base es un transformer de 350 millones de parametros especializado en matematicas y generacion de texto en ingles.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos de lenguaje de tamano pequeno en hardware embebido con aceleracion NPU, fuera del ecosistema habitual de GPU NVIDIA. Sobre un QCS6490 DragonWing (Hexagon HTP v68) se reportan 888,40 tokens/s en prefill (pp128) y 28,94 tokens/s en generacion (tg32), con un consumo de memoria RSS de 124 MB y una temperatura de 47,3 grados centigrados. El repositorio ocupa 0,8 GB y se distribuye bajo la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2-350M-Math) |
| Parametros totales | 350 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W8A16 con cache KV en UINT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (libreria onnxruntime); tamano de repo 0,8 GB |

## Arquitectura y entrenamiento
El modelo subyacente es LiquidAI/LFM2-350M-Math, un transformer de 350 millones de parametros desarrollado por LiquidAI y especializado en tareas matematicas. Los detalles concretos de arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) y del proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta distribucion es la compilacion del modelo a binarios de contexto QNN para la NPU Hexagon de Qualcomm, con cuantizacion W8A16 en pesos y UINT8 en la cache KV. El paquete incluye dos variantes de binario: una de 358,3 MB para AR=1 mas la cabeza de salida, y otra de 291,9 MB para AR=64. La ejecucion se realiza mediante onnxruntime-qnn, lo que permite desplegar el modelo en dispositivos con SoC Qualcomm sin depender de GPU dedicada.

## Capacidades
- Generacion de texto en ingles con enfasis en razonamiento matematico y resolucion de problemas aritmeticos.
- Ejecucion de inferencia sobre NPU Hexagon mediante ONNX Runtime QNN.
- Procesamiento de prompts de hasta 1024 tokens de contexto.
- Generacion autoregresiva con dos modos de ejecucion (AR=1 y AR=64) segun el binario seleccionado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Soporte multilingue limitado al ingles.

## Casos de uso
- Asistente matematico en dispositivos embebidos: el modelo puede resolver operaciones aritmeticas y problemas de algebra basica en un SoC Qualcomm, con 28,94 tokens/s de generacion, adecuado para calculadoras inteligentes o interfaces de voz con procesamiento local.
- Procesamiento en el borde sin conexion: al ejecutarse en NPU Hexagon con 124 MB de RSS, es viable integrarlo en dispositivos IoT o industriales que requieren inferencia local sin acceso a la nube.
- Tutoria educativa offline: con 1024 tokens de contexto y enfasis en matematicas, puede gestionar explicaciones paso a paso de ejercicios en aplicaciones educativas para dispositivos moviles.
- Generacion de texto en aplicaciones de bajo consumo: el perfil termico (47,3 grados centigrados en QCS6490) permite uso continuado en dispositivos con restricciones termicas.
- Prototipado de pipelines QNN: sirve como referencia para desarrolladores que quieran compilar y desplegar otros modelos en NPU Hexagon usando onnxruntime-qnn.
- Validacion de cuantizacion W8A16 en produccion: util para evaluar la perdida de calidad de la cuantizacion frente al modelo base en tareas matematicas concretas.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 358,3 MB (AR=1 + head) / 291,9 MB (AR=64) | 888,40 | 28,94 | 124 MB / 47,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, HumanEval) en la informacion disponible. Los datos anteriores son exclusivamente de rendimiento de inferencia en hardware Qualcomm.

## Requisitos de hardware
- VRAM: no aplica directamente; el modelo se ejecuta en NPU Hexagon con 124 MB de RSS reportados.
- GPU recomendadas: no aplica; el despliegue esta orientado a NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no disponible; los binarios QNN estan compilados para NPU Hexagon, no para GPU NVIDIA o AMD.
- Opciones de despliegue: onnxruntime-qnn (obligatorio para los binarios QNN), con dependencias onnxruntime, numpy, tokenizers y huggingface-hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 888,40 tokens/s en prefill (pp128) y 28,94 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.
- Tamano en disco: 0,8 GB de repositorio; binarios individuales de 358,3 MB (AR=1) y 291,9 MB (AR=64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2-350M-Math-QC | 350M | 1024 | LFM Open License v1.0 | NPU Qualcomm Hexagon | Hugging Face |
| LiquidAI/LFM2-350M-Math | 350M | no disponible | LFM Open License v1.0 | GPU/CPU generico | Hugging Face |
| Otros modelos matematicos de ~350M cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que no se dispone de informacion sobre otras distribuciones cuantizadas para NPU Qualcomm en la misma categoria.

## Limitaciones y advertencias
- El modelo esta entrenado y evaluado en ingles; no se garantiza rendimiento en castellano u otros idiomas.
- La ventana de contexto de 1024 tokens es reducida y limita conversaciones multi-turno extensas o documentos largos.
- La cuantizacion W8A16 con cache KV UINT8 puede introducir degradacion de calidad frente al modelo base en tareas matematicas complejas; no se publican metricas de calidad comparativas.
- La licencia LFM Open License v1.0 es "other" con nombre lfm1.0; es necesario revisar el archivo LICENSE y NOTICE para confirmar las condiciones de uso comercial.
- Los binarios estan compilados especificamente para NPU Hexagon (QNN); no son portables a otras plataformas sin recompilacion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido, lo que restringe su uso en pipelines agenticos.
- El riesgo de alucinacion en contenido matematico no ha sido cuantificado en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2-350M-Math-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M-Math
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Archivo de licencia: LICENSE y NOTICE (dentro del repositorio)
