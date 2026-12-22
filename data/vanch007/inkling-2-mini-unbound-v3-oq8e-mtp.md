# vanch007/Inkling-2-Mini-Unbound-v3-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3-oQ8e-mtp es una cuantizacion en formato MLX del modelo multimodal Inkling-2-Mini-Unbound v3, publicado por el usuario vanch007. El modelo base, desarrollado por thinkingmachines, es un transformer de tipo Mixture of Experts con 26,4B de parametros totales y 3,4B activos, articulados mediante un bucle intermedio de tres pasadas (3-pass middle loop). La variante Unbound v3 anade un componente RL denominado Prime sobre una ablacion direccional para reducir el sobre-razonamiento y los bucles de razonamiento en tareas de programacion y depuracion, manteniendo las capacidades de vision multimodal y tool calling.

Esta cuantizacion concreta aplica cuantizacion de precision mixta oQ (oMLX v0.8.4) con calibracion imatrix oQe sobre 128 muestras de 512 tokens del dataset oqe_code_multilingual. El resultado mantiene los expertos enrutados de las capas 0 a 19 en su formato NVFP4 original y las capas 20 a 23 en MXFP8, mientras que las proyecciones de atencion, embeddings y la cabeza de vocabulario pasan a 8 bits afines. El checkpoint incluye el modelo de lenguaje, el codificador de vision y un borrador DSpark para decodificacion especulativa (MTP) en `mtp.safetensors`, con un promedio efectivo de 5,619 bits por peso (5,741 incluyendo el borrador).

Es relevante porque ofrece una via de ejecucion local en Apple Silicon (MLX) de un modelo MoE multimodal de 26B con tool calling y vision, empaquetado en 18,8 GB de repositorio, lo que lo hace viable en equipos con 32-64 GB de memoria unificada. La licencia Apache 2.0 y la ausencia de filtros de seguridad adicionales (modelo abliterated/uncensored) lo orientan a entornos de investigacion y desarrollo controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts con bucle intermedio de 3 pasadas (inkling2_loop), multimodal (vision + texto) |
| Parametros totales | 26,4B (26,707B logicos en el checkpoint cuantizado; 27,024B incluyendo vision y borrador) |
| Parametros activos | 3,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: NVFP4 (grupo 16), MXFP8 (grupo 32), affine 8-bit (grupo 64), BF16 y FP32; promedio 5,619 bits/peso (5,741 con borrador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (incluye `mtp.safetensors` con borrador DSpark) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts con 26,4B de parametros totales y 3,4B activos, organizado con un bucle intermedio de tres pasadas (`inkling2_loop`). Incluye un codificador de vision (0,318B de parametros) que habilita el pipeline image-text-to-text, y un borrador DSpark (0,318B) para decodificacion especulativa mediante prediccion multi-token (MTP). La variante Unbound v3 incorpora un componente RL entrenado (Prime) sobre una ablacion direccional, orientado a mitigar el sobre-razonamiento y los bucles de razonamiento en tareas de codigo y depuracion, preservando vision y tool calling.

La cuantizacion oQ8e conserva sin re-cuantizacion los expertos enrutados de las capas 0-19 en NVFP4 y las capas 20-23 en MXFP8, y cuantiza a 8 bits afines las proyecciones de atencion, embeddings y cabeza de vocabulario mediante calibracion imatrix oQe (128 muestras x 512 tokens sobre `oqe_code_multilingual`). El codificador de vision y el borrador DSpark permanecen en BF16, y el router y los controladores del bucle en FP32. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de esfuerzo de razonamiento configurable (`reasoning_effort` con valores como low, medium, high).
- Generacion y depuracion de codigo, con enfasis en tareas de debugging (el autor reporta la resolucion de un caso de 3 bugs en Python sobre `TTLCache`).
- Vision multimodal: descripcion de imagenes y comprension image-text-to-text mediante el pipeline `/v1/responses`.
- Tool calling / function calling con salida en JSON valido.
- Soporte de agentes y razonamiento multi-paso.
- Decodificacion especulativa mediante borrador DSpark (MTP) para acelerar la inferencia.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modelo abliterated/uncensored: sin filtros de rechazo adicionales.

## Casos de uso

- Depuracion de codigo en local: el modelo puede analizar trazas y codigo fuente para localizar y corregir bugs en scripts Python, aprovechando el modo `reasoning_effort=high`; el autor verifico la resolucion de un caso de 3 bugs en 22 s y 807 tokens.
- Asistentes de programacion integrados en IDE: con tool calling y salida JSON valida, puede invocarse desde extensiones que necesiten generar parches, consultar APIs o ejecutar funciones, con latencias del orden de 1,6 s y 65 tok/s en M3 Max.
- Automatizacion de agentes multi-paso: su soporte de razonamiento multi-paso y function calling permite encadenar llamadas a herramientas en flujos de trabajo automatizados (por ejemplo, consulta de documentacion, edicion de ficheros y validacion).
- Analisis de imagenes en local: el codificador de vision permite describir capturas, diagramas o interfaces en equipos Apple Silicon sin enviar datos a la nube (verificado con una PNG de 1200x760 en ~6 s).
- Prototipado de investigacion sobre modelos abliterated: al carecer de filtros de rechazo, es adecuado para estudios controlados de comportamiento, sesgos o tecnicas de alineacion en entornos aislados.
- Evaluacion de cuantizacion de precision mixta: sirve como referencia practica para comparar el impacto de NVFP4/MXFP8/8-bit en calidad y velocidad frente al modelo base en BF16.
- Inferencia en Apple Silicon con memoria unificada limitada: al ocupar 18,8 GB en disco, permite ejecutar un MoE de 26B en equipos de 32-64 GB que no podrian cargar la version BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye verificaciones locales en Apple M3 Max de 128 GB con oMLX 0.8.4 + Splash 1.7.3 + DFlash 2:

| Prueba | Resultado |
|---|---|
| Depuracion de 3 bugs en Python (`TTLCache`), `reasoning_effort=high`, `max_tokens=2048` | 22 s, 807 tokens (554 de razonamiento), resuelto con `finish_reason=stop` |
| Function tool calling, `reasoning_effort=medium` | ~1,6 s, 75 tokens (28 de razonamiento), 65,2 tok/s, argumentos JSON validos |
| Vision multimodal (PNG 1200x760 via `/v1/responses`) | ~6 s, 132 tokens (103 de razonamiento), descripcion de escena precisa |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 18,8 GB en disco (18,062 GiB de tensores); se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon para cargar el modelo completo con margen para KV cache.
- GPU recomendadas: Apple Silicon con MLX (verificado en Apple M3 Max de 128 GB). No se indica soporte para GPU NVIDIA/AMD en la informacion disponible.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta (M2/M3 Max o Ultra con 32 GB o mas). No se documenta ejecucion en RTX 4090 u otras GPU consumer por requerir MLX.
- Opciones de despliegue: oMLX 0.8.4+ (MLX nativo) o Splash 1.7.3 junto con `incoai/Inkling-2-Mini-DFlash2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~65,2 tok/s en tool calling con M3 Max; ~22 s para 807 tokens en razonamiento de alta intensidad; ~6 s para inferencia de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-oQ8e-mtp (este) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | MLX, 18,8 GB | Cuantizacion mixta oQ, vision, MTP, abliterated |
| nokeepai/Inkling-2-Mini-Unbound | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | no disponible | Modelo base sin cuantizar; variante Unbound v3 |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | no disponible | Modelo original con filtros de seguridad |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo upstream Unbound v3 tiene los rechazos eliminados (abliterated/uncensored) y no incorpora filtros de seguridad adicionales; no es adecuado para despliegues publicos sin moderacion propia.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada en la informacion disponible; no se recomienda asumir ventanas largas sin verificacion.
- Los idiomas soportados no estan documentados.
- Requiere oMLX 0.8.4+ o Splash 1.7.3 + DFlash 2; no es compatible con stacks de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).
- Disenado para Apple Silicon (MLX); no hay soporte documentado para GPU NVIDIA/AMD.
- El recuento de parametros no esta verificado por Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.
- El modo de razonamiento puede consumir muchos tokens (554 de 807 en la prueba de depuracion), lo que afecta a coste y latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3-oQ8e-mtp
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio oMLX (herramienta de cuantizacion oQ): https://github.com/jundot/omlx
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X (Twitter): https://x.com/vanchYe
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
