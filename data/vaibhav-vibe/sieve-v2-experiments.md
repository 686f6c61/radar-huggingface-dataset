# vaibhav-vibe/sieve-v2-experiments

## Resumen

Sieve v2 Experiments es un repositorio de experimentos de vaibhav-vibe que compara dos estrategias de filtrado de datos para preentrenamiento de modelos de lenguaje: filtrado a nivel de palabra (token-level) mediante el detector Sieve, frente al filtrado a nivel de documento completo (descartar articulos enteros). El estudio se realiza sobre dos escalas de modelo con arquitectura ModernGPT: 60M y 125M parametros (equivalente a GPT-2 Small).

El corpus de partida combina FineWeb-Edu y Common Corpus (121,85M tokens de entrenamiento y 2,42M de validacion limpia), contaminado deliberadamente con fragmentos generados por DeepSeek, GPT-4o-mini y Claude Haiku 4.5 para simular "AI slop". El objetivo es medir si el filtrado fino a nivel de token preserva mas datos utiles que el descarte de documentos completos, que elimina el 36,3% del corpus.

La relevancia actual reside en que el filtrado de datos de preentrenamiento se ha convertido en una palanca critica de calidad: el repositorio publica checkpoints completos, curvas de entrenamiento, auditorias de generacion con 200 prompts y benchmarks externos sobre WikiText-2, permitiendo reproducir y auditar el efecto del filtrado en la perplejidad y en la generacion de cliches de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernGPT (RoPE, RMSNorm, QK-Norm, ReLU², causal SDPA, embeddings atados) |
| Parametros totales | 60M y 125M (GPT-2 Small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en BF16, formato PyTorch `best.pt`) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch `best.pt` (no se publican safetensors del modelo de lenguaje; el detector Sieve se distribuye en safetensors) |

## Arquitectura y entrenamiento

Los modelos emplean ModernGPT, un transformer causal con atención de producto escalar escalado (SDPA), embeddings rotatorios (RoPE), normalizacion RMSNorm, QK-Norm, activacion ReLU² y embeddings atados entre entrada y salida. El entrenamiento se realizo en BF16 con `torch.compile` sobre una unica GPU NVIDIA A40, en dos escalas: 60M y 125M.

El corpus contiene 121,85M tokens de entrenamiento y 2,42M tokens de validacion limpia, provenientes de FineWeb-Edu (anterior a 2023) y Common Corpus, envenenado con spans multi-LLM generados por DeepSeek, OpenAI y Anthropic, mas controles negativos factuales de IA. Se comparan cinco brazos por escala: sin filtro (arm0), filtrado a nivel de documento con computo igualado (arm1), filtrado a nivel de documento con +57% de computo adicional (arm1_fair, 2.904 pasos frente a 1.850), Sieve con mascara de perdida (arm2) y Sieve con token `<|hidden|>` (arm3). El filtrado Sieve retiene el 97,0% de los datos, frente al 63,7% del filtrado por documento.

## Capacidades

- Generacion de texto autoregresiva en ingles a escala de 60M y 125M parametros.
- Razonamiento y conocimiento de dominio limitado por el tamano del modelo; el foco del repositorio es la calidad de los datos, no capacidades instruidas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- Capacidad destacada: evaluacion cuantitativa de la generacion de cliches de IA (AI cliches por 1.000 palabras) mediante 200 prompts no vistos, y sonda de clasificacion (slop probe) sobre los checkpoints.

## Casos de uso

- Investigacion sobre filtrado de datos: el repositorio permite reproducir y comparar el efecto de conservar el 97% de los tokens con filtrado fino frente a descartar el 36,3% de los documentos, sirviendo como referencia metodologica para pipelines de preentrenamiento.
- Auditoria de contaminacion con salidas de LLM: los checkpoints y las muestras de 200 prompts permiten medir cuanto "AI slop" reaparece en la generacion antes y despues del filtrado.
- Desarrollo de detectores token-level: los resultados con Sieve arm2 y arm3 proporcionan senales para calibrar umbrales de filtrado en otros corpus.
- Validacion de control experimental de computo: el brazo arm1_fair (+57% de pasos, 2.904 frente a 1.850) sirve como guia para disenar comparativas justas de pipelines con perdida de datos.
- Baseline para modelos pequenos de 60M-125M en ingles: util como referencia de perplejidad en WikiText-2 y FineWeb-Edu para experimentos academicos.
- Prueba de tecnicas de mitigacion de cliches: el token `<|hidden|>` y la mascara de perdida reducen los cliches de IA de 30 a 2 por 1.000 palabras en el brazo ganador, dato util para quien disene filtros de calidad en generacion.
- Evaluacion de eficiencia: los registros de tiempo en GPU (26,6 min para 125M frente a 41,8 min del filtrado justo por documento) permiten estimar costes de pipelines de filtrado.

## Benchmarks y rendimiento

Resultados a 125M parametros (GPT-2 Small, 200 prompts no vistos):

| Brazo | Datos retenidos | Pasos (tiempo GPU) | Perplejidad validacion limpia ↓ | Perplejidad WikiText-2 ↓ | Perdida sonda de slop ↑ | Cliches IA / 1k palabras ↓ |
|---|---|---|---|---|---|---|
| `gpt_125m_arm0` (sin filtro) | 100% | 1.850 (27,0 min) | 65,74 | 144,14 | 2,88 | 1,66 (30 aciertos) |
| `gpt_125m_arm1` (filtrado doc, computo igual) | 63,7% | 1.850 (26,3 min) | 79,95 | 178,82 | 5,03 | 0,33 (6 aciertos) |
| `gpt_125m_arm1_fair` (filtrado doc, +57% computo) | 63,7% (repetido) | 2.904 (41,8 min) | 64,26 | 143,94 | 4,53 | 0,17 (3 aciertos) |
| `gpt_125m_arm2` (Sieve mascara de perdida) | 97,0% | 1.850 (26,6 min) | 66,00 | 146,15 | 4,77 | 0,39 (7 aciertos) |
| `gpt_125m_arm3` (Sieve `<\|hidden\|>`) | 97,0% | 1.850 (26,6 min) | 66,02 | 150,48 | 4,80 | 0,11 (2 aciertos, -93%) |

Resultados a 60M parametros (200 prompts no vistos):

| Brazo | Datos retenidos | Pasos (tiempo GPU) | Perplejidad validacion limpia ↓ | Perplejidad WikiText-2 ↓ | Perdida sonda de slop ↑ | Cliches IA / 1k palabras ↓ |
|---|---|---|---|---|---|---|
| `gpt_60m_arm0` (sin filtro) | 100% | 1.850 (15,9 min) | 71,61 | 163,08 | 2,92 | 3,94 (70 aciertos) |
| `gpt_60m_arm1` (filtrado doc, computo igual) | 63,7% | 1.850 (15,5 min) | 85,41 | 193,26 | 4,79 | 0,17 (3 aciertos) |
| `gpt_60m_arm1_fair` (filtrado doc, +57% computo) | 63,7% (repetido) | 2.904 (24,8 min) | 69,29 | 156,18 | 4,58 | 0,17 (3 aciertos) |
| `gpt_60m_arm2` (Sieve mascara de perdida) | 97,0% | 1.850 (15,6 min) | 72,27 | 163,44 | 4,82 | 0,11 (2 aciertos, -97%) |
| `gpt_60m_arm3` (Sieve `<\|hidden\|>`) | 97,0% | 1.850 (15,6 min) | 72,48 | 163,31 | 4,68 | 0,50 (9 aciertos) |

Los brazos Sieve igualan en computo al filtrado por documento con +57% de pasos en perplejidad limpia (66,00 frente a 64,26 a 125M; 72,27 frente a 69,29 a 60M) y reducen drasticamente los cliches de IA (arm2: -97% a 60M y -76% a 125M; arm3: -93% a 125M).

## Requisitos de hardware

- VRAM estimada: los modelos de 60M y 125M parametros en BF16 ocupan aproximadamente 0,24 GB y 0,5 GB de pesos, por lo que caben en cualquier GPU de consumo; incluso en cuantizacion de 8 o 4 bits ocuparian menos de 100 MB.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA A40; para inferencia basta con una GPU de consumo (RTX 3060, RTX 4090) o incluso CPU.
- Cabe en GPU de consumo: si, con amplio margen, en cualquier GPU con mas de 2 GB de VRAM.
- Opciones de despliegue: los pesos se publican como `best.pt` (PyTorch); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible de forma directa; como referencia de coste de entrenamiento, 26,6 min por brazo a 125M en A40 y 15,6 min por brazo a 60M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sieve v2 125M (arm3) | 125M | no disponible | 150,48 | MIT | Hugging Face (repo de experimentos) |
| Sieve v2 60M (arm2) | 60M | no disponible | 163,44 | MIT | Hugging Face (repo de experimentos) |
| GPT-2 Small (referencia nominal) | 124M | 1.024 tokens | no disponible | MIT | Amplia disponibilidad |

No se dispone de comparativas publicadas frente a otros modelos de la misma escala en la informacion proporcionada; la comparativa mas solida dentro del repositorio es entre los cinco brazos experimentales de filtrado.

## Limitaciones y advertencias

- Modelos experimentales de muy poca escala (60M-125M): no son aptos para tareas de produccion de razonamiento, codigo o agentes.
- Solo ingles; no hay soporte multilingue.
- No se documenta la longitud de contexto efectiva de entrenamiento.
- Riesgo de alucinacion alto por tamano del modelo y corpus limitado a 121,85M tokens.
- Sesgos derivados de FineWeb-Edu y Common Corpus; los controles de contaminacion solo cubren los LLM usados en el envenenamiento (DeepSeek, GPT-4o-mini, Claude Haiku 4.5).
- Licencia MIT en el repositorio; no se documentan restricciones adicionales para uso comercial, aunque los pesos de terceros derivados de datasets con sus propias condiciones deberian revisarse.
- El repo indica 0 descargas y 0 likes en el momento de la consulta; se trata de un recurso reciente (creado el 28 de diciembre de 2026) sin validacion externa ni revision por pares.
- Los checkpoints estan en `best.pt` y no en safetensors, lo que exige cargarlos con PyTorch y ejecutar codigo de terceros (riesgo de seguridad en el formato pickle).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vaibhav-vibe/sieve-v2-experiments
- Detector Sieve (ModernBERT v2, safetensors): https://huggingface.co/vaibhav-vibe/sieve-modernbert-v2
- Codigo y notebook reproducible de RunPod: https://github.com/vaifai/Sieve
- Datasets de referencia: HuggingFaceFW/fineweb-edu, PleIAs/common_corpus, Salesforce/wikitext (disponibles en el Hub de Hugging Face)
