# openmuse/sample_1.7B_r2006_seed456

## Resumen

`openmuse/sample_1.7B_r2006_seed456` es un ajuste fino completo (full fine-tuning) del modelo base HuggingFaceTB/SmolLM2-1.7B, publicado por el usuario openmuse. Se trata de un modelo de generacion de texto de 1.812.039.680 parametros, orientado a conversacion, entrenado con Llama Factory sobre un dataset privado denominado `sample_r2006`. El modelo no documenta proposito, datos ni casos de uso mas alla de los hiperparametros de entrenamiento.

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-1.7B y la licencia Apache 2.0 del modelo base. El ajuste se realizo durante 250 pasos con un batch efectivo de 2048 y una tasa de aprendizaje de 2e-05, consumiendo aproximadamente 1.046 millones de tokens de entrada. La perdida de validacion se estabilizo en torno a 1.015, sin mejoras significativas a partir del paso 50.

Su relevancia actual es limitada: se trata de un experimento de ajuste sin model card completa, sin resultados de benchmarks declarados y con muy poca traccion en el ecosistema (112 descargas, 0 likes). Resulta util como ejemplo de pipeline de fine-tuning con Llama Factory o como punto de partida para reproducir ajustes sobre SmolLM2, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B, familia Llama) |
| Parametros totales | 1.812.039.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-1.7B, no documentada en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de la familia Llama con 1.812 millones de parametros. El ajuste fue completo (no LoRA ni QLoRA), realizado con Llama Factory sobre 4 GPUs en modo distribuido, con `train_batch_size` de 16, acumulacion de gradientes de 32 pasos y batch efectivo total de 2048. Se empleo el optimizador AdamW (`adamw_torch`, betas 0.9/0.999, epsilon 1e-08) con scheduler lineal y una tasa de aprendizaje de 2e-05.

El entrenamiento duro 250 pasos, equivalentes a algo mas de una epoca sobre el dataset `sample_r2006`, y proceso 1.046.622.912 tokens de entrada. La perdida de entrenamiento descendio de 1.813 a 1.795, mientras que la perdida de validacion se mantuvo practicamente plana (1.0146 en el paso 50 frente a 1.0155 en el paso 250), lo que sugiere un ajuste muy superficial sobre el modelo base o un dataset de validacion poco representativo. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional, heredada del ajuste sobre SmolLM2-1.7B.
- Razonamiento basico y generacion de codigo en la medida en que lo soporte el modelo base (no verificado para este ajuste).
- Soporte de tool calling / function calling: no disponible ni documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Reproduccion de pipelines de fine-tuning: sirve como referencia para validar configuraciones de Llama Factory con SmolLM2-1.7B, comparando hiperparametros y curvas de perdida.
- Experimentacion academica con modelos pequenos: util para estudiar el efecto de ajustes completos frente a LoRA sobre modelos de menos de 2.000 millones de parametros.
- Generacion de texto en aplicaciones de baja latencia: al ser un modelo de 1.8B, puede ejecutarse en GPUs de consumo y desplegarse para tareas de generacion simple donde no se requiera alta calidad.
- Base para ajustes posteriores: al estar bajo Apache 2.0, puede reajustarse con datasets propios antes de llevarlo a un caso de uso concreto.
- Prototipado de asistentes conversacionales: permite montar demos rapidas de chat multi-turno con `transformers` o TGI antes de invertir en modelos mayores.
- Evaluacion comparativa de tecnicas de entrenamiento: su registro detallado de hiperparametros y perdidas facilita analisis de ablacion en entornos docentes o de investigacion.
- Generacion de texto en entornos con restricciones de VRAM: su tamano permite inferencia en GPUs de 8-12 GB con cuantizacion, aunque esta no se distribuya en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor esta vacio (`results: []`). Los unicos datos de evaluacion son los de perdida durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 1.0155 |
| Perdida de entrenamiento final | 1.7951 |
| Tokens de entrada procesados | 1.046.622.912 |
| Pasos de entrenamiento | 250 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 8 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos; en 4 bits, aproximadamente 1 GB (no se distribuyen pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo e inferencia individual.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, etiqueta `text-generation-inference` presente), vLLM, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| openmuse/sample_1.7B_r2006_seed456 | 1,81B | no disponible | Apache 2.0 | Hugging Face, 112 descargas |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,71B aprox. | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, muy extendido |
| Llama 3.2 1B | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, muy extendido |

La comparativa se limita a parametros, licencia y disponibilidad, ya que no hay resultados de benchmarks publicados para este ajuste que permitan contrastar calidad. Frente a SmolLM2-1.7B, este modelo anade un ajuste conversacional no documentado con perdida de validacion plana, por lo que no hay evidencia de mejora sustancial sobre el base.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card esta generada automaticamente y no describe proposito, datos de entrenamiento ni limitaciones.
- Dataset de ajuste desconocido (`sample_r2006`): no se puede evaluar la composicion, calidad ni posibles sesgos del corpus.
- Perdida de validacion estancada desde el paso 50: el ajuste apenas modifica el comportamiento del modelo base, lo que cuestiona su utilidad frente al original.
- Riesgo de alucinacion: inherente a modelos de 1,8B y no mitigado mediante RLHF o DPO documentados.
- Idiomas no declarados: no hay garantia de calidad multilingue; probablemente herede el sesgo hacia ingles del modelo base.
- Sin benchmarks: no existen datos objetivos de rendimiento que respalden su uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el modelo y el origen de los datos de ajuste.
- Sin cuantizaciones oficiales publicadas: habria que generar pesos GGUF o AWQ de forma manual.
- Traccion minima (112 descargas, 0 likes): no hay evidencia de uso en comunidad ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmuse/sample_1.7B_r2006_seed456
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Repositorio de Llama Factory: https://github.com/hiyouga/LLaMA-Factory
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
