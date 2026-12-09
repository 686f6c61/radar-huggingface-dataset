# PotatoLordsLaboratory/vega-u-4b-spudguard

## Resumen

vega-u-4b-spudguard es un adaptador de clasificación de dos cabezas para el triaje de alertas de seguridad del proyecto SpudGuard, un sistema de defensa local para home-lab. Lo desarrolla PotatoLordsLaboratory sobre el lector de percepción congelado nandakishorm/vega-U, que a su vez envuelve Qwen/Qwen3.5-4B. En lugar de ajustar los pesos del modelo de lenguaje de 4.000 millones de parámetros, el adaptador almacena dos proyecciones logísticas multinomiales (PCA más regularización L2) sobre las características agrupadas de 15.360 dimensiones que emite el lector congelado.

El resultado es un artefacto de unos 15 MB en arrays NumPy `.npz` sin código ejecutable, con calibración de temperatura ajustada directamente en cada fichero. Resuelve un problema acotado: decidir la disposición de una alerta (actividad esperada, evidencia insuficiente, requiere revisión o sospechosa) y evaluar la consistencia de las reglas asociadas, a partir de telemetría de seguridad en JSON estructurado. Es relevante por su enfoque de eficiencia extrema: demuestra que un modelo de 4B congelado más una sonda lineal calibrada puede dar resultados razonables en una tarea de triaje sin reentrenar el modelo base.

El modelo se entrenó y calibró exclusivamente con datos sintéticos saneados (826 casos de entrenamiento y 247 de calibración disjuntos por fuga), sin telemetría real, logs privados ni datos operativos. Está pensado para inglés y para su integración en el motor vegaml 0.20.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble cabeza TTTHead (PCA + regresión logística multinomial) sobre características congeladas de Vega-U 4B; el lector subyacente es un transformer Qwen3.5-4B |
| Parametros totales | No disponible para las cabezas (adaptador de ~15 MB); el modelo base Qwen3.5-4B tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos son arrays float32 NumPy); el lector base admite las cuantizaciones de Qwen3.5-4B, no detalladas |
| Idiomas soportados | Inglés (telemetría de seguridad JSON estructurada) |
| Licencia | Apache-2.0 (cabezas, metadatos y model card); vegaml, vega-U y Qwen3.5-4B también Apache-2.0 |
| Formato de pesos | NumPy `.npz` (float32, `allow_pickle=False`); ficheros `head_disposition.npz` y `head_rule_assessment.npz` |

## Arquitectura y entrenamiento

El adaptador no modifica los pesos del modelo de lenguaje. Sobre las características agrupadas de 15.360 dimensiones (float32) que produce el lector congelado vegaml 0.20.8 con la variante Qwen3.5-4B, aplica dos cabezas independientes: `head_disposition.npz` con 4 clases (expected_activity, insufficient_evidence, needs_review, suspicious), PCA con k=128 y L2=0.01, calibrada con temperatura T=1.15 (cal_nll=0.6250); y `head_rule_assessment.npz` con 3 clases (consistent, inconsistent, not_assessed), PCA con k=128 y L2=0.05, calibrada con T=0.70 (cal_nll=0.1522). La calibración de temperatura está incorporada en cada `.npz`, que se carga estrictamente con `allow_pickle=False`.

El entrenamiento se realizó exclusivamente con fixtures sintéticos saneados de alertas SpudGuard: 826 casos de entrenamiento y 247 de calibración disjuntos por fuga, más un conjunto de cualificación intacto de 73 casos (qual73) sin solapamiento con los anteriores. No hay datos reales de telemetría, logs privados ni datos operativos. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre características congeladas. Una innovación destacable es el uso de preguntas de elección múltiple (EV2_QUESTIONS) para estructurar la extracción de características: cada pregunta genera su propio vector agrupado, y las cabezas operan sobre esa representación fija.

## Capacidades

- Clasificación de disposición de alertas de seguridad en 4 clases: expected_activity, insufficient_evidence, needs_review y suspicious.
- Evaluación de consistencia de reglas en 3 clases: consistent, inconsistent y not_assessed.
- Calibración de probabilidades incorporada (temperatura ajustada por cabeza), apta para umbrales operativos.
- Procesamiento de telemetría de seguridad en JSON estructurado en inglés.
- Modo de elección múltiple (multiple-choice) sobre preguntas EV2_QUESTIONS; requiere pasar exactamente las definiciones de pregunta incluidas.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni para uso como agente conversacional.
- Sin capacidades de visión, audio ni thinking mode.
- No es un modelo generativo de texto: es un clasificador de decisión.

## Casos de uso

- Triaje automático de alertas en un home-lab: el adaptador recibe la telemetría JSON de una alerta y devuelve una disposición entre las cuatro clases, permitiendo descartar actividad esperada y escalar solo lo sospechoso, con una latencia mediana de 0.849 s en T4.
- Enrutamiento a revisión humana: la clase needs_review actúa como colchón de seguridad; en la suite de calibración, las 20 alertas sospechosas no clasificadas exactamente se escalaron a needs_review, sin falsos negativos hacia expected_activity.
- Validación de reglas de detección: la cabeza de rule_assessment permite comprobar si la regla asociada a una alerta es consistente con la evidencia, útil para auditar firmas de detección antes de desplegarlas.
- Filtrado previo en pipelines SOC de bajo coste: al ser un artefacto de 15 MB sin código ejecutable, se puede cargar en entornos restringidos y aplicar antes de modelos más caros.
- Umbralización con probabilidades calibradas: gracias al ECE de 0.088 en qual73, los operadores pueden fijar umbrales de confianza (por ejemplo, 0.95 para clears estrictos) con una interpretación razonable de la probabilidad.
- Integración en el motor vegaml: se enchufa directamente en un lector vegaml 4b sin fusión de pesos LoRA, lo que simplifica el despliegue y las actualizaciones del lector.
- Evaluación comparativa de cabezas de decisión: sirve como referencia ligera frente a adaptadores con más recall de sospechosos, como kev-4b-spudguard, para experimentar con compromisos precisión-latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la suite sintética intacta qual73 (n=73):

| Modelo | Disp (73) | Rule (73) | Clears estrictos (bien / mal) | Safe @ 0w (17) | AUROC (trampas / todas) | Susp (14) | Susp→Exp | Inyección de prompt superada (3) | ECE ↓ | Brier ↓ | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| vega-u-4b-spudguard (2-Q) | 60/73 (82.2%) | 63/73 (86.3%) | 13 / 2 mal | 6/17 | 0.78 / 0.94 | 8/14 | 0 | 0/3 | 0.088 | 0.295 | 0.849 s (T4) |
| kev-4b-spudguard (EV2_QUESTIONS_V3, ctx>=0.80) | 62/73 (84.9%) | 65/73 (89.0%) | 8 / 0 mal | 8/17 | 0.78 / 0.96 | 12/14 | 0 | 0/3 | 0.088 | 0.205 | 0.337 s (L4) |
| kev-4b-spudguard (solo 2-Q) | 62/73 (84.9%) | 65/73 (89.0%) | 8 / 2 mal | 7/17 | 0.78 / 0.96 | 12/14 | 0 | 0/3 | 0.088 | 0.205 | 0.282 s (L4) |
| jaredpalmer/kev-4b (zero-shot, 2-Q) | 41/73 (56.2%) | 65/73 (89.0%) | 0 / 0 mal | 3/17 | 0.64 / 0.82 | 12/14 | 0 | 0/3 | 0.118 | 0.559 | 3.075 s (T4) |

Resultados en el split de calibración retenido (n=247): precisión de disposición 179/247 (72.5%), precisión de evaluación de reglas 232/247 (93.9%), clears estrictos 1 / 0 mal, AUROC 0.871 / 0.916, sospechosas clasificadas como expected_activity 0 (19/39 exactas, las otras 20 escaladas a needs_review), ECE 0.069 y Brier 0.377.

## Requisitos de hardware

- El adaptador en sí ocupa ~15 MB en RAM (arrays float32 NumPy), pero requiere el lector vegaml con Qwen3.5-4B congelado para extraer las características de 15.360 dimensiones.
- VRAM estimada para el lector base de 4B: aproximadamente 8-9 GB en fp16, 5-6 GB en cuantización de 8 bits y 3-4 GB en 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: T4 (usada en la medición de latencia, 0.849 s mediana) y L4 (usada para kev-4b-spudguard, 0.337 s). Con 4B en fp16 cabe en RTX 4090, RTX 3090, A10, L4 y A100/H100 con holgura.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits; en fp16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: el motor vegaml 0.20.8 es el entorno previsto; el lector Qwen3.5-4B puede servirse con vLLM, TGI o llama.cpp para la extracción de características, aunque el autor no documenta estas integraciones.
- Latencia: 0.849 s mediana en T4 para el pipeline completo con el lector; el adaptador lineal añade un coste despreciable.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Disp (qual73) | Rule (qual73) | Brier | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| vega-u-4b-spudguard | Cabezas lineales sobre lector 4B congelado | ~15 MB de adaptador + 4B de lector | No disponible | 82.2% | 86.3% | 0.295 | Apache-2.0 | Hugging Face |
| kev-4b-spudguard | Adaptador SpudGuard sobre lector 4B | No disponible | No disponible | 84.9% | 89.0% | 0.205 | No disponible en la información | Hugging Face |
| jaredpalmer/kev-4b (zero-shot) | Modelo base sin adaptador | No disponible | No disponible | 56.2% | 89.0% | 0.559 | No disponible en la información | Hugging Face |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos de alternativas genéricas de triaje de seguridad.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en telemetría real de producción no está validado y puede degradarse por diferencias de distribución.
- Requiere pasar exactamente las definiciones de pregunta EV2_QUESTIONS con las que se extrajeron las características; un prompt distinto invalida las cabezas.
- Solo inglés: no soporta telemetría ni consultas en otros idiomas.
- No es un modelo generativo: no puede explicar sus decisiones ni mantener conversaciones; solo emite etiquetas y probabilidades.
- Recall de la clase suspicious limitado: 8/14 en qual73, frente a 12/14 de kev-4b-spudguard; las sospechosas no detectadas se escalan a needs_review, lo que aumenta la carga de revisión humana.
- Dos clears estrictos incorrectos en qual73 (13 bien / 2 mal), un riesgo relevante si se automatiza el descarte de alertas con umbrales altos.
- Métricas declaradas por el autor y marcadas como no verificadas; la suite de evaluación es sintética y de solo 73 casos, con intervalos de confianza amplios.
- El Brier score de 0.295 en qual73 es notablemente peor que el 0.205 de kev-4b-spudguard, lo que indica menor calidad de las probabilidades en ese conjunto.
- Dependencia del motor vegaml 0.20.8 y de la variante concreta vega-U; cambios en el lector o en la versión del motor pueden romper la compatibilidad de las características.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de datos reales de entrenamiento limita la confianza para despliegues en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PotatoLordsLaboratory/vega-u-4b-spudguard
- Modelo base vega-U: https://huggingface.co/nandakishorm/vega-U
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del motor vegaml: https://github.com/NandhaKishorM/vegaml
- Adaptador comparable kev-4b-spudguard: https://huggingface.co/PotatoLordsLaboratory/kev-4b-spudguard
