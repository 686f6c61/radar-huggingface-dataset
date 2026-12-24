# ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA

## Resumen

`Qwen3.5-4B-Wazuh-Triage-LoRA` es un modelo de clasificación de alertas de seguridad desarrollado por Mehdi Challakh (RAGraph.ai) sobre el modelo base Qwen3.5-4B. Su propósito es puntuar ventanas de 10 minutos de alertas Wazuh de un mismo host y estimar la probabilidad de que cada línea de log forme parte de actividad maliciosa, así como el riesgo agregado de toda la ventana. La versión publicada (build interno v1.8, 26 de octubre de 2026) se distribuye como tres adaptadores LoRA de rango 16 entrenados con semillas distintas, que se promedian en log-odds para formar un ensemble.

La pieza diferencial es su método de lectura: en lugar de generar texto, realiza una única pasada hacia adelante y lee los log-odds de dos tokens etiqueta (`A` malicioso frente a `B` benigno) en cada marcador ` ?` de las líneas juzgadas y en la posición final de respuesta. El modelo está entrenado específicamente para el tráfico benigno de un sitio concreto (un laboratorio con forma de GOAD), por lo que su utilidad práctica es filtrar y priorizar alertas para un analista SOC en ese entorno y no como detector genérico.

Su relevancia actual radica en que demuestra que un modelo de 4B con adaptadores de 124 MB y entrenamiento de 1,2 horas en una RTX 4090 puede ofrecer triaje de alertas con throughput de unos 8,7k tokens/s en bf16, lo que permite desplegarlo como capa de pre-filtrado en pipelines SOC con costes de cómputo muy contenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), solo modelo de lenguaje; adaptadores r=16, α=32, dropout 0.05 sobre todas las proyecciones de atención, Gated DeltaNet y MLP |
| Parametros totales | Modelo base 4B (no disponible el desglose exacto); adaptadores: 32,5M parámetros entrenables cada uno (124 MB por adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. La entrada típica es de unas 2,8–3,5k tokens (≤40 líneas juzgadas + ≤6 líneas de contexto) |
| Tipos de cuantizacion | No disponible (la model card no documenta cuantizaciones del adaptador ni del modelo base) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors PEFT (`adapter_model.safetensors` + `adapter_config.json`); tres carpetas `adapter_s1234/`, `adapter_s2/`, `adapter_s3/` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA, no un modelo completo: se aplica sobre Qwen3.5-4B con rango 16, α 32 y dropout 0.05 en todas las proyecciones de atención, Gated DeltaNet y MLP, lo que suma 32,5M de parámetros entrenables por adaptador. Se entrenaron tres semillas (1234, 2 y 3) y se distribuyen como ensemble promediando los log-odds de los tres adaptadores. El entrenamiento consistió en una época sobre 4.610 ventanas por semilla, con un coste de 1,2 horas por semilla en una RTX 4090 (pico de 13 GB de VRAM). El stack fijado es Wazuh 4.14.9, torch 2.13.0, transformers 5.18.0 y peft 0.21.2.

La innovación técnica destacable es la lectura por token de etiqueta ("label-token readout"): cada ventana se renderiza como texto (cabecera con rol del host, disponibilidad de historial, leyenda de líneas, tarjetas de reglas Wazuh y las líneas de alerta con marcadores ` ?`) y el modelo puntúa, sin generar texto, los log-odds de `A` (malicioso) frente a `B` (benigno) en cada marcador y en la posición final. El score de ventana que mejor funcionó es el máximo de los scores de línea. La model card no detalla la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación binaria de líneas de alerta Wazuh (malicioso frente a benigno) mediante log-odds, sin generación de texto.
- Cálculo de score agregado de ventana de 10 minutos por host (el máximo de los scores de línea).
- Lectura de alertas con log-odds por línea en una única pasada hacia adelante.
- Procesamiento de ventanas renderizadas de hasta 40 líneas juzgadas y 6 de contexto (unas 2,8–3,5k tokens).
- Funcionamiento en ensemble de tres adaptadores LoRA (promedio de log-odds).
- Inferencia de baja latencia: aproximadamente 0,35 s por ventana y adaptador en una RTX 4090 en bf16.
- Capacidades de chat o generación textual: no disponibles en este adaptador (el modelo base sí las tiene, pero este adaptador está entrenado para lectura por token de etiqueta).
- Soporte de tool calling, agentes, visión o audio: no disponible en el adaptador.
- Multilingüismo: solo inglés.

## Casos de uso

- Triaje de alertas SOC en un entorno Wazuh concreto: el modelo ordena las ventanas de 10 minutos por riesgo y señala las líneas candidatas a ser maliciosas, de modo que el analista revisa primero lo prioritario. Es adecuado porque fue ajustado sobre el tráfico benigno rutinario de un sitio concreto y aprende qué actividad administrativa es habitual allí.
- Pre-filtrado de alertas en pipelines de ingestión: como no genera texto y procesa una ventana en unos 0,35 s por adaptador en una RTX 4090, puede ejecutarse sobre cada ventana entrante para reducir el volumen antes de la correlación manual o de una fase de análisis más costosa.
- Detección de accesos privilegiados anómalos: en el ejemplo de la model card, el modelo marca un primer login de root y deja pasar la actividad rutinaria del sitio; se puede usar como regla de priorización de accesos administrativos fuera de patrón.
- Monitorización nocturna o de turnos con analistas reducidos: el ensemble puntúa cada línea y re-evalúa el riesgo de la ventana en cada alerta nueva, permitiendo alarmar solo cuando una ventana cruza un umbral elegido en validación.
- Integración con Wazuh 4.14.9 en producción: la model card fija esa versión de Wazuh, y el repositorio incluye el código de renderizado (`render/lines.py`, `render/build.py`, `render/rule_cards.py`) para reproducir exactamente el formato de entrada con las tarjetas de reglas Wazuh.
- Evaluación comparativa de reglas y baselines: el repositorio publica `scores/<model>/<split>.jsonl` con los scores de las tres semillas, el ensemble y todos los baselines en `val`, `test_w2`, `test_w4`, `test_w6` y `test_dedale`, además de `scores/recompute.py` para recalcular cada métrica sin GPU; sirve para comparar el comportamiento del clasificador frente a reglas estáticas.
- Investigación metodológica sobre lectura por token de etiqueta: el paper adjunto (v2, 16 páginas) documenta el enfoque de fine-tuning de un modelo de 4B para triaje de alertas Wazuh específico de sitio, lo que permite reutilizar la metodología en otros despliegues.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index) para la tarea "Wazuh alert-window triage":

| Dataset | Ventanas (ataque) | F1 de ventana (umbral de validación) | Average Precision |
|---|---|---|---|
| GOAD-shaped lab, test day w4 | 96 (17) | 0,92 | 1,00 |
| GOAD-shaped lab, test day w6 | 434 (28) | 0,79 | 0,83 |
| DEDALE weeks 3-4 (APT real) | 41.895 (24) | 0,52 | 0,89 |

Notas: el F1 se calcula con el umbral elegido en validación. El umbral del ensemble es p > 0,65 para el laboratorio y p > 0,91 para DEDALE (en `thresholds.json`). Los conjuntos DEDALE son APT reales con muy pocas ventanas de ataque (24 de 41.895), lo que explica el F1 bajo pese a un AP alto.

## Requisitos de hardware

- VRAM para entrenamiento: pico de 13 GB en una RTX 4090 por semilla (1,2 h de entrenamiento por semilla, una época de 4.610 ventanas).
- VRAM para inferencia: no disponible como cifra explícita; el modelo base es de 4B en bf16, por lo que el peso del base puede rondar los 8 GB, más el espacio de activaciones de una entrada de 2,8–3,5k tokens y el adaptador de 124 MB. Es una estimación del redactor, no un dato de la model card.
- GPU recomendadas: RTX 4090 (datos medidos por el autor: unos 8,7k tokens/s en bf16 y unos 0,35 s por ventana y adaptador). No hay datos para A100, H100 ni otras GPUs.
- GPU consumer: la RTX 4090 está soportada y medida. No se documentan resultados en GPUs de menor VRAM.
- Opciones de despliegue: PEFT (librería declarada), con stack fijado torch 2.13.0, transformers 5.18.0, peft 0.21.2. No se documentan soportes de vLLM, llama.cpp u Ollama.
- Latencia y throughput: 0,35 s por ventana y adaptador en RTX 4090 en bf16; el ensemble de tres adaptadores implica tres pasadas por ventana. La latencia total del ensemble no se declara.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información disponible: la model card no publica comparaciones con otros clasificadores de alertas ni con otros modelos del mismo tamaño.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Wazuh-Triage-LoRA | 4B base + 32,5M por adaptador | No disponible (entradas de 2,8–3,5k tokens) | F1 0,52–0,92; AP 0,83–1,00 en los tres datasets evaluados | Apache-2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Específico de sitio: está ajustado sobre el tráfico benigno de un sitio concreto (laboratorio con forma de GOAD). Su principal fortaleza, conocer qué actividad administrativa es rutinaria allí, es también la razón por la que no se traslada sin cambios a un sitio nuevo. La model card indica explícitamente que no es un detector de propósito general.
- Rendimiento dependiente del dominio: el F1 baja a 0,52 en APT reales (DEDALE weeks 3-4) pese a un AP de 0,89, con solo 24 ventanas de ataque entre 41.895. El umbral de validación para DEDALE (p > 0,91) es muy distinto del del laboratorio (p > 0,65), lo que sugiere sensibilidad del umbral al entorno.
- Métricas no verificadas: todos los resultados del model-index están marcados como `verified: false`. Los números del laboratorio proceden de conjuntos propios del autor.
- Sesgos e idioma: solo inglés (`en`). No se documentan sesgos específicos.
- Alucinación: no aplica en el sentido habitual porque no se genera texto, pero sí hay riesgo de clasificación errónea por confiar en el score de línea como verdad absoluta. La ventana se puntúa con el máximo de los scores de línea, lo que puede amplificar un falso positivo aislado.
- Datos de entrenamiento no publicados: los logs propios del laboratorio, las ventanas de entrenamiento y el texto renderizado de las ventanas no forman parte del release, así que la reproducibilidad total del entrenamiento no es posible.
- Licencia: Apache-2.0, sin restricciones documentadas para uso comercial en la model card. El modelo base Qwen3.5-4B también es Apache-2.0 según la model card.
- Stack de inferencia fijado: Wazuh 4.14.9, torch 2.13.0, transformers 5.18.0, peft 0.21.2. Dependencias fuera de esas versiones no han sido validadas.
- Uso de GPU: los requisitos de VRAM fuera de RTX 4090 no están documentados; conviene validar el déficit de memoria antes de producción en hardware distinto.
- Etiquetas think: la model card no menciona etiquetas de razonamiento del modelo base; al leer por token de etiqueta, este adaptador no usa razonamiento textual.

## Enlaces

- Hugging Face: https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (PDF, 16 páginas, v2 del 26 de octubre de 2026): https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA/blob/main/paper/paper.pdf
- DOI del paper: https://doi.org/10.5281/zenodo.25452456
- Vídeo de demostración (1 minuto, simulado): https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA/blob/main/assets/slm-soc-demo.mp4
- Esquema de uso (`example.py`): https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA/blob/main/example.py
