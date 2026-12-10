# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3B parametros, publicado por el usuario sanggusti en Hugging Face. Por la nomenclatura del identificador, el entrenamiento se ha orientado a tareas de razonamiento matematico sobre el conjunto de datos GSM8K, con una variante etiquetada como "language_medium" y una configuracion de entrenamiento "r4" (probablemente un rango LoRA de 4). El modelo se distribuye en formato safetensors con pesos completos (3.212.749.824 parametros, 6,5 GB en el repositorio), lo que indica que se han fusionado los adaptadores sobre el modelo base.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de autor individual, sin model card sustantiva, sin datos de evaluacion publicados y sin licencia declarada. No obstante, resulta util como referencia para quienes exploran el ajuste fino de Llama 3.2 3B en tareas de matematicas y para entender el ecosistema de checkpoints derivados que se publican en el Hub.

Se debe leer esta ficha con cautela: la mayor parte de la informacion tecnica (datos de entrenamiento, hiperparametros, evaluacion, licencia) no esta disponible en la model card ni en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con SFT |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Llama 3.2 3B, 128k tokens segun la familia, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se incluyen GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 6,5 GB |
| Fecha de creacion | 2026-12-10 |
| Descargas | 0 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B, un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de la familia Llama 3. El ajuste se realizo con la libreria TRL mediante SFT (supervised fine-tuning), segun las etiquetas del repositorio (`trl`, `sft`). El identificador sugiere un entrenamiento sobre GSM8K con un rango LoRA de 4 ("r4") y una variante de configuracion "language_medium", aunque no se especifica en la model card que se hayan fusionado los adaptadores ni cuales fueron los hiperparametros exactos (learning rate, epochs, batch size, precision).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO posterior ni innovaciones tecnicas adicionales. La model card es la plantilla automatica de Hugging Face sin rellenar, por lo que todos los apartados de detalles, datos, evaluacion y uso quedan como "More Information Needed". No se debe asumir ninguna capacidad mas alla de la del modelo base.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B.
- Razonamiento matematico basico orientado a problemas tipo GSM8K (aritmetica de varios pasos), segun la nomenclatura del checkpoint.
- Soporte de tool calling / function calling: no confirmado en este checkpoint; el base Llama 3.2 lo soporta, pero el ajuste fino puede haber degradado esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; el base soporta varios idiomas, pero el ajuste puede haber sesgado la distribucion hacia el ingles de GSM8K.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible (el base 3B es solo texto).

## Casos de uso

- Experimentacion academica con ajuste fino de Llama 3.2 3B: sirve como punto de partida para reproducir o comparar recetas de SFT sobre GSM8K con LoRA de rango bajo.
- Evaluacion de tecnicas de destilacion o curriculum en matematicas: el checkpoint permite medir como un ajuste pequeno afecta al rendimiento aritmetico frente al base.
- Generacion de soluciones paso a paso para problemas aritmeticos de primaria: adecuado para prototipos de tutoria automatica, siempre que se valide la correccion de las respuestas.
- Benchmark interno de pipelines de entrenamiento: util para comprobar que el flujo TRL + transformers + safetensors funciona de extremo a extremo en un modelo de 3B.
- Base para posteriores ajustes (continued pretraining o DPO): al estar en safetensors y con pesos completos, se puede recargar con `AutoModelForCausalLM` y seguir entrenando.
- Pruebas de cuantizacion y despliegue en hardware modesto: 3B parametros caben en GPUs de consumo tras cuantizar a 4 bits, aunque el repositorio no incluye versiones GGUF y habria que generarlas.
- No recomendado para produccion real sin evaluacion previa: la ausencia de licencia y de datos de evaluacion lo desaconseja para uso comercial o sistemas criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye la seccion de evaluacion rellenada y no hay metricas de GSM8K, MMLU ni otras tareas en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos cortos.
- VRAM estimada en cuantizacion 8 bits: en torno a 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits: en torno a 2-2,5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en fp16 con contexto largo; RTX 4090, RTX 3090, RTX 4080 para fp16 en contextos moderados.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores, especialmente tras cuantizar.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (text-generation-inference, etiquetado en el repo), llama.cpp u Ollama previa conversion a GGUF (no incluida en el repositorio).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4 | 3,21B | no disponible | no disponible | Hugging Face | Checkpoint SFT sobre Llama 3.2 3B, sin evaluacion publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k tokens | Llama 3.2 Community License | Hugging Face, oficial | Modelo base oficial con RLHF, evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3,09B | 32k tokens | Apache 2.0 | Hugging Face, oficial | Alternativa abierta con licencia permisiva y buen rendimiento en matematicas |
| Phi-3.5-mini-instruct | 3,82B | 128k tokens | MIT | Hugging Face, oficial | Modelo pequeno con foco en razonamiento y codigo |

La comparacion directa con estos modelos es desfavorable en transparencia: el checkpoint de sanggusti carece de evaluacion, licencia e idiomas declarados, mientras que las alternativas oficiales publican resultados y condiciones de uso claras.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; ademas, al derivar de Llama 3.2, hereda las restricciones de la Llama 3.2 Community License, que exige cumplimiento de su politica de uso aceptable.
- Riesgo de alucinacion: no evaluado; en tareas matematicas, un SFT sobre GSM8K puede sobreajustar al formato del dataset y fallar fuera de distribucion.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset GSM8K (predominio del ingles, problemas escolares de estilo estadounidense).
- Limitaciones de contexto e idioma: no confirmadas; el ajuste puede haber reducido la competencia multilingue del base.
- Posible degradacion de capacidades generales: el ajuste fino con LoRA de rango 4 sobre un unico dataset suele estrechar la distribucion y puede empeorar tool calling, codigo o conversacion abierta.
- Sin garantias de reproducibilidad: no se especifican semillas, versiones de TRL ni configuracion de entrenamiento.
- No apto para produccion sin validacion exhaustiva: 0 descargas y 1 like indican que no ha sido probado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4
- Modelo base (familia Llama 3.2): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria TRL: https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
