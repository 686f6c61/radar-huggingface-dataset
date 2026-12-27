# yixuanzheng/Thinking-Jev-PAR

## Resumen

Thinking-Jev PAR es un conjunto de modelos de investigación publicados por el usuario yixuanzheng en Hugging Face, derivados mediante ajuste fino de Qwen/Qwen2.5-0.5B. Implementa razonamiento latente ("latent reasoning") sobre una arquitectura de transformer con bucles ("looped transformer"): en lugar de generar tokens intermedios de cadena de pensamiento, reutiliza ocho capas intermedias del modelo base ejecutándolas varias veces sobre el mismo estado oculto.

El modelo está diseñado para una única tarea sintética de tipo ProsQA: determinar a qué concepto pertenece una persona a partir de 48 hechos barajados y cadenas de deducción de entre 1 y 12 saltos ("hops"). Incluye variantes con presupuesto de cómputo configurable ("thinking budget") y controladores de parada temprana aprendidos que deciden cuántas pasadas aplicar.

Es relevante como pieza de investigación sobre computación adaptativa y razonamiento latente, no como modelo de propósito general: el propio autor advierte explícitamente de que no debe usarse fuera de su dominio sintético. El repositorio ocupa 14,1 GB y contiene múltiples carpetas de modelos, controladores y scripts auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre Qwen/Qwen2.5-0.5B; se reutilizan 8 capas intermedias en múltiples pasadas (razonamiento latente) |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen2.5-0.5B tiene aproximadamente 0,5 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el input de ejemplo ronda los 460 tokens (433 de hechos y 27 de pregunta) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (tarea sintética en inglés; no se declara cobertura multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B (transformer decoder-only) y lo transforma en un "looped transformer": toma ocho capas intermedias y las aplica repetidamente (de 1 a 12 pasadas según la variante) sobre el estado latente, sin emitir tokens intermedios. Existen varias configuraciones: "vertical-strict" (un salto por pasada, todos los tokens reescritos), "vertical-relaxed" (dos saltos por pasada), "horizontal" (tras dos pasadas completas, cada pensamiento es un bloque corto nuevo que ve a los anteriores), "narrow" (solo se reescriben los tokens de la pregunta) y un control "pause" que no realimenta nada. También hay variantes "retention" con objetivo de intercambio de estado (state-swap) para conservar las deducciones.

El entrenamiento se realizó sobre grafos sintéticos al estilo ProsQA con preguntas de 1 a 6 saltos (los modelos, salvo `single-pass-12hop-s0`, nunca vieron 7-12 saltos en entrenamiento, usados como test de generalización). No hay datos de RLHF/DPO documentados. Los controladores de parada temprana (arquitectura de halting controllers de Hyungjoo Chae, commit `c83def6`) se ajustaron sobre estos modelos para decidir el número de pasadas a partir de márgenes y estados intermedios.

## Capacidades

- Deducción multi-salto en grafos sintéticos (1-12 hops) a partir de 48 hechos barajados.
- Respuesta a preguntas de pertenencia a concepto (elegir entre dos opciones).
- Presupuesto de cómputo configurable: número fijo de pasadas (`passes=k`) o parada aprendida por controlador.
- Devuelve respuesta, probabilidad, margen (log-odds de la primera opción) y pasadas consumidas.
- Trazado de estados y márgenes intermedios (`trace`, `think`) para métodos de parada.
- Voting sobre reformulaciones para modelos de una pasada (`vote`).
- Tool calling: no documentado / no disponible.
- Visión o audio: no soportadas.
- Multilingüe: no disponible; solo tarea en inglés.
- Agentes y razonamiento multi-paso general: no soportado (no es propósito general).

## Casos de uso

- Investigación en razonamiento latente: comparar razonamiento en espacio latente frente a cadenas de pensamiento explícitas sobre ProsQA, midiendo precisión por número de saltos.
- Estudio de computación adaptativa: usar los controladores de parada para analizar el equilibrio precisión/compute en distintas reglas (`trajectory`, `single state`, `prompt only`, `early budget`).
- Benchmark de transformers con bucles: emplear las variantes vertical, horizontal y narrow como base reproducible para probar arquitecturas looped.
- Evaluación de generalización fuera de distribución: entrenar en 1-6 saltos y medir caída en 7-12 saltos (tabla del README: 0,971 en 1-6 frente a 0,644 en 10-12 para `vertical-strict-s0`).
- Comparación de coste computacional: usar el desglose de billion multiply-adds (199 por pasada en single-pass; 58 por pasada extra en vertical) para estudio de eficiencia.
- Validación de controladores de halting: el repo incluye `verify.py` y `example.py` para comprobar respuestas y archivos tras descarga completa, útil como harness de pruebas.
- Didáctica: construir un ejemplo mínimo de integración con transformers y safetensors para explicar razonamiento latente en artículos técnicos.

## Benchmarks y rendimiento

Resultados publicados en el README (precisión sobre 500 grafos nuevos, 12.000 preguntas, azar = 0,50; entrenados en 1-6 saltos salvo indicación):

| Modelo | Pasadas (def./test) | 1-6 | 7-9 | 10-12 | Global |
|---|---|---|---|---|---|
| `vertical-strict-s0` | 9 / 12 | 0,971 | 0,906 | 0,644 | 0,873 |
| `vertical-strict-s1` | 9 / 12 | 0,930 | 0,910 | 0,630 | 0,850 |
| `vertical-relaxed-s0` | 6 / 8 | 0,981 | 0,893 | 0,629 | 0,871 |
| `vertical-relaxed-s1` | 5 / 8 | 0,970 | 0,857 | 0,580 | 0,844 |
| `horizontal-s0` | 5 / 8 | 0,987 | 0,868 | 0,589 | 0,858 |
| `horizontal-s1` | 6 / 8 | 0,976 | 0,870 | 0,615 | 0,859 |
| `narrow-s0` | 5 / 8 | 0,980 | 0,876 | 0,591 | 0,857 |
| `narrow-s1` | 5 / 8 | 0,960 | 0,851 | 0,581 | 0,841 |
| `pause-s0` | 3 / 8 | 0,991 | 0,842 | 0,554 | 0,844 |
| `retention-s0` | 6 / 8 | 0,960 | 0,840 | 0,590 | 0,840 |
| `strict-init-s0` | 9 / 12 | 0,980 | 0,780 | 0,530 | 0,820 |
| `single-pass-s0` | 1 | 0,995 | 0,784 | 0,507 | 0,821 |
| `single-pass-s0` (7 votos) | — | 1,000 | 0,930 | 0,581 | 0,878 |
| `single-pass-12hop-s0` (entrenado en 1-12) | 1 | 0,995 | 0,983 | 0,926 | 0,975 |

Nota del README: `vertical-strict-s1`, retention, strict-init y el modelo de 12 saltos se evaluaron en otros conjuntos de 500 grafos, por lo que las diferencias pequeñas solo son comparables dentro de un mismo conjunto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al estar basado en Qwen2.5-0.5B y pesar el repo 14,1 GB con múltiples variantes, un modelo individual en FP32/BF16 debería caber en GPU de consumo (rango de unos pocos GB), aunque no se publican cifras.
- GPU recomendadas: no disponibles (no se documentan A100, H100 ni RTX 4090).
- Cabida en GPU de consumo: plausible por tamaño de parámetros, pero no confirmado en la documentación.
- Despliegue: se usa la librería transformers mediante el módulo `par.py` del repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Coste computacional publicado: 199 billion multiply-adds por pregunta en una pasada; 174 en la primera pasada vertical y 58 por pasada adicional; 290 en tres pasadas horizontales/narrow y 3,4 por pasada extra.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ProsQA, global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thinking-Jev PAR (`vertical-strict-s0`) | ~0,5B (base Qwen2.5-0.5B) | no disponible | 0,873 (1-6: 0,971) | Apache 2.0 | Hugging Face, repo propio |
| Qwen2.5-0.5B (base) | ~0,5B | no disponible en esta ficha | no evaluado en ProsQA en la información disponible | Apache 2.0 | Hugging Face |
| `single-pass-12hop-s0` (del mismo repo) | ~0,5B | no disponible | 0,975 global (1-12 entrenado) | Apache 2.0 | Hugging Face |
| ProsQA original (referencia arXiv:2412.06769) | no disponible | no disponible | no disponible | no disponible | Paper |

No se conocen alternativas públicas directamente comparables fuera del propio repositorio; las variantes internas (single-pass, pause, 12-hop) actúan como baselines.

## Limitaciones y advertencias

- El autor lo declara explícitamente: "These are not general-purpose models". No sirve para generación libre, código, matemáticas generales ni conversación.
- Dominio restringido: solo responde a preguntas de pertenencia a concepto sobre grafos sintéticos de 48 hechos y 1-12 saltos.
- Los modelos (salvo `single-pass-12hop-s0`) solo se entrenaron con 1-6 saltos; la precisión cae notablemente en 10-12 saltos (0,50-0,64).
- Riesgo de alucinación no evaluado fuera del dominio sintético; no hay datos.
- Idiomas: no se declara soporte multilingüe; las tareas son en inglés.
- Sesgos: no documentados, pero el dataset es sintético y no representa distribución real.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni validado para producción.
- Tamaño del repo (14,1 GB) y dependencia de scripts propios (`par.py`, `words.json`, controladores) implican integración artesanal, no un pipeline estándar de transformers.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.

## Enlaces

- Hugging Face: https://huggingface.co/yixuanzheng/Thinking-Jev-PAR
- Paper ProsQA (referencia): https://arxiv.org/abs/2412.06769
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
