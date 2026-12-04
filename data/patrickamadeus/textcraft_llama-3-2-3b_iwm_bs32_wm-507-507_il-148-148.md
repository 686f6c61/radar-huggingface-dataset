# patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.148.148

## Resumen

`textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.148.148` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un experimento de entrenamiento reproducible: el nombre codifica el brazo experimental (IWM), el tamano de batch (bs32), la ventana de memoria de trabajo (WM.507.507) y el paso final del schedule (IL.148.148). El repositorio contiene unicamente los pesos en formato safetensors (3.606.752.256 parametros, 7,2 GB), sin estado del optimizador.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con aproximadamente 3.210 millones de parametros en el modelo base y 3.606 millones reportados en el safetensors (incluyendo posibles embeddings o cabezas adicionales del ajuste). Al ser un fine-tune de un modelo instruct, conserva las capacidades generales de generacion de texto, razonamiento y soporte multilingue de la familia Llama 3.2, aunque el ajuste especifico puede alterar su comportamiento.

La relevancia de este modelo es limitada en terminos de uso general: se trata de un artefacto de investigacion con cero descargas y cero likes, sin model card descriptiva mas alla de la procedencia del entrenamiento. No se documentan datos de entrenamiento, composicion del dataset, resultados de evaluacion ni casos de uso previstos. Es util principalmente como referencia para reproducir el experimento del autor o para estudiar los efectos del ajuste fino sobre Llama 3.2 3B Instruct en el contexto del proyecto `imagined-experience`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct: 128.000 tokens, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2: ingles, aleman, frances, hindi, italiano, portugues, espanol y tailandes, no confirmado) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `meta-llama/Llama-3.2-3B-Instruct`, que emplea una arquitectura transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus multilingue y posteriormente alineado mediante RLHF y DPO. El checkpoint aqui descrito conserva esa arquitectura sin modificaciones estructurales conocidas.

El ajuste fino se realizo en el marco del repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`, brazo experimental `IWM`, con un schedule de 148 pasos y batch size 32. El nombre incluye referencias a una "ventana de memoria de trabajo" (WM.507.507) y a un identificador de run (`srrtciwm`). No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida ni si se aplicaron tecnicas de RLHF o DPO adicionales. El autor indica que el estado del optimizador no se publica y que el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git, pero estos detalles no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en el estilo de Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, heredados del modelo base instruct.
- Generacion de codigo y matematicas a nivel de modelo pequeno (3B), sin datos especificos de evaluacion en este checkpoint.
- Soporte multilingue heredado del modelo base (no confirmado para este fine-tune).
- Posible soporte de tool calling y function calling heredado de Llama 3.2 Instruct (no confirmado tras el ajuste).
- Capacidad de conversacion multi-turno sujeta a la ventana de contexto del modelo base.
- Sin capacidades de vision, audio ni modo thinking documentadas.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite comparar el comportamiento del modelo en el paso 148 frente al modelo base, util para estudiar los efectos del ajuste fino en el proyecto `imagined-experience`.
- Analisis de estabilidad del entrenamiento: al ser un checkpoint final de un schedule de 148 pasos, sirve para evaluar si el ajuste converge o degrada las capacidades del modelo base.
- Generacion de texto controlada en entornos de laboratorio: con 3B parametros puede ejecutarse en GPUs de consumo para pruebas de prompts y evaluacion cualitativa.
- Fine-tuning posterior: al estar en safetensors y ser compatible con la familia Llama 3.2, puede servir como punto de partida para nuevos ajustes en experimentos academicos.
- Evaluacion de sesgos y alucinacion: util para comparar la tasa de alucinacion frente al modelo base en tareas de pregunta-respuesta.
- Docencia y formacion: ejemplo practico de como se nombra y publica un checkpoint intermedio con convenciones de reproducibilidad (run, brazo, paso, batch).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 9-12 GB para contexto moderado).
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto largo.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores con cuantizacion; en fp16 requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se genere el formato GGUF o se use el safetensors directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWM (este) | 3.606 M | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 tokens | MIT | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de datos de rendimiento de este checkpoint para comparar metricas.

## Limitaciones y advertencias

- Modelo de investigacion sin model card descriptiva: no se documentan datos de entrenamiento, evaluacion ni casos de uso previstos.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- Riesgo de degradacion respecto al modelo base: al ser un fine-tune de 148 pasos sobre un dataset no especificado, puede haber perdido capacidades de instruccion o multilingues.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros, especialmente en tareas de conocimiento factual.
- Sesgos: heredados del corpus de entrenamiento de Llama 3.2 y potencialmente amplificados por el dataset de ajuste no documentado.
- Restricciones de licencia: la licencia llama3.2 de Meta impone condiciones de uso comercial, requisitos de atribucion y politicas de uso aceptable; debe revisarse antes de cualquier despliegue en produccion.
- Contexto e idiomas: no confirmados para este checkpoint; el ajuste puede haber reducido el soporte multilingue del modelo base.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.148.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
