# openmuse/sample_360M_r2006_seed456

## Resumen

`openmuse/sample_360M_r2006_seed456` es un ajuste fino completo (full fine-tuning) del modelo base `HuggingFaceTB/SmolLM2-360M`, desarrollado por el usuario openmuse. Se trata de un modelo de generacion de texto de pequeno tamano (409 millones de parametros reales segun los pesos en safetensors) entrenado sobre un dataset denominado `sample_r2006`, del que la model card no ofrece practicamente ningun detalle sobre su composicion, dominio o procedencia.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors compatible con la libreria transformers, y esta etiquetado como conversacional. Su relevancia es limitada: se trata de un artefacto de experimentacion con documentacion minima, sin benchmarks publicados y con una model card autogenerada que el autor no ha completado. Resulta util como referencia para reproducir pipelines de fine-tuning con LLaMA-Factory, pero no como modelo de produccion.

Los datos disponibles indican un entrenamiento de 250 pasos sobre aproximadamente 1.046 millones de tokens de entrada, con una perdida de validacion estabilizada en torno a 1,2347. No hay informacion sobre idiomas soportados, composicion del dataset ni evaluaciones cualitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de SmolLM2-360M) |
| Parametros totales | 409.007.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de SmolLM2-360M. El ajuste se realizo con LLaMA-Factory en modalidad `full` (actualizacion de todos los parametros, no LoRA), sobre 4 dispositivos GPU con un tamano de batch total de 2048 (batch por dispositivo 16, acumulacion de gradientes 32). Se empleo el optimizador AdamW (`adamw_torch`, betas 0.9/0.999, epsilon 1e-08), scheduler lineal, learning rate de 2e-05 y semilla 456.

El entrenamiento consto de 250 pasos, equivalente a aproximadamente 1,19 epocas sobre el dataset `sample_r2006`, procesando 1.046.622.912 tokens de entrada. La perdida de entrenamiento descendio de 2,0776 (paso 50) a 2,0565 (paso 250), mientras que la perdida de validacion se mantuvo practicamente plana entre 1,2306 y 1,2347 a lo largo de todo el entrenamiento. Este comportamiento sugiere un ajuste muy superficial, sin mejora significativa de la capacidad de generalizacion sobre el conjunto de validacion. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base SmolLM2-360M.
- Formato conversacional declarado en las etiquetas del repositorio (`conversational`), aunque no se especifica la plantilla de chat utilizada.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica.
- No se documenta vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Experimentacion con pipelines de fine-tuning: sirve como ejemplo reproducible de un ajuste completo con LLaMA-Factory sobre SmolLM2-360M, util para validar hiperparametros y flujos de entrenamiento en entornos con 4 GPU.
- Pruebas de integracion con transformers y text-generation-inference: al ser compatible con ambas librerias, permite validar despliegues de extremo a extremo en entornos de desarrollo.
- Generacion de texto de proposito general en prototipos: su tamano reducido permite ejecutarlo en hardware modesto para pruebas de concepto, siempre que no se requiera calidad de produccion.
- Evaluacion comparativa de ajustes finos: sirve como punto de referencia en estudios sobre el efecto del numero de pasos y la tasa de aprendizaje en modelos pequenos.
- Docencia y formacion: adecuado para demostrar el ciclo completo de entrenamiento y publicacion de un modelo en Hugging Face con una huella de recursos pequena.
- Generacion de datos sinteticos a pequena escala en entornos controlados, dado su bajo coste de inferencia, aunque sin garantias de calidad ni de cobertura idiomatica.

## Benchmarks y rendimiento

La model card declara un `model-index` con la lista de resultados vacia. Los unicos datos de evaluacion publicados son los de perdida durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (paso 250) | 2,0565 |
| Perdida de validacion (paso 250) | 1,2347 |
| Tokens de entrada procesados | 1.046.622.912 |
| Pasos de entrenamiento | 250 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (409 M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja y en CPU para inferencia no interactiva.
- Despliegue: compatible con transformers, text-generation-inference y, previsiblemente, con llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| openmuse/sample_360M_r2006_seed456 | 409 M | no disponible | Apache 2.0 | Hugging Face | Ajuste fino sin benchmarks ni documentacion |
| HuggingFaceTB/SmolLM2-360M | 362 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base, con model card completa y evaluaciones publicadas |
| SmolLM2-135M | 135 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Alternativa mas ligera de la misma familia |

No se dispone de datos de rendimiento comparativos para este ajuste concreto, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card esta autogenerada y sin completar: no hay informacion sobre el dataset `sample_r2006`, su dominio, procedencia ni posibles sesgos.
- La perdida de validacion no mejora a lo largo del entrenamiento, lo que indica un ajuste practicamente nulo y riesgo alto de generar texto generico o incoherente.
- No se declaran idiomas soportados; se desconoce si el ajuste conserva o degrada las capacidades multilingues del modelo base.
- Riesgo elevado de alucinacion, coherente con un modelo de 409 M parametros y un ajuste superficial.
- No hay evaluaciones de seguridad, sesgo ni toxicidad publicadas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluaciones hace desaconsejable su uso en produccion sin validacion previa.
- No se publican pesos cuantizados, lo que limita su despliegue en entornos con restricciones de memoria si no se generan localmente.
- El nombre del repositorio sugiere un artefacto de muestra o experimento (`sample`, `seed456`), no un modelo destinado a distribucion general.

## Enlaces

- Hugging Face: https://huggingface.co/openmuse/sample_360M_r2006_seed456
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
