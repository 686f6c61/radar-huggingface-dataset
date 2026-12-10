# sajuofficial/looptrace-sft-carry-hold

## Resumen

Looptrace-sft-carry-hold es un adaptador LoRA (PEFT) sobre el modelo de investigación `thinkingmachines/TML-d24-varloop-research`, un transformer con bucles ("looped transformer") de 24 capas. Lo publica el usuario sajuofficial como participación en la competición White Circle Halo (pista ft-inkling, "Readable is not causal"), centrada en el trazado de código sin cadena de pensamiento (no-CoT). El adaptador incorpora además una compuerta de "carry" de 2.304 parámetros entrenable, y una función de pérdida ("hold loss") que entrena pasadas adicionales para preservar la respuesta final.

El problema que aborda es la interpretabilidad mecanicista: entender si las representaciones internas de un modelo de bucles son causalmente responsables de la respuesta, y si dicha responsabilidad se mantiene a lo largo de las pasadas recurrentes. El adaptador se calienta a partir de `looptrace-sft-carry:checkpoint-400` y se entrena 400 pasos con "swap loss" en profundidades 2-6 más la hold loss.

Es relevante porque publica resultados concretos de una ablación arquitectónica: el adaptador mantiene la respuesta híbrida en el 85,6-100 % de pares en profundidades 2-6, y la precisión en 1.200 programas deja de degradarse con pasadas extra (23,2 % a 5 pasadas, 21,8 % a 13). Es un artefacto de investigación, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con bucles (looped transformer) de 24 capas; incluye compuerta de carry de 2.304 parámetros |
| Parametros totales | no disponible (repo de 0,2 GB; el adaptador y la compuerta son de tamaño reducido) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato safetensors del adaptador) |
| Idiomas soportados | no disponibles (entrenado para trazado de código) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/TML-d24-varloop-research`, un transformer de 24 capas con ejecución recurrente ("varloop"), sobre el que se aplica un adaptador LoRA. El adaptador se acompaña de una compuerta de carry de 2.304 parámetros implementada en `looptrace/carry.py` y se carga con la opción `--carry`. Se inicializa a partir de `looptrace-sft-carry:checkpoint-400` y se entrena durante 400 pasos.

El entrenamiento combina dos señales: la "swap loss" aplicada en profundidades 2-6 y una "hold loss" que entrena pasadas adicionales para conservar la respuesta final. Según la model card, la compuerta se abrió más (media 0,16 → 0,22; máximo 0,63 → 0,77) al añadir pares de profundidad 4-6 y la hold loss. No se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Trazado de código sin cadena de pensamiento (no-CoT): el modelo produce la respuesta directamente, sin pasos intermedios explícitos.
- Mantenimiento de la respuesta híbrida a través de múltiples pasadas recurrentes (profundidades 2-6).
- Estabilidad de precisión con pasadas extra: la exactitud en 1.200 programas no cae al aumentar el número de pasadas.
- Evaluación de pares de swap en bucles `for` e `if/else` (rendimiento bajo: 0-11 % zero-shot).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación en interpretabilidad mecanicista: permite estudiar si las representaciones internas de un transformer con bucles son causalmente responsables de la respuesta, usando la compuerta de carry como sonda entrenable.
- Ablaciones arquitectónicas controladas: sirve para comparar el efecto de la hold loss frente a entrenamientos sin ella sobre la estabilidad de la respuesta a distintas profundidades.
- Reproducción de experimentos de la competición Halo: el comando documentado (`patch_passes.py --adapter ... --carry --pairs 200 --depths 4,5 --seed 902`) permite replicar los resultados publicados.
- Estudio de estabilidad de pasadas recurrentes: útil para analizar cómo varía la precisión con 5 frente a 13 pasadas en programas de código.
- Análisis de trazado de código no-CoT: como punto de partida para investigar por qué el modelo falla en pares de bucle `for` e `if/else` (0-11 %).
- Docencia y divulgación sobre transformers con bucles: el adaptador y sus logs en `looptrace/results/` sirven como material didáctico reproducible.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test de swap retenido (híbrido, profundidades 2-6) | 85,6-100 % de pares |
| Test de swap retenido (solo posición de respuesta) | 0-1,1 % |
| Precisión en 1.200 programas (5 pasadas) | 23,2 % |
| Precisión en 1.200 programas (13 pasadas) | 21,8 % |
| CRUXEval exact match (5 pasadas) | 34,5 % |
| Pares zero-shot `for` e `if/else` | 0-11 % |

No se publican comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo del adaptador ocupa 0,2 GB; requiere cargar el modelo base de 24 capas, cuyo tamaño no se detalla).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT con la opción `--carry` y el script `looptrace/patch_passes.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| looptrace-sft-carry-hold | no disponible (adaptador LoRA) | no disponible | 34,5 % CRUXEval EM a 5 pasadas | apache-2.0 | Hugging Face |
| thinkingmachines/TML-d24-varloop-research (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| looptrace-sft-carry (checkpoint previo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría fuera del linaje directo del modelo.

## Limitaciones y advertencias

- Artefacto de investigación: no está pensado para uso en producción ni para tareas generales.
- Rendimiento bajo en tareas de código: 23,2 % de precisión en 1.200 programas y 34,5 % en CRUXEval exact match.
- Falla en pares de bucle `for` e `if/else` zero-shot (0-11 %) y resuelve menos programas de bucle que IIT run 2.
- La respuesta híbrida se mantiene, pero la señal en la posición de respuesta es casi nula (0-1,1 %), lo que limita su uso como trazador directo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos.
- Licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base puede tener condiciones propias no detalladas.
- Depende de scripts y de la compuerta de carry externa (`looptrace/carry.py`) para funcionar correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-carry-hold
- Writeup: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Código (rama `work`, carpeta `looptrace/`): https://github.com/iam-saju/halo
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Checkpoint previo: https://huggingface.co/sajuofficial/looptrace-sft-carry
