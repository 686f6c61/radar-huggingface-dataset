# zzkai098/gemma4-e4b-a12a-span-loss-lora

## Resumen

Gemma-4-E4B span-loss SFT LoRA (A12a) es un adaptador LoRA de bajo rango desarrollado por el usuario zzkai098 sobre el checkpoint oficial cuantizado de Google `google/gemma-4-e4b-it-qat-q4_0-unquantized`. No es un modelo completo, sino un ajuste fino supervisado (SFT) de 18 MB que modifica el comportamiento del modelo base en una tarea muy concreta: copiar código de forma literal dentro de los argumentos de la herramienta `edit_file` en flujos de agente de programación, sin alterar la elección de herramienta ni la política de acciones del modelo.

El problema que aborda es el de la "pérdida de span" (span loss): en lugar de aplicar la función de pérdida a toda la secuencia de tokens, el entrenamiento solo penaliza los valores de los campos `old_string` y `new_string` (más el delimitador de cierre), de modo que el adaptador aprende a reproducir fragmentos de código exactos sin degradar la capacidad del modelo para decidir qué herramienta invocar. Según la model card, esto corrige el colapso de acciones de un adaptador anterior (A5) que forzaba ediciones en el 95,5% de los primeros pasos y resolvía solo 1 de 80 tareas.

El adaptador se publicó en el contexto de la competición Kaggle Gemma 4 Developer Agent y está pensado para servirse con vLLM 0.19.1 sobre el checkpoint QAT w4a16. Su relevancia es acotada: es una pieza de investigación reproducible (código y pipeline en GitHub) más que un modelo de propósito general, y su utilidad práctica está ligada a pipelines de agentes de código que usen el formato de herramientas de la competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 (modelo base: `google/gemma-4-e4b-it-qat-q4_0-unquantized`) |
| Parametros totales | no disponible (adaptador de 18 MB; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se sirve sobre checkpoint QAT w4a16 (`gemma-4-e4b-it-qat-w4a16-ct`); tambien compatible con PEFT en bf16 sobre el checkpoint q4_0 sin cuantizar |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 4) |
| Licencia | Gemma Terms of Use (license: gemma); el codigo del repositorio GitHub es MIT |
| Formato de pesos | safetensors (PEFT/LoRA), rango r = 8, alpha = 16, dropout 0.05 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 y dropout 0.05 aplicado exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo de lenguaje (no de la torre de visión, si la hubiera). Los nombres de tensor siguen el formato de la competición (`base_model.model.model.language_model.layers.N...`). El entrenamiento se realizó con transformers 5.13.1 y peft 0.21.2, una época, learning rate 1e-4, sobre aproximadamente 2.000 muestras de edición de un solo paso minadas de SWE-rebench con separación a nivel de repositorio (repo-level hold-out).

La innovación técnica es la función de pérdida selectiva: solo se calcula la pérdida sobre los valores de `old_string` y `new_string` y el delimitador de cierre `<|"|>`, nunca sobre los tokens de acción. Esto evita que el adaptador sobreajuste la política de selección de herramientas y preserve la distribución original de acciones del modelo base. La model card reporta la curva de pérdida en `train_log.json`.

## Capacidades

- Copia literal de fragmentos de código en los argumentos de `edit_file` (campo `old_string` y `new_string`) con una tasa de acierto del 80,3% en edición forzada sobre held-out, frente al 28,0% del modelo base.
- Preservación de la política de acciones del modelo base: 0% de ediciones en el primer paso sin haber leído ningún archivo, tanto en base como en A12a.
- Integración en flujos de agente multi-turno con tool calling (formato de herramientas de la competición Kaggle Gemma 4 Developer Agent).
- Replay fuera de distribución sobre 320 llamadas reales: 59,1% de copia literal frente al 54,4% del base.
- No se documentan capacidades adicionales (visión, audio, thinking mode, multilingüismo específico) más allá de las heredadas del modelo base Gemma 4, que no se detallan en la información proporcionada.

## Casos de uso

- Agentes de edición de código en producción: el adaptador se carga sobre el checkpoint QAT en vLLM y permite que un agente de SWE reproduzca fragmentos exactos al aplicar parches, reduciendo fallos por `old_string` no encontrado en pipelines de refactorización automatizada.
- Investigación en funciones de pérdida selectiva: sirve como referencia reproducible (código MIT en GitHub) para estudiar cómo el enmascaramiento de la pérdida por span afecta a la política de acciones en agentes.
- Evaluación de adaptadores LoRA en competiciones: útil como baseline para comparar técnicas de SFT sobre Gemma 4 en tareas de agente de desarrollo.
- Reproducción de experimentos de colapso de acciones: el contraste con el adaptador A5 (95,5% de ediciones en primer paso, 1/80 resueltas) permite analizar empíricamente el equilibrio entre copia literal y selección de herramienta.
- Fine-tuning incremental sobre Gemma 4 QAT: el adaptador demuestra un flujo de trabajo con PEFT en bf16 sobre el checkpoint q4_0 sin cuantizar, reutilizable para otras tareas de copia de spans.
- Despliegue con vLLM y LoRA dinámico: el comando `vllm serve ... --enable-lora --max-lora-rank 8` permite servir el adaptador junto al modelo base en un mismo endpoint para pruebas A/B controladas.

## Benchmarks y rendimiento

Datos reportados en la model card (temperatura T = 0):

| Metrica | Base | A12a |
|---|---|---|
| Primer paso es una edicion (sin leer archivo) | 0% | 0% |
| Edicion forzada en held-out: `old_string` encontrado | 28,0% | 80,3% |
| Replay fuera de distribucion (320 llamadas reales), copia literal | 54,4% | 59,1% |
| Agente multi-turno, 80 tareas FreshSWE (emparejadas) | 18 | 20 (no significativo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 18 MB y se sirve sobre el checkpoint QAT w4a16 del modelo base, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponible; la model card solo especifica vLLM 0.19.1 como servidor de referencia.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 8 --lora-modules main_lora=<ruta>` sobre `google/gemma-4-e4b-it-qat-w4a16-ct`; también PEFT en bf16 con `PeftModel.from_pretrained` sobre `google/gemma-4-e4b-it-qat-q4_0-unquantized`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| A12a (este adaptador) | LoRA sobre Gemma 4 E4B QAT | 18 MB de adaptador | no disponible | 80,3% copia literal en edicion forzada; 20/80 FreshSWE | Gemma Terms of Use | Hugging Face (0 descargas) |
| A5 (adaptador previo del mismo autor) | LoRA sobre Gemma 4 E4B QAT | no disponible | no disponible | 95,5% ediciones en primer paso; 1/80 FreshSWE | Gemma Terms of Use | Referenciado en la model card |
| Gemma 4 E4B base (QAT) | Modelo completo | no disponible | no disponible | 28,0% copia literal en edicion forzada; 18/80 FreshSWE | Gemma Terms of Use | Google / Hugging Face |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora en copia literal (80,3% frente a 28,0%) no se tradujo en un aumento significativo de tareas resueltas (20 frente a 18 sobre 80 tareas FreshSWE, marcado como no significativo en la model card).
- El adaptador está entrenado solo para la tarea de edición de un solo paso con el formato de herramientas de la competición; su comportamiento fuera de ese formato no está validado.
- Solo modifica las proyecciones de atención del modelo de lenguaje; no se documenta su efecto sobre otras capacidades del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan los del modelo base Gemma 4.
- Licencia Gemma Terms of Use: restricciones para uso comercial derivadas del modelo base; el código del repositorio GitHub es MIT, pero los pesos del adaptador no.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-08); no hay evidencia de uso en producción ni validación independiente.
- El tamaño del repo se reporta como 0.0 GB, lo que puede indicar que los pesos no están completamente subidos o que el reporte de Hugging Face es impreciso.

## Enlaces

- Hugging Face: https://huggingface.co/zzkai098/gemma4-e4b-a12a-span-loss-lora
- Repositorio GitHub (código, pipeline de datos y evaluación): https://github.com/zzkai098/gemma4-dev-agent
- Competición Kaggle Gemma 4 Developer Agent: https://www.kaggle.com/competitions/gemma-4-developer-agent
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it-qat-q4_0-unquantized
