# Xylolabs/Raon-1-nano-QC

## Resumen

Raon-1-nano-QC es un paquete de inferencia cuantizado y empaquetado por Xylolabs a partir del modelo base KRAFTON/Raon-1-nano, un modelo de lenguaje denso desarrollado por KRAFTON AI con 1,5 mil millones de parametros efectivos (3,1 mil millones totales, incluyendo una tabla de embeddings por capa de 1,5 mil millones). El paquete contiene binarios de contexto QNN listos para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN, en lugar de pesos en formato generico.

El modelo original esta disenado para seguir instrucciones, mantener contexto conversacional y llamar a herramientas correctamente en coreano e ingles, y se distribuye bajo licencia Apache 2.0. Esta variante cuantizada reduce el modelo a precision W8A16 por canal (con cabeza LM en W8) y lo restringe a una ventana de contexto de 1024 tokens, priorizando el despliegue en dispositivos con NPU Qualcomm (por ejemplo, QCS6490 DragonWing) frente a la ventana nativa de 262.144 tokens del modelo original.

Su relevancia actual reside en que permite ejecutar un modelo de 1,5B efectivos completamente sobre la NPU de un SoC Qualcomm con un consumo de memoria RSS de 366 MB y temperaturas de 57,9 grados, con una fidelidad de respuestas que, tras una recalibracion el 27 de diciembre de 2026, iguala al modelo original en BF16 (94 de 96 respuestas correctas en una prueba de preguntas cortas en ingles y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 24 capas: 18 capas Residual Delta Attention (RDA) y 6 capas Multi-Head Latent Attention (MLA) absorbida con NoPE; hyper-connections de 4 flujos con restriccion de manifold (mHC) y embeddings por capa (PLE) |
| Parametros totales | 3,1 mil millones (incluye tabla de embeddings por capa de 1,5 mil millones) |
| Parametros activos | 1,5 mil millones efectivos (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en este paquete QNN (el modelo base soporta hasta 262.144 tokens de forma nativa) |
| Tipos de cuantizacion | W8A16 por canal en los binarios de contexto (estado RDA en UINT16, cache KV latente MLA en UINT8) y cabeza LM en W8A16 |
| Idiomas soportados | Coreano, ingles y multilingue (segun etiquetas del repositorio) |
| Licencia | Apache 2.0 (heredada de KRAFTON/Raon-1-nano) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (no safetensors ni GGUF en este repositorio) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 24 capas que combina 18 capas de Residual Delta Attention (RDA) con 6 capas de Multi-Head Latent Attention (MLA) absorbida y sin codificacion posicional (NoPE). Sobre esa columna vertebral se aplican hyper-connections de 4 flujos con restriccion de manifold (mHC) y embeddings por capa (PLE), lo que explica la diferencia entre los 3,1 mil millones de parametros totales y los 1,5 mil millones efectivos: la tabla PLE anade 1,5 mil millones de parametros que no participan como parametros activos en cada paso de calculo.

En esta variante QNN, los pesos se cuantizan a W8A16 por canal y se dividen en dos binarios de contexto con pesos compartidos, uno para prefill con factor de replicacion AR=8 y otro con AR=1, mas una cabeza LM W8A16, todo dentro de un unico dominio de proteccion FastRPC. El estado RDA se almacena en UINT16 y la cache KV latente de MLA en UINT8. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en coreano e ingles, con enfasis declarado en conversacion natural y fiel al contexto.
- Seguimiento de instrucciones y de contexto conversacional, medido en los benchmarks del modelo base.
- Llamada a herramientas (tool calling) dentro de conversaciones, orientada a tareas de oficina y control de dispositivos moviles.
- Razonamiento basico y conocimiento general, evaluado con sumas y preguntas cortas en la prueba de exactitud del paquete.
- Capacidad multilingue segun las etiquetas del repositorio (ko, en, multilingual).
- Ejecucion en dispositivo (on-device) sobre NPU Qualcomm Hexagon mediante ONNX Runtime QNN, con modo de prefill acelerado (`--use-ar-prefill`) que procesa 8 tokens a la vez.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en dispositivo movil: el paquete permite mantener conversaciones multi-turno de hasta 1024 tokens completamente en la NPU, sin enviar datos a la nube, con un consumo de memoria de 366 MB que cabe en el presupuesto de un SoC movil.
- Control de dispositivos por voz o texto en coreano e ingles: el soporte de tool calling dentro de conversaciones permite mapear ordenes del usuario a funciones de control del dispositivo, y la inferencia local evita latencia de red.
- Automatizacion de tareas de oficina en portatiles con NPU Qualcomm: el modelo puede clasificar, resumir y generar respuestas cortas en aplicaciones de correo o documentos, con un throughput de 7,21 tok/s en decodificacion suficiente para tareas interactivas no criticas en tiempo real.
- Procesamiento por lotes de preguntas cortas offline: con 35,80 tok/s de prefill en modo AR=8, es viable procesar cientos de consultas cortas en un dispositivo de borde sin conexion, por ejemplo en entornos industriales o de campo.
- Evaluacion y prototipado de modelos cuantizados para NPU: los binarios QNN y el script `run_raon_qcs6490.py` sirven como referencia para validar el flujo ONNX Runtime QNN antes de llevar otros modelos de la familia Raon al mismo hardware.
- Aplicaciones de privacidad regulada en el borde: al ejecutarse integramente en hardware local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del dispositivo, como registros medicos o documentos internos de empresa con consultas cortas.

## Benchmarks y rendimiento

Rendimiento medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, un nucleo Cortex-A78 con `taskset -c 4`, `pp128` / `tg32`, `ctx_len=1024`):

| Hardware | Precision | Binarios (shards + head) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + W8 head | 1.574,1 MB | 8,78 / 35,80 tok/s | 7,21 tok/s | 366 MB / 57,9 grados |

El par de valores de prefill corresponde a un token a la vez (por defecto) frente a 8 tokens a la vez con `--use-ar-prefill`.

Exactitud en 96 preguntas cortas en ingles y coreano (sumas, conocimiento general y una linea para copiar), con decodificacion greedy:

| Modelo | Correctas | Texto identico al original |
|---|---|---|
| KRAFTON/Raon-1-nano en BF16 | 94 de 96 | no disponible |
| Este paquete, QCS6490 DragonWing | 94 de 96 | 85 |
| Este paquete con `--use-ar-prefill` | 94 de 96 | 89 |

Tras la recalibracion del 27 de diciembre de 2026, las respuestas correctas pasaron de 40 a 94 de 96. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: los binarios de contexto ocupan 1.574,1 MB en disco y el proceso consume 366 MB de RSS durante la inferencia en QCS6490.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). La model card no documenta compatibilidad con otras NPU ni con GPU convencionales.
- No cabe ejecutarse sobre GPU consumer (RTX 4090, etc.) con este paquete, ya que los pesos estan en formato de binarios de contexto QNN, no en safetensors ni GGUF; para GPU habria que usar el modelo base KRAFTON/Raon-1-nano.
- Despliegue: `onnxruntime` y `onnxruntime-qnn`, librerias `numpy`, `tokenizers<1` y `huggingface-hub`; script `run_raon_qcs6490.py` con opciones `--use-ar-prefill` y `--bench`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 8,78 tok/s token a token o 35,80 tok/s con prefill AR de 8 tokens; decodificacion de 7,21 tok/s; temperatura de 57,9 grados en las condiciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-QC (este) | 1,5B efectivos / 3,1B totales | 1024 tokens | 94/96 en prueba corta; 7,21 tok/s decode en QCS6490 | Apache 2.0 | Hugging Face, ONNX Runtime QNN |
| KRAFTON/Raon-1-nano | 1,5B efectivos / 3,1B totales | 262.144 tokens | 94/96 en la misma prueba; BF16 | Apache 2.0 | Hugging Face, formatos GGUF, MLX y LiteRT-LM |
| Otros modelos de ~1,5B (p. ej. Qwen o Llama de similar tamano) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es unicamente contra el modelo base: este paquete sacrifica ventana de contexto (1024 frente a 262.144 tokens) y precision (W8A16 frente a BF16) a cambio de ejecucion en NPU Qualcomm, manteniendo la misma tasa de acierto en la prueba corta publicada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 1024 tokens frente a los 262.144 nativos del modelo base, lo que invalida el uso en tareas de documentos largos o conversaciones extensas.
- Paquete especifico de hardware: los binarios QNN solo son utilizables en NPU Qualcomm Hexagon compatibles; no hay ruta de despliegue documentada para GPU, CPU ni Apple silicon en este repositorio.
- Cuantizacion W8A16 con estado en UINT16/UINT8: puede introducir degradacion en tareas de precision numerica o generacion larga, aunque la prueba de 96 preguntas cortas no la detecte.
- Riesgo de alucinacion inherente a un modelo de 1,5B efectivos; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Historial de calidad inestable: una calibracion anterior producia solo 40 de 96 respuestas correctas; es necesario descargar la version posterior al 27 de diciembre de 2026.
- Licencia Apache 2.0: permite uso comercial, pero la model card indica que es un proyecto comunitario independiente, sin afiliacion ni respaldo de Qualcomm, y que Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se documentan capacidades de agente multi-paso, vision ni audio, ni evaluaciones multilingues mas alla de coreano e ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-QC
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano/tree/b2ad9e4ba2e3
- Repositorio del modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/raon-1-nano-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion (mencionado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados completos de verificacion: BENCHMARKS.md en el propio repositorio
- Pagina de KRAFTON AI: https://krafton.ai/en/
- Perfil de KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Articulo referenciado en las etiquetas: arXiv:2605.28207 (https://arxiv.org/abs/2605.28207)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
