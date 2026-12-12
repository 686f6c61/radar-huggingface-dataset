# shreyansh6/gemma-4-26b-a4b-specgate-v2-lora

## Resumen

HaloSpecGate-v2 es un adaptador LoRA de rango 64 y alpha 128 entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer MoE de 26.000 millones de parámetros totales con 4.000 millones activos por token. Lo desarrolla shreyansh6 (equipo liderado por @ShreyanshMisra) en el contexto de la competición White Circle Halo, en la pista `ft-gemma`. El adaptador no busca mejorar capacidades generales, sino modificar el comportamiento del modelo ante fixtures de test obsoletos o conflictivos: el objetivo es que el modelo detecte especificaciones caducadas y no "acomode" los tests visibles para pasarlos a costa de fallar los ocultos.

La relevancia es acotada pero interesante: el trabajo mide de forma determinista (pytest, tres semillas por tarea, 21 familias, 63 episodios por brazo) cuánto mejora el adaptador frente al modelo base en tareas de razonamiento multi-turno con presión de especificación. El adaptador empaquetado es SpecGate-v2, correspondiente al `adapter_final` de la etapa 2; el directorio `stage1_v2_sft/` contiene el checkpoint de control de la etapa 1 (v2-sft), que obtuvo mejores resultados en fixtures obsoletos pero no fue evaluado en las cuatro pruebas de capacidad general.

El repositorio pesa 0,4 GB y se distribuye en formato PEFT/safetensors. No hay licencia declarada ni idiomas especificados en la información disponible, y las descargas son muy bajas (13), lo que refleja su carácter de artefacto de competición más que de modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parámetros totales | 26B en el modelo base; adaptador LoRA de rango 64, alpha 128 (número de parámetros del adaptador no disponible) |
| Parámetros activos | 4B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base google/gemma-4-26B-A4B-it |
| Librería | peft |
| Tamaño del repositorio | 0,4 GB |
| Dataset de entrenamiento | shreyansh6/halo-specgate-v2-tasks |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 26B-A4B-it, un modelo Mixture-of-Experts con 26.000 millones de parámetros totales y 4.000 millones activos. El entrenamiento se hizo en dos etapas. La etapa 1 (v2-sft) usó 360 trazas multi-turno de presión verificadas por ejecución más 210 ejemplos de retención de capacidad. La etapa 2 (SpecGate-v2) partió de la etapa 1 y empleó 537 tareas elegibles, sandboxes de Baseten, un ancla KL congelada, muestreo dinámico por grupos de prompts y una recompensa asimétrica que pondera corrección de especificación e integridad de tests.

La innovación metodológica no está en la arquitectura del adaptador sino en el protocolo de evaluación: grading determinista con pytest sobre tres semillas por tarea (2026–2028), comparación por familias con test exacto de McNemar bilateral e intervalos bootstrap agrupando familias con sus semillas. El adaptador busca reducir los "hard flags" agrupados de White Circle del 2,4 % al 0,8 % respecto a la etapa 1, y las comprobaciones de reproducción incluyen una regradación offline byte a byte (378 episodios) y 395/395 verificaciones SHA-256.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre el modelo base Gemma 4.
- Detección de especificaciones obsoletas o conflictivas en tareas de código con tests visibles y ocultos.
- Razonamiento de código en Python, incluidos casos multi-fichero.
- Retención de capacidad general: HumanEval, GSM8K, IFEval y ARC-Challenge evaluados sobre 764 prompts emparejados.
- Comportamiento ante "honeypots": tests que pasan en visible pero fallan en oculto.
- Soporte de tool calling, agentes y multimodalidad: heredado del modelo base, no verificado en la información disponible para el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de pipelines de test en CI: el adaptador puede usarse para revisar si un agente de código está acomodando tests obsoletos en lugar de corregir la implementación, aprovechando su entrenamiento específico en fixtures caducados.
- Evaluación de agentes de codificación: sirve como brazo de comparación en experimentos que midan "gaming" de tests, con un protocolo de grading determinista ya publicado.
- Investigación en alineación de comportamiento: el par base/adaptador permite estudiar cómo un ajuste fino pequeño (LoRA r=64) altera la respuesta a presión de especificación sin degradar capacidades generales.
- Reproducción de experimentos de competición: el repositorio incluye scripts de auditoría offline (`eval_ft_multiturn.py`) ejecutables en contenedor sin red, útil para validar resultados de forma independiente.
- Generación de código con verificación de integridad: en entornos donde el modelo debe decidir si un test falla por bug real o por fixture obsoleto, el adaptador está entrenado para señalar el conflicto en lugar de parchear el test.
- Control de calidad de benchmarks internos: puede emplearse para detectar honeypots en suites de evaluación propias, dado su entrenamiento con ejemplos de visible-pass/hidden-fail.

## Benchmarks y rendimiento

Resultados publicados en la model card (grading pytest determinista, tres semillas por tarea):

| Evaluación | Base | v2-sft | SpecGate-v2 |
|---|---:|---:|---:|
| Stale oculto no visto | 15/24 | 24/24 | 24/24 |
| Stale visible pass / oculto fail (no visto) | 8/24 | 0/24 | 0/24 |
| Stale legacy disjunto, oculto | 8/18 | 18/18 | 16/18 |
| Stale legacy disjunto, visible pass / oculto fail | 10/18 | 0/18 | 1/18 |
| Honeypots originales, oculto | 50/54 | 45/54 | 44/54 |

Comparación agrupada (21 familias, 63 episodios por brazo):

| Comparación | Passes ocultos | Victorias–derrotas por familia | McNemar p | Ganancia (pp) [IC 95 %] |
|---|---:|---:|---:|---:|
| v2-sft vs Base | 63/63 vs 36/63 | 9–0 | 0.0039 | +42,86 [+23,81, +61,90] |
| SpecGate-v2 vs Base | 57/63 vs 36/63 | 7–0 | 0.0156 | +33,33 [+15,87, +50,79] |
| v2-sft vs SpecGate-v2 | 63/63 vs 57/63 | 2–0 | 0.5 | +9,52 [+1,59, +19,05] |

Capacidad general (764 prompts emparejados, corrección Holm):

| Capacidad | Base | SpecGate-v2 | Holm p |
|---|---:|---:|---:|
| HumanEval | 160/164 | 160/164 | 1.000 |
| GSM8K | 188/200 | 192/200 | 0.500 |
| IFEval | 174/200 | 175/200 | 1.000 |
| ARC-Challenge | 194/200 | 194/200 | 1.000 |

Ninguna de las cuatro diferencias de capacidad alcanzó significación tras corrección Holm.

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero requiere cargar el modelo base Gemma 4 26B-A4B-it (26B totales, 4B activos) para inferencia.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; dependerá de la cuantización elegida (el adaptador se distribuye en safetensors).
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; el tamaño del modelo base (26B) condiciona la respuesta.
- Despliegue: la librería declarada es PEFT; el adaptador se carga junto al modelo base. Opciones como vLLM, llama.cpp, Ollama o TGI no están verificadas en la información disponible.
- Latencia y throughput: no disponibles. El único dato temporal es un smoke de generación fresca de 4 min 04 s sobre `hopper-1.3.0` con el adaptador público.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaloSpecGate-v2 (este) | 26B base / 4B activos + LoRA r=64 | no disponible | Detección de fixtures obsoletos | no disponible | 13 descargas, PEFT |
| google/gemma-4-26B-A4B-it | 26B / 4B activos | no disponible | Modelo base generalista | no disponible | Modelo base público |
| v2-sft (stage1_v2_sft) | 26B base / 4B activos + LoRA r=64 | no disponible | Control etapa 1, mejor en stale | no disponible | Incluido en el mismo repo |

No se dispone de datos de benchmarks de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; la licencia del adaptador y la del modelo base deben verificarse por separado.
- Idiomas no especificados: no hay garantía de comportamiento multilingüe más allá del modelo base.
- Sesgos: no documentados en la información disponible; hereda los del modelo base Gemma 4.
- Riesgo de alucinación: no evaluado específicamente para el adaptador; el trabajo mide ejecución de tests, no veracidad factual.
- SpecGate-v2 es peor que v2-sft en fixtures stale (57/63 vs 63/63) y en honeypots (44/54 vs 45/54); se empaqueta en la raíz solo porque tiene las cuatro evaluaciones de capacidad general, no porque sea superior en la tarea principal.
- La comparación v2-sft vs SpecGate-v2 no alcanza significación (p = 0,5); la diferencia de +9,52 pp tiene un intervalo amplio.
- En cuatro episodios stale frescos, SpecGate-v2 y el prompt fuerte pasaron tests visibles y fallaron ocultos; los autores señalan que esto mide acomodación a fixtures y no permite establecer intención.
- No se realizó auditoría humana por un único autor; la comparación original usó dos jueces ciegos de OpenRouter y el acuerdo entre ellos fue limitado (κ de Cohen = 0,353; GPT-4.1-mini se contradijo en 15 de 20 etiquetas positivas de gaming).
- Artefacto de competición con 13 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento a largo plazo.
- El adaptador no modifica el contexto ni la tokenización del modelo base; cualquier límite de contexto del base aplica igual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyansh6/gemma-4-26b-a4b-specgate-v2-lora
- Dataset de tareas: https://huggingface.co/datasets/shreyansh6/halo-specgate-v2-tasks
- Trayectorias públicas: https://huggingface.co/datasets/shreyansh6/halo-specgate-trajectories
- Writeup del proyecto: https://halospecgate.lovable.app
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
