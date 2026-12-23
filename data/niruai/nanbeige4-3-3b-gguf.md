# niruai/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicado por NIRU AI (Neural Intelligence & Reasoning Unit), un laboratorio independiente con sede en India orientado a ejecutar modelos de IA en dispositivos de borde. El modelo base, desarrollado por Nanbeige, es un modelo compacto de pesos abiertos de aproximadamente 3B parametros (4.169.800.704 parametros segun los metadatos del Hub) disenado para programacion, uso de herramientas y tareas de multiples pasos, con un modo de razonamiento opcional (thinking mode).

Este repositorio distribuye 16 archivos GGUF con distintos niveles de cuantizacion, desde BF16 (8,34 GB) hasta IQ1_M (1,27 GB), todos convertidos con llama.cpp. Los archivos por debajo de Q4 se cuantizaron usando una matriz de importancia (imatrix) calculada sobre mas de 3,3 millones de tokens de calibracion, lo que permite conservar calidad a anchos de bit muy bajos. La relevancia actual radica en que ofrece una via practica para ejecutar un modelo de 3B con capacidades de codigo y agentes en CPU, portatiles y hardware de bajo coste, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer, segun la model card del modelo original no detallada en la informacion proporcionada) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q3_K_S, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base Nanbeige/Nanbeige4.3-3B) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura del modelo base Nanbeige4.3-3B ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card del repositorio cuantizado indica unicamente que el modelo base esta pensado para programacion, uso de herramientas y tareas de multiples pasos, con un modo de razonamiento opcional.

El proceso de cuantizacion si esta documentado: los pesos originales en BF16 se convirtieron primero a GGUF BF16 (conversion sin perdida) y despues se cuantizaron con `llama-quantize`. Los archivos por debajo de Q4 se generaron con una matriz de importancia (imatrix) de aproximadamente 3,3 millones de tokens de calibracion (6.511 fragmentos de 512 tokens), calculada sobre los pesos Q8_0 en 2 GPU T4 y posteriormente fragmentada y fusionada. Esa misma matriz se publica en el repositorio como `imatrix.dat` (~5,5 MB) para que la comunidad pueda generar sus propias cuantizaciones de alta calidad. Cada archivo fue probado con `llama-cli` antes de su publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiquetas chat y conversational).
- Programacion y generacion de codigo, segun la descripcion del modelo base.
- Uso de herramientas (tool calling / function calling), segun la descripcion del modelo base.
- Tareas de multiples pasos (multi-step reasoning).
- Modo de razonamiento opcional (thinking mode), que produce salidas mas largas que el chat estandar.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Ejecucion en dispositivos de borde (CPU y offloading a GPU mediante llama.cpp).
- No se indica soporte de vision ni audio.

## Casos de uso

- Asistente de codigo en portatil o estacion de trabajo sin GPU dedicada: con Q4_K_M (2,57 GB) o Q3_K_M (2,17 GB) el modelo cabe en RAM de un equipo convencional y puede usarse como autocompletado o chat de programacion mediante llama.cpp o LM Studio.
- Integracion en pipelines de CI/CD: el modelo soporta tool calling y tareas multi-paso, por lo que puede ejecutarse con llama-server para revisar diffs, generar mensajes de commit o resumir errores de build en un contenedor sin acceso a GPU.
- Aplicaciones de borde en movil o dispositivo embebido: las variantes IQ3_S (2,00 GB) e IQ2_M (1,66 GB) permiten desplegar un asistente conversacional en hardware con 2-4 GB de RAM disponible, aceptando cierta perdida de calidad en razonamiento.
- Atencion al cliente automatizada en ingles o chino: el modelo esta etiquetado como chat y conversational y soporta conversaciones multi-turno; la ventana de contexto exacta no esta disponible, por lo que habria que validarla antes de usarlo con historiales largos.
- Prototipado rapido de agentes: el modo de razonamiento opcional y el soporte de tool calling permiten construir agentes de varios pasos en local con llama-server y una API compatible con OpenAI (etiqueta endpoints_compatible).
- Investigacion en cuantizacion: el repositorio publica `imatrix.dat` y todos los niveles de cuantizacion, lo que lo convierte en un banco de pruebas para estudiar la degradacion de calidad entre Q8_0, Q4_K_M, IQ3 y IQ2 en un modelo de 3B.
- Generacion de texto archivistico o re-cuantizacion: la variante BF16 (8,34 GB) sirve como referencia de maxima fidelidad para generar nuevas cuantizaciones con `llama-quantize --imatrix`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamano del archivo mas 1-2 GB para la ventana de contexto. Ejemplos: Q8_0 ~4,43 GB + 1-2 GB; Q6_K ~3,42 GB + 1-2 GB; Q4_K_M ~2,57 GB + 1-2 GB; IQ3_S ~2,00 GB + 1-2 GB; IQ2_M ~1,66 GB + 1-2 GB; IQ1_M ~1,27 GB + 1-2 GB.
- GPU recomendadas: no se especifican en la informacion proporcionada. La calibracion de la imatrix se realizo en 2 GPU T4, lo que indica compatibilidad con GPU de gama profesional de NVIDIA.
- GPU de consumo: con Q4_K_M (2,57 GB) o Q3_K_M (2,17 GB) cabe en GPU de consumo con 4-6 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060). Las variantes IQ3 e IQ2 caben en GPU con 2-4 GB.
- Despliegue: llama.cpp (llama-cli, llama-server), LM Studio y Ollama mediante importacion de GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- CPU: el modelo esta disenado para ejecutarse en CPU, con offloading a GPU si el build de llama.cpp lo incluye.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | 4,17B | no disponible | Apache 2.0 | GGUF (16 cuantizaciones) | Enfocado en codigo, tool use y tareas multi-paso; en y zh |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Alucinacion: al ser una re-cuantizacion sin evaluacion adicional, no hay datos que cuantifiquen la tasa de alucinacion; en cuantizaciones de 2 bits o inferiores se esperan errores visibles.
- Degradacion por cuantizacion: la model card advierte de que la calidad cae progresivamente por debajo de 3 bits, de forma mas evidente en razonamiento y codigo. IQ1_M (~1 bit) es experimental y solo para demos.
- Idiomas: solo ingles y chino (en, zh); no hay soporte declarado de espanol.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, lo que impide garantizar conversaciones largas.
- Modo de razonamiento: el thinking mode genera salidas mas largas que el chat estandar, lo que incrementa el consumo de tokens y la latencia.
- Licencia: Apache 2.0, permisiva para uso comercial, pero la responsabilidad del modelo base recae en los autores originales; este repositorio solo aporta las conversiones cuantizadas.
- Produccion: no se ha realizado entrenamiento ni evaluacion adicional mas alla de una prueba de humo con llama-cli; conviene validar en el caso de uso concreto antes de desplegar.
- Compatibilidad: si la carga falla, la model card recomienda actualizar llama.cpp.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niruai/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Instagram de NIRU AI: https://www.instagram.com/niruailab
