# Slomin/Qwen4-35B-A3B-Potato-Ternary

## Resumen

Qwen4-35B-A3B-Potato-Ternary es una cuantizacion ternaria del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Slomin el 14 de diciembre de 2026. Cada peso de los expertos se reduce a uno de tres valores (-1, 0 o +1) multiplicados por una escala, lo que comprime el modelo en un unico fichero GGUF de 12,7 GB: 8,5 GB de pesos y 4,2 GB de tabla de n-gramas leida del disco bajo demanda.

El modelo mantiene la arquitectura MoE subyacente del original, con 35B de parametros totales y 3B activos por token, y admite longitud de contexto de hasta 96K tokens segun el comando de ejemplo del autor. La relevancia practica es que comprime un modelo de 59,1 GB en FP8 (8 bits) hasta 8,5 GB con 1,69 bits por peso en los expertos, a costa de una perdida medida de precision en benchmarks, mientras aumenta el rendimiento en tarjetas consumer como la RTX 3090.

El repositorio incluye tambien un fichero de vision opcional (`mmproj-Qwen4-35B-A3B-Potato-Ternary-Q4_0.gguf`, 265 MB) que aporta el codificador visual del modelo original en 4 bits (no ternario). La cuantizacion requiere un build especifico de llama.cpp con tipos tensoriales ternarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen4-35B-A3B) con cuantizacion ternaria de expertos |
| Parametros totales | 35B (55.518.065.792 de pesos completos segun metadatos Hub) |
| Parametros activos | 3B (arquitectura A3B del modelo base) |
| Longitud de contexto | Hasta 98304 tokens (ejemplo de ejecucion del autor) |
| Tipos de cuantizacion | 1.58-bit / ternario (-1, 0, +1 con escala); expertos a 1,69 bits por peso; codificador visual en Q4_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 12,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos por token. La cuantizacion ternaria sustituye cada peso de los expertos por un valor en {-1, 0, +1} multiplicado por una escala, alcanzando 1,69 bits por peso en los 32,2B de parametros de expertos. Los pesos no expertos mantienen otra precision (no detallada) y el codificador visual opcional se conserva en Q4_0 (4 bits).

No se proporciona informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni metodos de alineacion (RLHF/DPO) en la informacion disponible; dicha informacion corresponde al modelo base. Se reporta una divergencia KL de 0,42 respecto a las probabilidades del siguiente token del modelo completo FP8 en wikitext-2, con coincidencia del top token en el 74,8% de las posiciones. La inferencia usa una tabla de n-gramas de 4,2 GB leida del disco bajo demanda (esquema de decodificacion especulativa del build de llama.cpp).

## Capacidades

- Generacion de texto, razonamiento y resolucion de problemas (modo thinking disponible; ver benchmarks con y sin thinking).
- Matematicas y razonamiento numerico (GSM8K al 94,8% sin thinking).
- Codigo: no se reportan datos especificos de benchmarks de generacion de codigo.
- Tool calling / function calling: BFCL v4 de un turno al 73,3%.
- Multilingue limitado a ingles (en) y chino (zh).
- Vision opcional: con el fichero `mmproj-...-Q4_0.gguf` (265 MB) acepta imagenes; el autor reporta un rendimiento comparable al modelo completo para "que hay en la imagen" y peor para leer texto y graficos.
- Conversacional multi-turno (pipeline text-generation, tag conversational).
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Despliegue local con un LLM de 35B MoE en tarjetas consumer: el fichero de 12,7 GB y el consumo de 11,3 GB de VRAM en una RTX 3090 en el ejemplo del autor permiten ejecutar un modelo de 35B parametros en hardware de gama alta consumer, algo inviable con los pesos completos (59,1 GB en FP8).
- Inferencia sobre CPU sin GPU: segun el autor, en un Ryzen 9 5900X se obtienen 43 tokens/s de prompt y 15 tokens/s de decodificacion usando 6-8 GB de RAM, adecuado para estaciones de trabajo sin GPU dedicada.
- Servicio multi-usuario con 8 peticiones concurrentes: el autor reporta 200-260 tokens/s agregados con 8 peticiones simultaneas en la RTX 3090 limitada a 280 W, adecuado para consumo interno con varios usuarios.
- Asistente conversacional de contexto largo: con ventana de hasta 98304 tokens y 8 slots de 12288 tokens en el ejemplo de ejecucion, puede gestionar conversaciones multi-turno o documentos extensos con varias sesiones en paralelo.
- Automatizacion de tool calling: BFCL v4 single-turn al 73,3% frente al 75,6% del modelo completo (perdida de 2,3 puntos), viable para pipelines de agentes simples en entornos con recursos limitados.
- Razonamiento matematico estructurado: GSM8K al 94,8% (sin thinking) y 95,2% (con thinking) permiten usar el modelo para asistencia en tareas cuantitativas con calidad cercana al modelo completo.
- Analisis de imagenes en local: con el fichero mmproj de 265 MB, puede describir escenas e imagenes en entornos sin conexion, aunque el autor advierte que lee texto y graficos con menor precision que el modelo completo.

## Benchmarks y rendimiento

Resultados reportados por el autor (una ejecucion por prompt, con ajustes de muestreo de la model card de Qwen4, thinking off salvo indicacion):

| Test | Potato-Ternary | Modelo completo (FP8) |
|---|---|---|
| MMLU-Pro (2000 preguntas) | 62,1% | 70,7% |
| GSM8K (1319 preguntas) | 94,8% | 96,7% |
| MMLU-Pro, thinking on (500 preguntas) | 65,6% | 81,0% |
| GSM8K, thinking on (250 preguntas) | 95,2% | 97,2% |
| Tool calls BFCL v4, un turno (2351 items) | 73,3% | 75,6% |
| KL divergence vs. FP8 (wikitext-2) | 0,42 | - |
| Coincidencia top token | 74,8% | - |

Rendimiento segun el autor:

| Maquina | Prompt | Decode | Memoria |
|---|---|---|---|
| RTX 3090 (limitada a 280 W) | 3150 tokens/s | 117 tokens/s | 11,3 GB VRAM con 8 slots de 12288 tokens |
| Misma tarjeta, 8 peticiones simultaneas | - | 200-260 tokens/s totales | - |
| Ryzen 9 5900X sin GPU | 43 tokens/s | 15 tokens/s | 6-8 GB RAM |

## Requisitos de hardware

- VRAM estimada en inferencia: 11,3 GB en RTX 3090 con 8 slots de 12288 tokens (contexto total 98304 tokens), segun el autor.
- GPU recomendadas: RTX 3090 (medida por el autor); por tamaño de pesos (8,5 GB + tabla de 4,2 GB), deberia caber en tarjetas consumer con 12 GB o mas de VRAM.
- Cabe en GPU consumer: si, segun la medicion del autor en RTX 3090.
- Opciones de despliegue: llama.cpp con build especifico (rama `qwen4-ternary` del repositorio potato-os/llama.cpp). CUDA y CPU x86 probados; Vulkan no probado; Metal sin soporte para estos tipos tensoriales. Comando del autor: `llama-server -m Qwen4-35B-A3B-Potato-Ternary.gguf -ngl 99 -fa on -ot per_layer_token_embd=CPU --lazy-mode on -c 98304 -np 8 --jinja --reasoning-format auto`.
- Vision: requiere anadir `--mmproj mmproj-Qwen4-35B-A3B-Potato-Ternary-Q4_0.gguf` (265 MB extra).
- Latencia y throughput: 117 tokens/s de decode y 3150 tokens/s de prompt en RTX 3090 a 280 W; 15 tokens/s de decode en Ryzen 9 5900X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Slomin/Qwen4-35B-A3B-Potato-Ternary | 35B totales, 3B activos | hasta 98304 tokens | apache-2.0 | GGUF en HF (1092 descargas) | MMLU-Pro 62,1%, GSM8K 94,8%, BFCL 73,3% |
| Qwen/Qwen4-35B-A3B (completo FP8) | 35B totales, 3B activos | no disponible | apache-2.0 | HF (modelo base) | MMLU-Pro 70,7%, GSM8K 96,7%, BFCL 75,6% |
| Alternativas ternarias de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es contra su propio modelo base: en formato FP8 ocupa 59,1 GB frente a 12,7 GB del GGUF ternario, con perdidas de 8,6 puntos en MMLU-Pro sin thinking, 15,4 puntos en MMLU-Pro con thinking y 1,9 puntos en GSM8K. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida significativa de precision en razonamiento complejo: MMLU-Pro con thinking cae de 81,0% a 65,6% (-15,4 puntos), mayor que sin thinking (-8,6 puntos).
- Divergencia KL de 0,42 frente al modelo FP8 y solo 74,8% de coincidencia en el top token, lo que implica degradacion en tareas sensibles a la distribucion de probabilidades.
- Idiomas: solo en y zh; no se reporta soporte de castellano ni otros idiomas.
- Vision degradada: lee peor texto y graficos que el modelo completo; el codificador visual esta en Q4_0 (no ternario) y el autor indica que los numeros de evaluacion de vision aun estan pendientes.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales reportadas; aun asi, verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si hay terminos de uso asociados.
- Requiere un build especifico de llama.cpp (rama `qwen4-ternary` de potato-os/llama.cpp); no funciona con builds estandar ni con Metal (sin tipos ternarios). Vulkan no ha sido probado.
- La tabla de n-gramas de 4,2 GB se lee del disco bajo demanda, por lo que el rendimiento depende del almacenamiento (no se detalla si necesita SSD).
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks del autor usan una sola ejecucion por prompt, sin intervalos de confianza.
- El modelo es una cuantizacion no oficial de la comunidad (v0.1, usuario Slomin), no un lanzamiento de Qwen; no hay garantia de mantenimiento ni actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Slomin/Qwen4-35B-A3B-Potato-Ternary
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de llama.cpp con soporte ternario: https://github.com/potato-os/llama.cpp/tree/qwen4-ternary
- Imagen de cabecera del repo: https://huggingface.co/Slomin/Qwen4-35B-A3B-Potato-Ternary/resolve/main/Qwen4-35B-A3B-Potato-Ternary-header.jpg
