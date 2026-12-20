# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de "preference tuning nativo" (serie `s01c_language_medium`). El objetivo declarado es el entrenamiento en el idioma `su` (sundanés) partiendo de un conjunto de datos de razonamiento matemático traducido, `sanggusti/gsm8k-su-rft`.

El modelo hereda la arquitectura transformer densa de Llama 3.2 3B Instruct (aproximadamente 3.200 millones de parámetros, contexto de 128 000 tokens según la familia base) y añade adaptadores LoRA entrenados sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento emplea 390 filas del dataset, 3 épocas, rango LoRA 16 y alpha 32.

Su relevancia es acotada: se trata de un artefacto de investigación con 139 descargas y 0 likes, pensado para medir el efecto del ajuste fino en un idioma de bajos recursos sobre una tarea concreta (GSM8K en sundanés), no como un modelo de propósito general listo para producción. La licencia declarada en la model card es MIT, aunque el modelo base subyacente (Llama 3.2) está sujeto a la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct) con adaptadores LoRA |
| Parametros totales | Aproximadamente 3.200 millones (heredados del modelo base; no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la familia Llama 3.2 3B Instruct soporta 128 000 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 6,5 GB) |
| Idiomas soportados | `su` (sundanés) declarado en la model card; el modelo base soporta inglés y otros idiomas de Llama 3.2 |
| Licencia | MIT (declarada en la model card); el modelo base está sujeto a Llama 3.2 Community License |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE. Sobre esa base se aplica un ajuste fino supervisado con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales de atención y MLP. Los hiperparámetros declarados incluyen batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, `max_grad_norm` 1,0 y 3 épocas, con `train_on_inputs=True` y semilla 33.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0,390. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning + SFT) dentro del estudio `s01c_language_medium`. No se documentan detalles sobre la composición lingüística del dataset ni sobre si hubo fases adicionales de RLHF o DPO más allá del ajuste supervisado.

## Capacidades

- Generación de texto conversacional en sundanés (`su`) y, por herencia del modelo base, en inglés.
- Resolución de problemas aritméticos de estilo GSM8K (razonamiento matemático de varios pasos) en sundanés.
- Razonamiento multi-paso básico orientado a problemas de matemáticas de nivel escolar.
- Capacidad conversacional multi-turno heredada de Llama 3.2 3B Instruct (formato instruct).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido (thinking mode) ni etiquetas think.

## Casos de uso

- Evaluación de investigación en NLP de bajos recursos: el modelo sirve como punto de medida para comparar el efecto de RFT-SFT con LoRA sobre sundanés frente a otros checkpoints de la misma serie (`s01c_language_medium`), usando el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-su`.
- Clasificación y resolución de problemas aritméticos escolares en sundanés: puede emplearse para generar soluciones paso a paso a problemas de GSM8K traducidos, con una precisión reportada de 0,3268 sobre 1319 ejemplos.
- Generación de datos sintéticos de entrenamiento: al estar ajustado sobre GSM8K en sundanés, puede producir borradores de soluciones matemáticas que luego se filtran por coincidencia numérica para ampliar datasets de entrenamiento.
- Prototipado de asistentes conversacionales en sundanés: con 3B parámetros y licencia MIT declarada, es viable desplegarlo en entornos de investigación para probar interacción conversacional básica en ese idioma.
- Estudio de transferencia cross-lingüe: permite analizar cuánto conocimiento matemático en inglés del modelo base se transfiere al sundanés tras un ajuste LoRA con solo 390 filas.
- Benchmarking de pipelines de evaluación multilingüe: el checkpoint y su configuración de evaluación (temperatura 0,0, max tokens 2048, intervalos Wilson 95 %) sirven como referencia reproducible para validar herramientas de scoring numérico localizado.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3268 [0,302; 0,353] | 1319 | No disponible | No disponible | `sanggusti/gsm8k-su@f1708e79` |

El scorer empleado es `numeric_match_locale` (primario), con decodificación a temperatura 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La model card indica explícitamente que no hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora frente a Llama 3.2 3B Instruct sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de aproximadamente 3.200 millones de parámetros en FP16, se requieren del orden de 6-7 GB de VRAM; en cuantización de 8 bits, aproximadamente 3,5-4 GB; en 4 bits, aproximadamente 2-2,5 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no datos declarados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en FP16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: el repo usa la librería `transformers` y está etiquetado como compatible con `text-generation-inference` y `endpoints_compatible`. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM en la información disponible, aunque al ser un modelo Llama 3.2 modificado con LoRA sería convertible a GGUF mediante herramientas estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3` | ~3,2B (base) | No disponible | 0,3268 en `gsm8k-su` (n=1319) | MIT declarada (base: Llama 3.2 Community License) | Hugging Face, 139 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | ~3,2B | 128 000 tokens | No evaluado en `gsm8k-su` en la información disponible | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Otros checkpoints de la serie `s01c_language_medium` | ~3,2B (base) | No disponible | No disponible | MIT declarada | No disponible en la información proporcionada |

No se dispone de datos comparativos frente a otros modelos ajustados para sundanés ni frente a modelos de tamaño similar en tareas GSM8K multilingües en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- Precisión limitada: 0,3268 de exactitud en `gsm8k-su` implica que aproximadamente dos de cada tres problemas no se resuelven correctamente.
- Sin referencia del modelo base: no se puede determinar si el ajuste mejora o degrada el rendimiento respecto a Llama 3.2 3B Instruct, ya que la evaluación base no está disponible.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Llama 3.2 3B Instruct hereda los sesgos del modelo base y los del dataset `gsm8k-su-rft` (390 filas, cobertura 0,390).
- Riesgo de alucinación: presente como en cualquier modelo de 3B parámetros; especialmente relevante en problemas matemáticos donde puede generar pasos plausibles pero incorrectos.
- Limitaciones de idioma: el ajuste se centra en `su` (sundanés); el rendimiento en otros idiomas no está evaluado y podría degradarse respecto al modelo base.
- Restricciones de licencia: aunque la model card declara MIT, el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, que impone condiciones adicionales para uso comercial y requiere atribución; es necesario verificar la compatibilidad antes de cualquier uso comercial.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste LoRA; se asume la del modelo base (128 000 tokens) pero no está verificado.
- Tamaño del repo: 6,5 GB, lo que sugiere que puede incluir pesos en precisión completa o múltiples artefactos; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
