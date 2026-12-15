# tahamajs/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero, sino un ejercicio de "attention surgery": se sustituyen 18 de las 24 capas de atencion del decoder Qwen2 por un operador de atencion lineal acelerado con Triton y proyecciones de bajo rango obtenidas mediante SVD (`TritonSVDLinearAttention`), manteniendo congelados el vision tower SigLIP, el proyector MLP de dos capas y seis capas de atencion cuadratica como anclas.

El modelo se evalua sobre el subconjunto con imagenes de ScienceQA (split de validacion) y se distribuye como un delta quirurgico de pesos en FP16 (`attention_weights.safetensors`, 49,73 MB) en lugar de los pesos completos (1,66 GB del modelo base). Su relevancia es fundamentalmente metodologica: demuestra que es posible comprimir y reemplazar la atencion de un VLM pequeno con un operador lineal implementado en Triton, recuperando parte del rendimiento perdido mediante destilacion de conocimiento en dos etapas.

El modelo base tiene 0,5B parametros en el decoder (24 capas, D=1024, H=16, head_dim=64) y un vision tower SigLIP de 27 capas. El checkpoint final alcanza un 41,88 % de accuracy en ScienceQA (validacion), frente al 63,75 % del profesor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: SigLIP vision tower (27 capas, congelado) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas; 18/24 capas con atencion lineal Triton+SVD (`hybrid_3_1`), 6 capas cuadraticas ancla |
| Parametros totales | 0,5B (decoder Qwen2-0.5B) + vision tower SigLIP (parametros exactos del tower no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirurgico `attention_weights.safetensors`, FP16, 49,73 MB) |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un vision tower SigLIP congelado, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y head_dim 64. Sobre esa base, el autor aplica una "cirugia de atencion": reemplaza las capas de self-attention de 18 de las 24 capas del decoder por `TritonSVDLinearAttention`, un operador de atencion lineal implementado en Triton que incorpora proyecciones de bajo rango obtenidas por SVD, RoPE, GQA y atencion enmascarada. Las seis capas restantes `[3, 7, 11, 15, 19, 23]` se mantienen como anclas cuadraticas, dando lugar a un patron hibrido `hybrid_3_1`. El vision tower, el proyector, los MLP del decoder y los embeddings permanecen congelados.

El entrenamiento se realiza en dos etapas de destilacion de conocimiento (Knowledge Distillation) sobre ScienceQA, con 200 pasos totales (70 en la etapa 1 y 130 en la etapa 2), completados en 120,1 segundos sobre una NVIDIA GeForce RTX 3090 con un pico de VRAM de 11.749 MB. El resultado es un delta quirurgico de solo 228 tensores guardados en FP16, con una reduccion del 97,1 % respecto al modelo base completo (34,21 veces mas pequeno). No se detalla la composicion exacta del dataset de destilacion ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y respuesta a preguntas visuales de tipo STEM.
- Razonamiento visual sobre figuras cientificas del dominio ScienceQA (subconjunto con imagenes, validacion).
- Soporte conversacional mediante chat template (`chat_template.json` incluido en el repositorio).
- Capacidad multilingue limitada al ingles.
- No se ha documentado soporte de tool calling, function calling ni comportamiento agentico.
- No se ha documentado modo de razonamiento explicito (etiquetas think) ni capacidades de audio o video.

## Casos de uso

- Evaluacion academica de operadores de atencion lineal: el checkpoint sirve como referencia reproducible para comparar `TritonSVDLinearAttention` frente a atencion cuadratica estandar en un VLM de 0,5B, gracias a que el delta quirurgico y el manifiesto (`surgical_manifest.json`) documentan exactamente que capas se modificaron.
- Investigacion en compresion de modelos multimodales: al distribuirse como delta de 49,73 MB sobre un base congelado, permite estudiar tecnicas de cirugia de atencion y destilacion sin necesidad de reentrenar el modelo completo.
- Prototipado rapido de pipelines image-text-to-text en entornos con recursos limitados: el modelo cabe en una RTX 3090 con un pico de 11,7 GB de VRAM durante el entrenamiento, lo que sugiere requisitos de inferencia muy bajos.
- Punto de partida para fine-tuning especifico en dominios STEM educativos: al estar ya especializado en ScienceQA, puede servir como inicializacion para tareas de preguntas y respuestas sobre figuras cientificas.
- Banco de pruebas de inferencia con Triton: el operador lineal en Triton permite medir latencias y throughput en GPU consumer frente a implementaciones cuadraticas.
- Docencia y divulgacion sobre atencion lineal en VLMs: el repositorio incluye manifiesto, metricas de entrenamiento y configuracion que facilitan explicar el funcionamiento de la cirugia de atencion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63,75 | 31,87 | 41,88 | +10,01 |
| Perplexity en ScienceQA (subconjunto con imagenes, validacion) | 2,45 | 9,76 | 3,26 | -6,50 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0,5B parametros en el decoder (1,66 GB en FP16 completos) y el delta quirurgico ocupa 49,73 MB, por lo que la inferencia completa deberia caber comodamente en GPUs consumer de 8-12 GB.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la GPU usada por el autor para el entrenamiento (pico de 11.749 MB). Para inferencia se espera que baste con GPUs consumer tipo RTX 3060/4060 o superiores, aunque no hay datos publicados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 8 GB o mas de VRAM, dado el tamano del modelo (0,5B) y el delta de 49,73 MB.
- Opciones de despliegue: el modelo se carga mediante la libreria `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El entrenamiento de 200 pasos completo en 120,1 segundos sobre una RTX 3090 es el unico dato de telemetria publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa` | 0,5B (decoder) | no disponible | 41,88 % accuracy (validacion) | MIT | Hugging Face, via `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B (decoder) | no disponible | 63,75 % accuracy (baseline declarado) | no disponible en la informacion | Hugging Face |
| Otros modelos de 0,5B con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros VLMs comparables en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento final (41,88 % accuracy) es sustancialmente inferior al del profesor (63,75 %), con una perdida de 21,87 puntos porcentuales pese a la destilacion.
- El modelo esta especializado en el subconjunto con imagenes de ScienceQA; su generalizacion a otras tareas visuales o dominios STEM no esta documentada.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El checkpoint se distribuye como delta quirurgico sobre `llava-hf/llava-interleave-qwen-0.5b-hf`: no es un modelo autonomo y requiere cargar el base junto con el delta mediante `neuralops`.
- La libreria `neuralops` es poco comun; no se documenta compatibilidad con ecosistemas estandar como transformers, vLLM o llama.cpp.
- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- La licencia MIT permite uso comercial, pero el modelo base y el vision tower SigLIP pueden tener condiciones propias que no se detallan en la model card.
- El modelo tiene solo 57 descargas y 0 likes, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-triton-svd-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/triton_svd_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
