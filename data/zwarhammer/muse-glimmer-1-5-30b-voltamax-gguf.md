# zWarhammer/Muse-Glimmer-1.5-30B-VoltaMax-GGUF

## Resumen

Muse Glimmer 1.5 30B VoltaMax GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por Meta Superintelligence Labs. La cuantizacion ha sido realizada por el usuario zWarhammer mediante el pipeline VoltaMax, que parte de la conversion GGUF de Unsloth en BF16 y produce un build mixto Q6_K/Q8_0 cualificado sobre GPU NVIDIA Volta.

El paquete resuelve el despliegue de un modelo de 27.854.794.240 parametros (aproximadamente 27,9 mil millones, comercializado como 30B) en hardware con 32 GiB de VRAM, manteniendo las proyecciones de atencion, el embedding de tokens y la cabeza de salida en Q8_0 mientras el resto de pesos se almacena en Q6_K. Incluye ademas un borrador DFlash-2 para decodificacion especulativa y un proyector de vision cuantizado a Q8_0, lo que habilita tareas de image-text-to-text.

Su relevancia radica en que, segun las mediciones del autor, el build alcanza una ventana fisica de 262.144 tokens y velocidades de decodificacion nativa cercanas a 110 tok/s en una unica Tesla V100S 32 GiB (CUDA SM70), con una tasa de aceptacion de borrador del 23,23 % en cargas de codigo solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens fisicos; admision restringida a 261.888 tokens (prompt renderizado + salida solicitada); tope de salida de 4.096 tokens en el perfil de produccion |
| Tipos de cuantizacion | Q6_K mixto con Q8_0 en proyecciones de atencion, embedding de tokens y cabeza de salida; Q8_0 para el borrador DFlash-2 y el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun el Hub; el autor referencia tambien LICENSE y USAGE_POLICY.md del modelo original de Meta) |
| Formato de pesos | GGUF (fichero principal de 24.591.589.440 bytes; borrador DFlash-2 de 2.959.526.912 bytes; proyector mmproj de 2.055.298.080 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se indica si emplea mezcla de expertos, atencion lineal, capas hibridas o un transformer denso convencional. Lo que si se documenta es que el modelo es multimodal, con un proyector de vision independiente (mmproj) cuantizado a Q8_0, y que el pipeline de inferencia cualificado admite solicitudes con imagenes mediante dicho proyector.

El proceso de cuantizacion consistio en partir de la conversion GGUF en BF16 de Unsloth, cuantizar a Q6_K como base elevando a Q8_0 las proyecciones de atencion, el embedding de tokens y la cabeza de salida, y cualificar el resultado sobre NVIDIA Volta. No se realizo fine-tuning, no se anadieron adaptadores ni se incluyeron pesos experimentales o podas. El paquete incorpora un borrador DFlash-2 sin modificar que permite decodificacion especulativa en cargas solo texto, con anchura de borrado fija de 15 y estado K/V en FP16 para el modelo objetivo y el borrador. En solicitudes con contenido multimedia (incluidas las continuaciones con historial de imagenes) la decodificacion especulativa se desactiva.

## Capacidades

- Generacion de texto conversacional en una ventana de hasta 262.144 tokens fisicos.
- Razonamiento en modo controlado ("fixed-low reasoning" en el perfil de produccion cualificado).
- Generacion de codigo: el benchmark de desarrollo de codigo con prompt corto resuelve 13 de 14 problemas.
- Comprension imagen-texto: perfil de imagen fija con proyector de vision en GPU y limite de 512 tokens de imagen.
- Preguntas sobre capturas de pantalla: 5 de 5 respuestas correctas en el perfil cualificado.
- Llamadas a herramientas y agentes multi-paso: el Hub marca el modelo como conversacional y "endpoints_compatible", pero la informacion disponible no detalla soporte de function calling.
- Multilingue: no disponible.
- Decodificacion especulativa opcional con borrador DFlash-2 (solo en solicitudes sin multimedia).
- Restriccion documentada: no se ofrece soporte de video ni de finalizacion multimodal con ventana completa en este build.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 261.888 tokens admitidos de entrada mas salida, lo que permite cargar historiales extensos y documentos de soporte en una sola ventana sin recuperacion externa.
- Generacion de codigo en desarrollo: el resultado medido de 13/14 problemas resueltos y 5,05 soluciones por minuto en una V100S permite integrarlo en bucles de desarrollo asistido sobre hardware volcado relativamente accesible.
- Analisis de documentacion tecnica extensa: la ventana de 262.144 tokens facilita lectura completa de manuales, especificaciones y ficheros de configuracion de gran tamano, con un coste medido de 596,89 segundos hasta el primer contenido en una carga fria de 261.824 tokens.
- Revision de capturas y pantallas: el perfil de imagen fija (512 tokens de imagen, 2,74 segundos de mediana hasta la primera respuesta visible) encaja en tareas de verificacion visual de interfaces o lectura de errores en pantalla.
- Despliegue en infraestructura de una sola GPU: al caber en una Tesla V100S 32 GiB con cuantizacion mixta Q6_K/Q8_0, resulta idoneo para entornos con placas Volta de segunda mano en vez de aceleradores actuales de gama alta.
- Procesamiento por lotes de textos largos: el perfil de imagen fija registra 95,6 tok/s de decodificacion nativa media sobre 15 solicitudes y un lote/microlote de 128/128 con 512 tokens de imagen, lo que habilita cargas por lotes tanto de texto como de imagen.
- Experimentacion con decodificacion especulativa: el borrador DFlash-2 incluido permite evaluar aceleracion especulativa con un 23,23 % de aceptacion (4.008 de 17.250 tokens de borrador aceptados) en cargas de codigo solo texto.

## Benchmarks y rendimiento

Resultados publicados por el autor (mediciones historicas de referencia en una unica Tesla V100S 32 GiB, SM70, un slot, K/V en FP16):

| Carga de trabajo | Resultado |
|---|---|
| Benchmark de desarrollo de codigo con prompt corto (estandar) | 13/14 resueltos; 109,95 tok/s de decodificacion nativa agrupada; 5,05 soluciones/min |
| Capacidad de texto sintetico en frio | 261.824 tokens de entrada sin cache + 64 de salida; 596,89 s hasta el primer contenido generado; 598,02 s en total |
| Perfil de imagen fija, preguntas breves sobre capturas | 5/5 correctas; 2,74 s de mediana hasta la primera respuesta visible |
| Entorno de imagen fija, codigo solo texto | 95,6 tok/s de decodificacion nativa media en 15 solicitudes; 4.008/17.250 tokens de borrador aceptados (23,23 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 29,6 GB en el repo; el fichero objetivo mixto pesa 24.591.589.440 bytes, el borrador 2.959.526.912 bytes y el proyector 2.055.298.080 bytes. El perfil cualificado se ejecuto en una Tesla V100S de 32 GiB con K/V en FP16, un slot y estado de borrador, lo que indica que la suma de pesos, cache K/V y estado de borrador debe caber en 32 GiB.
- GPU recomendadas: el build se cualifico especificamente en NVIDIA Volta (Tesla V100S, CUDA SM70). No se documentan mediciones en A100, H100, RTX 4090 u otras generaciones.
- GPU de consumo: no disponible; no hay datos publicados sobre ejecucion en placas consumer, y el volumen de pesos (cerca de 25 GB solo para el modelo objetivo) hace inviable un despliegue completo en GPU con 24 GB de VRAM sin reducir la cuantizacion.
- Opciones de despliegue: cualquier backend con soporte de GGUF para Muse Glimmer 1.5; el borrador opcional exige soporte de DFlash-2 y la entrada de imagen exige la implementacion compatible del proyector. Las etiquetas del Hub incluyen "endpoints_compatible". No se mencionan nombres concretos de servidores (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput medidos: 109,95 tok/s (caption de codigo, solo texto), 95,6 tok/s (perfil de imagen fija, codigo solo texto), 2,74 s hasta primera respuesta visible en preguntas sobre capturas, 596,89 s hasta el primer contenido en una carga fria de 261.824 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B VoltaMax GGUF (este) | 27.854.794.240 | 262.144 fisicos (261.888 admitidos) | Apache 2.0 | GGUF Q6_K/Q8_0 | Cualificado en Tesla V100S 32 GiB; incluye borrador DFlash-2 y proyector de vision |
| Muse-Glimmer-1.5-30B (modelo base de meta-models) | no disponible | no disponible | Apache 2.0 segun el Hub | no disponible (BF16 citado por el autor) | Modelo original de Meta Superintelligence Labs; no es una distribucion de este autor |
| Conversion GGUF de Unsloth (origen del BF16 y del borrador/proyector) | mismo modelo base | no disponible | Apache 2.0 segun el Hub | GGUF | Aporta el BF16 de partida, los ficheros Q8_0 y los componentes DFlash-2 y mmproj sin modificar |

No se dispone de datos de otros modelos de la misma categoria para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Este build no es una publicacion de Meta ni cuenta con su aval; es una cuantizacion de terceros sobre el modelo de Meta Superintelligence Labs.
- Los benchmarks publicados son mediciones historicas de una unica Tesla V100S y no constituyen garantias independientes del hardware ni del rendimiento en otras GPUs.
- No hay soporte declarado de video ni de finalizacion multimodal con la ventana completa; el perfil de imagen fija limita la imagen a 512 tokens.
- La decodificacion especulativa se desactiva en solicitudes con contenido multimedia, incluidas continuaciones con historial de imagenes.
- La tasa de aceptacion del borrador es del 23,23 % en codigo solo texto, por lo que la ganancia especulativa es moderada en esa carga.
- La carga fria de ventana completa tarda 596,89 segundos hasta el primer contenido generado, lo que penaliza escenarios interactivos con prompts muy extensos.
- El tope de salida del perfil cualificado es de 4.096 tokens y la admision se limita a 261.888 tokens de prompt renderizado mas salida solicitada.
- No se detallan sesgos conocidos, idiomas soportados ni resultados de evaluaciones de alucinacion o seguridad en la informacion disponible.
- Licencia Apache 2.0 segun el Hub, pero el autor remite ademas a los terminos originales de Meta (LICENSE y USAGE_POLICY.md) del modelo base; conviene revisar ambas condiciones antes de uso comercial.
- Riesgo de alucinacion inherente a modelos generativos: no hay datos publicados de evaluacion de fidelidad en la informacion disponible.
- El borrador DFlash-2 y el proyector de vision se distribuyen sin modificar; cualquier cambio en la implementacion del backend puede afectar a su compatibilidad.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/zWarhammer/Muse-Glimmer-1.5-30B-VoltaMax-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- VoltaMax (pipeline de cuantizacion): https://github.com/schwaa/voltamax
- Documentacion interna referenciada: BENCHMARKS.md, QUANTIZATION.md, NOTICE, LICENSE, USAGE_POLICY.md y SHA256SUMS (dentro del repositorio del modelo)
