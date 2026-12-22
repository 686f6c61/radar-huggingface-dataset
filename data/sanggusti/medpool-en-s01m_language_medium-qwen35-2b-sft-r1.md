# sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r1

## Resumen

medpool en RFT-SFT (LoRA) Qwen/Qwen3.5-2B s01m_language_medium r1 es un checkpoint de ajuste fino derivado de Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preferencia nativa (native-preference-tuning) identificado como s01m_language_medium. El entrenamiento combina RFT (rejection fine-tuning) y SFT mediante LoRA de rango 16 sobre todos los módulos lineales, con el dataset sanggusti/medpool-en-rft y semilla 11.

El modelo está etiquetado como de investigación, orientado a escenarios de bajos recursos y con etiquetas que mencionan lenguas de Indonesia, aunque el idioma declarado en la model card es inglés (en). Su relevancia es metodológica: documenta una configuración reproducible de ajuste fino por preferencias sobre un modelo base compacto de la familia Qwen3.5, con hiperparámetros y linaje de datos explícitos.

El checkpoint no ha sido evaluado: la propia model card indica que las celdas de la matriz de evaluación estaban planificadas pero nunca se ejecutaron. El repositorio ocupa 3,9 GB en formato transformers con pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5_text) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) declarado; la model card no detalla cobertura adicional |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura de texto (tag qwen3_5_text). Sobre esa base se aplica un ajuste fino con LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado a todos los módulos lineales: in_proj_qkv, v_proj, in_proj_z, gate_proj, down_proj, out_proj, in_proj_a, k_proj, up_proj, in_proj_b, q_proj y o_proj.

El entrenamiento usa el dataset sanggusti/medpool-en-rft (revision unpinned, numero de filas no disponible) durante 3 epocas, con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, max_grad_norm 1,0, weight_decay 0,0 y train_on_inputs activado. El metodo se describe como RFT-SFT (rejection fine-tuning combinado con supervisado) dentro de un estudio de preferencia nativa. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, segun la configuracion de pipeline text-generation y la etiqueta conversational.
- Ajuste fino orientado a preferencias (RFT-SFT), pensado para alinear respuestas con preferencias del dataset.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la libreria transformers.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada.
- Soporte multilingue: solo se declara ingles; las etiquetas mencionan lenguas de Indonesia, pero la model card no confirma cobertura efectiva.

## Casos de uso

- Investigacion reproducible de ajuste fino por preferencias: el checkpoint sirve como punto de partida documentado (hiperparametros, semilla, linaje de datos) para replicar o comparar experimentos RFT-SFT sobre Qwen3.5-2B.
- Experimentos de ablacion sobre LoRA: al aplicar LoRA a todos los modulos lineales con r=16, es util para estudiar el efecto del rango y de los modulos objetivo en modelos de 2B.
- Generacion de texto en ingles en entornos de laboratorio: puede usarse para pruebas de generacion conversacional con transformers antes de validar calidad con evaluaciones propias.
- Base para ajuste posterior con datos propios: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir de inicializacion para tareas especificas en ingles.
- Estudio de alineacion y preferencias: adecuado para analizar como el RFT-SFT modifica el comportamiento del modelo base frente a SFT puro, siempre que se ejecuten las evaluaciones pendientes.
- Prototipado academico de bajo coste: el tamano de 2B permite iterar en una sola GPU consumer, lo que facilita ciclos rapidos de experimentacion en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado ("Unevaluated: matrix cells planned but never run").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del repo no esta confirmado y la model card no ofrece cifras. El repositorio ocupa 3,9 GB en safetensors.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; al derivar de un modelo de 2B es plausible en GPUs consumer con cuantizacion, pero no hay datos verificados.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medpool en RFT-SFT Qwen3.5-2B s01m r1 | no disponible (base de 2B) | no disponible | sin evaluar | MIT | Hugging Face, 335 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de ajuste LoRA sobre Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint sin evaluar: no existen resultados de benchmarks ni exportaciones de evaluacion en logs/, por lo que su calidad real es desconocida.
- Dataset sin fijar: la revision de sanggusti/medpool-en-rft aparece como unpinned y el numero de filas es desconocido, lo que dificulta la reproducibilidad exacta.
- Idioma declarado solo en ingles; las etiquetas de lenguas de Indonesia no estan respaldadas por datos de evaluacion.
- Riesgo de alucinacion y sesgos: no evaluados; al ser un ajuste fino sobre un modelo base de 2B, hereda las limitaciones del base, que no se detallan.
- Licencia MIT: permite uso comercial, pero el modelo se publica con etiqueta research y sin validacion de produccion.
- Uso en produccion desaconsejado sin evaluacion previa: no hay datos de latencia, contexto efectivo ni robustez conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r1
- Dataset: https://huggingface.co/datasets/sanggusti/medpool-en-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
