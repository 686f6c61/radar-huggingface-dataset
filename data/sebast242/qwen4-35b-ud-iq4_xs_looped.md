# sebast242/Qwen4-35b-ud-iq4_xs_Looped

## Resumen

Qwen4-35b-ud-iq4_xs_Looped es un paquete de inferencia local publicado por el usuario sebast242 que combina los pesos cuantizados UD-IQ4_XS del modelo Qwen/Qwen4-35B-A3B (cuantización de Unsloth en formato GGUF) con un adaptador denominado Strata Loop. No se trata de un modelo entrenado desde cero, sino de una distribución orientada a ejecutar el modelo base Qwen4-35B-A3B, de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, en GPUs de consumo bajo Windows mediante motores CUDA propietarios de Strata.

Su rasgo diferencial es el adaptador Strata Loop, que aplica tres pasadas recurrentes sobre el modelo cuando el razonamiento está habilitado (y una sola pasada cuando se desactiva), con el objetivo de mejorar la calidad de las respuestas de razonamiento a cambio de mayor coste computacional. El paquete se distribuye como un kit para Windows con instalador, perfiles de servidor local y cliente ShaetherLm, y expone una API compatible con OpenAI en `http://127.0.0.1:8185/v1`.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con contexto configurado de hasta 133K tokens en una GPU de 16 GB de VRAM (RTX 5070 Ti) manteniendo velocidades del orden de 60 tokens por segundo, aunque se trata de una observación del mantenedor y no de un benchmark estandarizado. La licencia del repositorio es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); modelo base Qwen4-35B-A3B con adaptador Strata Loop de pasadas recurrentes |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | 133K configurados por el mantenedor; 121.856 tokens (119K) en el perfil inicial del kit v1.0 |
| Tipos de cuantizacion | UD-IQ4_XS (Unsloth Dynamic IQ4_XS, formato GGUF); el kit corresponde a este único esquema |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 32,0 GB / 29,8 GiB) más adaptador en safetensors (`Qwen4-35B-A3B-Loop.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Sobre esos pesos, la distribución añade el adaptador Strata Loop, una técnica de razonamiento recurrente que ejecuta tres pasadas del modelo cuando el razonamiento está activado y una sola pasada cuando se desactiva. El adaptador se distribuye como fichero `Qwen4-35B-A3B-Loop.safetensors` procedente de la organización strata-engine.

Los pesos cuantizados provienen de Unsloth (revisión fijada `85a51187d937d87d799be9a10fa30732ee31432c`), en el esquema dinámico UD-IQ4_XS, que asigna mayor precisión a las capas más sensibles. La inferencia no se realiza con llama.cpp estándar, sino con un motor CUDA propio de Strata (q4-lite CUDA 13, versión 0.1.74), acompañado de Strata Terminal 0.2.28 y Control 0.1.75.0 en el kit v1.0. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ni sobre innovaciones del modelo base como decodificación especulativa o attention lineal.

## Capacidades

- Generacion de texto: pipeline declarado `text-generation` en Hugging Face.
- Razonamiento multi-paso: el adaptador Loop ejecuta hasta tres pasadas recurrentes con razonamiento activado, con presupuestos de respuesta y de pensamiento configurables mediante `START-OPTIONS.cmd`.
- Modo estándar: con razonamiento desactivado, el kit realiza una única pasada, reduciendo el coste computacional.
- Servidor local compatible con OpenAI: expone `http://127.0.0.1:8185/v1` con el identificador de modelo `qwen4-35b-a3b-ud-iq4_xs`, utilizable por clientes compatibles además de ShaetherLm.
- Contexto largo: ventana configurable hasta 133K tokens, con perfil inicial de 119K.
- Ejecución local en Windows: instalador que descarga, verifica tamaños y hashes SHA-256 de GGUF, adaptador y runtime, y genera el perfil `qwen4-iq4-xs-loop.json`.
- Soporte multilingüe, tool calling, function calling, agentes, visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento local con contexto largo: ejecutar análisis o resúmenes de documentos extensos (hasta 133K tokens configurados) en un equipo con RTX 5070 Ti de 16 GB, usando el modo Loop de tres pasadas para tareas que requieren más profundidad de razonamiento.
- Sustitución de APIs en cuadernos de trabajo: el servidor local compatible con OpenAI en `http://127.0.0.1:8185/v1` permite apuntar clientes existentes (ShaetherLm u otros) sin cambiar el código de integración, manteniendo los datos en local.
- Evaluación de técnicas recurrentes de razonamiento: investigadores que comparan una pasada frente a dos o tres pasadas del adaptador Loop sobre el mismo modelo MoE pueden ajustar el número de pasadas desde `START-OPTIONS.cmd` y medir calidad y latencia.
- Prototipado de asistentes conversacionales sin cuota de API: con el cliente ShaetherLm y el kit Windows se obtiene un chat local completo, útil para validar prompts y flujos antes de pasar a producción.
- Ajuste de presupuestos de memoria y contexto: los parámetros de reservas de memoria, presupuesto de pensamiento y ventana de contexto del kit permiten buscar el punto de equilibrio entre contexto, calidad y velocidad en hardware de 16 GB.
- Pruebas de despliegue reproducible: el instalador verifica SHA-256 de cada componente descargado y fija revisiones concretas (GGUF, adaptador, motor CUDA), lo que facilita reproducir una configuración idéntica en varias máquinas Windows con CUDA 13.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es una observación del mantenedor: aproximadamente 60 tokens por segundo en una ejecución de tres pasadas sobre una RTX 5070 Ti de 16 GB con 32 GB de RAM, contexto de 133K y SSD. El propio autor advierte de que se trata de una observación local no estandarizada y que el tiempo total de respuesta depende del arranque, el procesamiento del prompt, la reutilización de caché y el hardware.

## Requisitos de hardware

- VRAM estimada: los pesos completos en UD-IQ4_XS suman 32,0 GB (29,8 GiB) en disco; con MoE de aproximadamente 3.000 millones de parámetros activos, la configuración de referencia funciona en 16 GB de VRAM (RTX 5070 Ti) con 32 GB de RAM de sistema y caché de contexto en memoria.
- GPU recomendadas: RTX 5070 Ti de 16 GB es la configuración reportada por el mantenedor; el kit exige GPU NVIDIA con driver compatible con CUDA 13, sin que se publiquen otros modelos validados.
- GPU de consumo: sí cabe en GPU de consumo, concretamente en la clase de 16 GB usada por el mantenedor; no hay datos para tarjetas de menos VRAM.
- Almacenamiento: alrededor de 60 GB libres en SSD para una instalación nueva (shards de 32,0 GB más motor, adaptador y ficheros preparados).
- Sistema operativo: Windows de 64 bits; no se documenta soporte para Linux ni macOS.
- Despliegue: no es compatible con llama.cpp u Ollama estándar en este kit; se ejecuta con el motor CUDA de Strata (q4-lite CUDA 13 engine 0.1.74) y expone API compatible con OpenAI; clientes: ShaetherLm 1.6.3 o cualquier cliente compatible.
- Latencia y throughput: alrededor de 60 tokens por segundo en tres pasadas según el mantenedor, sin datos independientes de latencia de primer token o de procesamiento de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sebast242/Qwen4-35b-ud-iq4_xs_Looped | 35B MoE (~3B activos) | 133K configurados (119K en el kit v1.0) | Hasta tres pasadas con adaptador Strata Loop | Apache 2.0 | Kit Windows en GitHub, pesos en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B MoE (~3B activos) | No disponible | Una pasada (sin adaptador) | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B MoE (~3B activos) | No disponible | Cuantización sin adaptador | Apache 2.0 | Hugging Face |
| sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA | 35B MoE, variante abliterated | No disponible | Loop con variante SC117 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Exposición muy baja: 0 descargas y 2 likes en el momento de la consulta; es un empaquetado comunitario sin validación externa exhaustiva.
- El rendimiento reportado (60 tokens por segundo) es una observación del mantenedor no estandarizada y no un benchmark reproducible.
- La ventana de 133K depende de la reserva de memoria configurada; el perfil inicial del kit es de 119K y el contexto efectivo puede degradarse si se reduce la memoria reservada.
- Dependencia fuerte de un stack propietario: motor CUDA de Strata, Strata Terminal, Control y el cliente ShaetherLm; no hay ruta documentada para llama.cpp, vLLM ni Ollama.
- Requisitos de sistema estrictos: Windows 64 bits, GPU NVIDIA con CUDA 13 y SSD con unos 60 GB libres; no hay soporte documentado en Linux o macOS.
- El adaptador Loop multiplica el coste por pasada (hasta tres), por lo que la latencia real puede ser sensiblemente mayor que la de una ejecución estándar, especialmente con prompts largos.
- Riesgo de alucinación inherente a modelos de lenguaje y agravado por la cuantización IQ4_XS; no se han publicado evaluaciones de fidelidad para esta combinación de pesos y adaptador.
- Idiomas soportados no declarados: no hay garantía documentada de calidad multilingüe en esta distribución.
- Licencia Apache 2.0 en el repositorio, pero los componentes del ecosistema Strata y el kit se distribuyen con sus propios términos; conviene revisarlos antes de un uso comercial.
- El instalador descarga archivos de terceros y verifica SHA-256; se recomienda comprobar los hashes publicados antes de ejecutar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/sebast242/Qwen4-35b-ud-iq4_xs_Looped)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Pesos cuantizados Unsloth UD-IQ4_XS](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ4_XS)
- [Adaptador Strata Loop (safetensors)](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/blob/e41f3637798568c4e0f7844bf14c217bbbe0f69e/Qwen4-35B-A3B-Loop.safetensors)
- [Kit Windows v1.0 (GitHub Releases)](https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.3)
- [SHA-256 del kit](https://github.com/sebast242-creator/ShaetherLm/releases/download/1.6.3/ShaetherLm_Strata_Qwen4_35B_IQ4_XS_Loop_Windows_Kit_v1.0.zip.sha256)
- [ShaetherLm (Hugging Face Spaces)](https://huggingface.co/spaces/sebast242/ShaetherLm)
- [Strata release v0.2.26 (motor CUDA 0.1.74)](https://github.com/Niko1221/Strata/releases/tag/v0.2.26)
- [Strata release v0.2.28 (Terminal 0.2.28 y Control 0.1.75.0)](https://github.com/Niko1221/Strata/releases/tag/v0.2.28)
- [Variante SC117 Abliterated Loop](https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA)
