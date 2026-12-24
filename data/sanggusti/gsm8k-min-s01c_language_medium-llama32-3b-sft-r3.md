# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de investigacion derivado de `meta-llama/Llama-3.2-3B-Instruct` mediante ajuste fino supervisado con LoRA (RFT-SFT) sobre el conjunto `sanggusti/gsm8k-min-rft`, un subconjunto de GSM8K traducido o adaptado a la lengua min (minangkabau, codigo ISO `min`, familia de lenguas de Indonesia). Lo publica el usuario sanggusti dentro de un estudio de "preference tuning nativo" identificado como `s01c_language_medium`, con semilla 33.

El modelo resuelve un problema concreto de investigacion: medir hasta que punto un ajuste fino ligero con LoRA sobre un modelo de 3B puede trasladar capacidad aritmetica de razonamiento (GSM8K) a un idioma de bajos recursos. El resultado reportado es una precision de 0,3897 (intervalo de Wilson al 95 %: 0,364-0,416) sobre 1319 ejemplos de evaluacion en min, con decodificacion determinista (temperatura 0,0) y 2048 tokens maximos.

Es relevante ahora por su caracter de artefacto reproducible: documenta revision exacta del dataset, hiperparametros completos de LoRA, configuracion de la serie y criterio de evaluacion, algo poco frecuente en modelos de bajos recursos. No obstante, es un artefacto de investigacion con 152 descargas y 0 likes, sin referencia base comparativa en la matriz de evaluacion, por lo que su uso en produccion no esta respaldado por datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (el modelo base es Llama-3.2-3B-Instruct de 3B; el recuento del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | `min` (minangkabau); el modelo base soporta multilingue, pero no se detalla en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only. Sobre el se aplica un ajuste fino supervisado (SFT) con adaptadores LoRA de rango 16, alpha 32 y dropout 0,05, aplicados a todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa 3 epocas, batch size 4, tasa de aprendizaje 2e-4 con planificador coseno (0,5 ciclos, warmup del 3 %), `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-min-rft` en la revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`, con 427 filas y una cobertura declarada de 0,427. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT) con LoRA; no se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa. El estudio se enmarca en una serie `s01c_language_medium` con registro de linaje (configuracion de serie, pines de revisiones de datos, exportaciones de evaluacion y ledger de experimentos).

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base.
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste especifico para la lengua min (minangkabau) en tareas de matematicas escolares.
- Capacidad multilingue residual del modelo base Llama-3.2-3B-Instruct, aunque no evaluada en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.
- No se documenta longitud de contexto extendida ni tecnicas de attention lineal.

## Casos de uso

- Investigacion sobre transferencia cross-lingue en razonamiento aritmetico: el checkpoint sirve como punto de comparacion en estudios que midan cuanto conocimiento matematico de un modelo 3B se conserva tras un ajuste LoRA sobre 427 ejemplos en min.
- Evaluacion reproducible de metodologias RFT-SFT: al documentar revisiones de dataset, hiperparametros y semilla (33), permite replicar el experimento y comparar variantes de la serie `s01c_language_medium`.
- Generacion de respuestas educativas en min para problemas de aritmetica escolar: con una precision del 38,97 % en el conjunto de evaluacion, es adecuado como基线 de investigacion, no como tutor en produccion.
- Analisis de sensibilidad al idioma: comparar la precision en min (0,3897) frente a otros idiomas de la misma serie de experimentos para caracterizar el efecto del idioma de entrenamiento.
- Benchmarking de eficiencia de LoRA en modelos de 3B: el checkpoint permite medir el coste computacional de un ajuste de 3 epocas con rango 16 sobre todas las lineales.
- Prototipado de pipelines de evaluacion con `numeric_match_locale`: sirve para validar scorers y configuraciones de decodificacion (temperatura 0,0, 2048 tokens) antes de aplicar el pipeline a modelos mayores.
- Estudio de linaje y trazabilidad de artefactos: el modelo ejemplifica un flujo con pines de datos y ledger de experimentos, util como referencia para disenar registros de experimentacion en laboratorios pequenos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3897 [0,364; 0,416] | 1319 | no disponible (?) | no disponible (?) | `sanggusti/gsm8k-min@d468efb6` |

El scorer empleado es `numeric_match_locale`, con temperatura 0,0 y 2048 tokens maximos; los intervalos son de Wilson al 95 %. La model card indica explicitamente que no hay referencia base disponible ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora atribuible al ajuste fino con los datos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente. Para el modelo base de 3B en precision completa se requieren aproximadamente 6-8 GB de VRAM; en cuantizacion de 8 bits, en torno a 4 GB, y en 4 bits, en torno a 2-3 GB. Estas cifras son estimaciones del modelo base, no del checkpoint, que no documenta cuantizaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del base (3B), cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100, pero el autor no publica mediciones.
- Cabe en GPU consumer: probablemente si, por el tamano del base (3B), aunque el modelo no lo confirma ni indica cuantizacion probada.
- Opciones de despliegue: compatible con transformers y text-generation-inference segun los tags; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI verificado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B-Instruct + LoRA) | 3B (base) | no disponible | 0,3897 (n=1319, Wilson 95 %) | MIT | Hugging Face, 152 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128k segun ficha oficial del base (no verificada aqui) | no disponible en esta matriz | Llama 3.2 Community License | Publico en Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) | no disponible | no disponible | MIT segun esta ficha | Publicos por el mismo autor, segun linaje |
| Alternativas de ajuste LoRA multilingue de 3B en min | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de una comparativa cuantitativa con modelos equivalentes en min dentro de la informacion proporcionada; la model card no incluye linea base (`?` en la columna Base y Delta).

## Limitaciones y advertencias

- Artefacto de investigacion declarado explicitamente ("Research artifact"); no hay evidencia de uso en produccion.
- La model card no indica sesgos conocidos; por herencia del modelo base, pueden existir sesgos linguisticos y culturales no evaluados en min.
- Riesgo de alucinacion no cuantificado; precision del 38,97 % en el conjunto de evaluacion implica un 61 % de respuestas incorrectas en problemas aritmeticos, lo que desaconseja su uso en contextos donde la exactitud sea critica.
- No se documenta la longitud de contexto efectiva tras el ajuste ni el comportamiento con prompts largos.
- No se documentan cuantizaciones ni pruebas de despliegue en motores de inferencia distintos de transformers/TGI.
- La licencia del checkpoint es MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` se rige por la Llama 3.2 Community License; el uso comercial debe verificar el cumplimiento de ambas condiciones.
- El tag de idioma es `min`, pero la lista de idiomas de Hugging Face aparece como "no disponibles"; no se detalla el nivel de competencia en otros idiomas.
- Solo 427 filas de entrenamiento y 3 epocas con LoRA de rango 16: riesgo de sobreajuste al conjunto y baja generalizacion fuera de la distribucion de GSM8K-min.
- Intervalo de confianza amplio ([0,364; 0,416]) sobre 1319 ejemplos; diferencias de pocos puntos porcentuales no son estadisticamente significativas.
- No hay verificación del recuento de parametros del checkpoint en Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir del mismo.
- La model card indica `train_on_inputs=True`, lo que puede afectar la calidad de la generacion en formato chat si el plantilla no esta alineada con la de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft (revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`)
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-min (revision `d468efb6`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
