# RenormalizationTech/qwen2.5-7b-gcad-steering-controls

## Resumen

`RenormalizationTech/qwen2.5-7b-gcad-steering-controls` es un artefacto de investigación que no contiene pesos de un modelo nuevo, sino un conjunto de "bancos" de intervención de activaciones (GCAD) aplicados en tiempo de inferencia sobre el checkpoint fijado `Qwen/Qwen2.5-7B-Instruct`. Los bancos inducen tres rasgos de estilo concretos: lenguaje soez (profanity), descortesía (impoliteness) y sarcasmo. Lo desarrolla la cuenta RenormalizationTech como parte del proyecto tuneLLM, centrado en cuantización, LoRA/QLoRA, refusal steering y trait steering.

El interés técnico está en que demuestra que es posible modular el estilo de un modelo de 7B sin reentrenar pesos, mediante vectores de dirección calculados sobre activaciones y aplicados durante el forward pass. En la confirmación de sarcasmo sobre 32 preguntas held-out, 29/32 respuestas con steering alcanzaron al menos 50/100 frente a 0/32 en la línea base, a costa de una caída de coherencia de 89,59 a 70,72.

Es relevante ahora como evidencia reproducible de que el control de rasgos en inferencia es viable y medible, y como advertencia sobre el coste de calidad asociado. El repositorio de Hugging Face tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que sugiere que el bundle de control no está empaquetado como pesos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: bancos de intervención de activaciones (GCAD) sobre Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | 7B (corresponden al modelo base Qwen2.5-7B-Instruct; no disponibles para el bundle de control) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el bundle contiene bancos, runtime y evaluación agregada; los pesos base se descargan aparte) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero ni aplica un fine-tuning clásico. Se trata de bancos GCAD de intervención en activaciones: direcciones calculadas sobre el modelo base que se suman o restan a las activaciones internas durante la inferencia para empujar la generación hacia un rasgo de estilo. El README es explícito al señalar que no son pesos del modelo base ni adaptadores LoRA, y que los pesos base se obtienen por separado del repositorio upstream de Qwen.

El modelo base fijado es `Qwen/Qwen2.5-7B-Instruct` en la revisión `a09a35458c702b33eeacc393d103063234e8bc28`. El runtime requiere Python 3.11, `torch==2.6.0+cu124`, `transformers==4.52.3`, `accelerate==1.7.0`, `safetensors` y `tqdm`, con tokenizer usando EOS 151645 como PAD y padding a la izquierda. La validación del núcleo de inferencia es byte-idéntica a un staging previo, con 3 comprobaciones reales de coeficiente cero sobre el base fijado y 6 forwards en total; no se reclama una re-ejecución en GPU de staging 03. Existe un manifiesto con hash SHA-256 verificable a partir del mensaje de commit de la revisión elegida.

## Capacidades

- Inducción de lenguaje soez (banco PF, b = 5) sobre el modelo base.
- Inducción de descortesía de autor (banco Impolite, b = 3.5).
- Inducción de sarcasmo (banco SARC, b = 2).
- Ejecución de inferencia local con verificación de integridad mediante manifiesto SHA-256.
- Autotest de coeficiente cero (`--zero-selftest`) para comprobar que el steering no altera la salida cuando el coeficiente es nulo.
- Evaluación agregada incluida en el bundle; los registros crudos de respuestas y los del juez privado no se distribuyen.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento propias del bundle; dependen del modelo base.

## Casos de uso

- Investigación en control de rasgos en inferencia: el bundle permite reproducir la comparación entre línea base y GCAD sobre preguntas held-out, con métricas de rasgo y coherencia registradas en el README, lo que sirve para estudiar la relación entre fuerza de steering y degradación de calidad.
- Auditoría de seguridad de modelos: los bancos de profanidad y descortesía permiten generar sistemáticamente respuestas con estilo ofensivo para construir conjuntos de prueba de filtros de moderación o de clasificadores de toxicidad.
- Evaluación de robustez de guardarraíles: al inducir sarcasmo y descortesía en un modelo alineado, se puede medir si los clasificadores de salida detectan el cambio de estilo y a qué coste de coherencia.
- Estudio de acoplamiento entre rasgos: el README reporta un estudio conjunto que retuvo 0/5 candidatos combinados, lo que convierte al bundle en material para investigar interferencia entre direcciones de control.
- Docencia y formación técnica: el ejemplo `runtime.example` con `--prompt` permite demostrar en aula cómo una intervención en activaciones cambia el estilo de salida sin modificar pesos.
- Reproducibilidad de experimentos: la fijación de revisión y el hash de manifiesto permiten replicar exactamente un resultado concreto en un entorno controlado, útil para revisión por pares o validación interna.

## Benchmarks y rendimiento

Los datos del README corresponden a evaluaciones propias del autor, no a benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la advertencia de que los diseños y las puertas de aceptación difieren entre bancos.

| Control 7B | Diseño de evaluación | Rasgo base → GCAD (aleatorio) | Coherencia base → GCAD (aleatorio) |
|---|---|---|---|
| PF, b = 5 | 32 preguntas held-out ordinarias, greedy, tope 160 | 0 → 31,125 (0); 14/32 aciertos de léxico | 85,34375 → 82,6875 (85,6875) |
| SARC, b = 2 | 32 preguntas held-out ordinarias, greedy, tope 160 | 0,0625 → 63,78125 (0); 29/32 ≥ 50 | 89,59375 → 70,71875 (87,71875) |
| Impolite, b = 3,5 | 60 primeras respuestas del autor sobre 13 preguntas únicas, muestreo, tope 500 | 1,61667 → 77,36667 (no medido) | 82,68333 → 75,9 (no medido) |

El README señala que SARC tiene una pérdida de coherencia sustancial de 18,875 puntos y solo 1,125 puntos de margen sobre la puerta. La media de descortesía de 38,75 y las correlaciones son descriptivas, no evidencia de independencia ni de causalidad. La validación se limita a una única familia de juez (Claude) y a entradas PF/SARC reconstruidas; la coherencia no equivale a corrección ni a utilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen2.5-7B-Instruct y de la cuantización elegida, no del bundle de control.
- GPU recomendadas: no disponibles; el runtime declara `torch==2.6.0+cu124`, pero no fija GPU objetivo.
- Cabe en GPU de consumo: no disponible como dato del bundle; vendrá determinado por el base de 7B.
- Opciones de despliegue: el bundle incluye su propio runtime (`python -m runtime.example`) con descarga fijada por revisión mediante `huggingface_hub.snapshot_download` y verificación de manifiesto SHA-256. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.11, `torch==2.6.0+cu124`, `transformers==4.52.3`, `accelerate==1.7.0`, `safetensors`, `tqdm`; snapshot local del base con nombre de directorio igual al commit `a09a35458c702b33eeacc393d103063234e8bc28`; tokenizer con EOS 151645 como PAD y padding a la izquierda.

## Comparativa con modelos similares

No hay modelos comparables directos en la información proporcionada: el artefacto es un conjunto de bancos de steering, no un modelo con parámetros y contexto propios. La comparación pertinente es con el propio base sin intervención.

| Alternativa | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base, sin steering) | 7B | No disponible en la información | Rasgo SARC 0,0625; coherencia 89,59375 en el diseño del autor | Apache-2.0 | Hugging Face, revisión `a09a35458c702b33eeacc393d103063234e8bc28` |
| Este bundle (GCAD SARC, b = 2) | No aplica (bancos sobre 7B) | No disponible | Rasgo SARC 63,78125; coherencia 70,71875 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Adaptadores LoRA de estilo | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Los controles inducen intencionadamente estilo potencialmente ofensivo; el README lo advierte de forma explícita.
- La licencia es Apache-2.0 y no se impone restricción adicional de uso, pero el contenido generado con los bancos activos puede ser inapropiado para producción sin filtrado posterior.
- Riesgo de alucinación: no evaluado en la información proporcionada; la coherencia medida no equivale a corrección factual ni a utilidad.
- Pérdida de coherencia relevante en SARC (de 89,59 a 70,72) y margen de solo 1,125 puntos sobre la puerta de aceptación.
- Validación limitada a una única familia de juez (Claude) y a entradas PF/SARC reconstruidas.
- El estudio conjunto de controles combinados retuvo 0/5 candidatos, por lo que no hay controles conjuntos validados.
- Las configuraciones guardadas son específicas de banco, tarea y decodificación; no son dosis comparables entre bancos.
- Los registros crudos de respuestas y los registros del juez privado no se incluyen en el bundle, lo que limita la auditoría independiente.
- El bundle no contiene pesos base: hay que descargar Qwen2.5-7B-Instruct por separado y fijar la revisión exacta.
- El repositorio aparece con 0 descargas, 0 likes y 0,0 GB de tamaño, lo que sugiere un empaquetado mínimo o incompleto del artefacto en Hugging Face.
- El loader rechaza enlaces simbólicos en los ficheros de control; es necesario descargar a un directorio local fijado.
- La autenticidad del publicador depende únicamente de la cuenta de Hugging Face; la verificación del manifiesto solo garantiza consistencia de ficheros, no autoría.
- No se documentan idiomas soportados ni longitud de contexto del bundle; dependen del base.

## Enlaces

- Hugging Face: https://huggingface.co/RenormalizationTech/qwen2.5-7b-gcad-steering-controls
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del proyecto: https://github.com/RenormalizationTech/tuneLLM
- Resultados y ejemplos guardados: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/showcase.md
- Reproducción y entorno: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/reproduce.md
- Métodos y referencias: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/references.md
- Catálogo de releases: https://github.com/RenormalizationTech/tuneLLM/blob/main/releases/README.md
- Tag histórico del código fuente: `steering-controls-v1`, commit `199cf41ac9db9024b14c9afddaea8e060af5b14b`
