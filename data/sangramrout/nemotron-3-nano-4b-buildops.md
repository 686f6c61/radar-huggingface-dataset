# sangramrout/Nemotron-3-Nano-4B-BuildOps

## Resumen

Nemotron-3-Nano-4B-BuildOps es un ajuste fino (fine-tuning) del modelo base NVIDIA Nemotron-3-Nano-4B-BF16, desarrollado por el usuario sangramrout para la competición White Circle Halo (track ft-nemotron). El modelo está especializado en planificación de operaciones de edificios: recibe una ficha del edificio (tamaño, construcción, manejadoras de aire, horario, banda de confort), la previsión meteorológica horaria del día siguiente y una nota opcional del operador, y genera en JSON un plan de calefacción y refrigeración con diez ajustes sobre el controlador por defecto del edificio.

El modelo cuenta con aproximadamente 3.973 millones de parámetros (3,97 B) y se distribuye en formato safetensors con código personalizado (`nemotron_h`), lo que requiere `trust_remote_code` en transformers. Su relevancia radica en que demuestra una mejora sustancial en ahorro de costes (26,78 % en el conjunto de test frente a -2,44 % del modelo base) en el simulador Smart Buildings, con una tasa de días inseguros del 0 % en test, manteniendo además capacidades generales de razonamiento y seguimiento de instrucciones cercanas al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (híbrida transformer + Mamba, segun tags `nemotron_h`) |
| Parametros totales | 3.973.556.832 (~3,97 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no indicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | NVIDIA Nemotron Open Model License (`license: other`) |
| Formato de pesos | safetensors (tamano del repo: 8,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA Nemotron-3-Nano-4B-BF16, etiquetada como `nemotron_h`, que combina capas de atención transformer con proyecciones Mamba (el propio autor menciona "attention + Mamba in/out projections" en el ajuste LoRA). El entrenamiento se realizó en cinco fases documentadas: (1) LoRA SFT con rango 16 sobre proyecciones de atención y Mamba de entrada/salida, 2 épocas, semilla 0, usando 2.893 planes generados por un profesor de simulador más 2.423 filas de replay general; (2) fusión del adaptador con la herramienta merge-peft-adapters de Halo; (3) SMPO (preferencia) sobre 1.142 pares que contrastan un plan seguro y económico frente a uno que "explotó"; (4) fusión del adaptador SMPO sobre los tensores con `lora_merge.py`; y (5) mezcla de pesos 0,9 × modelo ajustado + 0,1 × base, lo que recuperó IFEval hasta quedar a 0,6 puntos del base.

El dataset de entrenamiento está publicado como `sangramrout/buildops-nemotron-train`. No se dispone de información sobre el número total de tokens de preentrenamiento del base ni sobre la composición detallada del dataset de replay general.

## Capacidades

- Generación de planes de operación HVAC en formato JSON: diez ajustes sobre el controlador por defecto del edificio a partir de ficha del edificio, previsión meteorológica horaria y nota opcional del operador.
- Razonamiento general: GSM8K 92,3 % con razonamiento activado y 81,0 % desactivado (base: 92,7 % / 71,7 %).
- Seguimiento de instrucciones: IFEval 87,8 % con razonamiento activado y 83,7 % desactivado (base: 88,4 % / 84,7 %).
- Modo de razonamiento activable/desactivable (etiquetas think); la evaluación de seguridad se realizó con razonamiento desactivado y decodificación greedy.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes multi-paso.

## Casos de uso

- Planificación diaria de HVAC en edificios simulados: el modelo genera el plan de calefacción y refrigeración del día siguiente en JSON, listo para inyectar en el controlador del edificio; es adecuado porque fue entrenado y evaluado específicamente en el simulador Smart Buildings con un 26,78 % de ahorro en test.
- Evaluación de políticas de control energético en investigación: permite comparar estrategias de control por defecto frente a planes generados por el modelo en entornos simulados con métricas de coste (60 % confort, 20 % energía, 20 % carbono).
- Optimización multiobjetivo confort-energía-carbono: el modelo aprende a equilibrar la banda de confort con el coste energético y las emisiones, con 0 % de días inseguros en el conjunto de test.
- Adaptación a climas no vistos: en el conjunto pre-registrado de Minneapolis (58 días, 9 edificios) logró un 24,0 % de ahorro, lo que lo hace útil para estudiar generalización climática.
- Generación de datos sintéticos de planes operativos: los planes JSON generados pueden servir como datos de entrenamiento o validación para otros modelos de control de edificios.
- Prototipado de asistentes de operador de edificio: aunque el modelo ignora las notas del operador en la práctica, puede integrarse en pipelines de generación de planes automáticos con revisión humana.
- Benchmark de ajuste fino eficiente: el proceso (LoRA + SMPO + mezcla de pesos) sirve como referencia reproducible para especializar modelos pequeños en dominios técnicos concretos.

## Benchmarks y rendimiento

Resultados publicados por el autor (una respuesta greedy por día, edificios no vistos en entrenamiento):

| Conjunto | Días (edificios) | Modelo base | Este modelo [IC 95 %] | Días inseguros (base / este) |
|---|---|---|---|---|
| Test, H100 (3 ejecuciones, 14 dic; mismos planes cada vez) | 193 (18) | -2,44 % | +26,78 % | 1,6 % / 0 % |
| Test, L40S (media de 3 ejecuciones) | 193 (18) | -2,5 % | +26,6 % (semilla 0: +26,9 % [+20,5, +33,5]) | 1,0-1,6 % / 0 % |
| Fresh, pre-registrado | 149 (20) | -1,2 % | +30,5 % [+24,2, +37,7] | 0,7 % / 0,7 % |
| Clima no visto (Minneapolis), pre-registrado | 58 (9) | -2,2 % | +24,0 % [+15,5, +33,1] | 0 % / 0 % |

Ahorro = (coste del plan por defecto - coste del plan) / coste por defecto, donde el coste es el coste diario del simulador (60 % confort, 20 % energía, 20 % carbono).

Habilidades generales (comprobación del autor):

| Benchmark | Este modelo (razonamiento on / off) | Base (on / off) |
|---|---|---|
| GSM8K | 92,3 % / 81,0 % | 92,7 % / 71,7 % |
| IFEval | 87,8 % / 83,7 % | 88,4 % / 84,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~3,97 B parámetros en BF16 se requiere aproximadamente 8 GB de VRAM para los pesos, más overhead de contexto y activaciones.
- GPU recomendadas: el autor evaluó en H100 y L40S; por tamaño, el modelo cabe en GPUs consumer de gama alta (p. ej. RTX 4090 con 24 GB) en BF16.
- Opciones de despliegue: vLLM, con la línea de lanzamiento en `competition/buildops/eval_command.py` (`--print_launch`); también es compatible con transformers usando `trust_remote_code` por el código personalizado `nemotron_h`.
- Decodificación recomendada: greedy (temperatura 0) y razonamiento desactivado, que es como se evaluó la seguridad.
- Latencia y throughput: no disponibles. Se documenta que en L40S la decodificación greedy no fue bit-reproducible (tres ejecuciones: +26,9 %, +26,45 %, +26,45 %), mientras que en H100 las tres ejecuciones produjeron los mismos planes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-BuildOps (este) | ~3,97 B | no disponible | +26,78 % ahorro en test (simulador); GSM8K 92,3 % on | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~3,97 B | no disponible | -2,44 % ahorro en test; GSM8K 92,7 % on | NVIDIA Nemotron Open Model License | Hugging Face |
| Otros modelos de ~4 B especializados en edificios | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (planificación HVAC en edificios) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo evaluado en el simulador Smart Buildings; no se ha probado en un edificio real.
- El modelo ignora las notas del operador: eliminarlas del prompt no cambia la salida.
- La decodificación greedy no fue bit-reproducible en L40S (variación entre +26,9 % y +26,45 %); en H100 sí fue consistente.
- Los resultados de seguridad (0 % de días inseguros) corresponden a decodificación greedy y razonamiento desactivado; otros ajustes de decodificación pueden alterar el comportamiento.
- Idioma limitado al inglés.
- Licencia NVIDIA Nemotron Open Model License: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar (MIT, Apache 2.0).
- Riesgo de alucinación en la generación de JSON: el plan debe validarse contra el esquema esperado antes de inyectarlo en un controlador real.
- El modelo requiere código personalizado (`nemotron_h`) y `trust_remote_code`, lo que implica revisar el código antes de ejecutarlo en producción.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangramrout/Nemotron-3-Nano-4B-BuildOps
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/sangramrout/buildops-nemotron-train
- Writeup de la competición: https://huggingface.co/spaces/sangramrout/buildops-nemotron-writeup
- Código: https://github.com/skr3178/halo/tree/work/competition/buildops
- Publicación en X: https://x.com/skr3178/status/2130658149053124649
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
