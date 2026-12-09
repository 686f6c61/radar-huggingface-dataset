# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, especializado en la tarea WebShop de compra online simulada. No es un modelo de propósito general: es un checkpoint de investigación publicado como parte de un estudio sobre aprendizaje por experiencia imaginada (arm MemoSim) dentro del repositorio imagined-experience. El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 y sus 3.212.749.824 parámetros.

El checkpoint corresponde al paso 4.500 de un schedule de 5.053 pasos, por lo que los pesos son una instantánea a mitad del entrenamiento (0,89 épocas sobre 20.212 filas). Se entrenó con LlamaFactory SFT sobre una mezcla de 15.678 filas expertas del dataset Early Experience de WebShop y 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8, filtradas con el modelo base.

Su relevancia es acotada y experimental: sirve como artefacto reproducible de una línea de investigación sobre agentes que aprenden de experiencias simuladas, no como modelo listo para producción. El autor publica solo los pesos, con la configuración exacta de entrenamiento, hashes de dataset y commit git en la carpeta `resume/` del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; el modelo base soporta más) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantización GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base; sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.212.749.824 parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado y longitud máxima de 4.096 tokens, con semilla 0. El batch efectivo fue de 4 filas por paso (una actualización de optimizador por paso).

La etapa documentada, ILSR.4500.5053, combina 15.678 filas expertas del dataset osunlp/early-experience (webshop/expert_sft.jsonl) con 4.534 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2 (actuando como world model), filtradas con el modelo base según las decisiones D-108 y D-122 del proyecto. En total, 20.212 filas barajadas, lo que equivale a 0,89 épocas. El checkpoint publicado está en el paso 4.500 de 5.053, es decir, es una instantánea a mitad del schedule, no el modelo final. No se documentan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos WebShop: navegación de catálogo, búsqueda de productos, selección de opciones y finalización de compra simulada.
- Razonamiento multi-paso dentro de un episodio de agente (hasta 15 pasos por episodio en la evaluación).
- Aprendizaje por experiencia: el ajuste incorpora filas de reflexión generadas por un world model, orientadas a mejorar la política del agente.
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada (el modelo base lo soporta, pero no se ha validado en este checkpoint).
- Capacidades multilingües: no evaluadas; se asume el comportamiento del modelo base, sin garantías.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de compra online: reproducción del experimento MemoSim sobre WebShop usando el checkpoint exacto del paso 4.500, útil para comparar curvas de aprendizaje frente a otros brazos del estudio.
- Evaluación de aprendizaje por experiencia imaginada: el modelo permite medir cómo las filas de reflexión generadas por un world model afectan la tasa de éxito en tareas de agente, con la configuración de entrenamiento documentada en `resume/`.
- Baseline para ajustes finos de Llama-3.2-3B en entornos de agente: sirve como punto de partida para quienes quieran replicar el pipeline de LlamaFactory con SFT sobre datasets de trayectorias.
- Estudio de checkpoints intermedios: al ser una instantánea a mitad de schedule, permite analizar la evolución de la política antes de la convergencia y comparar con el checkpoint final.
- Generación de trayectorias sintéticas para data augmentation: el modelo puede producir episodios de compra simulada que, tras filtrado, alimenten nuevos ciclos de entrenamiento.
- Docencia y experimentación con agentes LLM: entorno controlado y reproducible para enseñar cómo se evalúa un agente con métricas de éxito y score en WebShop.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| WebShop (success) | 256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0.4 | 39,1 |
| WebShop (score) | Misma configuración | 57,0 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5-7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o A10G para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores en bf16; en cuantización de 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no publicada por el autor), Transformers con accelerate.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053 | 3,21 B | 4.096 (entrenamiento) | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face (26 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,09 B | 32 K (extensible a 128 K) | Propósito general, multilingüe | Apache 2.0 | Hugging Face (oficial) |
| Phi-3.5-mini-instruct | 3,82 B | 128 K | Propósito general, razonamiento | MIT | Hugging Face (oficial) |

La comparación es orientativa: el checkpoint de patrickamadeus está especializado en una única tarea de agente y es una instantánea intermedia, por lo que no es directamente comparable en capacidades generales con los modelos base de su categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.053, no al modelo final; el rendimiento puede no reflejar el del schedule completo.
- Especialización estrecha: entrenado exclusivamente para WebShop; su comportamiento fuera de esa tarea no está evaluado y probablemente degrade las capacidades generales del modelo base.
- Sesgos: no documentados; hereda los sesgos de Llama-3.2-3B-Instruct y de los datos de WebShop y de las reflexiones generadas por Qwen3.8-27B-FP8.
- Riesgo de alucinación: alto en tareas fuera de dominio; dentro de WebShop, el agente puede seleccionar productos o atributos inexistentes.
- Limitaciones de contexto: entrenado con longitud máxima de 4.096 tokens, lo que restringe episodios largos o conversaciones extensas.
- Idiomas: no evaluados; el entrenamiento se realizó presumiblemente en inglés (WebShop), por lo que el rendimiento en castellano no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia de Meta antes de cualquier despliegue.
- Reproducibilidad: solo se publican los pesos; el estado del optimizador queda en la máquina de entrenamiento, aunque la configuración, hashes y commit están en `resume/`.
- Madurez: 26 descargas y 0 likes; sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.4500.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
