# Xylolabs/LFM2.5-2.6B-QC

## Resumen

LFM2.5-2.6B-QC es una cuantizacion del modelo LiquidAI/LFM2.5-2.6B preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN. El resultado son binarios de contexto QNN (QNN context binaries) con pesos en W4A16 y cache KV en UINT8, pensados para despliegue en dispositivos con chipset Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68).

El modelo base es un decoder hibrido de 30 capas que combina convolucion corta (short-convolution) con atencion GQA, con 2.6B parametros y ventana de contexto limitada a 1024 tokens en esta build. La relevancia practica de esta variante no es la calidad del modelo en si, sino la posibilidad de ejecutarlo en hardware movil/edge sin GPU dedicada, con un consumo de memoria del orden de 1.2-1.5 GB y una tasa de generacion de ~9.6 tokens/s en el hardware de referencia.

La ficha describe la variante cuantizada para Qualcomm; los datos de arquitectura, entrenamiento y licencia provienen del modelo base LiquidAI/LFM2.5-2.6B y de la model card de esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 30 capas: convolucion corta + atencion GQA (modelo base) |
| Parametros totales | 2.6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en esta build QNN) |
| Tipos de cuantizacion | W4A16 para pesos, UINT8 para cache KV |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); tamano del repo 3.3 GB |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM2.5-2.6B es un decoder de 30 capas que alterna capas de convolucion corta con capas de atencion con GQA (Grouped Query Attention). Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo capacidad expresiva, un patron habitual en modelos disenados para edge. La variante Xylolabs/LFM2.5-2.6B-QC no reentrena el modelo: cuantiza los pesos a W4A16 y la cache KV a UINT8, y los empaqueta como binarios de contexto QNN para ejecucion en Hexagon HTP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card de esta build no describe innovaciones tecnicas adicionales mas alla de la propia cuantizacion y del empaquetado para QNN. El modelo base referencia un commit concreto (`7141b56cd465`) del repositorio de LiquidAI.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, chino, japones y otros idiomas multilingues.
- Razonamiento y respuesta a preguntas en contexto corto (hasta 1024 tokens en esta build).
- Generacion de codigo y texto tecnico (capacidad heredada del modelo base).
- Soporte multilingue declarado en la model card (en, ko, zh, ja, multilingual).
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes embebidos en dispositivos moviles con chipset Qualcomm: el modelo se ejecuta sobre la NPU Hexagon sin GPU dedicada, con ~1.2-1.5 GB de memoria y ~9.6 tokens/s, adecuado para respuestas cortas en aplicaciones de sistema.
- Traduccion y generacion multilingue en edge: soporta en, ko, zh y ja, util en interfaces de usuario o teclados predictivos que necesitan inferencia local sin conexion.
- Clasificacion y extraccion de informacion en dispositivo: con contexto de 1024 tokens se pueden procesar notas, correos o fichas cortas para extraer campos estructurados sin enviar datos a la nube.
- Autocompletado y sugerencias en aplicaciones de escritorio o movil: la latencia de generacion (~9.6 tokens/s en QCS6490) permite sugerencias de texto cortas en linea.
- Prototipado de pipelines QNN: sirve como referencia para validar el flujo ONNX Runtime + QNN EP + Hexagon HTP antes de portar modelos mayores.
- Evaluacion de cuantizacion W4A16 en hardware real: util para medir el impacto de la cuantizacion en calidad y throughput antes de adoptar la tecnica en produccion.
- Inferencia offline en entornos industriales o de campo: el bajo consumo de memoria (237 MB RSS medido) permite desplegar en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.49 GB / 1.23 GB | 238.74 | 9.60 | 237 MB / 53.5 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1.23-1.49 GB para los binarios QNN; ~237 MB de RSS en ejecucion segun la medicion en QCS6490.
- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing; otras versiones de Hexagon no verificadas en la informacion disponible).
- No esta pensado para GPU consumer (RTX 4090, etc.); el formato de pesos es QNN context binary, no safetensors ni GGUF.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` sobre Hexagon; el script `run_lfm25_qc.py` incluido en el repo sirve como ejemplo de ejecucion.
- Latencia y throughput: 238.74 tokens/s en prefill (pp128) y 9.60 tokens/s en generacion (tg32) en QCS6490 con modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-QC | 2.6B | 1024 | QNN context binary | lfm1.0 | NPU Hexagon (Qualcomm) |
| LiquidAI/LFM2.5-2.6B | 2.6B | no disponible | safetensors (modelo base) | lfm1.0 | GPU/CPU generico |
| Otros modelos edge de ~2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque no se dispone de datos de otros modelos cuantizados para QNN en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (1024 tokens): no apto para tareas que requieran ventanas largas, RAG extenso o conversaciones multi-turno largas.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones de calidad en la informacion disponible.
- Dependencia de hardware Qualcomm Hexagon: no ejecutable en GPU NVIDIA/AMD ni en CPU generica sin reconvertir el modelo.
- Licencia LFM Open License v1.0: revisar los terminos del archivo LICENSE y NOTICE antes de uso comercial; la licencia no es estandar (no es Apache 2.0 ni MIT).
- Riesgo de alucinacion inherente a modelos de 2.6B; no se documentan mitigaciones especificas.
- Idiomas declarados (en, ko, zh, ja) pero sin evaluacion publicada de calidad por idioma.
- Proyecto comunitario independiente: no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face)
- Licencia: LICENSE y NOTICE (dentro del repo de Hugging Face)
