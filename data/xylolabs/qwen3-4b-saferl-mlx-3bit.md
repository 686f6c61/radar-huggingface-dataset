# Xylolabs/Qwen3-4B-SafeRL-MLX-3bit

## Resumen

Qwen3-4B-SafeRL-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen3-4B-SafeRL, publicada por Xylolabs. El modelo base es una versión alineada en seguridad de Qwen3-4B, desarrollada por Qwen (Alibaba) mediante aprendizaje por refuerzo con una señal de recompensa híbrida que combina Qwen3Guard-Gen para la detección de contenido inseguro, WorldPM-Helpsteer2 para la evaluación de utilidad y una penalización moderada por rechazos innecesarios. El resultado es un modelo que incrementa de forma notable la tasa de seguridad frente a Qwen3-4B original sin caer en un comportamiento evasivo o de rechazo sistemático.

Esta variante concreta aplica cuantización GPTQ/OBS en MLX con una precisión mixta: 3 bits para las proyecciones de atención y MLP, 4 bits para los embeddings y BF16 para las normalizaciones. El repositorio ocupa 1,7 GB y está pensado para ejecutarse en Apple Silicon mediante `mlx-lm`, lo que permite desplegar un modelo de 4B parámetros en equipos con memoria unificada limitada. Es relevante para desarrolladores que necesitan un modelo conversacional con garantías de seguridad razonables y requisitos de memoria muy bajos en entornos macOS.

La cuantización a 3 bits introduce una degradación medible de la calidad (KL de 0,244 en WikiText-2 frente a 0,002 de la versión de 8 bits), por lo que conviene evaluar el compromiso entre ahorro de memoria y fidelidad antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en MLX con precisión mixta |
| Parametros totales | 4B (modelo base Qwen3-4B-SafeRL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (atención y MLP), 4 bits (embeddings), BF16 (RMSNorm); group_size 64 y 128 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL parte de la arquitectura Qwen3-4B, un transformer decoder-only de 4B parámetros con modos de pensamiento híbridos (think y non-think). El ajuste de seguridad se realizó mediante aprendizaje por refuerzo con una función de recompensa híbrida que optimiza simultáneamente tres objetivos: maximización de seguridad (penalizando contenido inseguro detectado por Qwen3Guard-Gen-4B), maximización de utilidad (evaluada por WorldPM-72B-HelpSteer2) y minimización de rechazos (penalización moderada por rechazos innecesarios identificados por Qwen3Guard-Gen-4B). Este diseño busca evitar el problema habitual de los modelos sobre-alineados que rechazan peticiones benignas.

La cuantización aplicada por Xylolabs utiliza GPTQ/OBS en el framework MLX con un mapa de precisión por grupos de capas: `model.embed_tokens` (con lm_head atado) en 4 bits affine con group_size=128; las proyecciones `q, k, v, o` de self-attention en 3 bits affine con group_size=64; las proyecciones `gate, up, down` del MLP en 3 bits affine con group_size=128; y los pesos de RMSNorm (layernorm, q_norm, k_norm, norm) en BF16. El tamaño final del repositorio es de 1,713 GB, por debajo de 4,5 bits por peso.

## Capacidades

- Generación de texto conversacional en modo chat.
- Razonamiento híbrido: soporta modos think y non-think, con etiquetas think en el modo de razonamiento extendido.
- Razonamiento matemático y resolución de problemas (evaluado en AIME25).
- Generación de código y programación competitiva (evaluado en LiveCodeBench v6).
- Razonamiento científico y de conocimiento avanzado (evaluado en GPQA).
- Alineación de seguridad reforzada frente a prompts dañinos o adversariales, con menor tasa de rechazos innecesarios que el modelo base.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo ocupa 1,7 GB y se ejecuta con `mlx-lm` en Macs con memoria unificada, lo que permite tener un asistente conversacional con alineación de seguridad en portátiles sin GPU dedicada.
- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con un comportamiento de rechazo reducido (5,3 % en WildGuard en modo non-think frente al 12,9 % de Qwen3-4B), lo que mejora la experiencia del usuario en consultas legítimas.
- Moderación y filtrado de contenido: su tasa de seguridad del 98,1 % en WildGuard lo hace adecuado como primera capa de filtrado en pipelines de contenido generado por usuarios.
- Generación de código asistida en entornos de desarrollo locales: con 27,7 % en LiveCodeBench v6 (modo non-think) puede integrarse en editores o scripts de automatización en macOS.
- Prototipado de asistentes con requisitos de seguridad: útil para equipos que necesitan validar flujos conversacionales seguros antes de escalar a modelos mayores, gracias a su bajo coste de memoria.
- Investigación sobre cuantización extrema: el modelo sirve como caso de estudio del compromiso entre compresión a 3 bits y degradación de calidad (KL de 0,244 frente a 0,002 en 8 bits), útil para evaluar técnicas de cuantización.
- Educación y demostraciones offline: al caber en memoria de un portátil, permite ejecutar demostraciones de IA conversacional sin conexión ni infraestructura cloud.

## Benchmarks y rendimiento

Datos de precisión de la cuantización (comparados con la referencia PyTorch BF16 en WikiText-2 80x512, chat 39x512 y prosa held-out 40x512; decodificación greedy en mlx-lm):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 1,713 | 0,244273 | 80,23 % | 0,210908 | 82,47 % | 0,220540 | 79,49 % | 6/7 |
| MLX 4-bit | 2,318 | 0,064354 | 88,68 % | 0,061976 | 90,41 % | 0,066913 | 88,16 % | 6/7 |
| MLX 6-bit | 3,366 | 0,004809 | 96,97 % | 0,004280 | 97,65 % | 0,004101 | 97,15 % | 7/7 |
| MLX 8-bit | 4,274 | 0,002046 | 97,74 % | 0,001606 | 98,28 % | 0,002007 | 97,58 % | no disponible |

Rendimiento del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (según la model card del base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (Winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,7 GB solo para los pesos en 3 bits; el uso real en memoria unificada debe sumar KV cache y overhead de mlx-lm, no cuantificado en la información disponible.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX está orientado específicamente a este hardware.
- Compatibilidad con GPU consumer NVIDIA: no aplicable directamente, ya que el formato es MLX y no GGUF; para NVIDIA habría que usar la versión original en safetensors con transformers o convertir a otro formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-3bit --prompt "Hello"`), Model Zoo de Xylolabs; vLLM, llama.cpp, Ollama y TGI no están indicados para este formato en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-MLX-3bit | 4B | no disponible | top-1 ~80-82 % frente a BF16; answer check 6/7 | Apache 2.0 | MLX, safetensors |
| Qwen3-4B-SafeRL-MLX-4bit | 4B | no disponible | top-1 ~88-90 %; answer check 6/7 | Apache 2.0 | MLX, safetensors |
| Qwen3-4B-SafeRL-MLX-8bit | 4B | no disponible | top-1 ~97-98 %; answer check no disponible | Apache 2.0 | MLX, safetensors |
| Qwen3-4B-SafeRL (base) | 4B | no disponible | Safety Rate 98,1 % (WildGuard, non-think) | Apache 2.0 | safetensors, transformers |

## Limitaciones y advertencias

- Degradación de calidad notable: la cuantización a 3 bits reduce la coincidencia top-1 hasta ~80 % frente a la referencia BF16 y multiplica por más de 100 la KL en WikiText-2 (0,244 frente a 0,002 en 8 bits); no es recomendable para tareas que exijan alta fidelidad.
- Riesgo de alucinación: inherente a los modelos de 4B parámetros y acentuado por la cuantización agresiva.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos de Qwen3-4B y del proceso de RL con Qwen3Guard.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe homogéneo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; conviene revisar las condiciones del modelo base Qwen3-4B-SafeRL y de los modelos de recompensa utilizados en el entrenamiento (Qwen3Guard, WorldPM) si se redistribuye.
- Compatibilidad: requiere `transformers>=4.51.0` para el modelo base y `mlx-lm` para esta cuantización; no es portable a CUDA sin reconversión.
- Caveat de producción: el formato MLX limita el despliegue a hardware Apple; para servidores NVIDIA o Linux con GPU habría que usar el modelo base o generar una cuantización GGUF/AWQ equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe técnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Variantes de cuantización: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit, https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Paper referenciado (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
