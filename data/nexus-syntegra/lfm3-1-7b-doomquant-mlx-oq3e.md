# nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3e

## Resumen

LFM3-1.7B-DoomQuant-MLX-oQ3e es una cuantizacion de 3 bits del modelo LiquidAI/LFM3-1.7B, realizada por nexus-syntegra mediante su metodo DoomQuant y empaquetada en formato MLX para su ejecucion en Macs con chip Apple (M1 o superior). El modelo base, con 1.728.801.536 parametros y una ventana de contexto de 262.144 tokens, esta orientado a generacion de texto conversacional y soporta 16 idiomas, entre ellos el castellano.

La cuantizacion reduce el peso de descarga de 3,46 GB a 0,76 GB (un 78 % menos), manteniendo el 84,0 % de coincidencia con la siguiente palabra elegida por el modelo original. El autor reporta que esta variante queda mas cerca del original que 9 de los 13 archivos MLX publicados que comparo, con una metrica de deriva de 180,9 frente a 0 del modelo sin cuantizar.

Es relevante porque permite ejecutar un modelo de 1,7B con contexto de 262.144 tokens en hardware de consumo Apple, sin instalar dependencias adicionales: es un modelo MLX estandar que mlx-lm carga directamente. Existe ademas una familia de cinco variantes (oQ3e, oQ3.5e, oQ4e, oQ5e y oQ6e) con distintos compromisos entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B; cuantizacion MLX de 3 bits) |
| Parametros totales | 1.728.801.536 (del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits, media de 3,50 bits por parametro (DoomQuant oQ3e) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (herencia del modelo base) |
| Formato de pesos | MLX con safetensors; tamano del repo 0,8 GB (descarga de 0,76 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo original LiquidAI/LFM3-1.7B en la informacion proporcionada. La unica referencia estructural es que se trata de un modelo de 1.728.801.536 parametros y contexto de 262.144 tokens, y que la model card del autor indica que la cuantizacion conserva "los mismos" parametros.

El metodo DoomQuant, segun la model card, prioriza calidad, despues velocidad y despues tamano, y calcula cada version especificamente para su modelo y para el programa que lo ejecuta (en este caso mlx-lm). La evaluacion se realizo cargando el modelo cuantizado y midiendo sobre 279.459 tokens de texto no visto durante el proceso de cuantizacion. No consta informacion sobre uso de RLHF, DPO ni detalles del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento del modelo base LiquidAI/LFM3-1.7B, limitado por la perdida de calidad introducida por la cuantizacion a 3 bits (16 palabras de cada 100 cambian respecto al original).
- Soporte multilingue en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Ejecucion local nativa en Mac con chip Apple M1 o superior mediante mlx-lm y LM Studio.
- Compatibilidad con un servidor API de estilo OpenAI implementado por `mlx_lm.server`.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar `mlx_lm.chat` con el modelo cuantizado permite tener un chatbot privado sin conexion, sin depender de la nube, aprovechando los 262.144 tokens de contexto para conversaciones largas.
- Prototipado rapido de aplicaciones de generacion de texto: el repo pesa 0,76 GB y se carga directamente en mlx-lm, lo que acelera ciclos de iteracion en desarrollo sobre portatiles Apple.
- Servicio de API local para pruebas de integracion: `mlx_lm.server` expone una API compatible con OpenAI en localhost:8080, util para simular un backend de tipo OpenAI en desarrollo sin coste de tokens externos.
- Generacion de texto multilingue en entornos con restricciones de privacidad: al soportar 16 idiomas, incluido el castellano, puede redactar borradores, correos y resumenes en dispositivos personales sin enviar datos a terceros.
- Analisis y resumen de documentos extensos: el contexto de 262.144 tokens permite introducir documentos largos en una sola pasada, aunque la fidelidad reducida a 3 bits puede afectar a tareas de precision.
- Comparacion y evaluacion de cuantizaciones: util para investigadores que quieran medir la degradacion de calidad de oQ3e frente a oQ3.5e, oQ4e, oQ5e y oQ6e en sus propios datos, con las metricas de deriva publicadas como referencia.
- Aplicaciones educativas o de demostracion en hardware modesto: con 0,76 GB de descarga y ejecucion en Apple Silicon, encaja en charlas, talleres y entornos docentes donde el hardware disponible es un Mac.

## Benchmarks y rendimiento

La informacion disponible recoge metricas de fidelidad frente al modelo original, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | oQ3e (este repo) | oQ3.5e | oQ4e | oQ5e | oQ6e | Original |
|---|---:|---:|---:|---:|---:|---:|
| Descarga | 0,76 GB | 0,92 GB | 1,08 GB | 1,24 GB | 1,40 GB | 3,46 GB |
| Misma siguiente palabra, de 100 | 84,0 | No disponible | No disponible | No disponible | No disponible | 100 |
| Palabras cambiadas, de 100 | 16,0 | 9,6 | 6,0 | 3,7 | 2,5 | 0 |
| Deriva (menor es mejor) | 180,9 | 61,7 | 23,5 | 8,87 | 3,73 | 0 |
| Bits por parametro (media) | 3,50 | No disponible | No disponible | No disponible | No disponible | 16 |

El autor indica que, de 13 archivos MLX publicados comparados, esta version quedo mas cerca del original que 9 y empatada con 1, y que 3 quedaron por delante. La evaluacion se realizo sobre 279.459 tokens de texto no visto.

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: la descarga de pesos es de 0,76 GB (3,50 bits por parametro de media). El consumo real de memoria adicional durante la inferencia no esta especificado.
- Hardware soportado: Mac con chip Apple M1 o superior. Las etiquetas indican `mlx`, por lo que requiere Apple Silicon.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple M1 o posterior; no esta indicado para GPU NVIDIA o AMD, que requieren las variantes GGUF o vLLM del mismo autor.
- Opciones de despliegue: mlx-lm (0.32.3.dev0 o posterior, probado en esa version; versiones antiguas pueden no reconocer el modelo), LM Studio, y servidor via `mlx_lm.server` con API de estilo OpenAI en localhost:8080.
- Latencia y throughput: no disponible. La model card no incluye datos de velocidad de generacion ni de memoria maxima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Descarga | Licencia | Plataforma | Fidelidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant-MLX-oQ3e (este) | 1.728.801.536 (base) | 262.144 | 0,76 GB | lfm1.0 | MLX (Apple Silicon) | 84,0 % misma siguiente palabra; deriva 180,9 |
| LFM3-1.7B-DoomQuant-MLX-oQ3.5e | 1.728.801.536 (base) | 262.144 | 0,92 GB | lfm1.0 | MLX | Deriva 61,7 |
| LFM3-1.7B-DoomQuant-MLX-oQ4e | 1.728.801.536 (base) | 262.144 | 1,08 GB | lfm1.0 | MLX | Deriva 23,5 |
| LiquidAI/LFM3-1.7B (original) | 1.728.801.536 | 262.144 | 3,46 GB | lfm1.0 | General | Referencia, deriva 0 |
| DoomQuant GGUF (mismo autor) | 1.728.801.536 (base) | 262.144 | No disponible | lfm1.0 | llama.cpp, Ollama, LM Studio | No disponible |
| DoomQuant W4A16 / W4A16-L / NVFP4 (mismo autor) | 1.728.801.536 (base) | 262.144 | No disponible | lfm1.0 | vLLM (NVIDIA RTX 30+, RTX 50/B200 para NVFP4) | No disponible |

No hay datos disponibles de models comparables de terceros con las mismas caracteristicas en la informacion proporcionada. Las variantes del mismo autor cubren distintas plataformas y niveles de compression; para facilitar la eleccion, la model card recomienda tomar una variante inferior (mas grande) si hay espacio disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad medible: 16 palabras de cada 100 se eligen de forma distinta al modelo original, con una deriva de 180,9. Tareas de precision (codigo, matematicas, hechos raros) pueden degradarse mas que la generacion conversacional general.
- Requiere Apple Silicon: no funciona en GPU NVIDIA/AMD ni en CPU sin GPU sin recurrir a las variantes GGUF del mismo autor.
- Requiere mlx-lm 0.32.3.dev0 o superior; versiones anteriores pueden no reconocer el modelo.
- Riesgo de alucinacion común a los modelos de lenguaje de 1,7B, presumiblemente agravado por la cuantizacion a 3 bits; no se han publicado evaluaciones especificas.
- Sesgos: no hay informacion sobre sesgos del modelo base ni del cuantizado en la documentacion proporcionada.
- Licencia lfm1.0 (etiquetada como "other"): no se detallan las condiciones en la informacion disponible; antes de un uso comercial hay que consultar el archivo LICENSE del repo del modelo base.
- El contexto de 262.144 tokens es nominal; el rendimiento real en ventanas muy largas no esta verificado en la documentacion proporcionada.
- El autor indica que la version de 3 bits fue comparada con 13 archivos MLX publicados y que 3 quedaron por delante, por lo que otras cuantizaciones externas pueden ofrecer mejor relacion tamano/fidelidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ5e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ6e
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante vLLM INT4: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
- Variante vLLM INT4 large: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L
- Variante vLLM NVFP4: enlace truncado en la informacion proporcionada (la model card lo referencia como LFM3-1.7B-DoomQuant-W4A16-NVFP4 o similar)
