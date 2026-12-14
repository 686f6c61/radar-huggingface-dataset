# Slomin/Qwen4-35B-A3B-Potato-Ternary

## Resumen

Qwen4-35B-A3B-Potato-Ternary es una cuantización ternaria (1,58 bits por peso) del modelo MoE Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Slomin en Hugging Face. Todos los pesos de los expertos se reducen a valores {-1, 0, +1} multiplicados por una escala, lo que comprime el modelo a un único archivo GGUF de 12,7 GB frente a los 59,1 GB que ocupa la versión completa en FP8. El modelo base tiene 55.518.065.792 parámetros totales según los metadatos del Hub, de los cuales 32,2 B corresponden a pesos de expertos cuantizados a 1,69 bits por peso.

La propuesta es relevante porque demuestra que un MoE de gran tamaño puede ejecutarse en una GPU de consumo (RTX 3090 con 11,3 GB de VRAM) manteniendo una calidad competitiva: 62,1 % en MMLU-Pro y 94,8 % en GSM8K sin modo de razonamiento, frente al 70,7 % y 96,7 % del modelo completo. Requiere una build de llama.cpp con los tipos tensoriales ternarios específicos de este archivo. Es un modelo solo de texto, con soporte para inglés y chino, publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), cuantización ternaria |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | 35B-A3B según el nombre del modelo; no se detalla el número exacto de activos en la model card |
| Longitud de contexto | 98.304 tokens (valor usado en el comando de ejemplo con `-c 98304`) |
| Tipos de cuantizacion | Ternaria (1,58 bits, valores -1/0/+1 con escala); pesos de expertos a 1,69 bits por peso |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único de 12,7 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un modelo de mezcla de expertos. La cuantización ternaria sustituye cada peso de experto por un valor en {-1, 0, +1} multiplicado por un factor de escala, logrando 1,58 bits por peso en el conjunto y 1,69 bits por peso en los expertos (32,2 B de parámetros). El archivo GGUF incluye además una tabla de n-gramas de 4,2 GB (3,87 GiB) que se lee de disco bajo demanda, lo que explica que el archivo completo ocupe 12,7 GB mientras que el modelo en memoria son 8,5 GB (7,95 GiB).

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la model card proporcionada. La cuantización se evaluó frente a la versión FP8 de Qwen con divergencia KL de 0,42 en wikitext-2 y coincidencia del token top-1 del 74,8 %. La inferencia requiere una build de llama.cpp con los tipos tensoriales ternarios específicos del archivo.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo de pensamiento (thinking) activable o desactivable; la model card indica ajustes de muestreo distintos para cada modo.
- Razonamiento matemático (evaluado en GSM8K).
- Conocimiento general y de dominio (evaluado en MMLU-Pro).
- Llamada a herramientas (tool calling), evaluado con BFCL v4 en modo de un solo turno.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Formato de chat con plantilla Jinja (`--jinja`) y formato de razonamiento automático (`--reasoning-format auto`).
- Solo texto: no se mencionan capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional en local para estaciones de trabajo con una única GPU de consumo: el modelo cabe en 11,3 GB de VRAM en una RTX 3090 con 8 slots de 12.288 tokens, lo que permite atender múltiples sesiones concurrentes (200-260 tokens/s agregados con 8 peticiones).
- Generación de código y matemáticas en entornos con recursos limitados: con 94,8 % en GSM8K sin modo thinking, es adecuado para resolver problemas matemáticos paso a paso en pipelines offline donde no hay acceso a GPU de datacenter.
- Despliegue en CPU para prototipado y pruebas: en un Ryzen 9 5900X sin GPU alcanza 43 tokens/s de prompt y 15 tokens/s de decodificación con 6-8 GB de RAM, suficiente para demos y desarrollo.
- Evaluación de técnicas de cuantización extrema: sirve como referencia para investigadores que estudian el impacto de la cuantización ternaria en modelos MoE, con métricas publicadas de divergencia KL y coincidencia top-1 frente al modelo completo.
- Servidor de inferencia con llama.cpp (`llama-server`) para aplicaciones internas: el comando de ejemplo con `-np 8` y contexto de 98.304 tokens permite atender varias peticiones concurrentes con tool calling (73,3 % en BFCL v4).
- Agentes con razonamiento multi-paso en inglés o chino: el modo thinking mejora MMLU-Pro de 62,1 % a 65,6 % y GSM8K de 94,8 % a 95,2 %, útil para tareas que requieren cadena de razonamiento aunque con mayor coste de latencia.
- Experimentación con modelos de 35B activos en hardware de consumo: al reducir el modelo a 8,5 GB en memoria, permite probar arquitecturas MoE grandes sin infraestructura de datacenter.

## Benchmarks y rendimiento

| Test | Este modelo | Modelo completo (FP8) |
|---|---|---|
| MMLU-Pro, 2.000 preguntas | 62,1 % | 70,7 % |
| GSM8K, 1.319 preguntas | 94,8 % | 96,7 % |
| MMLU-Pro, thinking on, 500 preguntas | 65,6 % | 81,0 % |
| GSM8K, thinking on, 250 preguntas | 95,2 % | 97,2 % |
| Tool calls (BFCL v4, un turno, 2.351 ítems) | 73,3 % | 75,6 % |

Divergencia KL frente a las probabilidades next-token del modelo completo en wikitext-2: 0,42; mismo token top-1 el 74,8 % de las veces.

Rendimiento de inferencia:

| Máquina | Prompt | Decode | Memoria |
|---|---|---|---|
| RTX 3090 limitada a 280 W | 3.150 tokens/s | 117 tokens/s | 11,3 GB VRAM con 8 slots de 12.288 tokens |
| Misma tarjeta, 8 peticiones simultáneas | no disponible | 200 a 260 tokens/s en total | no disponible |
| Ryzen 9 5900X, sin GPU | 43 tokens/s | 15 tokens/s | 6 a 8 GB RAM |

## Requisitos de hardware

- VRAM estimada: 11,3 GB en una RTX 3090 con 8 slots de 12.288 tokens; el modelo en memoria ocupa 8,5 GB (7,95 GiB) más la tabla de n-gramas de 4,2 GB leída de disco bajo demanda.
- GPU recomendadas: RTX 3090 (datos medidos); no se proporcionan mediciones para A100, H100 u otras tarjetas.
- Cabe en GPU de consumo: sí, en RTX 3090 con 11,3 GB de VRAM; no se confirma para tarjetas con menos memoria.
- Opciones de despliegue: llama.cpp con soporte para los tipos tensoriales ternarios del archivo (`llama-server` con `-ngl 99 -fa on -ot per_layer_token_embd=CPU --lazy-mode on -c 98304 -np 8 --jinja --reasoning-format auto`); también ejecutable en CPU.
- Latencia y throughput: 117 tokens/s de decodificación en RTX 3090 a 280 W; 15 tokens/s en Ryzen 9 5900X sin GPU; 3.150 tokens/s de prompt en GPU y 43 tokens/s en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Potato-Ternary | 55,5 B totales (32,2 B expertos a 1,69 bits) | 98.304 tokens | Apache-2.0 | GGUF ternario, 12,7 GB | MMLU-Pro 62,1 %, GSM8K 94,8 % |
| Qwen4-35B-A3B (FP8, modelo base) | 55,5 B totales | no disponible en la información proporcionada | Apache-2.0 | FP8, 59,1 GB | MMLU-Pro 70,7 %, GSM8K 96,7 % |
| Otras cuantizaciones del Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 (heredada) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE cuantizados en ternario) en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad frente al modelo completo: 8,6 puntos en MMLU-Pro sin thinking (62,1 % frente a 70,7 %) y 15,4 puntos con thinking (65,6 % frente a 81,0 %), lo que supone una degradación notable en tareas de conocimiento.
- El modo thinking no aporta mejoras significativas en GSM8K (94,8 % a 95,2 %) y solo 3,5 puntos en MMLU-Pro, con mayor coste de latencia.
- Requiere una build específica de llama.cpp con los tipos tensoriales ternarios del archivo; la model card indica que el release se enlazará, pero no está disponible en la información proporcionada.
- Solo admite inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Modelo solo de texto: sin capacidades de visión ni audio.
- La tabla de n-gramas de 4,2 GB se lee de disco bajo demanda, lo que puede introducir latencia dependiente del almacenamiento.
- Riesgo de alucinación no cuantificado en la model card; la divergencia KL de 0,42 y la coincidencia top-1 del 74,8 % indican desviaciones respecto al modelo completo.
- Licencia Apache-2.0 heredada del modelo base; no se indican restricciones adicionales, pero conviene verificar los términos del modelo base Qwen4-35B-A3B.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la versión es v0.1, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Slomin/Qwen4-35B-A3B-Potato-Ternary
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
