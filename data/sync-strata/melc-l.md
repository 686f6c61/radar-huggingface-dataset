# sync-strata/Melc-L

## Resumen

Melc-L es una re-cuantización experimental del modelo Qwen4-35B-A3B, publicada por sync-strata (usuario hiruhiru2005) como primer miembro de la familia Melc. No se trata de un modelo entrenado desde cero, sino de un "pack de expertos" re-cuantizado que conserva los pesos densos y los expertos enrutados del modelo original, empaquetados en un formato propio (r1q2) que solo carga el motor Sync-Strata 0.2.0 o superior, un fork del motor Strata. El objetivo es hacer viable un modelo MoE de 35B parámetros en un PC de consumo con 32 GB de RAM y una GPU de la serie RTX 30/40, sacrificando precisión a cambio de un tamaño manejable.

El pack contiene únicamente los expertos enrutados (12,08 GB) y los pesos densos (0,81 GB); el tronco, la tabla PLE, la cabeza MTP, el tokenizador y la parte de lectura de imágenes residen en un repositorio compartido separado (hiru2005/Melc-shared, unos 15,9 GB). No es un GGUF y no carga en llama.cpp ni en el Strata original, lo que limita su uso al ecosistema Sync-Strata. Es relevante para quienes buscan ejecutar un MoE grande en hardware modesto, pero conviene tener presente que es un artefacto experimental, sin descargas ni validación comunitaria en el momento de redactar esta ficha.

La licencia es Apache 2.0, heredada del modelo base Qwen4-35B-A3B, y el autor declara una divergencia KL de 0,1457 frente al original Q8_0 sobre 320 fragmentos de texto, además de velocidades de decodificación de 248,3 tok/s en una RTX 3080 de 12 GB con 32 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; pesos re-cuantizados en formato r1q2 |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | no disponible (el modelo base es A3B, pero la model card no detalla el numero de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | re-cuantizacion propietaria r1q2 de los expertos enrutados; pesos densos en el pack; componentes compartidos en BF16 y UD-Q4_K_XL (GGUF de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | r1q2 (binario propio del motor Sync-Strata); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

Melc-L no entrena pesos nuevos: parte de Qwen4-35B-A3B, un transformer con mezcla de expertos, y re-cuantiza los expertos enrutados con el mismo método empleado en Sync-L, empaquetándolos junto con los pesos densos que el motor lee directamente del pack. El resultado se distribuye en dos repositorios: este (12,89 GB, 12,01 GiB) con los expertos re-cuantizados y los pesos densos, y el repositorio compartido hiru2005/Melc-shared (unos 15,9 GB) con el tronco, la tabla PLE, la cabeza MTP, el tokenizador y la parte de lectura de imágenes. Dos ficheros del compartido se toman tal cual del GGUF de Unsloth: el segundo fichero de UD-Q4_K_XL (para la tabla PLE) y el mmproj-BF16 (lectura de imágenes).

La cuantización se calibró sobre texto público y sobre texto generado a partir de los registros de chat del propio autor; el texto de calibración no se distribuye. La model card cita como referencias técnicas QTIP (Tseng et al., 2024), llama.cpp/ggml y el formato de trellis Gyro de agentionai. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que el modelo hereda las capacidades del base sin ajuste posterior. La innovación principal es el formato de empaquetado r1q2 y el motor Sync-Strata, que selecciona e instala automáticamente la build adecuada del motor.

## Capacidades

- Generación de texto y decodificación en inglés, japonés, código, JSON y tareas de copia de texto (los benchmarks de velocidad cubren estos dominios).
- Lectura de imágenes mediante la parte mmproj-BF16 incluida en los componentes compartidos (capacidad multimodal heredada del base, condicionada a que el motor la cargue).
- Razonamiento y generación de código heredados de Qwen4-35B-A3B, aunque degradados por la re-cuantización (KL 0,1457 frente al Q8_0).
- Soporte de tool calling y function calling: no documentado en la model card; se desconoce si el motor Sync-Strata lo implementa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los benchmarks de velocidad solo mencionan inglés y japonés.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Inferencia local en PC de consumo: el caso principal del modelo es ejecutar un MoE de 35B en un equipo con 32 GB de RAM y una RTX 30/40, usando Sync-Strata como motor; el pack está dimensionado para ese perfil de hardware.
- Prototipado y experimentación con cuantizaciones extremas: investigadores que quieran medir el impacto de la re-cuantización r1q2 frente al Q8_0 pueden usar la métrica KL publicada y reproducir el pipeline con el motor Sync-Strata.
- Generación de texto y código en local sin conexión: con 248,3 tok/s de decodificación en una RTX 3080, es viable para asistentes de código o generación de documentación en entornos aislados.
- Procesamiento de documentos con componente visual: la parte mmproj-BF16 permite, si el motor la carga, tareas de descripción de imágenes o extracción de información de capturas, aunque sin benchmarks publicados de calidad.
- Evaluación de motores alternativos: sirve como banco de pruebas para comparar el rendimiento de Sync-Strata frente a llama.cpp u otros motores con el mismo modelo base en distintas cuantizaciones.
- Despliegue en estaciones de trabajo con NVMe: el modelo lee parte de los pesos desde SSD cuando falta RAM, por lo que encaja en equipos con 16-32 GB de RAM y almacenamiento NVMe rápido para tareas por lotes no interactivas.

## Benchmarks y rendimiento

| Metrica | Melc-L |
|---|---|
| KL frente al original Q8_0 (menor es mejor) | 0,1457 |
| Decodificación (tok/s) | 248,3 |
| Prefill 4k (tok/s) | 4.005 |
| Prefill 32k (tok/s) | 4.198 |

Medido con Sync-Strata 0.2.0 en R10 (tail skip 0), sobre una RTX 3080 de 12 GB con 32 GB de RAM en Linux; decodificación como media geométrica de 10 elementos (texto en inglés, texto en japonés, código, JSON y copia de texto, a temperatura 0 y 0,7), prefill leyendo 4k y 32k tokens, mediana de 3 ejecuciones. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: recomendado para PCs con 32 GB; con menos RAM parte del modelo se lee del SSD y la velocidad cae.
- Disco: el pack (12,89 GB) más los componentes compartidos (unos 15,9 GB, incluida la parte opcional de imagen de unos 0,9 GB); se recomienda SSD NVMe.
- CPU: AVX2 obligatorio.
- GPU compatibles: NVIDIA RTX 30/40 con driver R580 o superior; RTX 50 confirmada en una RTX 5090 bajo Linux, sin verificar en Windows; otras GPUs según la tabla del repositorio de Sync-Strata.
- Cabe en GPU de consumo: sí, el diseño apunta a una sola GPU de consumo (probado en RTX 3080 de 12 GB).
- Opciones de despliegue: exclusivamente el motor Sync-Strata 0.2.0 o superior (fork de Strata); no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 248,3 tok/s de decodificación y 4.005-4.198 tok/s de prefill en el hardware de referencia; la velocidad depende fuertemente del PC, la RAM y el SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Melc-L (sync-strata) | 35B (MoE) | no disponible | r1q2 | Apache 2.0 | Sync-Strata |
| Qwen4-35B-A3B (original) | 35B (MoE) | no disponible | safetensors | Apache 2.0 | Transformers, vLLM, etc. |
| Qwen4-35B-A3B GGUF (Unsloth) | 35B (MoE) | no disponible | GGUF (UD-Q4_K_XL) | Apache 2.0 | llama.cpp, Ollama |
| Sync-L (misma familia) | no disponible | no disponible | r1q2 | Apache 2.0 | Sync-Strata |

La comparación de calidad entre Melc-L y otras cuantizaciones del mismo base no es posible con los datos publicados: el autor remite a las notas de la versión 0.2.0 de Sync-Strata para esas comparaciones, y advierte que la KL frente a los modelos Sync (Qwen3.8-Flash-Next) no es comparable porque el modelo original es distinto.

## Limitaciones y advertencias

- Modelo experimental: 0 descargas y 0 likes en el momento de redactar la ficha; sin validación independiente.
- Dependencia total del motor Sync-Strata 0.2.0 o superior; no carga en llama.cpp, Ollama, vLLM, TGI ni en el Strata original.
- Requiere descargar y montar dos repositorios (el pack y Melc-shared) con la estructura de carpetas exacta (`melc-l-sb` y `melc-shared`).
- Pérdida de calidad documentada: KL de 0,1457 frente al Q8_0 del original, sin benchmarks de tareas que permitan cuantificar el impacto real.
- Calibración opaca: el texto de calibración incluye registros de chat del autor y no se distribuye, lo que dificulta auditar sesgos o cobertura.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda del modelo base y puede aumentar con la re-cuantización.
- Idiomas y contexto no documentados; los benchmarks de velocidad solo cubren inglés y japonés.
- Compatibilidad de hardware limitada: AVX2 en CPU, RTX 30/40 con driver R580+, RTX 50 solo verificada en Linux.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; las donaciones no alteran los términos de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sync-strata/Melc-L
- Componentes compartidos: https://huggingface.co/hiru2005/Melc-shared
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Tabla de GPUs compatibles: https://github.com/hiruhiru2005/sync-strata#supported-gpus
- Notas de la versión 0.2.0: https://github.com/hiruhiru2005/sync-strata/releases/tag/v0.2.0
- Motor Strata original: https://github.com/Niko1221/Strata
- llama.cpp / ggml: https://github.com/ggml-org/llama.cpp
- agentionai (formato Gyro): https://huggingface.co/agentionai
- Página de donaciones: https://ko-fi.com/hiruhiru2005
