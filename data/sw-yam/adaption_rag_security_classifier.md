# sw-yam/adaption_rag_security_classifier

## Resumen

`sw-yam/adaption_rag_security_classifier` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-3-4b-pt`, un transformer denso de 4.000 millones de parametros de la familia Gemma 3 de Google. El adaptador ha sido generado con la plataforma AutoScientist de Adaption Labs y esta orientado a una unica tarea de dominio: clasificacion de seguridad en el contexto de RAG (recuperacion aumentada), segun indica el nombre del repositorio.

El adaptador se publica en formato safetensors con pesos LoRA en FP32 (sin cuantizar) y un tamano de repositorio de 0,3 GB. Se entrenó sobre 1.249 filas de datos de instruccion, todas del dominio "technology" (100 %), con rango LoRA 32, alpha 64 y 3 epocas. Su relevancia practica es limitada: se trata de un adaptador muy especializado, de autor individual, sin descargas ni validacion externa, y con una mejora reportada de solo el 14 % de win rate frente al modelo base en el dominio de tecnologia.

No es un modelo generalista: debe entenderse como una capa de ajuste fino sobre Gemma 3 4B para una tarea concreta de clasificacion de seguridad en pipelines RAG, y su uso en produccion exige evaluacion propia antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 text) con adaptador LoRA sobre atencion y MLP |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto de pesos entrenables (r=32, alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones soportadas por Gemma 3 (no especificadas en la ficha) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (licencia personalizada; no se detalla el texto) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer denso de 4B parametros. El ajuste es un LoRA con rango 32, alpha 64 y dropout 0,05, aplicado a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo en precision mixta BF16, manteniendo los pesos entrenables LoRA como master weights en FP32, y el adaptador se exporta directamente desde esos master weights en FP32 sin cuantizacion.

El procedimiento es SFT (supervised fine-tuning) sobre datos en formato de instruccion, con 3 epocas, batch size "max", learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y `train_on_inputs=false`. El dataset de entrenamiento consta de 1.249 filas, con distribucion de dominio 100 % tecnologia. No se reporta el numero de tokens totales, la composicion del dataset, ni si hubo fases de RLHF o DPO. La evaluacion se hizo sobre un conjunto de test held-out in-distribution y un conjunto especifico de dominio mas amplio para medir generalizacion.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Gemma 3 4B.
- Clasificacion de seguridad orientada a pipelines RAG (tarea objetivo del adaptador, segun el nombre del repositorio).
- Ajuste fino de instruccion: el adaptador responde al formato `### Instruction: ... ### Response:` (el modelo base no tiene chat template).
- Capacidades heredadas del modelo base Gemma 3 4B: razonamiento basico, generacion de codigo y matematicas a nivel de modelo de 4B (no evaluadas especificamente en este adaptador).
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en la informacion disponible.
- Multilingue: solo ingles declarado en la model card.

## Casos de uso

- Filtrado de seguridad en pipelines RAG: el adaptador puede clasificar fragmentos recuperados o consultas de usuario para detectar contenido inseguro antes de pasarlos al generador, integrándose como paso previo a la generacion de respuesta.
- Moderacion de contenido en aplicaciones de busqueda semantica: al estar ajustado sobre el dominio tecnologia, puede servir para etiquetar documentos tecnicos recuperados segun su riesgo de seguridad.
- Clasificacion de prompts en asistentes tecnicos: uso como clasificador binario o multiclase de solicitudes potencialmente maliciosas (prompt injection, exfiltracion de datos) en un asistente interno.
- Investigacion academica sobre adaptadores LoRA: el repositorio documenta hiperparametros y configuracion de AutoScientist, lo que lo hace util como referencia reproducible de un flujo SFT con LoRA sobre Gemma 3 4B.
- Prototipado rapido de clasificadores de dominio: al ser un adaptador pequeno (0,3 GB) sobre un base de 4B, permite experimentar con bajo coste de almacenamiento y despliegue en una GPU consumer.
- Evaluacion comparativa de tecnicas de ajuste: puede usarse como baseline para medir el efecto de LoRA r=32 frente a otros rangos o metodos de fine-tuning en tareas de clasificacion de seguridad.

## Benchmarks y rendimiento

Unica metrica publicada en la model card:

| Dominio | Win rate frente al modelo base |
|---|---|
| technology | 14 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se reportan metricas de precision, recall, F1 ni matriz de confusion para la tarea de clasificacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa unos 0,3 GB; el modelo base Gemma 3 4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion 4-bit alrededor de 2,5-3 GB (estimaciones basadas en el tamano del modelo base, no publicadas en la ficha).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) para inferencia en BF16 con holgura.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB o mas en cuantizacion 4-bit/8-bit; en BF16 completo se recomienda 12 GB o mas.
- Opciones de despliegue: transformers + peft (merge_and_unload para fusionar el adaptador), vLLM y TGI tras fusionar el adaptador al modelo base; llama.cpp/Ollama requeririan convertir el modelo fusionado a GGUF (no documentado en la ficha).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sw-yam/adaption_rag_security_classifier` (LoRA sobre Gemma 3 4B) | 4B base + LoRA r=32 | No disponible | Win rate 14 % vs base en tecnologia | other (personalizada) | Hugging Face, 0 descargas |
| `google/gemma-3-4b-pt` (modelo base) | 4B | No disponible en esta ficha | Referencia base | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Clasificadores de seguridad dedicados (p. ej. modelos de moderacion tipo Llama Guard) | 1B-8B segun variante | No disponible en esta ficha | No comparable con los datos disponibles | Licencias especificas de cada modelo | Hugging Face |

La comparativa cuantitativa no es posible con la informacion disponible: no hay benchmarks comunes publicados para este adaptador. Como referencia cualitativa, el adaptador solo mejora un 14 % de win rate sobre su propio base en el dominio technology, por lo que un clasificador de seguridad dedicado y evaluado con metricas estandar seria la alternativa natural a considerar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo con datos de dominio tecnologia en ingles, el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: inherente al modelo base generativo; el adaptador no reporta metricas de calibracion ni de falsos positivos/negativos en clasificacion.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto efectiva depende del modelo base y no se especifica.
- Restricciones de licencia: licencia "other" sin texto detallado en la informacion disponible; ademas hereda las condiciones de uso de Gemma 3, que deben revisarse antes de uso comercial.
- Caveat de produccion: el adaptador se entreno con `train_on_inputs=false` y espera el formato `### Instruction: ... ### Response:`; el modelo base no tiene chat template, por lo que integrarlo en un stack conversacional exige gestionar el prompt manualmente.
- Repositorio sin descargas ni likes y de autor individual: no hay evidencia externa de validacion independiente ni de mantenimiento.
- La evaluacion reportada (win rate del 14 %) es una metrica agregada y no sustituye a una evaluacion de precision/recall especifica de la tarea de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sw-yam/adaption_rag_security_classifier
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Plataforma Adaption (AutoScientist): https://adaptionlabs.ai
