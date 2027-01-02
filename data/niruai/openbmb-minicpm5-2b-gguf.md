# niruai/openbmb-MiniCPM5-2B-gguf

## Resumen
MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF de MiniCPM5-2B, un modelo de lenguaje de ~2.500 millones de parametros desarrollado por OpenBMB y redistribuido en cuantizaciones por NIRU AI (Neural Intelligence & Reasoning Unit), un laboratorio independiente con sede en India. El repositorio pone a disposicion del usuario una coleccion de ficheros cuantizados en diferentes precisiones (Q8_0, Q6_K, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, Q2_K y Q2_K_S), ademas de una matriz de importancia (imatrix) generada para permitir cuantizaciones personalizadas.

El modelo base emplea una arquitectura transformer con ~2.516 millones de parametros y esta orientado a generacion de texto conversacional, razonamiento y codigo, con un enfoque explicito en despliegue en dispositivos de borde (telefonos, portatiles y hardware de bajo coste). El paquete es relevante ahora por su licencia Apache 2.0, su compatibilidad con llama.cpp y el rango de tamanos de fichero (desde ~0,92 GB hasta 2,50 GB), que permite ejecutar un modelo de 2B en equipos sin GPU dedicada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, Q2_K, Q2_K_S (con imatrix para las variantes de 4 a 2 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde conversion BF16 del modelo base) |

## Arquitectura y entrenamiento
El modelo base es un transformer de ~2,5 B de parametros con pipeline text-generation y capacidades descritas de razonamiento y generacion de codigo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas especificas para el modelo base.

Las cuantizaciones han sido generadas directamente desde la conversion BF16 de `openbmb/MiniCPM5-2B` mediante `llama-quantize` (revision `02c61cb3` de llama.cpp). Las variantes Q8_0 y Q6_K se cuantizaron sin matriz de importancia; las variantes Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, Q2_K y Q2_K_S se cuantizaron con una matriz de importancia propia (`MiniCPM5-2B-imatrix.gguf`) construida con 512 chunks sobre 8 shards de T4 duales y un corpus mixto de un 60 % de razonamiento/STEM, un 25 % de instrucciones y un 15 % de texto general. La evaluacion de cercania por KLD no se realizo para esta compilacion.

## Capacidades
- Generacion de texto conversacional multi-turno orientada a chat.
- Razonamiento y resolucion de problemas paso a paso, con soporte de etiquetas think para modos de razonamiento, segun la model card del modelo base.
- Generacion de codigo, con capacidades declaradas de coding y reasoning.
- Capacidades bilingues limitadas al ingles (el modelo base esta declarado solo en `en`).
- Compatibilidad con llama.cpp, lo que habilita integracion con servidores OpenAI-compatible (endpoints_compatible) para tool calling en funcion de la plantilla del modelo base, aunque el repo cuantizado no lo documenta explicitamente.
- Adecuado para despliegue en dispositivos de borde (edge-ai) con memoria muy limitada.

## Casos de uso
- Asistentes conversacionales locales en portatil o telefono: la variante Q4_K_M (~1,45 GB) cabe en dispositivos con 2-3 GB de RAM libre y permite un chat multi-turno sin conexion ni GPU dedicada.
- Autocompletado y generacion de codigo en IDE integrado: la variante Q6_K (~1,93 GB) ofrece calidad cercana al BF16 y puede integrarse en extensiones de editor via llama.cpp servers.
- Razonamiento en equipo de bajos recursos: la etiqueta de reasoning permite usar el modelo en tareas de resolucion de problemas y matematicas con prompts en cadena, a un coste de memoria reducido (Q3_K_M, ~1,20 GB).
- Enrutador o clasificador previo en pipelines RAG: el modelo puede generar resumenes, reformulaciones de consulta y clasificacion de intencion con latencia baja en CPU.
- Prototipado de agentes en entornos con restricciones de memoria: al ser compatible con servidores OpenAI de llama.cpp, se puede conectar a frameworks de agentes con presupuesto minimo de VRAM.
- Evaluacion comparativa de cuantizaciones en investigacion: la imatrix publicada y la matriz de ficheros permiten estudiar el impacto de la cuantizacion en calidad para modelos de ~2 B.
- Demostraciones educativas de IA local: el rango de tamanos (0,92-2,50 GB) facilita ejecutar el modelo en aulas o laboratorios sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion de cercania por KLD entre cuantizaciones y BF16 no se realizo. Se recomienda consultar los benchmarks del modelo base en `openbmb/MiniCPM5-2B` para obtener referencias de calidad.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente el tamano del fichero mas 1-2 GB para la ventana de contexto. Por variante: ~3,0-4,5 GB para Q8_0; ~2,5-3,9 GB para Q6_K; ~1,7-3,5 GB para Q4_K_M; ~1,4-3,1 GB para Q3_K_M; ~1,2-3,0 GB para Q2_K.
- GPU recomendadas: funciona en CPU; con offload en GPU cabe en tarjetas con 4-6 GB de VRAM (RTX 3050/3060, GTX 1660), y con margen amplio en RTX 4090, A100 o H100.
- Compatibilidad consumer: cabe en la mayoria de GPU consumer modernas con 4 GB o mas de VRAM, y en CPU de escritorio con 4-8 GB de RAM para las variantes Q4 y Q3.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama (via importacion de GGUF), y cualquier herramienta compatible con GGUF (llama.cpp, LM Studio, text-generation-webui). El repositorio es compatible con endpoints OpenAI.
- Optimizacion para poca memoria: usar `--no-repack` en llama.cpp evita el pico de memoria del buffer de repacking de CPU, a cambio de una pequeña penalizacion de velocidad.
- Latencia y throughput: no disponibles; dependen del hardware y de la variante de cuantizacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| MiniCPM5-2B (este repo, GGUF) | ~2,5 B | No disponible | Apache 2.0 | GGUF cuantizado |
| Modelo base openbmb/MiniCPM5-2B | ~2,5 B | No disponible | Apache 2.0 | BF16/safetensors |
| Otros modelos ~2-3 B de la familia MiniCPM | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente en el material proporcionado para comparar con modelos concretos de la misma categoria distinta de la propia familia MiniCPM.

## Limitaciones y advertencias
- El modelo esta entrenado y declarado unicamente en ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- La ventana de contexto no esta especificada; no debe asumirse un tamano concreto sin verificar el modelo base.
- Riesgo de alucinacion propio de modelos de ~2 B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Las cuantizaciones Q2_K y Q2_K_S (menos de 1 GB) implican una perdida notable de calidad, segun la propia model card.
- La evaluacion de KLD no se realizo, por lo que no hay medicion objetiva de la perdida de calidad frente al BF16.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el modelo base y los datos de entrenamiento no estan detallados.
- Para uso comercial: la licencia Apache 2.0 lo permite, pero deben tenerse en cuenta los terminos del modelo base (openbmb/MiniCPM5-2B) y las implicaciones de un modelo cuantizado de terceros.
- El repositorio procede de un autor independiente (niruai), no del equipo de OpenBMB, por lo que conviene verificar los ficheros antes de un despliegue en produccion critico.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/niruai/openbmb-MiniCPM5-2B-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio llama.cpp (referencia de los comandos de ejecucion): https://github.com/ggerganov/llama.cpp
- Perfil del autor en Instagram: https://www.instagram.com/niruailab
