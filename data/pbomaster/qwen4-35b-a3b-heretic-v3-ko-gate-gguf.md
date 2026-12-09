# pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF es una distribucion cuantizada en formato GGUF del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B del equipo Qwen. El autor, pbomaster, aplica la metodologia del proyecto Heretic (p-e-w/heretic) para reducir la tendencia del modelo a rechazar peticiones, y publica versiones cuantizadas con llama.cpp en Q4_K_M, Q5_K_M y Q8_0.

El modelo se presenta como una variante afinada sobre la base Qwen4 de tipo Mixture of Experts con 35B de parametros nominales y 3B activos por token, segun la nomenclatura del identificador. El repositorio incluye ademas un modulo de vision (mmproj) en BF16 de 861 MB convertido desde la torre visual del modelo original Qwen4, lo que permite inferencia multimodal en llama.cpp.

Es relevante ahora porque combina tres piezas practicas: cuantizacion lista para consumo en hardware de gama alta, soporte de vision mediante mmproj y compatibilidad declarada con el drafter DFlash 2 para decodificacion especulativa. La licencia declarada es Apache-2.0 y el unico idioma etiquetado es coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen4-35B-A3B, presumiblemente transformer MoE) |
| Parametros totales | 56.376.690.560 (dato del safetensors del modelo base) |
| Parametros activos | no disponible (el identificador indica A3B, es decir, 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (Q8_0 dividido en 2 fragmentos) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas mmproj BF16 para vision) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. El identificador Qwen4-35B-A3B sugiere una arquitectura Mixture of Experts con 35B de parametros nominales y aproximadamente 3B activos por token, pero esta informacion no se confirma en la documentacion proporcionada. El dato de parametros totales del safetensors (56,37 mil millones) no coincide con la cifra de 35B del nombre, lo que sugiere que el conteo incluye componentes adicionales o que la nomenclatura comercial no refleja el total real.

El entrenamiento especifico de esta variante consiste en la aplicacion de la metodologia Heretic sobre el modelo Qwen4-35B-A3B-KO-Gate para reducir el comportamiento de rechazo de respuestas. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion se realizo con llama.cpp. El repositorio incluye la torre visual del modelo original convertida a BF16 mmproj (861 MB, SHA-256 57e317b88382782fbea5bb52c006905ff8a3ba2d879b0b492a2e0c82f149c15e) y se declara compatibilidad con el drafter DFlash 2 de RadixArk para decodificacion especulativa, aunque este ultimo no se redistribuye por falta de licencia explicita.

## Capacidades

- Generacion de texto conversacional en coreano, con el comportamiento de rechazo reducido respecto al modelo base.
- Procesamiento de imagenes mediante el modulo mmproj BF16, que se carga con la opcion --mmproj en llama.cpp.
- Compatibilidad con decodificacion especulativa mediante el drafter DFlash 2 (integracion con -md, previa conversion del drafter por el usuario).
- Inferencia en runtime compatible con GGUF de Qwen4, principalmente llama.cpp.
- Soporte de cuantizaciones de distinto nivel (Q4_K_M, Q5_K_M, Q8_0) para ajustar el equilibrio entre calidad y memoria.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking ni audio.

## Casos de uso

- Asistente conversacional en coreano: el modelo esta etiquetado exclusivamente para coreano y ha sido ajustado para reducir rechazos, lo que lo hace adecuado para dialogos abiertos donde el modelo base tenderia a declinar peticiones.
- Analisis de imagenes con descripcion textual: cargando el mmproj BF16 junto al GGUF principal, se pueden procesar imagenes y generar descripciones o respuestas sobre su contenido en llama.cpp.
- Despliegue en estaciones de trabajo con GPU de gran memoria: la cuantizacion Q4_K_M reduce el peso del modelo y permite ejecutarlo en hardware de gama alta sin infraestructura de servidor dedicada.
- Prototipado e investigacion sobre alineacion: al derivar de una intervencion Heretic, sirve para estudiar el efecto de la reduccion de rechazos en la calidad y seguridad de las respuestas.
- Evaluacion de decodificacion especulativa: integrando el drafter DFlash 2 se puede medir la ganancia de throughput en llama.cpp frente a la decodificacion estandar.
- Pruebas de cuantizacion comparativa: al ofrecer tres niveles (Q4_K_M, Q5_K_M, Q8_0), permite comparar la degradacion de calidad frente al coste de memoria en un mismo pipeline.
- Uso en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 facilita la integracion en productos y flujos internos sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo con 56,37 mil millones de parametros en Q4_K_M ocupa del orden de 32-35 GB, en Q5_K_M del orden de 38-42 GB y en Q8_0 del orden de 60 GB; estas cifras son estimaciones a partir del conteo de parametros y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por el volumen de pesos, se requieren GPU profesionales o configuraciones multi-GPU (A100 80 GB, H100 80 GB) para las cuantizaciones altas; no se confirma compatibilidad con GPU de consumo.
- GPU de consumo: no disponible. Las cuantizaciones Q4_K_M y Q5_K_M podrian caber en tarjetas de 48 GB o en configuraciones multi-GPU de 24 GB, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (runtime principal declarado), con soporte de mmproj para vision y de drafter DFlash 2 para decodificacion especulativa. No se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF | 56,37 B (total safetensors) | no disponible | Apache-2.0 | GGUF | Variante Heretic en coreano con vision |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar del que deriva esta ficha |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | no disponible | Modelo original del equipo Qwen, sin la modificacion Heretic |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El unico idioma declarado es el coreano; el rendimiento en castellano u otros idiomas no esta documentado y puede ser deficiente.
- La reduccion de rechazos introducida por Heretic puede aumentar la probabilidad de generar contenido inapropiado o de responder a peticiones que el modelo original declinaria; conviene aplicar filtros y moderacion en produccion.
- No se documentan la longitud de contexto, el comportamiento en tool calling ni el rendimiento en tareas de codigo o matematicas.
- El repositorio ocupa 138 GB; conviene descargar solo la cuantizacion necesaria.
- El drafter DFlash 2 no se redistribuye por falta de licencia explicita en su repositorio de origen; su uso requiere descarga y conversion manuales y la licencia aplicable es incierta.
- La model card limita el uso a fines de investigacion y traslada al usuario toda la responsabilidad sobre el uso y la distribucion de las salidas, pese a la licencia Apache-2.0 declarada.
- Existe una discrepancia entre el nombre comercial (35B) y el conteo real de parametros del safetensors (56,37 B) que conviene tener en cuenta al planificar el hardware.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF
- Modelo base sin cuantizar: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modulo de vision (mmproj BF16): https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-Heretic-v3-KO-Gate-BF16.gguf
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto Heretic: https://github.com/p-e-w/heretic
