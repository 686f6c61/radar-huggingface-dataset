# Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16

## Resumen

Inkling-2-Mini-MTPLX-Bare-Speed-FP16 es un empaquetado cuantizado y adaptado del modelo Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario Youssofal para su uso con MTPLX, un motor de inferencia local orientado a Apple Silicon (macOS, chips M1 y M2). El modelo base es un modelo de pesos abiertos de tipo MoE pensado para programación, agentes e imágenes, con 26.400 millones de parámetros totales y 3.400 millones activos por token, y una ventana de contexto de hasta 1 millón de tokens según la model card del modelo base.

Este empaquetado concreto almacena todos los tensores de 16 bits (torre de visión y cabeza de borrador incluidas) como float16, porque los Mac con M1 y M2 carecen de bfloat16 nativo, y mantiene los códigos de 4 y 8 bits del paquete padre. Las capas de expertos 0 a 19 conservan los pesos oficiales NVFP4 y las capas 20 a 23 se recodifican de MXFP8 a NVFP4; las proyecciones de atención, la cabeza de salida y el embedding usan pesos de 4 bits en grupos de 64, con calibración offline de activaciones y una base de Hadamard con signo plegada offline en las proyecciones de atención relativa.

Su relevancia radica en que permite ejecutar un MoE de 26,4B con visión y decodificación especulativa (multi-token prediction) en Macs M1/M2 con 32 GB o más de memoria unificada, con un tamaño de descarga de 16,0 GB y un pico de memoria medido de 18,3 GiB sirviendo un prompt de 4.142 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión; empaquetado para MTPLX (MLX en Apple Silicon) |
| Parametros totales | 26.400 millones (26,4B), segun la model card del modelo base citada en el README |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | Hasta 1 millon de tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | NVFP4 (4 bits) en capas de expertos 0-19; NVFP4 recodificado desde MXFP8 en capas 20-23; 4 bits en grupos de 64 para proyecciones de atencion, cabeza de salida y embedding; tensores de 16 bits en float16; etiquetas del repo: 4-bit, 8-bit, fp16, nvfp4, modelopt |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria mtplx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 26,4B parámetros totales y 3,4B activos por token, según la model card del modelo base citada en el README. Incluye una torre de visión completa que permite leer capturas de pantalla, diagramas y fotografías, y una cabeza de borrador (draft head) que habilita decodificación especulativa mediante multi-token prediction (MTP): MTPLX redacta varios tokens por adelantado con la cabeza de borrador del propio modelo y los verifica en una sola pasada del modelo completo, de modo que la distribución de salida se mantiene.

Este empaquetado no modifica el entrenamiento del modelo base, sino su representación numérica: convierte a float16 todos los tensores de 16 bits (torre de visión y cabeza de borrador incluidas) para M1 y M2, mantiene NVFP4 en las capas de expertos 0-19, recodifica de MXFP8 a NVFP4 las capas 20-23 y aplica cuantización de 4 bits en grupos de 64 a las proyecciones de atención, la cabeza de salida y el embedding, con calibración offline de activaciones (redondeo consciente de activaciones) en las proyecciones de atención y la cabeza de salida, y una base de Hadamard con signo plegada offline en las proyecciones y tablas de atención relativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Generación y ejecución de código: el README reporta 6 de 6 pruebas de código ejecutables superadas (3 tareas, 2 semillas cada una, temperatura 1,0).
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión completa; lee capturas de pantalla, diagramas y fotos (en la medición citada, leyó el nombre y ambos recuentos de una captura de un test fallido).
- Llamada a herramientas (tool calling): en la medición citada, llamó a la herramienta solicitada con la ciudad indicada por el usuario.
- Decodificación especulativa mediante multi-token prediction con cabeza de borrador propia.
- Capacidades de agente y razonamiento multi-paso (el modelo base está orientado a agentes según el README).
- Capacidades multilingües: no disponibles como dato explícito.
- Modo de pensamiento: no disponible como dato explícito (las etiquetas del repo incluyen "thinking-machines", que hace referencia al autor del modelo base, no a un modo de pensamiento).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código en un flujo de trabajo con prompts de miles de tokens (se midió con un prompt de 4.142 tokens) y ejecutar pruebas de código, lo que lo hace adecuado para desarrollo offline en un MacBook Pro o Mac Studio con M1/M2 y 32 GB o más.
- Revisión de capturas de pantalla y diagramas: la torre de visión completa permite introducir capturas de errores, diagramas de arquitectura o fotos y obtener texto estructurado o diagnóstico; en la medición citada identificó el nombre y los recuentos de un test fallido a partir de una captura.
- Agentes con llamada a herramientas: el soporte de tool calling y de razonamiento multi-paso permite construir agentes que consulten APIs o ejecuten acciones; en la medición citada llamó a la herramienta pedida con el parámetro correcto.
- Procesamiento de documentos largos: con una ventana de hasta 1M tokens según la model card del modelo base, es adecuado para resumir o consultar repositorios, informes o bases de código extensas en local.
- Asistencia conversacional en local con privacidad: al ejecutarse íntegramente en Apple Silicon mediante MTPLX, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluación y prototipado de modelos MoE cuantizados: el empaquetado permite comparar el rendimiento de NVFP4 y 4 bits frente a los pesos oficiales (el README reporta 241 de 256 posiciones con el mismo token top y una divergencia KL media de 0,0292 tras un prompt de 4.142 tokens).
- Generación de código en pipelines de CI/CD locales: las pruebas ejecutables superadas (6 de 6) y la integración por línea de comandos (`mtplx start`) permiten usarlo en tareas de verificación de parches en máquinas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El README incluye mediciones propias de MTPLX 2.13 (22 de noviembre de 2026) realizadas en un MacBook Pro M5 Max con 128 GB, ejecutando la ruta de código de M1/M2 (mismos kernels y pesos float16):

| Prueba | Resultado |
|---|---|
| Mismo token top que los pesos oficiales, 256 posiciones tras un prompt de 4.142 tokens | 241 de 256 (94,1%), divergencia KL media 0,0292 |
| Pruebas de código ejecutables (3 tareas, 2 semillas, temperatura 1,0) | 6 de 6 superadas |
| Captura de pantalla de un test fallido | Leyó el nombre del test y ambos recuentos |
| Turno de llamada a herramienta | Llamó a la herramienta pedida con la ciudad indicada |
| Pico de memoria sirviendo un prompt de 4.142 tokens | 18,3 GiB |

Velocidad de decodificación (tokens por segundo) medida el 23 de noviembre de 2026 en un MacBook Pro M5 Max con 128 GB, con los mismos pesos oficiales (20,2 GB):

| Prueba | MTPLX 2.13.2 | mlx-serve 26.11.4 pre-release | oMLX 0.8.3 |
|---|---:|---:|---:|
| Prompt de código, 4.142 tokens: primera petición tras carga | 96,2 | 79,0 | 62,9 |
| Prompt de código, 4.142 tokens: petición repetida | 90,5 | 73,9 | 57,6 |
| Prompt corto, 558 tokens | 75,0 | 72,3 | 56,8 |
| Respuesta larga, 1.500 tokens | 78,1 | 70,1 | 53,0 |
| Media de las cuatro pruebas | 85,0 | 73,8 | 57,6 |

Cada motor con su propio paquete rápido (MTPLX Optimized Speed 17,2 GB; mlx-serve 8-bit 18,7 GB; oMLX oQ4e 16,9 GB):

| Prueba | MTPLX 2.13.2 | mlx-serve 26.11.4 pre-release | oMLX 0.8.3 |
|---|---:|---:|---:|
| Prompt de código, 4.142 tokens: primera petición tras carga | 97,7 | 83,2 | 66,3 |
| Prompt de código, 4.142 tokens: petición repetida | 101,2 | 85,6 | 74,9 |
| Prompt corto, 558 tokens | 95,0 | 90,5 | 69,8 |
| Respuesta larga, 1.500 tokens | 94,6 | 83,5 | 64,7 |
| Media de las cuatro pruebas | 97,1 | 85,7 | 68,9 |

Tiempo hasta el primer token con los pesos oficiales: 1,53 s en mlx-serve, 1,78 s en MTPLX y 2,54 s en oMLX para un prompt nuevo de 4.142 tokens; en petición repetida, 0,19 s, 0,81 s y 0,21 s respectivamente. Las cifras del 22 de noviembre de 2026 se registraron sobre los pesos iniciales del paquete, antes de la actualización de calibración de activaciones y de la base de Hadamard plegada.

## Requisitos de hardware

- Memoria: MTPLX ofrece este paquete en Macs M1 y M2 con 32 GB o más de memoria unificada, desde MacBook Pro hasta Mac Studio. La descarga es de 16,0 GB y el pico de memoria medido sirviendo un prompt de 4.142 tokens es de 18,3 GiB.
- GPU recomendadas: Apple Silicon M1 y M2 (paquete FP16); los Mac más recientes usan el paquete padre (Inkling 2 Mini Bare Speed). No se dispone de requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon con 32 GB o más; no hay datos para GPUs de consumo de NVIDIA o AMD.
- Opciones de despliegue: MTPLX (aplicación y línea de comandos `mtplx start`), librería mtplx sobre MLX. El README compara con mlx-serve y oMLX como motores alternativos en Mac.
- Latencia y throughput: en un M5 Max con 128 GB, media de 85,0 tok/s con pesos oficiales y 97,1 tok/s con el paquete rápido de MTPLX; tiempo hasta el primer token de 1,78 s para un prompt nuevo de 4.142 tokens y 0,81 s en petición repetida. No se ha medido la velocidad en un M1 o M2 real.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada. La única comparación disponible es entre motores de inferencia ejecutando el mismo modelo (MTPLX, mlx-serve y oMLX), recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El README indica que este paquete no se ha ejecutado todavía en un M1 o M2 real; las mediciones se hicieron en un M5 Max siguiendo la ruta de código de M1/M2, por lo que la velocidad en M1/M2 no está verificada.
- Las cifras de rendimiento del 22 de noviembre de 2026 corresponden a los pesos iniciales del paquete, anteriores a la calibración de activaciones y a la base de Hadamard plegada.
- La cuantización introduce divergencia respecto a los pesos oficiales: 241 de 256 posiciones con el mismo token top y divergencia KL media de 0,0292 en la medición citada.
- El recuento de parámetros del repositorio aparece marcado como no verificado; el dato de 26,4B totales y 3,4B activos procede de la model card del modelo base citada en el README.
- No hay datos sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia; el modelo base es de Thinking Machines Lab y el empaquetado es de un tercero (Youssofal), lo que conviene tener en cuenta para soporte y trazabilidad.
- El paquete está restringido a Macs con Apple Silicon (M1/M2) y a la librería mtplx; no es directamente utilizable en otros entornos de inferencia sin conversión.
- El contexto de 1M tokens procede de la model card del modelo base; no se ha verificado en este empaquetado, y el pico de memoria medido corresponde a un prompt de 4.142 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
- Paquete padre (Inkling 2 Mini Bare Speed): https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MTPLX: https://mtplx.com
- Página del modelo en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Comparativa de motores: https://mtplx.com/compare/mlx-serve-vs-omlx-vs-mtplx/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
