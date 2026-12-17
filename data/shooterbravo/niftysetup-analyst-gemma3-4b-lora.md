# Shooterbravo/NiftySetup-Analyst-Gemma3-4B-LoRA

## Resumen

NiftySetup-Analyst-v1 es un adaptador LoRA entrenado sobre el modelo base google/gemma-3-4b-pt (4.000 millones de parámetros) por Pinnamraju Abhishek (usuario Shooterbravo de Hugging Face). Su función es generar planes de trading en JSON estructurado para derivados de índices indios (NIFTY y BANKNIFTY), clasificando el régimen de mercado y aplicando reglas de gestión de riesgo. El adaptador se entrenó de extremo a extremo en la plataforma Adaption (Tiny AutoScientist) como parte del HackCulture Adaptive Intelligence Challenge.

El modelo resuelve un problema muy concreto: convertir instantáneas intradía del mercado (spot, VWAP, VIX, PCR, open interest) en salidas JSON deterministas con claves como `regime`, `directional_bias`, `actionable_setup`, `recommended_structure`, `legs`, `invalidation_spot`, `target_spot`, `risk_reward_ratio` y `rationale`. Incorpora reglas específicas de contratos de la NSE para 2026 (tamaños de lote de 65 para NIFTY y 30 para BANKNIFTY, vencimientos semanales en martes y el margen extra del 2 % en opciones vendidas el día de vencimiento) y bloquea setups accionables ante eventos macroeconómicos programados.

Es relevante porque demuestra un patrón de especialización vertical con LoRA de bajo rango (r=16, alpha=32) sobre un modelo abierto de 4B, con un incremento declarado de 40 puntos porcentuales en win rate frente al modelo base en la evaluación interna de Adaption. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (salida JSON estructurada) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-pt, un transformer decoder-only de 4B parámetros. El entrenamiento es un SFT con LoRA (`train_on_inputs: false`) usando PEFT 0.15.1, con rango r=16, alpha=32 y dropout 0, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La optimización usó 2 épocas, batch_size="max", learning rate 1e-5, scheduler coseno (min_lr_ratio=0.1, warmup_ratio=0.03, scheduler_num_cycles=0.5), max_grad_norm=1 y weight_decay=0. La pérdida de entrenamiento bajó de ~1,6 a menos de 1,0 y la de validación de ~1,27 a ~1,21 en 5 checkpoints de evaluación.

El dataset se sintetizó en la plataforma Adaption mediante las etapas Invent a Dataset, Expand Your Dataset (con razonamiento de análisis de mercado) y Visualize, con una puntuación de calidad semilla de 9,3 (grado A). Las salvaguardas de dominio incluidas en el entrenamiento son: esquema JSON estricto con diez claves fijas; reglas de contratos NSE 2026 (lote NIFTY=65, lote BANKNIFTY=30, vencimientos semanales en martes para NIFTY, vencimiento mensual solo el último martes para BANKNIFTY, y aviso del margen extra del 2 % ELM en opciones vendidas el día de vencimiento); bloqueo de setups ante eventos binarios programados (`RBI_POLICY`, `FED_FOMC`, `UNION_BUDGET`) y regímenes de VIX alto, devolviendo `NO_TRADE` con `legs: []`; y restricciones geométricas de riesgo-beneficio (spreads de riesgo definido en días de vencimiento, colocación válida de invalidación respecto al spot y umbral mínimo de ratio riesgo-beneficio).

## Capacidades

- Generación de planes de trading en JSON determinista con esquema fijo de diez claves.
- Clasificación de régimen de mercado y sesgo direccional a partir de instantáneas intradía.
- Selección de estructura de opciones (spreads de riesgo definido, etc.) y cálculo de piernas (`legs`).
- Aplicación de reglas de gestión de riesgo: invalidación, objetivo y ratio riesgo-beneficio.
- Filtrado por eventos macroeconómicos (`RBI_POLICY`, `FED_FOMC`, `UNION_BUDGET`) con salida `NO_TRADE`.
- Codificación de reglas de contratos NSE 2026 (lotes, vencimientos, margen ELM del 2 %).
- Generación de una justificación textual (`rationale`) junto al JSON.
- Capacidades generales heredadas de Gemma 3 4B no verificadas en este adaptador: razonamiento y código (no documentadas específicamente para el adaptador).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación automática de planes de trading para NIFTY y BANKNIFTY: a partir de una instantánea intradía (spot, VWAP, VIX, PCR, open interest), el modelo devuelve un JSON con régimen, sesgo, estructura recomendada, piernas, invalidación, objetivo y ratio riesgo-beneficio, listo para ser consumido por un sistema de ejecución o de alertas.
- Filtro de riesgo previo a la ejecución: el modelo devuelve `NO_TRADE` con `legs: []` cuando detecta eventos macroeconómicos programados o regímenes de VIX alto, actuando como capa de gating en un pipeline de trading algorítmico.
- Validación de reglas de contrato NSE: al incorporar tamaños de lote (65 para NIFTY, 30 para BANKNIFTY), vencimientos semanales en martes y el margen ELM del 2 % en vencimiento, el modelo puede usarse para comprobar que un plan propuesto cumple las reglas vigentes antes de enviarlo al bróker.
- Backtesting y generación de escenarios: el adaptador puede producir planes etiquetados para conjuntos de instantáneas históricas, facilitando la evaluación de estrategias y la construcción de datasets de entrenamiento adicionales.
- Asistente de análisis para mesas de derivados: integrado en una interfaz interna, permite a un analista introducir una instantánea y obtener una propuesta estructurada y justificada (`rationale`) que luego revisa manualmente.
- Auditoría de decisiones: al ser la salida JSON determinista con claves fijas, los planes generados se pueden registrar y comparar sistemáticamente para auditar la lógica de decisión del modelo.
- Educación y simulación: útil para mostrar a estudiantes cómo se estructura un plan de opciones con riesgo definido y reglas de invalidación, con la salida en un formato parseable.

## Benchmarks y rendimiento

El autor publica una única métrica interna de la plataforma Adaption (AutoScientist Win Rate) sobre el split de validación:

| Modelo | AutoScientist Win Rate |
|---|---|
| google/gemma-3-4b-pt (base) | 30 % |
| NiftySetup-Analyst-v1 (adaptado) | 70 % (+40 puntos) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La métrica anterior es una evaluación propietaria de Adaption y no es directamente comparable con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en bfloat16 requiere aproximadamente 8-10 GB de VRAM; en cuantización de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB. El adaptador LoRA añade una sobrecarga mínima (el repositorio pesa 0,3 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con mayor throughput; RTX 4090, RTX 3090 o RTX A6000 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bfloat16 (RTX 3070/4060 Ti o superiores) y en tarjetas de 4-6 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: el ejemplo de la model card usa transformers con PEFT (`PeftModel.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada; el formato LoRA PEFT requiere fusionar el adaptador con el modelo base o cargarlo con PEFT antes de servir.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NiftySetup-Analyst-v1 (este) | 4B base + LoRA | No disponible | 70 % win rate interno Adaption | Gemma | Hugging Face (adaptador PEFT) |
| google/gemma-3-4b-pt | 4B | No disponible en la informacion | 30 % win rate interno Adaption | Gemma | Hugging Face |
| Alternativas de dominio financiero | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (asistentes de trading estructurado para derivados indios) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con datos sintéticos generados en la plataforma Adaption; no se documenta validación con datos reales de mercado fuera del split interno.
- Riesgo de alucinación: aunque la salida es JSON estructurado, el contenido (niveles de invalidación, objetivos, ratio riesgo-beneficio) puede ser incorrecto o inconsistente con el mercado real; el modelo no debe usarse como única fuente para decisiones financieras.
- Limitaciones de contexto o idioma: el modelo está orientado a inglés y salida JSON; no se documenta soporte multilingüe ni longitud de contexto específica.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, incluida la política de uso aceptable de Google; es necesario revisar los términos antes de un uso comercial.
- Caveat de producción: el adaptador se entrenó en un contexto de hackathon con 2 épocas y datos sintéticos; la métrica de 70 % win rate es propietaria y no auditable externamente. No se documenta calibración, pruebas de estrés ni comportamiento ante regímenes de mercado no vistos.
- El ejemplo de inferencia de la model card contiene un identificador de adaptador truncado (`Shooterbravo/NiftySetup-Analyst-Gemma3-4B-LoR`) que no coincide con el ID completo del repositorio; debe usarse el ID completo `Shooterbravo/NiftySetup-Analyst-Gemma3-4B-LoRA`.
- Este modelo no constituye asesoramiento financiero; cualquier uso en trading real requiere supervisión humana y validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shooterbravo/NiftySetup-Analyst-Gemma3-4B-LoRA
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Plataforma Adaption: no disponible como enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
