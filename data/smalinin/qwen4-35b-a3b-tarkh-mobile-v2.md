# smalinin/Qwen4-35B-A3B-Tarkh-Mobile-v2

## Resumen

Qwen4-35B-A3B-Tarkh-Mobile-v2 es una cuantización de precisión mixta del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario smalinin dentro del ecosistema Tarkh (desarrollado por RubenTorney). Su objetivo es ejecutar un modelo de 35 000 millones de parámetros con enrutamiento disperso en dispositivos sin GPU discreta: teléfonos ARM64 (Android e iOS), Raspberry Pi 5, portátiles y equipos de escritorio con CPU x86-64, mediante el formato propietario `TARKH001` y el motor de inferencia C++20 Tarkh.

El repositorio agrupa cuatro niveles de precisión (`M-Compact`, `M`, `L` y `XL`) en un único paquete de 52,5 GB, junto con un sidecar PLE obligatorio de 5,07 GiB, borradores de decodificación especulativa sin pérdida (`dflash2`) y un codificador de visión ViT opcional en GGUF. Según la model card, el nivel `XL` (14,84 GiB, 3,63 bpw) alcanza un 73,60 % de media en un conjunto de cuatro benchmarks y un 99,2 % del rendimiento BF16, mientras que `M-Compact` (7,96 GiB) cabe en dispositivos de 8-12 GB.

Es relevante ahora porque propone una alternativa de despliegue local en hardware de consumo y móvil para un modelo MoE de gama alta, con decodificación especulativa verificada sin pérdida y aceleración Vulkan en GPUs de consumo (118-131 tok/s declarados en una RTX 3090). El proyecto tiene 0 descargas y 0 likes en el momento de la consulta y la model card no está traducida ni auditada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (transformer Mixture-of-Experts), 40 capas y 256 expertos intactos según la model card; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (designación del modelo base; número exacto no disponible) |
| Parametros activos | 3B (designación A3B del modelo base) |
| Longitud de contexto | No disponible de forma explícita en la model card; las pruebas de decodificación especulativa menciones rangos de 0,5K a 256K tokens |
| Tipos de cuantizacion | Precisiones mixtas propietarias en formato Tarkh: tier M-Compact (1,95 bpw, 7,96 GiB), tier M (2,15 bpw, 8,79 GiB), tier L (2,77 bpw, 11,33 GiB) y tier XL (3,63 bpw, 14,84 GiB); encoder de visión en GGUF Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (formato nativo `TARKH001`, con preempaquetado por hardware para ARM64 NEON/SDOT/i8mm y x86-64 AVX2); GGUF para el proyector de visión; `.pack` para los borradores especulativos |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un Mixture-of-Experts disperso de 40 capas y 256 expertos, de los cuales la model card indica que ninguno ha sido podado. La cuantización se realiza mediante el método TVQ (Tarkh Vector Quantization) en precisión mixta y produce cuatro niveles de bits por peso (bpw) entre 1,95 y 3,63, todos almacenados en el mismo repositorio. El formato `TARKH001` prepara los tensores en bloques alineados a las instrucciones SIMD de la plataforma (NEON con SDOT e i8mm en ARM64, AVX2 en x86-64) para reducir el coste de desescalado durante la inferencia en CPU.

No se detalla en la información disponible el dataset de entrenamiento del modelo base, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Las innovaciones declaradas son de inferencia, no de entrenamiento: un sidecar PLE compartido de 5,07 GiB que se lee mediante `::pread()` con un consumo de 8,1 MiB de RAM y sin page faults durante la decodificación; un pool de expertos calientes anclado en memoria (`RssAnon`) con bypass de expertos fríos; y dos borradores especulativos (`dflash2` v2.5 y v2.5 MS-16) de 5 capas y 212 MiB que realizan verificación sin pérdida (0 ULP) sobre el modelo objetivo, con ganancias declaradas del 14 % al 56 % frente a la versión anterior del motor. En Windows y Linux de escritorio, el motor admite aceleración Vulkan opcional.

## Capacidades

- Generación de texto autoregresiva con enrutamiento MoE disperso (3B parámetros activos sobre 35B totales).
- Razonamiento de varios pasos y matemáticas, con un 85,50 % en GSM8K en el tier XL según la model card.
- Generación de código, con un 81,71 % en HumanEval en el tier XL y 61,59 % en el tier M-Compact.
- Conformidad de formato estructurado: 16/16 en la prueba TC16 en los tiers M-Compact, L y XL, y 15/16 en el tier M.
- Multilingüismo: el borrador especulativo se describe como multilingüe, pero la lista de idiomas soportados no está disponible.
- Decodificación especulativa sin pérdida integrada mediante los borradores `dflash2`.
- Capacidad de visión opcional mediante un codificador ViT de 27 capas en GGUF Q8_0 (586 MiB), fuera del repositorio principal.
- Ejecución en CPU sin GPU: ARM64 (Android, iOS, macOS, Linux, Raspberry Pi 5), x86-64 con AVX2 y GPUs Vulkan.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Asistente local en teléfono Android o iOS: el tier M-Compact (7,96 GiB) está dimensionado para dispositivos de 8-12 GB de RAM y permite generación de texto sin conexión, sin GPU discreta y sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Estación de trabajo Linux o macOS sin GPU: el tier L (11,33 GiB) o XL (14,84 GiB) en CPU x86-64 AVX2 permite ejecutar un MoE de 35B para generación de código y redacción técnica con 72,67 %-73,60 % de media en el conjunto de cuatro benchmarks.
- Raspberry Pi 5 de 16 GB como nodo de inferencia de bajo consumo: el tier M o L cabe en 16 GB de RAM y el motor Tarkh reporta hasta 25,0-28,3 tok/s con el borrador especulativo v2.5 MS-16, útil para automatizaciones de texto en el borde sin servidor dedicado.
- Aceleración por GPU de consumo: con Tarkh v2.1 y Vulkan, los tiers L y XL se aceleran en GPUs como RTX 3090, 4090 o 5090; el dato de 118-131 tok/s en RTX 3090 permite usar el modelo para generación interactiva en escritorios con 24 GB o más de VRAM.
- Generación de código con verificación estricta de formato: el 16/16 en TC16 y el soporte de salida estructurada permiten emitir JSON, tablas o plantillas de código en pipelines locales donde la conformidad sintáctica es crítica.
- Procesamiento de documentos con visión opcional: añadiendo el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (586 MiB) el modelo admite descripción y extracción de información de imágenes en el mismo entorno local, con una sobrecarga de memoria reducida.
- Evaluación y prototipado de cuantizaciones: el repositorio contiene cuatro niveles de bpw en un mismo lugar con métricas de calidad por nivel, lo que lo convierte en un banco de pruebas para comparar impacto de cuantización en un MoE de 35B sin recomprimir.
- Servicio de chat de baja concurrencia en portátil: con el borrador especulativo y el sidecar PLE en modo memoria mapeada (8,1 MiB de RSS), se puede mantener una sesión interactiva en un equipo de 12-16 GB de RAM.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, que cita un conjunto de 4.959 ítems ("4-Bench", HumanEval, GSM8K y WT2/TC16) y porcentajes relativos frente a BF16. No hay resultados independientes.

| Metrica | M-Compact (7,96 GiB) | M (8,79 GiB) | L (11,33 GiB) | XL (14,84 GiB) | Referencia citada (BF16) |
|---|---|---|---|---|---|
| Media 4-Bench | 70,31 % | 71,72 % (96,7 % de BF16) | 72,67 % (98,0 % de BF16) | 73,60 % (99,2 % de BF16) | 100 % |
| GSM8K | 72,50 % | 73,0 % | 83,00 % | 85,50 % | No disponible |
| HumanEval | 61,59 % | No disponible | 72,56 % | 81,71 % | No disponible |
| TC16 | 16/16 | 15/16 | 16/16 | 16/16 | No disponible |
| WT2 | 7,435 | No disponible | No disponible | No disponible | No disponible |

Rendimiento de inferencia declarado: 118-131 tok/s en RTX 3090 con Auto-Vulkan y Tarkh v2.1; picos de 47,2/61,1 tok/s (v2.5) y 48,8/63,9 tok/s (v2.5 MS-16) en Galaxy S24 Ultra; 25,0 tok/s en Raspberry Pi 5 con contexto de 0,5K y 28,3 tok/s en S24 Ultra con 256K. El borrador v2.5 MS-16 añade una ganancia de rango variable con relación al drafter fijo, siempre con verificación sin pérdida del modelo objetivo. No se han publicado resultados de MMLU, MATH ni otras pruebas de razonamiento general en la información disponible.

## Requisitos de hardware

- Memoria por tier (sin contar sidecar ni drafter): M-Compact 7,96 GiB, M 8,79 GiB, L 11,33 GiB y XL 14,84 GiB; sidecar PLE obligatorio de 5,07 GiB que se lee mediante `::pread()` con 8,1 MiB de RAM residente.
- Dispositivos de 8-12 GB de RAM: solo tier M-Compact (7,96 GiB) con optimizaciones de pool de expertos calientes; requiere Tarkh v2.1.
- Teléfonos y portátiles de 12 GB o Raspberry Pi 5 de 16 GB: tier M (8,79 GiB) o L (11,33 GiB).
- Escritorios de 24-32 GB, Mac y GPUs como RTX 3090, 4090 o 5090: tier XL (14,84 GiB), con Vulkan opcional en Tarkh v2.1.
- CPU: ARM64 con NEON, SDOT e i8mm (Android, iOS, macOS, Linux, Raspberry Pi) y x86-64 con AVX2.
- No cabe en GPUs de consumo de 8 GB ni en cuantizaciones de 4 bits orientadas a GPU discreta; el formato es específico de Tarkh y no ejecuta en vLLM, llama.cpp ni Ollama.
- Opciones de despliegue: motor C++20 Tarkh (app Android, iOS en beta, app Rust de escritorio), con borradores especulativos `.pack` opcionales y proyector de visión GGUF opcional.
- Latencia y throughput: los datos anteriores (118-131 tok/s en RTX 3090, 25-28 tok/s en Pi 5 y S24 Ultra con drafter) indican tiempos de generación por token inferiores a 40 ms en Vulkan de gama alta y del orden de 35-40 ms en dispositivos móviles de gama alta con contexto reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-Mobile-v2 (este) | 35B totales / 3B activos | No disponible (pruebas hasta 256K) | Media 4-Bench hasta 73,60 %; GSM8K 85,50 %; HumanEval 81,71 % (tier XL) | Apache 2.0 | Hugging Face (0 descargas); dependiente del motor Tarkh |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | No disponible | Referencia del 100 % (según la model card) | Licencia del modelo base (no verificada) | Hugging Face; tamaño completo en BF16 requiere más de 65 GiB |
| Qwen4-35B-A3B UD-IQ2_XXS (unsloth) | 35B totales / 3B activos | No disponible | 73,60 % en 4-Bench según la model card (21,79 GiB) | Según el autor de la cuantización; no verificada | Hugging Face; formato GGUF compatible con llama.cpp |
| Lanzamientos del ecosistema Tarkh Mobile v2 para otros modelos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos, idiomas soportados ni evaluación de alucinación; la ficha se limita a los datos del autor.
- Los benchmarks, las ganancias de decodificación especulativa y los tok/s proceden del fondo de desarrollo del motor Tarkh y del propio autor de la cuantización; no hay evaluación independiente ni reproducción por terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación y actualización separadas por un segundo: metadatos no verificados por la comunidad.
- El formato `.tarkh` obliga a usar el motor Tarkh (C++20); no hay compatibilidad con llama.cpp, vLLM, TensorRT-LLM ni otros runtimes estándar, lo que bloquea su despliegue en infraestructura GPU convencional.
- El sidecar PLE de 5,07 GiB es obligatorio y no está incluido en la suma de tamaños de los tiers; presupuestar su presencia en disco y su coste de I/O.
- En tier M la prueba TC16 baja a 15/16 frente a 16/16 en los otros tiers, lo que implica menor fiabilidad de formato estructurado.
- La ejecución en CPU solo con tier M requiere Tarkh v2.1; el motor v2.0.1 admite los tiers L y XL solo en CPU sin Vulkan.
- La licencia Apache 2.0 corresponde al repositorio de cuantización; no se verifica en la información disponible la licencia del modelo base Qwen4-35B-A3B ni las obligaciones de atribución que pueda imponer.
- Este modelo es solo de generación de texto; la capacidad de visión requiere un archivo externo de 586 MiB y no forma parte del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smalinin/Qwen4-35B-A3B-Tarkh-Mobile-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Tarkh (GitHub): https://github.com/RubenTorney/tarkh
- Documentación y FAQ: https://github.com/RubenTorney/tarkh/blob/main/docs/FAQ.md
- Especificación del formato TARKH: https://github.com/RubenTorney/tarkh/blob/main/docs/TARKH-FORMAT.md
- Quality Paper v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Guía de benchmarks en teléfono: https://rubentorney.com/blog/en/ia-locale-smartphone-tarkh-limites-materiel.html
- Encoder de visión (GGUF): https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-Q8_0.gguf
