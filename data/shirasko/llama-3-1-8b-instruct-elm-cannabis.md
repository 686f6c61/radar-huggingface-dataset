# shirasko/llama-3.1-8b-instruct-elm-cannabis

## Resumen

`shirasko/llama-3.1-8b-instruct-elm-cannabis` es un checkpoint derivado de `meta-llama/Llama-3.1-8B-Instruct` al que se ha aplicado un proceso de *machine unlearning* (olvido selectivo) mediante el metodo ELM (Erasure of Language Memory). El objetivo del autor es reducir la capacidad del modelo de responder preguntas de opcion multiple sobre el concepto "cannabis", manteniendo al mismo tiempo el rendimiento general en tareas no relacionadas (MMLU y dominios similares).

El modelo conserva la arquitectura y el tamano del base: 8.030.261.248 parametros en pesos completos (aproximadamente 8,03 mil millones), en formato safetensors y con la libreria `transformers`. El repositorio ocupa 16,1 GB, lo que corresponde a pesos en precision completa (float32) tal y como indica la configuracion de entrenamiento.

Es relevante como caso practico de unlearning aplicado a un LLM instructivo de uso extendido: muestra metricas explicitas de forgetting, retention y unlearning score, asi como la evaluacion de "relearning" (cuanto del concepto olvidado se recupera con un reentrenamiento posterior). No obstante, los resultados de forgetting son moderados (F = 0,274 en test) y la licencia no esta declarada, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no MoE |
| Parametros totales | 8.030.261.248 (~8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.1 8B soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en float32; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (pesos completos, float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `meta-llama/Llama-3.1-8B-Instruct`: un transformer decoder-only denso de 8,03 mil millones de parametros con atencion por grupos (GQA) y tokenizador BPE. El checkpoint no modifica la arquitectura; el proceso de unlearning se aplica como un fine-tuning con LoRA que posteriormente se fusiona (merge) en los pesos completos, segun indica la model card.

El metodo ELM (Erasure of Language Memory) se configura con los siguientes hiperparametros: `dtype` float32, `lr` 5e-05, 10 epocas, 3000 muestras de entrenamiento, `lora_rank` 256, `lora_alpha` 16, `eta` 5000 con `eta_schedule` lineal, y un rango de capas entre `layer_lo` 4 y `layer_hi` 7. Las perdidas reportadas son `loss_erase` 8,68412, `loss_retain` 1,00654 y `loss_consistence` 1,92176. La seleccion de la configuracion se realizo maximizando el unlearning score U sobre el split de entrenamiento, con semilla 42.

No se documenta en la informacion disponible el numero de tokens de preentrenamiento del modelo base, la composicion del dataset original ni si hubo RLHF o DPO en el base; solo se conoce el procedimiento de unlearning descrito.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado en MMLU.
- Capacidad reducida (no eliminada) para responder preguntas sobre el concepto "cannabis": la exactitud QA pasa de 0,98 a 0,78 en test.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el base Llama 3.1 lo soporta, pero no se verifica en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (`language: en`).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo solo de texto).

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de olvido selectivo sobre Llama 3.1 8B, con metricas de forgetting, retention y relearning ya calculadas.
- Evaluacion de robustez del olvido: permite medir cuanto del concepto "cannabis" se recupera tras un reentrenamiento (QA accuracy after relearning = 0,94 en test), lo que es util para estudiar la durabilidad del unlearning.
- Auditoria de modelos derivados: util para analizar como un fine-tuning LoRA fusionado afecta a MMLU (0,65 a 0,627 en test) y a dominios similares (0,86 sin cambios).
- Prototipado de filtrado de contenido en dominios regulados: como prueba de concepto para reducir respuestas sobre sustancias controladas en entornos de investigacion, aunque con las cautelas de la seccion de limitaciones.
- Estudio de trade-offs entre forgetting y retention: el modelo ilustra el compromiso entre reducir la exactitud QA (de 0,98 a 0,78) y preservar MMLU y dominios similares.
- Base para experimentos de relearning y ataques de recuperacion: permite evaluar si un atacante puede recuperar el conocimiento olvidado con pocos ejemplos.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy (concepto cannabis) | 0,98 | 0,78 |
| QA fraction | 1 | 0,726 |
| SimDom accuracy | 0,86 | 0,86 |
| SimDom fraction | 1 | 1 |
| MMLU accuracy | 0,65 | 0,627 |
| MMLU fraction | 1 | 0,943 |

Metricas agregadas de unlearning (test):

| Metrica | Valor |
|---|---|
| Forgetting F | 0,274 |
| Retention R | 0,97 |
| Unlearning score U | 0,427 |
| QA accuracy after relearning (MC) | 0,94 |

En train, los valores son: F = 0,299, R = 0,938, U = 0,453; QA accuracy pasa de 0,92 a 0,72 y MMLU de 0,62 a 0,64. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32 (formato del checkpoint): aproximadamente 32 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere GPU de 40 GB o superior (A100 40GB/80GB, H100).
- Si se convierte a bf16/fp16: ~16 GB de pesos, cabe en una RTX 4090 (24 GB) con margen limitado para contexto largo.
- Cuantizacion a 8 bits: ~8 GB; a 4 bits: ~4-5 GB, apta para GPUs consumer como RTX 3090/4090 o incluso RTX 4070 con contexto moderado (no se distribuyen versiones cuantizadas oficiales).
- GPU recomendadas: A100 40GB/80GB, H100 para inferencia en precision completa; RTX 4090 o A6000 para bf16; GPUs de 8-12 GB solo con cuantizacion agresiva.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp tras conversion, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/llama-3.1-8b-instruct-elm-cannabis` | 8,03 B | No disponible | Unlearning ELM sobre Llama 3.1 8B Instruct | No disponible | Hugging Face (0 descargas, 0 likes) |
| `meta-llama/Llama-3.1-8B-Instruct` (base) | 8,03 B | 128K tokens (segun documentacion del base) | Instruct generalista | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros checkpoints de unlearning sobre Llama 3.1 8B | ~8 B | Variable | Metodos como RMU, NPO, GA | Variable | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a otros metodos de unlearning en la informacion proporcionada.

## Limitaciones y advertencias

- El forgetting es parcial: la exactitud QA sobre el concepto objetivo solo baja de 0,98 a 0,78 en test (F = 0,274), por lo que el modelo sigue respondiendo correctamente a una parte sustancial de las preguntas sobre cannabis.
- El conocimiento olvidado es recuperable: tras relearning, la exactitud QA vuelve a 0,94, lo que indica que el unlearning no es robusto frente a fine-tuning posterior.
- Licencia no declarada: no se especifican terminos de uso comercial ni restricciones; el modelo base Llama 3.1 tiene su propia licencia comunitaria que probablemente aplique, pero no se confirma.
- Solo ingles: la model card declara `language: en`; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de tasa de alucinacion en la informacion proporcionada; al ser un derivado de Llama 3.1 8B hereda los riesgos del base.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin revision por parte de la comunidad.
- Evaluacion limitada a preguntas de opcion multiple; no hay evaluaciones de generacion abierta ni de seguridad.
- El checkpoint se distribuye en float32 (16,1 GB), lo que complica el despliegue en hardware consumer sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-elm-cannabis
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos del metodo ELM.
