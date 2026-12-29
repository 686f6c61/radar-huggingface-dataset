# RepublicOfKorokke/MiniCPM5-15B-A2.5B-oQ4e-fp16

## Resumen
MiniCPM5-15B-A2.5B-oQ4e-fp16 es una cuantizacion mixta del modelo MiniCPM5-15B-A2.5B, publicada por el usuario RepublicOfKorokke en Hugging Face el 26 de diciembre de 2026. Se trata de un checkpoint cuantizado en formato MLX (orientado a Apple Silicon) mediante la herramienta oQ de oMLX v0.8.9, con una precision media efectiva de 4,807 bits por peso sobre un total de 15,003 mil millones de parametros logicos.

El modelo base es un MiniCPM5 de arquitectura MoE (tag `minicpm5_moe`), con 15B de parametros totales y 2,5B activos segun el nombre del checkpoint. La cuantizacion reduce el almacenamiento a 8,395 GiB (9,014 GB) manteniendo la practica totalidad de los pesos en 4 bits afines con grupo de 64, lo que facilita su ejecucion en equipos con memoria unificada de gama alta.

Su relevancia radica en que permite probar un modelo MoE de 15B en hardware Apple con MLX sin disponer de los 30 GB que requeriria el checkpoint en FP16. La model card se limita a documentar la distribucion de bits y el desglose de almacenamiento; no incluye informacion sobre licencia, idiomas, benchmarks ni capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `minicpm5_moe`) |
| Parametros totales | 15,003B (pesos logicos) |
| Parametros activos | 2,5B (segun el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit afín (grupo 64) para el 90,582% de los pesos, 6-bit afín (3,718%), 8-bit afín (5,640%) y FP16 (0,060%); media efectiva de 4,807 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

Distribucion detallada de la cuantizacion:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Afín 4-bit, grupo 64 | 13,590B | 90,582% | 7,119 GiB | 4,50 |
| Afín 6-bit, grupo 64 | 0,558B | 3,718% | 0,422 GiB | 6,50 |
| Afín 8-bit, grupo 64 | 0,846B | 5,640% | 0,837 GiB | 8,50 |
| FP16 | 0,009B | 0,060% | 0,017 GiB | 16,00 |
| Total | 15,003B | 100% | 8,395 GiB | 4,807 |

## Arquitectura y entrenamiento
El checkpoint deriva de un modelo MiniCPM5 con arquitectura MoE, segun el identificador generico `minicpm5_moe` presente en los tags. El nombre del repositorio indica 15B de parametros totales y 2,5B activos por token, lo que situa la ratio de activacion en aproximadamente el 16,7% de los pesos logicos.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, tecnicas de alineacion (RLHF, DPO) ni innovaciones arquitectonicas especificas. La model card solo documenta el proceso de cuantizacion: oQ de oMLX v0.8.9 aplica precision mixta asignando 4 bits a la mayoria de proyecciones, 6 y 8 bits a subconjuntos sensiblemente menores (0,558B y 0,846B respectivamente) y manteniendo 0,009B en FP16, presumiblemente capas de normalizacion o embeddings.

## Capacidades
La model card no documenta capacidades especificas. A partir del identificador generico `minicpm5_moe` y del tamano de 15B/2,5B activos cabria esperar generacion de texto y razonamiento basicos, pero no hay confirmacion en la informacion proporcionada para:

- Generacion de texto, razonamiento, codigo, matematicas o vision: no disponible
- Soporte de tool calling / function calling: no disponible
- Soporte de agentes y razonamiento multi-paso: no disponible
- Capacidades multilingues: no disponible
- Modo thinking, vision, audio u otras capacidades especiales: no disponible

## Casos de uso
Dado que la model card no documenta capacidades, los casos de uso se plantean como hipotesis sujetas a validacion empirica del checkpoint:

- Inferencia local en Mac con Apple Silicon: el formato MLX y los 8,395 GiB de almacenamiento permiten cargar el modelo en equipos con 16 GB o 24 GB de memoria unificada, algo inviable con el checkpoint original en FP16 (unos 30 GB).
- Experimentacion y prototipado con modelos MoE: util para desarrolladores que quieran evaluar el comportamiento de un MoE de 15B/2,5B en entornos Apple antes de comprometerse con infraestructura GPU.
- Comparativa de tecnicas de cuantizacion: el checkpoint documenta con detalle la distribucion de bits, lo que lo convierte en una referencia practica para estudiar el impacto de la precision mixta en calidad de salida.
- Desarrollo de aplicaciones MLX: libreria y formato compatibles con el ecosistema MLX de Apple, evitando conversion desde safetensors estandar.
- Evaluacion en pipelines de investigacion: util para medir latencia y consumo de memoria en un MoE de estas dimensiones sin necesidad de GPU dedicada.
- Base para pruebas de fine-tuning ligero compatible con MLX: el formato permite cargar los pesos y aplicar adaptadores LoRA en Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Almacenamiento: 9,014 GB (8,395 GiB) para el checkpoint en disco.
- VRAM o memoria unificada estimada: en torno a 9-10 GB solo para pesos; con contexto y KV cache se requiere previsiblemente 12-16 GB, aunque no hay mediciones publicadas.
- Hardware objetivo: el formato MLX apunta a Apple Silicon (M1/M2/M3/M4). No se documenta soporte para CUDA, ROCm ni CPU convencional en la model card.
- GPU NVIDIA recomendadas: no aplicable directamente; el checkpoint no esta en formato estandar safetensors compatible con vLLM o llama.cpp sin conversion.
- Opciones de despliegue: libreria `mlx` (Python) sobre Apple Silicon. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. A continuacion se indica la informacion minima de referencia, si se dispusiera de ella, junto con los campos no disponibles:

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| RepublicOfKorokke/MiniCPM5-15B-A2.5B-oQ4e-fp16 | 15B/2,5B activos | no disponible | no disponible | Cuantizacion MLX 4,807 bits/peso |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia no declarada: sin informacion sobre la licencia base ni sobre los terminos de uso comercial del checkpoint, por lo que no es recomendable utilizarlo en produccion sin verificarla.
- Idiomas no declarados: sin confirmacion del conjunto de idiomas soportados.
- Sin benchmarks publicados: no hay evidencia publica del impacto de la cuantizacion en calidad (perplejidad, tareas downstream).
- Restriccion de plataforma: el formato MLX solo es directamente ejecutable en Apple Silicon con la libreria `mlx`; otros backends requeririan conversion.
- Repositorio comunitario: publicado por un usuario individual (RepublicOfKorokke) con 41 descargas, no por el equipo de ModelBest/OpenBMB (autores del modelo base MiniCPM), por lo que la fidelidad de la cuantizacion no cuenta con validacion oficial.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero aplicable como riesgo generico en cualquier LLM.
- Etiquetas `think` no confirmadas: no hay informacion sobre si el modelo emplea etiquetas think para razonamiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/RepublicOfKorokke/MiniCPM5-15B-A2.5B-oQ4e-fp16
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
