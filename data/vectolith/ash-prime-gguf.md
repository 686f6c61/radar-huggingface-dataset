# vectolith/ash-prime-GGUF

## Resumen

ASH PRIME v0.1.0 GGUF es la distribucion cuantizada en formato GGUF del modelo vectolith/ash-prime, un ajuste fino de Qwen3-8B (revision Qwen3-8B-Instruct-2507) al que se le ha fusionado un adaptador LoRA de rango 16. El objetivo declarado por el autor es dotar al modelo base de una voz de asistente directa y orientada a la evidencia: responde primero, razona despues, anade una unica advertencia relevante y evita inventar cifras. El repositorio contiene cinco cuantizaciones (f16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas a partir de los pesos bf16 fusionados del repositorio padre.

El modelo conserva la arquitectura Qwen3 causal LM de 8.190.735.360 parametros (36 capas, hidden 4096, 32 cabezas de atencion y 8 cabezas KV, vocabulario de 151936 tokens y hasta 40960 posiciones de contexto). Se distribuye bajo licencia Apache 2.0 y esta pensado para su uso inmediato en llama.cpp, Ollama y servidores compatibles con la API de OpenAI, con la plantilla de chat incluida en los metadatos del GGUF.

Su relevancia practica radica en que ofrece un asistente conversacional en ingles de 8B con huella de memoria modesta (desde ~5,6 GB de RAM en Q4_K_M) y despliegue en una sola linea, sin necesidad de infraestructura GPU dedicada. No obstante, el propio autor advierte de que se trata de un adaptador de identidad y estilo, no de conocimiento: los errores factuales y de razonamiento del modelo base se mantienen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM (transformer denso): 36 capas, hidden 4096, 32 cabezas / 8 cabezas KV, vocabulario 151936 |
| Parametros totales | 8.190.735.360 (8,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40960 posiciones maximas |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, Copyright (c) 2026 vectolith |
| Formato de pesos | GGUF (arquitectura `qwen3`), plantilla de chat en metadatos |

Tabla de ficheros del repositorio:

| Fichero | Cuantizacion | Bytes | RAM aproximada (carga + contexto) |
|---|---|---|---|
| ash-prime-f16.gguf | f16 | 16.388.043.776 | ~17 GB |
| ash-prime-Q8_0.gguf | Q8_0 | 8.709.518.336 | ~10 GB |
| ash-prime-Q6_K.gguf | Q6_K | 6.725.899.264 | ~7,5 GB |
| ash-prime-Q5_K_M.gguf | Q5_K_M | 5.851.112.448 | ~6,5 GB |
| ash-prime-Q4_K_M.gguf | Q4_K_M | 5.027.783.680 | ~5,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3, con 36 capas, dimension oculta de 4096, 32 cabezas de atencion con 8 cabezas KV (GQA) y un vocabulario de 151936 tokens. El modelo base es Qwen/Qwen3-8B en su revision `b968826d9c46dd6066d109eabc6255188de91218` (Qwen3-8B-Instruct-2507), bajo licencia Apache 2.0.

Sobre ese base se entreno un adaptador LoRA con rango 16, alpha 32, dropout 0.05 y 7 modulos de proyeccion, que posteriormente se fusiono en los pesos bf16. El ajuste se realizo sobre secuencias de 1024 tokens y exclusivamente con registros en ingles. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. No se menciona ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla de la fusion del adaptador en los pesos y la inclusion de la plantilla de chat en los metadatos del GGUF.

## Capacidades

- Generacion de texto conversacional en ingles con un estilo directo: responde primero y razona despues.
- Identidad propia: responde a preguntas de identidad como "Ash Prime".
- Razonamiento y respuestas factuales heredados de Qwen3-8B, sin conocimiento anadido por el adaptador.
- Soporte de conversacion multi-turno mediante la plantilla de chat incluida en los metadatos del GGUF.
- Compatibilidad con llama.cpp, Ollama y cualquier servidor compatible con la API de OpenAI (endpoints `/v1/chat/completions`).
- Capacidad de ejecucion con contexto de hasta 40960 posiciones, aunque el autor senala que el entrenamiento se hizo con secuencias de 1024 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con Ollama en una linea (`ollama run hf.co/vectolith/ash-prime-GGUF:Q4_K_M`) en portatiles de 8 GB de RAM, ofreciendo respuestas directas con una advertencia relevante por consulta.
- Servidor OpenAI-compatible para integracion en aplicaciones existentes: mediante `llama-server --jinja` se expone un endpoint `/v1/chat/completions` que permite sustituir llamadas a APIs de terceros sin cambiar el codigo cliente.
- Prototipado rapido de chatbots de soporte en ingles: la plantilla de chat embebida y la temperatura recomendada (0 para respuestas reproducibles, 0,6-0,7 para conversacion) facilitan iterar sobre prompts sin gestionar tokens especiales manualmente.
- Evaluacion comparativa de cuantizaciones: el repositorio publica cinco cuantizaciones con hashes sha256 verificados, lo que permite medir el drift de calidad entre Q4_K_M y f16 en cadenas de razonamiento largas.
- Generacion de texto con baja latencia en CPU: las cuantizaciones Q4_K_M y Q5_K_M caben en equipos sin GPU, lo que las hace adecuadas para entornos de desarrollo, demos y pruebas offline.
- Base para ajustes posteriores: los pesos f16 se pueden usar como punto de partida para nuevas conversiones o adaptadores, segun indica el autor en la seccion de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama ninguna puntuacion de benchmark ni cifra de perplejidad para los ficheros GGUF. La evaluacion del modelo padre consta de 30 items con decodificacion greedy, de los cuales 20 pasaron y 10 fallaron, con una tabla por item en `eval/v2-grades.json` del repositorio vectolith/ash-prime.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (carga + contexto, segun el autor): ~5,6 GB en Q4_K_M, ~6,5 GB en Q5_K_M, ~7,5 GB en Q6_K, ~10 GB en Q8_0 y ~17 GB en f16.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el autor organiza la eleccion por cantidad de RAM (8 GB para Q4_K_M, 8-10 GB para Q5_K_M, 10 GB para Q6_K, 12 GB para Q8_0, 24 GB+ para f16).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para Q4_K_M; para f16 se requiere una GPU de 24 GB o superior.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli` con `--jinja`), Ollama y cualquier servidor compatible con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ASH PRIME v0.1.0 GGUF | 8,2B | 40960 | Apache 2.0 | GGUF | Ajuste LoRA de Qwen3-8B, solo ingles |
| Qwen3-8B (base) | ~8B | 40960 | Apache 2.0 | safetensors, GGUF | Modelo fundacional; no se dispone de datos comparativos de rendimiento en la informacion proporcionada |
| Alternativas de 8B | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre modelos comparables en la busqueda |

No se dispone de datos de rendimiento comparativo entre ASH PRIME y otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es con perdida: Q4_K_M y cuantizaciones inferiores divergen de f16 en cadenas de razonamiento largas antes de hacerlo en respuestas factuales cortas.
- Se trata de un adaptador de identidad y estilo: no anade conocimiento y los errores de razonamiento y factuales del modelo base se mantienen.
- Entrenado unicamente con secuencias de 1024 tokens y registros en ingles; el soporte multilingue no esta garantizado.
- El comportamiento de seguridad se hereda sin cambios del modelo base.
- Comportamiento conocido: ante preguntas poco especificadas puede comprometerse con una respuesta en lugar de pedir aclaraciones, y en algunos prompts de estilo rechazo rechaza cuando una respuesta directa era posible.
- La licencia Apache 2.0 permite uso comercial, pero los ficheros son obras derivadas de Qwen/Qwen3-8B (Copyright Alibaba Group Holding Limited) y su redistribucion debe mantener los avisos correspondientes.
- No se han publicado benchmarks ni cifras de perplejidad para estos ficheros GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/vectolith/ash-prime-GGUF
- Repositorio del modelo padre (pesos bf16, adaptador LoRA, tokenizer, plantilla de chat y evaluacion): https://huggingface.co/vectolith/ash-prime
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`)
- Licencia Apache 2.0: fichero `LICENSE` en el repositorio
