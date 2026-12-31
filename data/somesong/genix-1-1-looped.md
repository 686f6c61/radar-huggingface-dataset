# SomeSong/genix-1.1-looped

## Resumen

Genix-1.1-looped (LHT-80-Code) es un modelo de lenguaje de 1.409 millones de parámetros desarrollado por SomeSong como evolución de Genix-1.0-looped. Se trata de un transformer "looped" de 80 bloques con pesos compartidos (weight tying) en dos iteraciones, con un total de 160 pasadas por token, y con un Code Intelligence Module (CIM) insertado en cada bloque. Su especialización declarada es la generación de código creativo Three.js, WebGL y HTML, con soporte de indonesio e inglés.

El modelo parte de los 24 layers de Genix-1.0-merged-v3b, que a su vez deriva de Qwen2.5-0.5B-Instruct, y los replica cíclicamente hasta 80 bloques aplicando ReZero escalonado: los 24 primeros bloques conservan `residual_scale = 1,0` y los 56 restantes arrancan en 0,005. La relevancia actual es más experimental que práctica: el autor documenta explícitamente que la mejora medible se concentra en la loss de SFT (−25,5%) y en la sonda de sintaxis profunda, pero no en la calidad del HTML generado, que se mantiene prácticamente igual que en la versión anterior.

El checkpoint se publica en formato safetensors con código remoto personalizado (`trust_remote_code=True`), ocupa 2,8 GB en el Hub y no dispone todavía de soporte para KV cache, GGUF ni llama.cpp, lo que limita su uso a entornos de investigación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped de 80 bloques con pesos compartidos (2 iteraciones, ACT halting por token) y patron hibrido `[global, local, recurrent, local] × 20` |
| Parametros totales | 1.409.267.593 (1,409 B) |
| Parametros activos | No aplica (no es MoE). Parametros entrenados: 80,29 M |
| Longitud de contexto | No disponible (entrenamiento con seq 384) |
| Tipos de cuantizacion | No disponible (solo bf16 documentado en el autor) |
| Idiomas soportados | Bahasa Indonesia e ingles (segun la model card) |
| Licencia | No disponible en metadatos del Hub; derivado de Qwen2.5-0.5B-Instruct (Apache-2.0) y de la documentacion de three.js (MIT) |
| Formato de pesos | safetensors con codigo remoto (`genix_looped_code`, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 80 bloques que replica cíclicamente los 24 layers de Genix-1.0-merged-v3b. La disposición de atención sigue el patrón `[global, local, recurrent, local] × 20`, lo que da 20 bloques globales, 40 locales y 20 recurrentes. Sobre esa base se aplica un esquema de looped depth con dos iteraciones de pesos atados (tied) y halting por token mediante ACT (Adaptive Computation Time), con `loop_scale` inicial de 0,01 y valor final de 0,0077. Cada bloque incorpora un Code Intelligence Module (CIM) compuesto por tres piezas: un adaptador LoRA de rango 8 sobre `q, k, v, o, gate, up, down` (aproximadamente 14,7 M parámetros en total), un Code-Intent FiLM con 8 intenciones de código que aplica scale y shift por token sobre la FFN de cada bloque, y una Deep Code-Syntax Probe de 8 clases (`whitespace`, `html_tag`, `js_keyword`, `three_api`, `string`, `number_color`, `operator`, `prose_other`) conectada a la salida del bloque 80 con una auxiliary loss de λ = 0,03.

El entrenamiento se realizó sobre un corpus combinado de `genix_html_v4`, `genix_html_v3b`, `genix_github_sft` y `genix_sft_v2` (1.881 pares únicos) más 600 fragmentos de `genix_pretrain` (documentación y código fuente de Three.js), lo que suma 2.357 muestras de entrenamiento y 124 de validación, 849.211 tokens y secuencia de 384. Las etiquetas de sintaxis de 8 clases se generaron mediante heurísticas de offset de token en `scripts/prepare_data.py`. El ajuste se llevó a cabo en una T4 de 15,64 GB en bf16 con gradient checkpointing, AdamW con lr 1,5e-4 y scheduler coseno, batch efectivo de 8 y 100 pasos (aproximadamente 57 minutos), con la loss bajando de 1,4107 a 0,8579 en entrenamiento y 0,9142 en validación.

## Capacidades

- Generación de código HTML, JavaScript y Three.js orientada a escenas WebGL autocontenidas en un único archivo HTML.
- Generación de texto en indonesio e inglés, con prompts de chat en formato estilo ChatML (`<|im_start|>`).
- Razonamiento multi-paso dentro de la arquitectura looped (160 pasadas por token), con halting adaptativo por token.
- Supervisión interna de sintaxis de código mediante la Deep Code-Syntax Probe de 8 clases.
- Adaptación de intención de código por token mediante FiLM (8 intenciones distintas).
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Generación de demos interactivas de Three.js: el modelo produce un archivo HTML completo con escena WebGL a partir de una descripción en lenguaje natural, lo que permite prototipar visualizaciones 3D en minutos sin escribir el boilerplate.
- Prototipado de shaders y efectos WebGL: la especialización en `three_api` y en tokens de color y número facilita generar fragmentos con parámetros de materiales, luces y cámaras razonables.
- Educación en programación gráfica: como genera HTML autocontenido y comentado, sirve como material didáctico para introducir escenas 3D en el navegador.
- Investigación sobre arquitecturas looped: el checkpoint y el `ARCHITECTURE.md` permiten reproducir y extender experimentos de pesos atados, ACT halting y ReZero escalonado.
- Estudio de adaptadores de dominio por bloque: el CIM con LoRA + FiLM + sonda de sintaxis es un caso concreto para investigar cómo inyectar conocimiento de dominio en cada capa sin reentrenar el modelo completo.
- Evaluación de sondas de sintaxis: la Deep Code-Syntax Probe permite medir consistencia estructural de código generado, útil en pipelines de análisis de salidas de modelos.
- Generación de snippets HTML para documentación técnica: el modelo puede producir ejemplos mínimos de uso de APIs de Three.js que luego se revisan manualmente.

## Benchmarks y rendimiento

| Metrica | Genix-1.0-looped | Genix-1.1-looped |
|---|---:|---:|
| Held-out SFT loss (60 muestras) | 1,2276 | 0,9142 (−25,5%) |
| Puntuacion de completitud HTML (8 prompts held-out, 9 criterios) | 0,736 | 0,723 (equivalente; 1 criterio de diferencia sobre 72) |
| Deep Code-Syntax Probe, bloque 1 → bloque 80 | — | 0,4184 → 0,6252 (media 0,579) |
| Parametros totales / entrenados | 494 M / ~8,8 M | 1,409 B / 80,29 M |
| Bloques × loop | 24 × 1 | 80 × 2 (tied) = 160 pasadas, ACT halting |
| Tiempo de generacion de 256 tokens | ~10 s | ~240 s (sin KV cache) |

El autor advierte explícitamente que la puntuación de completitud HTML no ha mejorado de forma medible y que `loop_scale` (0,0077) y el `residual_scale` de los 56 bloques nuevos (~0,0045) siguen siendo pequeños, por lo que la mejora observada procede sobre todo de los adaptadores LoRA, FiLM y la supervisión profunda de sintaxis, no de la activación plena del segundo loop. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 3 GB de pesos más activaciones; el repositorio ocupa 2,8 GB en safetensors.
- GPU recomendadas para entrenamiento y evaluación: NVIDIA T4 de 15,64 GB (configuración usada por el autor), o superiores como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se acepte la lentitud de inferencia.
- Opciones de despliegue: únicamente `transformers` con `trust_remote_code=True`; no hay soporte documentado para vLLM, TGI, llama.cpp, Ollama ni GGUF.
- Latencia y throughput: aproximadamente 240 segundos para generar 256 tokens en una T4 sin KV cache, unas 24 veces más lento que Genix-1.0-looped (~10 s para la misma longitud). El cuello de botella es el recálculo de 160 pasadas por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genix-1.1-looped | 1,409 B (80,29 M entrenados) | No disponible (seq 384 en entrenamiento) | Looped transformer 80 bloques, Three.js/HTML | No disponible en el Hub; base Apache-2.0 | safetensors + código remoto |
| Genix-1.0-looped | 494 M (~8,8 M entrenados) | No disponible | Looped transformer 24 bloques | No disponible en el Hub | safetensors + código remoto |
| Qwen2.5-0.5B-Instruct | 0,494 B | 32.768 tokens | Transformer denso, propósito general | Apache-2.0 | safetensors, GGUF, amplio ecosistema |
| Qwen2.5-Coder-0.5B | 0,494 B | 32.768 tokens | Transformer denso, código | Apache-2.0 | safetensors, GGUF, amplio ecosistema |

Frente a Qwen2.5-0.5B-Instruct y Qwen2.5-Coder-0.5B, Genix-1.1-looped triplica el número de parámetros y multiplica por más de 20 el coste de inferencia por token sin ofrecer todavía mejoras medibles en la calidad del HTML generado. Su interés es arquitectónico y experimental, no competitivo como modelo de producción.

## Limitaciones y advertencias

- No dispone de KV cache ni de FlashAttention específica para profundidad looped; la inferencia es aproximadamente 24 veces más lenta que la de Genix-1.0-looped.
- La puntuación de completitud HTML no ha mejorado respecto a Genix-1.0-looped (0,723 frente a 0,736), por lo que no hay evidencia de mejora en la calidad de generación.
- `loop_scale` (0,0077) y `residual_scale` de los 56 bloques nuevos (~0,0045) son valores muy bajos: el segundo loop no está plenamente activo.
- No se ha evaluado en benchmarks de matemáticas ni en tareas generales; el foco es exclusivamente Three.js y HTML.
- Las etiquetas de sintaxis usan heurísticas basadas en texto de token, no un parser AST completo, por lo que la sonda mide consistencia estructural y no sintaxis JavaScript formal.
- El checkpoint requiere `trust_remote_code=True` y un módulo de código personalizado (`genix_looped_code`); no hay conversión a GGUF ni a llama.cpp.
- Licencia no declarada en los metadatos del Hub; el uso comercial debe verificarse contra las licencias heredadas (Apache-2.0 de Qwen2.5-0.5B-Instruct y MIT de three.js).
- Riesgo de alucinación en APIs de Three.js no presentes en el corpus de entrenamiento; el autor no documenta mitigaciones.
- El modelo no soporta tool calling ni uso en agentes, lo que limita su integración en pipelines automatizados.
- El tamaño del corpus de ajuste (2.357 muestras, 849.211 tokens) es reducido, lo que favorece sobreajuste al dominio Three.js.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SomeSong/genix-1.1-looped
- Modelo predecesor Genix-1.0-looped: https://huggingface.co/SomeSong/genix-1-looped
- Showcase estático con 8 generaciones HTML: https://somesong-genix-1-1-looped-showcase.static.hf.space/
- Repositorio Three.js (corpus de documentación): https://github.com/mrdoob/three.js
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ficheros citados en la model card (no verificables desde el Hub): `ARCHITECTURE.md`, `modeling_genix_looped.py`, `train_summary.json`, `eval/eval_report.json`, `scripts/prepare_data.py`
