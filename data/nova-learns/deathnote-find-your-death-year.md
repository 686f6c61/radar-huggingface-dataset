# Nova-learns/DeathNote-find-your-death-year

## Resumen

DeathNote-find-your-death-year (LifeCurve) es un adaptador PEFT de tipo LoRA sobre el modelo base Qwen/Qwen3-8B, desarrollado por Nova-learns, orientado a análisis de supervivencia actuarial en tiempo discreto y simulación contrafactual de longevidad. Inspirado en el enfoque de life2vec (Savcisens et al., *Nature Computational Science*, 2024), estima curvas de supervivencia poblacionales calibradas, años de vida restantes esperados (RMST), rangos conformales del 80% e impactos de intervenciones modificables del estilo de vida.

El adaptador resuelve tres problemas técnicos habituales en estudios longitudinales de mortalidad: censura a la derecha elevada (75–85%), seguimientos de 10–30 años en lugar de vidas completas y patrones de datos faltantes heterogéneos entre cohortes. Para ello combina un adaptador de supervivencia de rango alto (r=64) con una cabeza residual de 93 bins anclada a tablas de Gompertz, más un segundo adaptador (r=32) para explicaciones con etiquetas think. El autor declara un entrenamiento sobre 1.762.138 registros de una época multi-cohorte.

El modelo tiene relevancia como referencia open source de adaptación de un LLM de 8B a una tarea estadística estructurada (supervivencia en tiempo discreto) sin modificar el backbone congelado. Su licencia MIT y su despliegue como adaptador PEFT sobre un modelo abierto lo hacen reutilizable en investigación biomédica y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen/Qwen3-8B congelado + dos adaptadores PEFT LoRA (r=64 supervivencia + r=32 explicador con enable_thinking) + cabeza residual de 93 bins anclada a Gompertz |
| Parametros totales | No disponible de forma explícita (backbone Qwen3-8B de ~8.000 millones + adaptadores LoRA r=64 y r=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del backbone Qwen3-8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantización del backbone no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT LoRA, librería peft) |

## Arquitectura y entrenamiento

El modelo manipula un backbone Qwen/Qwen3-8B congelado y añade dos adaptadores LoRA ligeros mediante PEFT. El Adaptador 1 (r=64, lora_alpha=64) actúa como motor de supervivencia y se acompaña de una cabeza residual de supervivencia en tiempo discreto con 93 bins (edades 18–110) anclada a tablas de vida Gompertz-Makeham de WHO/CDC. Predice 93 log-odds de riesgo anuales residuales, entrenados de extremo a extremo con verosimilitud negativa exacta para datos truncados a la izquierda, censurados a la derecha y doblemente truncados, junto con regularización de concordancia pareada DeepHit y suavidad entre edades adyacentes. El Adaptador 2 (r=32), asociado al modo enable_thinking, produce explicaciones y está envuelto en una función verify_explanation_grounding que restringe las respuestas a matemáticas actuariales verificadas.

Los datos de entrenamiento se armonizaron a partir de 2.209.434 vidas reales de IPUMS NHIS (1986–2018), CDC NHANES (1999–2018) y RAND HRS (1992–2022), con MIDUS retenido para evaluación zero-shot. El autor declara una época completa de 1.762.138 registros (55.066 pasos equivalentes en 32 bits / 13.767 pasos en A100), con conjuntos de control intermedios como milestone_50k (1.600.000 registros) y checkpoints best/ (1.674.880 registros). Además del ajuste supervisado de supervivencia se incorpora predicción conformal sin distribución para obtener intervalos del 80%. No consta uso de RLHF ni DPO.

## Capacidades

- Generación de curvas de supervivencia condicionales S(a | T ≥ a_now) y años de vida restantes esperados (RMST).
- Cálculo de probabilidades por horizonte temporal y año de horizonte probabilístico, sin fechas fatales concretas.
- Intervalos de incertidumbre conformales sin distribución al 80%.
- Cálculo de brecha de edad biológica actuarial frente a edad cronológica.
- Simulación contrafactual "What-If" de intervenciones modificables: tabaquismo, sueño, estrés crónico, fibra dietética, actividad física, control de presión arterial y HbA1c, redes sociales.
- Impactos firmados de factores mediante leave-one-out.
- Modo explicativo con etiquetas think mediante el segundo adaptador LoRA, sujeto a verificación de grounding.
- Procesamiento de registros longitudinales heterogéneos y faltantes entre cohortes.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Docencia en epidemiología y salud pública: el modelo sirve para construir casos prácticos en los que el alumnado introduce hábitos y observa cómo se desplaza la curva de supervivencia condicional con intervalos conformales del 80%.
- Investigación actuarial exploratoria: permite generar curvas condicionales y RMST sobre cohortes armonizadas sin entrenar un modelo de supervivencia desde cero, usando el adaptador r=64 como punto de partida reproducible.
- Simulación de intervenciones preventivas: las simulaciones contrafactuales cuantifican cuántos años esperados añade dejar de fumar, regular el sueño a 7–8 h o reducir estrés crónico, útil en estudios de coste-efectividad de salud pública.
- Sistemas de explicación biomédica asistida: el adaptador r=32 con etiquetas think y la verificación verify_explanation_grounding permiten generar explicaciones auditables que citan matemáticas actuariales y bloquean fechas concretas.
- Prototipos educativos de IA sanitaria: el Space interactivo de Hugging Face y la app Gradio en hf_space/app.py permiten desplegar demostraciones sin infraestructura GPU propia.
- Investigación sobre brechas biológicas de envejecimiento: el cómputo de edad biológica frente a edad cronológica con certificados conformales del 80% sirve como línea base en estudios sobre determinantes sociales y biomarcadores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (marcados como no verificados). La evaluación se realizó sobre la validación estratificada multi-cohorte armonizada IPUMS NHIS + CDC NHANES + RAND HRS con N=4.096.

| Metrica | Conjunto | Valor |
|---|---|---|
| Left-Truncated C-index | best/ (1.674.880 registros) | 0,6467 |
| Validation Survival NLL | best/ (1.674.880 registros) | 0,9647 |
| Left-Truncated C-index | final/ (1.762.138 registros) | 0,6436 |
| Validation Survival NLL | final/ (1.762.138 registros) | 0,9636 |
| Left-Truncated C-index | milestone_50k/ (1.600.000 registros) | 0,6434 |

No se han publicado resultados de benchmarks en la información disponible más allá de estos datos del model-index.

## Requisitos de hardware

- Backbone Qwen3-8B en precisión completa (bf16/fp16): aproximadamente 16–17 GB de VRAM solo para pesos, más estado de activaciones y KV cache.
- Backbone en cuantización de 8 bits: aproximadamente 8–9 GB de VRAM; en 4 bits: aproximadamente 5–6 GB. Los adaptadores LoRA r=64 y r=32 añaden una carga pequeña frente al backbone.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento e inferencia en bf16 con lotes grandes; en consumer GPU el backbone cabe en RTX 4090 (24 GB) sin cuantizar y en GPUs de 12–16 GB solo con cuantización 8/4 bits.
- Opciones de despliegue: llama.cpp, Ollama y otros motores GGUF para cuantización local; vLLM o TGI con soporte de adaptadores LoRA; también el Space estático interactivo en Hugging Face y la app Gradio incluida para ejecución local, Colab o HF PRO.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento declarado usó 13.767 pasos en A100 para 1.762.138 registros por época.

## Comparativa con modelos similares

| Modelo | Backbone / parametros | Contexto | Tarea / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeathNote-find-your-death-year | Qwen3-8B (~8B) + LoRA r=64/r=32 | No disponible | Supervivencia actuarial; C-index 0,6467 | MIT | Hugging Face + Space |
| life2vec (Savcisens et al., 2024) | Transformer propio (no LLM) | No aplica | Predicción de eventos vitales; referencia conceptual | No disponible en esta ficha | No disponible |
| Qwen/Qwen3-8B base | Qwen3-8B (~8B) | No disponible | Generación de texto general; sin cabeza de supervivencia | No disponible en esta ficha | Hugging Face |

No están disponibles en la información proporcionada cifras de comparación con life2vec ni con otros adaptadores actuariales sobre Qwen3-8B.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no debe usarse como consejo médico, diagnóstico clínico ni herramienta de suscripción o seguros; es una simulación educativa.
- No predice fechas fatales concretas; cualquier uso que interprete una salida como una fecha de fallecimiento es un mal uso y el adaptador explicador bloquea esas salidas.
- Sesgos de cohorte: los datos provienen de IPUMS NHIS (EE. UU., 1986–2018), CDC NHANES (1999–2018) y RAND HRS (1992–2022), por lo que la calibración refleja esas poblaciones y periodos.
- MIDUS se mantuvo fuera del entrenamiento como prueba zero-shot, lo que indica posible degradación fuera de las cohortes estadounidenses armonizadas.
- Idioma restringido a inglés; no hay soporte multilingüe demostrado (los tags y la model card solo indican en).
- Alto nivel de censura a la derecha (75–85%) y seguimientos limitados a 10–30 años, lo que condiciona la fiabilidad en horizontes largos y edades avanzadas.
- Riesgo de alucinación en el adaptador explicador mitigado parcialmente mediante verify_explanation_grounding, pero no garantizado.
- Los benchmarks del model-index figuran como no verificados por el autor y proceden de un único conjunto de validación N=4.096.
- La licencia MIT del adaptador no necesariamente cubre los términos del backbone Qwen3-8B, que deben revisarse por separado para uso comercial.
- No se especifican detalles de cuantización soportada por el adaptador ni requisitos de memoria en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nova-learns/DeathNote-find-your-death-year
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Space interactivo: https://huggingface.co/spaces/Nova-learns/DeathNote-find-your-death-year
- Referencia life2vec (Savcisens et al., Nature Computational Science, 2024): no se proporciona URL en la información disponible
- Repositorio, paper propio o demo adicional: no disponible
