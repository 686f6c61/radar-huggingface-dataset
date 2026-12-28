# russellbal/unQwen-0.6B-Looped

## Resumen

unQwen-0.6B-Looped es una adaptación de profundidad recurrente (depth-recurrent) del modelo Qwen/Qwen3-0.6B-Base, publicada por el usuario russellbal. Sin añadir un solo parámetro a la arquitectura base, reutiliza las cuatro capas centrales (L12–L15) para ejecutar un refinamiento recurrente amortiguado (α = 0.5, reentrada de ancla β = 0.25), de modo que el modelo puede funcionar como un Qwen3 nativo de 28 capas (K = 1) o como un modelo recurrente de 32 capas efectivas (K = 2, recomendado).

El modelo conserva los 596 millones de parámetros totales (440,5 millones sin embeddings) de Qwen3-0.6B-Base, con 28 capas físicas, dimensión oculta d = 1024 y embeddings atados. Su relevancia radica en que demuestra que el cómputo en tiempo de inferencia (test-time compute) mediante repetición de capas mejora el rendimiento en tareas de razonamiento sin incrementar el número de parámetros, lo que lo convierte en un caso de estudio interesante para investigadores que exploran arquitecturas recurrentes y estrategias de escalado por profundidad efectiva.

El modelo está orientado a inglés, se distribuye bajo licencia Apache 2.0 y requiere un script adicional (unqwen_looped.py) para la inferencia recurrente K = 2, mientras que el modo K = 1 es compatible directamente con cargadores estándar de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptación de profundidad recurrente (looped transformer); 28 capas físicas, capas L12–L15 reutilizables con actualizaciones residuales amortiguadas |
| Parametros totales | 596.049.920 (596M); 440,5M sin embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers/vLLM/llama.cpp en modo K = 1) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-0.6B-Base: un transformer decoder-only de 28 capas físicas, dimensión oculta 1024 y embeddings atados. La modificación introduce un mecanismo de profundidad recurrente sobre las capas L12–L15: en el modo K = 2, estas cuatro capas se ejecutan dos veces con actualizaciones residuales amortiguadas (α = 0.5) y reentrada de ancla (β = 0.25), lo que produce una profundidad efectiva de 32 capas con un incremento del 14 % en visitas de capa y cero parámetros adicionales. El modo K = 1 mantiene el comportamiento nativo de 28 capas.

El entrenamiento incluyó adaptación de las capas recurrentes, ajuste supervisado (SFT) y ajuste de preferencias posterior, según se desprende de la comparación con el control nativo de SFT con +25 % de datos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF/DPO. La evaluación se realizó sobre 1.600 preguntas retenidas de ARC-Easy, ARC-Challenge, PIQA y HellaSwag, con la convención nativa del tokenizador de Qwen3 (add_bos_token=false, bos_token=null) y una métrica adicional de bits-per-byte (BPB) sobre prosa limpia.

## Capacidades

- Generación de texto en inglés y razonamiento de sentido común, evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag.
- Refinamiento iterativo mediante cómputo en tiempo de inferencia: el modo K = 2 reejecuta las capas centrales para mejorar respuestas sin aumentar parámetros.
- Compatibilidad directa con el ecosistema Qwen3 en modo K = 1 (transformers, vLLM, llama.cpp).
- Inferencia recurrente mediante el módulo unqwen_looped.py incluido en el repositorio.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Evaluación de arquitecturas recurrentes en investigación: permite comparar el rendimiento de K = 1 frente a K = 2 en las mismas tareas y con los mismos pesos, aislando el efecto del cómputo adicional por profundidad efectiva.
- Clasificación y respuesta a preguntas de sentido común en entornos de bajos recursos: el modelo de 596M parámetros puede ejecutarse en GPUs de consumo y servir como baseline en pipelines de evaluación de ARC o HellaSwag.
- Experimentos de test-time compute: investigadores pueden medir la ganancia marginal de repetir capas (por ejemplo, variando K) frente a aumentar el tamaño del modelo o el número de tokens de entrenamiento.
- Prototipado de decodificación en inglés con modelos ligeros: el modo K = 1 es un reemplazo directo de Qwen3-0.6B-Base en aplicaciones existentes que usen transformers o llama.cpp, sin cambios en el código de carga.
- Benchmarking de técnicas de profundidad recurrente: el repositorio incluye un script de inferencia y métricas de retención (95,6 %) que facilitan reproducir la comparación con el modelo base y con el control nativo de SFT.
- Educación y divulgación técnica: sirve como ejemplo reproducible de cómo modificar capas internas de un transformer para habilitar computación recurrente sin añadir parámetros.

## Benchmarks y rendimiento

Evaluación sobre 1.600 preguntas retenidas (400 por tarea: ARC-Easy, ARC-Challenge, PIQA y HellaSwag):

| Modelo | Política de inferencia | Profundidad efectiva | 4 tareas raw (n=1.600) | 4 tareas norm. (n=1.600) | BPB prosa limpia Δ | Retención vs base |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-0.6B-Base | K = 1 | 28L | 53,06 % (849) | 53,75 % (860) | +0,00 % | baseline |
| Qwen/Qwen3-0.6B-Base (amortiguado, solo inferencia) | K = 2 | 32L | 54,75 % (876) | 55,69 % (891) | +0,66 % | 96,5 % |
| Control nativo emparejado (+25 % tokens + SFT) | K = 1 | 28L | 56,69 % (907) | 57,81 % (925) | +0,04 % | 96,0 % |
| unQwen-0.6B-Looped | K = 1 (nativo) | 28L | 56,94 % (911) | 58,56 % (937) | +0,69 % | 95,5 % |
| unQwen-0.6B-Looped | K = 2 (recomendado) | 32L | 57,75 % (924, +4,69 %) | 59,12 % (946, +5,37 %) | +0,61 % | 95,6 % |

Desglose de ganancias:

- Frente a Qwen/Qwen3-0.6B-Base (K = 1): +75 respuestas netas (+4,69 % raw, p = 5,79 × 10⁻¹⁰) y +5,37 % de precisión normalizada.
- La pasada adicional K = 2 aporta +13 respuestas raw (+0,81 %) y +9 respuestas normalizadas (+0,56 %) sobre el modo K = 1 del modelo adaptado.
- Frente al control nativo con +25 % de datos y SFT: +4 respuestas raw en K = 1 (911 frente a 907) y +17 respuestas raw en K = 2 (924 frente a 907, 41W/24L, p = 0,046). El modelo adaptado recibió además ajuste de preferencias tras el SFT, mientras que el control se detuvo tras el SFT.
- Retención de aciertos del base en K = 2: 95,6 % (812 de 849 retenidos, 112 adquiridos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 596M parámetros en bfloat16, el peso ocupa aproximadamente 1,2 GB (tamaño del repositorio), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPUs recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4090 o superiores, así como para A100/H100 en entornos de servidor.
- Formato de despliegue: modo K = 1 compatible con transformers, vLLM y llama.cpp (cargador estándar de Qwen3); modo K = 2 requiere el script unqwen_looped.py.
- Latencia y throughput: no disponibles; el modo K = 2 incrementa las visitas de capa en un 14 % respecto a K = 1, lo que implica un coste computacional adicional proporcional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unQwen-0.6B-Looped | 596M (440,5M sin embeddings) | No disponible | Apache 2.0 | Adaptación recurrente con K = 1 (28L) y K = 2 (32L); 57,75 % raw en 4 tareas |
| Qwen/Qwen3-0.6B-Base | 596M | No disponible | Apache 2.0 | Modelo base original; 53,06 % raw en las mismas 4 tareas |
| Control nativo SFT (+25 % datos) | 596M | No disponible | No disponible | 56,69 % raw; solo SFT, sin ajuste de preferencias |
| Qwen/Qwen3-0.6B | 596M | No disponible | Apache 2.0 | Versión conversacional/tuned del base; no evaluada en la información |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación no evaluado en la información proporcionada; al ser un modelo base adaptado de 0,6B, la fiabilidad factual es limitada.
- Sesgos conocidos no documentados; el modelo hereda los sesgos de los datos de entrenamiento de Qwen3-0.6B-Base.
- La ganancia frente al control nativo de SFT (+17 respuestas raw en K = 2) es estadísticamente significativa pero modesta (p = 0,046), y el modelo adaptado recibió ajuste de preferencias adicional que el control no recibió, lo que puede confundir la comparación.
- El modo K = 2 requiere código personalizado (unqwen_looped.py) y no se ejecuta mediante cargadores estándar sin modificación; el modo K = 1 es necesario para compatibilidad total con transformers/vLLM/llama.cpp.
- La retención de aciertos del modelo base es del 95,6 %, lo que implica que pierde aproximadamente un 4,4 % de respuestas correctas originales.
- El modelo está etiquetado como no verificado y sin descargas ni likes en el momento de la consulta; no existe validación externa independiente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe conservarse la atribución y el NOTICE correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/russellbal/unQwen-0.6B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Script de inferencia recurrente: unqwen_looped.py (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
- Atribución: NOTICE (incluido en el repositorio)
