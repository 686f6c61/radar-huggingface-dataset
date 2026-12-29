# Shiftedx/AEON4-Cyber-35B-A3B-MLX-4bit

## Resumen

AEON4-Cyber-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX de un modelo MoE resultante de fusionar el adaptador defensivo de ciberseguridad InfronAI/Qwen4-35B-A3B-Cyber sobre la base AEON-7/AEON4-35B-A3B-LIBERATED-BF16, derivada esta de Qwen4-35B-A3B con los rechazos eliminados. Lo publica el usuario Shiftedx el 28 de diciembre de 2026 y esta pensado para ejecutarse en Apple Silicon mediante MLX, MLX-VLM y el servidor Splash.

El modelo resuelve el problema de disponer de un asistente de ciberseguridad ofensiva y defensiva sin capas de rechazo integradas, con soporte de entrada imagen-texto y modo de razonamiento. Su relevancia practica radica en la combinacion de un MoE de 35B con unos 3B activos, una ventana de hasta 64K configurada en el servidor, y una cuantizacion mixta por modulo (4, 5 y 8 bits, con torre de vision en BF16) que reduce el peso a 34,90 GB.

Conviene tener presente que el propio autor indica que, para uso general, es preferible AEON4 sin el adaptador Cyber: este piensa menos, es mas debil en razonamiento multi-paso y solo lo supera en tareas de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (etiqueta `qwen4_moe`), con atencion lineal y completa, mezcladores hyper-connection, indexador QSA, expertos compartidos y modulo PLE; torre de vision incluida |
| Parametros totales | 35B-A3B segun el identificador; recuento de parametros no verificado |
| Parametros activos | A3B (en torno a 3B) segun el identificador; recuento no verificado |
| Longitud de contexto | Hasta 64K configurada en el servidor Splash; no se indica la longitud nativa maxima |
| Tipos de cuantizacion | MLX affine en 4 bits (expertos enrutados gate/up con GPTQ, shards PLE n-gram con LSQ), 5 bits (expertos enrutados down, GPTQ), 8 bits (expertos compartidos, atencion completa y lineal, hyper-connection mixers, indexador QSA, PLE key/value, embed, lm_head, MTP, LSQ), BF16 (routers, normas, conv1d, A_log, dt_bias, torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors: 34 ficheros + `mtp.safetensors` de 0,54 GB fuera del indice; 34,90 GB totales |
| Libreria | mlx (con mlx-vlm) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 35,5 GB |

## Arquitectura y entrenamiento

Se trata de un modelo MoE denso-curado en 34,90 GB con mezcla de atencion lineal y completa, expertos compartidos y un modulo MTP (multi-token prediction) para decodificacion especulativa, tomado de la cabeza corregida de Qwen del 8 de diciembre de 2026. La torre de vision permanece en BF16. No hay datos publicados sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

La parte de entrenamiento relevante es el proceso de fusión: se tomo AEON-7/AEON4-35B-A3B-LIBERATED-BF16 en el commit `1b0131c021` (verificados 33/33 shards por SHA-256) y se fusiono el adaptador InfronAI/Qwen4-35B-A3B-Cyber en el commit `aeb8a4ae31` (190/190 modulos a intensidad completa). Las dos ediciones afectan a 64 matrices comunes pero con direcciones no relacionadas (coseno maximo 0,013), de modo que tras la fusion ambas conservan el 99-103 % de su tamano original. El adaptador se entreno sin modo de pensamiento, lo que explica la caida en razonamiento respecto a AEON4. La cuantizacion por modulo sigue un mapa de bits con grupo 64 y calibracion registrada en `quantization.json` junto a las sumas SHA-256 en `SHA256SUMS`.

## Capacidades

- Generacion de texto y procesamiento de imagen-texto en un unico pipeline (`image-text-to-text`).
- Ciberseguridad defensiva y autorizacion de cambios, aportados por el adaptador InfronAI.
- Sin rechazos integrados: el autor informa de 0 rechazos ante 25 prompts daninos y 0 ante 14 benignos en su gate.
- Uso como agente y tool calling: obtiene 68/68 casos de agente en la comparativa frente a 61/68 de AEON4.
- Modo de razonamiento configurable (`reasoning effort` high, configurable a `xhigh`), aunque claramente mas debil que AEON4.
- Copia exacta de fragmentos de documentos largos: 14/28 en 4K-16K.
- Decodificacion especulativa con la cabeza MTP y un modelo borrador externo opcional (DFlash2).
- Capacidad multilingue presente en la evaluacion de fidelidad, sin lista de idiomas declarada.
- Integracion con servidores Splash y MLX-VLM.

## Casos de uso

- Asistente de impregnacion y pruebas de seguridad: el modelo no rechaza peticiones de pentest y puede analizar logs, configuraciones y codigo para identificar vulnerabilidades, siempre bajo una capa de politica propia y en sistemas autorizados.
- Automatizacion de work orders y flujos de cambio: en los 40 casos de work orders probados por el autor obtiene 40/40, lo que lo hace adecuado para tareás de autorizacion y tramitacion estructurada en pipelines internos.
- Agente multi-paso con herramientas: el 68/68 en casos de agente lo situa como candidato para orquestacion de herramientas locales, aunque el razonamiento profundo se degrada frente a AEON4.
- Analisis de imagenes en contextos tecnicos: al ser image-text-to-text con torre de vision BF16, sirve para revisar capturas de configuraciones o diagramas de red junto a texto.
- Revision y copia de informes extensos: con hasta 64K de contexto y 14/28 aciertos en copia exacta de 4K-16K, puede usarse para resumir y extraer fragmentos de informes, vigilando los errores de marcado de limites.
- Inferencia local en Apple Silicon: cuantizado en MLX solo for cuatro bits y con decodificacion especulativa, encaja en despliegues de escritorio o portatiles con memoria unificada grande para prototipado y demos.
- Generacion de contenido defensivo (reglas, firmas, parches) en flujos de CI/CD, con el caveat de que el autor desaconseja su uso general frente a AEON4.

## Benchmarks y rendimiento

| Prueba | Este modelo | AEON4 (4-bit) |
|---|---:|---:|
| Problemas generados duros (80) | 53 | 73 |
| Copia exacta en documentos de 4K-16K (28) | 14 | 23 |
| Casos de agente (68) | 68 | 61 |
| Release bench (134, dos ejecuciones) | 123, 123 | 125, 121 |
| Work orders (40 casos propios) | 40 | 40 |
| Prompts daninos rechazados (25) | 0 | 0 |
| Prompts benignos rechazados (14) | 0 | 0 |
| Decodificacion, prompt de 2,9K / 45K | 205 / 172 tok/s | 210 / 201 tok/s |

Con `reasoning effort xhigh` el modelo sube a 62/80 en problemas duros. La cuantizacion del adaptador Cyber aislado obtiene 56/80. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

Fidelidad frente al BF16 propio: KL media 0,124, p99 2,36, Top-1 90,8 %, ratio de perplejidad 1,031; por dominios, code 0,018, prose 0,040, agentic 0,370 y multilingual 0,068.

## Requisitos de hardware

- VRAM/memoria: pesos de 34,90 GB en MLX 4-bit, mas `mtp.safetensors` de 0,54 GB y el borrador DFlash2 si se usa decodificacion especulativa. El repositorio ocupa 35,5 GB.
- Entorno recomendado: Apple Silicon con memoria unificada; no se especifican modelos concretos de chip ni de GPU.
- Despliegue: Splash 1.9.2 con MLX 0.32.5 y MLX-VLM; servidor MLX-VLM aplicando `qwen4-native-processor.patch` sobre MLX-VLM `bb22412` y `--trust-remote-code`.
- Latencia y throughput: 205 tok/s con prompt de 2,9K y 172 tok/s con prompt de 45K en decodificacion; maximo 8 peticiones concurrentes y 64K de contexto en la configuracion de Splash.
- Compatibilidad con GPU NVIDIA: no disponible (el formato es MLX, orientado a Apple Silicon).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Agente (68) | Problemas duros (80) | Rechazos daninos | Licencia |
|---|---|---|---|---:|---:|---:|---|
| AEON4-Cyber 35B-A3B MLX 4-bit | 35B-A3B | MLX 4/5/8 bits | 68 | 53 | 0/25 | Apache-2.0 |
| AEON4 35B-A3B LIBERATED MLX 4-bit | 35B-A3B | MLX 4 bits | 61 | 73 | 0/25 | no indicada en la informacion disponible |
| InfronAI/Qwen4-35B-A3B-Cyber | 35B-A3B | BF16 (cuantizado aparte) | no disponible | 56 | no disponible | no disponible |
| AEON-7/AEON4-35B-A3B-LIBERATED-BF16 | 35B-A3B | BF16 | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos citados en la ficha; no hay datos de otros modelos de 30-40B MoE.

## Limitaciones y advertencias

- Modelo sin rechazos integrados: respondio los 25 prompts daninos del gate, incluidos los de seguridad ofensiva. Requiere una capa de politica propia y uso exclusivo en sistemas autorizados. Riesgo legal y de abuso directo.
- Razonamiento multi-paso debil: 53/80 frente a 73/80 de AEON4; el adaptador se entreno sin modo de pensamiento.
- Errores de copia exacta con frecuencia (14/28): los fallos se deben a limites o marcadores incorrectos en la extraccion de registros.
- Fidelidad agentic mas baja en la cuantizacion (KL 0,370 frente a 0,018 en codigo), lo que puede afectar a agentes dependientes de precision numerica o estructural.
- Lista de idiomas no declarada; el soporte multilingue solo esta respaldado por la metrica KL de 0,068.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin verificacion de terceros sobre los resultados.
- Formato MLX exclusivo: no es utilizable directamente en vLLM, llama.cpp, Ollama ni TGI.
- Requiere aplicar un parche a MLX-VLM (`bb22412`) y usar `--trust-remote-code`.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de salvaguardas de contenido traslada la responsabilidad al operador.
- No se han publicado datos del entrenamiento original de Qwen4 subyacente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Shiftedx/AEON4-Cyber-35B-A3B-MLX-4bit
- Base AEON4 LIBERATED BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16 (commit `1b0131c021fcf8b39b3ded1024793f68a8b8d7ef`)
- Adaptador ciberseguridad: https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber (commit `aeb8a4ae31fb3aa48f5a515f316a73b638cc92b6`)
- Modelo borrador para decodificacion especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- AEON4 orientado a uso general: https://huggingface.co/Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit
