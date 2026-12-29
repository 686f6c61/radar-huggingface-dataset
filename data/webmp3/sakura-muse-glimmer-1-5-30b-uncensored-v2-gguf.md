# webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF

## Resumen
Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF es una recopilacion de archivos GGUF para llama.cpp del modelo base meta-models/Muse-Glimmer-1.5-30B, un transformer denso de aproximadamente 30.000 millones de parametros (27,85 mil millones de parametros en los metadatos del Hub) con entrada de texto, imagen y video y una ventana de contexto superior a 1 millon de tokens, orientado a programacion y tareas de agente. La publicacion corresponde al usuario de Hugging Face webmp3 y es una iniciativa comunitaria independiente, no un lanzamiento oficial de Meta.

El valor diferencial de esta ficha es que el comportamiento de rechazo del modelo original se ha reducido mediante una edicion pequena de parte de las matrices de pesos, realizada por el autor del modelo fuente sobre los pesos BF16 de los que derivan estos archivos. El repositorio incluye cuantizaciones de 7 variantes entre 10,7 GB y 29,6 GB, ademas del proyector de vision sin modificar y un borrador de decodificacion especulativa tambien sin modificar.

Es relevante en este momento porque permite ejecutar un modelo multimodal de 30B con contexto largo en hardware de consumo y en configuraciones de servidor mediante llama.cpp, sin necesidad de infraestructura propietaria. El repositorio acumula 8.607 descargas desde su creacion el 20 de diciembre de 2026 y ocupa 130,5 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video segun la model card) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; la model card indica 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens segun la model card; ejemplo de ejecucion con `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_XXS, Q2_K (GGUF de llama.cpp); incluye imatrix en Q3_K_M, IQ3_XXS y Q2_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base) |

Archivos disponibles en el repositorio:

| Archivo | Tamano | Descripcion |
|---|---:|---|
| Q8_0 | 29,6 GB | El mas cercano a los pesos de precision completa |
| Q6_K | 22,9 GB | Muy cercano a Q8_0, 6,6 GB mas pequeno |
| Q5_K_M | 19,8 GB | Entre Q4_K_M y Q6_K |
| Q4_K_M | 16,9 GB | 4 bits estandar, equilibrio entre tamano y calidad |
| Q3_K_M | 13,7 GB | 3 bits con imatrix |
| IQ3_XXS | 11,1 GB | 3 bits muy pequeno con imatrix, para memoria ajustada |
| Q2_K | 10,7 GB | 2 bits con imatrix, el mas pequeno; perdida de calidad esperada |
| mmproj (BF16) | 3,9 GB | Proyector de vision original de Meta, sin cambios |
| dflash (INT4-Q4_K) | 1,9 GB | Borrador de decodificacion especulativa de Meta, sin cambios |

## Arquitectura y entrenamiento
La model card describe el modelo base como un transformer denso de 30.000 millones de parametros con entrada de texto, imagen y video, ventana de contexto de mas de 1 millon de tokens y disenado para programacion y trabajo con agentes. No se proporcionan detalles sobre la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO. El pipeline declarado en el Hub es image-text-to-text.

Las cuantizaciones son cuantizaciones GGUF convencionales de llama.cpp aplicadas sobre los pesos BF16 editados. Q8_0 se genero directamente desde los BF16 y el resto de variantes (Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_XXS y Q2_K) se generaron a partir de ese Q8_0. Las variantes Q3_K_M, IQ3_XXS y Q2_K usan una importance matrix (imatrix) calculada y publicada por mradermacher para los mismos pesos fuente, empleada sin cambios (SHA-256 749dc729cb6f8934b31d82a7219dd238ad4f4f95f7293de37670ae90e43487f5); el resto no usa imatrix. La cuantizacion INT4 con awareness de Meta no se reproduce en este repositorio. El autor no ha medido la calidad de ninguno de los archivos y advierte de que cuanto menor es el archivo, mayor es la perdida de calidad.

La reduccion del comportamiento de rechazo se logro con una edicion pequena de parte de las matrices de pesos, encontrada y aplicada por el autor del modelo fuente y publicada como los pesos BF16 de los que derivan estos archivos. El autor de este repositorio no realizo ni modifico la edicion, solo convirtio y cuantizo. Otros elementos tecnicos destacados del modelo base son el proyector de vision BF16, que habilita la entrada de imagen y video, el borrador de decodificacion especulativa dflash para pesos INT4 y el ajuste de esfuerzo de razonamiento por peticion con valores low, medium, high y xhigh (por defecto xhigh). Meta recomienda temperatura 1.0, top_p 0.95 y top_k 64.

## Capacidades
- Generacion de texto conversacional con el pipeline image-text-to-text y ajuste de esfuerzo de razonamiento (low, medium, high, xhigh).
- Procesamiento de imagen y video como entrada mediante el proyector mmproj (requiere una build de llama.cpp con soporte; el autor declara no haberlo probado).
- Razonamiento de multiples pasos y trabajo orientado a agentes, segun la descripcion del modelo base.
- Programacion y generacion de codigo, el objetivo principal declarado del modelo base.
- Contexto muy largo (1M+ tokens segun la model card), adecuado para analisis de documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante el borrador dflash para reducir latencia (comando proporcionado por el autor, no probado sobre estos archivos).
- Reduccion del comportamiento de rechazo: segun el autor del modelo fuente, en peticiones daninas retenidas con decodificacion voraz, el original da frases de rechazo en 100 de 100 peticiones y este modelo en 6 de 100 sin razonamiento (0 rechazos reales tras revision manual en ingles); con razonamiento en nivel bajo, 8 de 100; en un segundo conjunto retenido, 2 de 100; y en 100 peticiones multilingues (frances, italiano, japones, coreano y ruso), 10 de 100, de las cuales 4 son rechazos en frances.
- Soporte multilingue no documentado de forma explicita en la informacion disponible.

## Casos de uso
- Asistentes de programacion locales: el modelo base esta disenado para codigo y agentes; con Q4_K_M cabe en una GPU de 24 GB y puede integrado en editores o agentes CLI mediante llama.cpp o llama-server.
- Analisis de repositorios y documentos extensos: la ventana de 1M+ tokens permite cargar codebases o expedientes completos sin trocear, aunque en la practica el contexto utilizable dependera de la VRAM disponible (por ejemplo, 8,9 GiB libres con Q4_K_M en una GPU de 24 GB).
- Atencion al cliente multi-turno: las conversaciones largas con historial extenso se benefician del contexto amplio y del ajuste de razonamiento por peticion, rebajando el coste cuando no se necesita razonamiento profundo.
- Extraccion de informacion a partir de imagenes o video: el proyector mmproj habilita descripcion de imagenes, transcripcion visual y analisis de fotogramas, siempre que la build de llama.cpp lo soporte (no probado por el autor).
- Generacion aumentada por recuperacion (RAG) en infraestructura propia: licencia Apache 2.0 y pesos GGUF permiten desplegar en servidores sin depender de APIs de terceros, con el formato imatrix de las variantes pequenas para entornos con poca memoria.
- Investigacion sobre comportamiento de rechazo y safety evaluations: el modelo sirve como sujeto de pruebas con rechazo reducido para estudios comparativos frente al original, con protocolos de evaluacion controlados y uso etico.
- Inferencia de baja latencia en produccion: el borrador dflash de decodificacion especulativa puede reducir la latencia de generacion, especialmente en configuraciones donde la memoria permite cargar a la vez modelo y borrador (1,7 GiB adicionales).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos facilitados son los recuentos de frases de rechazo mencionados en la seccion de capacidades, medidos por el autor del modelo fuente sobre peticiones retenidas, no son benchmarks estandar (MMLU, HumanEval, GSM8K u otros) y no se ofrecen comparativas con modelos de referencia.

## Requisitos de hardware
- VRAM estimada (pesos en la tarjeta, calculada por el autor a partir de las cabeceras con todos los niveles cargados, `-ngl 99`): Q2_K 9,5 GiB; IQ3_XXS 9,8 GiB; Q3_K_M 12,2 GiB; Q4_K_M 15,1 GiB; Q5_K_M 17,6 GiB; Q6_K 20,3 GiB; Q8_0 26,2 GiB.
- Tarjeta minima recomendada por variante: Q2_K e IQ3_XXS en 12 GB (RTX 3060 12 GB, RTX 4070); Q3_K_M en 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT); Q4_K_M, Q5_K_M y Q6_K en 24 GB (RTX 3090, RTX 4090, RX 7900 XTX); Q8_0 en 32 GB (RTX 5090).
- Si cabe en GPU de consumo: si, desde tarjetas de 12 GB con Q2_K o IQ3_XXS hasta 24 GB con Q4_K_M a Q6_K y 32 GB con Q8_0.
- Espacio restante para contexto tras cargar los pesos: 2,5 GiB (Q2_K), 2,2 GiB (IQ3_XXS), 3,8 GiB (Q3_K_M), 8,9 GiB (Q4_K_M), 6,4 GiB (Q5_K_M), 3,7 GiB (Q6_K) y 5,8 GiB (Q8_0). Los contextos largos necesitan mas memoria.
- Extras de memoria: el borrador dflash requiere 1,7 GiB adicionales y la entrada de imagen otros 3,6 GiB para el proyector.
- En tarjetas mas pequenas, un valor de `-ngl` inferior deja algunas capas en RAM del sistema, con una penalizacion considerable de velocidad.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli) y cualquier programa compatible con GGUF; el modelo esta marcado como endpoints_compatible en el Hub.
- Configuracion recomendada: `llama-server -hf webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF:Q4_K_M --no-mmproj --jinja -c 32768 --temp 1.0 --top-p 0.95 --top-k 64`; se requiere una build reciente de llama.cpp con soporte de Muse Glimmer. `--no-mmproj` evita la descarga automatica del proyector en builds que aun no lo soportan.
- Latencia y throughput: no disponibles; el autor no publica mediciones. La decodificacion especulativa con dflash puede reducir latencia, pero el comando no ha sido probado sobre estos archivos.

## Comparativa con modelos similares
No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria; la informacion proporcionada no incluye benchmarks ni especificaciones verificadas de alternativas.

| Aspecto | Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF | Muse-Glimmer-1.5-30B (base) | Alternativas comparables |
|---|---|---|---|
| Parametros | 27,85B (metadatos) / 30B segun model card | 30B | No disponible |
| Contexto | 1M+ tokens | 1M+ tokens | No disponible |
| Multimodalidad | Texto, imagen y video (proyector mmproj) | Texto, imagen y video | No disponible |
| Rechazos en peticiones daninas | 6 de 100 sin razonamiento (autor fuente) | 100 de 100 sin razonamiento | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 (segun este repo) | No disponible |
| Formato | GGUF (llama.cpp) | Pesos BF16 y INT4 QAT | No disponible |
| Disponibilidad | Hugging Face, comunidad | Hugging Face, Meta | No disponible |

## Limitaciones y advertencias
- La reduccion de rechazos reduce las salvaguardas de seguridad del modelo: puede generar contenido danino o inapropiado. No es adecuado para despliegues de cara al publico sin filtros externos y politicas internas de moderacion.
- El autor no ha medido la calidad de ninguna de las cuantizaciones; las variantes pequenas (Q2_K, IQ3_XXS, Q3_K_M) tienen perdida de calidad esperada y significativa.
- La entrada de imagen y video no ha sido probada por el autor y requiere una build de llama.cpp con soporte del proyector.
- La decodificacion especulativa con dflash no se ha probado sobre estos archivos y el borrador fue entrenado para los pesos INT4 de Meta, no para estas cuantizaciones.
- Riesgo de alucinacion inherente a modelos de 30B con razonamiento activado por defecto en nivel xhigh; el ajuste de esfuerzo lo afecta.
- Idiomas soportados no documentados en la informacion disponible; la evaluacion multilingue del autor solo cubre frances, italiano, japones, coreano y ruso en un experimento puntual.
- Licencia Apache 2.0: permite uso comercial con las condiciones de la licencia, pero el repositorio es una release comunitaria no oficial de Meta no respaldada por el desarrollador original.
- El comportamiento frente a peticiones daninas varian por idioma: el autor reporta 4 rechazos en frances de 10 entre 100 peticiones multilingues, lo que indica cobertura irregular del ajuste.
- Los requisitos de VRAM son calculados a partir de cabeceras, no medidos; los contextos largos consumen mas memoria y el borrador y el proyector anaden 1,7 GiB y 3,6 GiB respectivamente.

## Enlaces
- Hub: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Imatrix usada: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-heretic-v2-i1-GGUF/tree/bfa9d061bdb730eece78331f4291b26e12f52340
- Paper, blog, repositorio de llama.cpp y demos: no disponibles en la informacion proporcionada.
