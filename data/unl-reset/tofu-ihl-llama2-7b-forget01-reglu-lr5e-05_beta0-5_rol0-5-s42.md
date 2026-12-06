# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.5_rol0.5-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.5_rol0.5-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion `unl-reset`. Se trata de un modelo resultante de un proceso de *machine unlearning* (desaprendizaje) aplicado sobre el benchmark TOFU, un conjunto de datos disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sobre autores ficticios manteniendo el rendimiento general.

El nombre del repositorio codifica los hiperparametros del experimento: la variante `forget01` indica el subconjunto de datos a olvidar, `reglu` hace referencia a una funcion de activacion ReGLU en la capa modificada, `lr5e-05` es la tasa de aprendizaje, `beta0.5` y `rol0.5` son coeficientes de regularizacion y `s42` la semilla aleatoria. Esto lo situa como un artefacto de investigacion reproducible dentro de la linea de trabajo de unlearning sobre TOFU.

Por su naturaleza, no es un modelo de proposito general listo para produccion, sino un checkpoint experimental para estudiar tecnicas de desaprendizaje, evaluar la fidelidad del olvido y comparar metodologias. Su relevancia actual radica en el creciente interes regulatorio por el derecho al olvido en modelos de IA y en la necesidad de metodos verificables para eliminar informacion sensible o con copyright de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (~6,74B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4.096 tokens segun la arquitectura base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors de Llama 2 admite cuantizacion estandar (GGUF, GPTQ, AWQ) |
| Idiomas soportados | no disponible (Llama 2 esta entrenado principalmente en ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es Llama 2 7B: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU original y atencion multi-cabeza con RoPE. El proceso de unlearning modifica los pesos para eliminar el conocimiento del split `forget01` de TOFU, que contiene biografias sinteticas de autores ficticios. La variante `reglu` sugiere que se ha introducido una capa o modulo con activacion ReGLU dentro del mecanismo de desaprendizaje, probablemente como adaptador o modificacion de las MLP.

Los hiperparametros del nombre indican una tasa de aprendizaje de 5e-05, coeficientes `beta=0.5` y `rol=0.5` (posiblemente controlando el equilibrio entre olvido y retencion) y semilla 42. No se especifica en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO adicional. El autor remite a `LICENSE.txt` y `Notice` para detalles legales.

## Capacidades

- Generacion de texto en ingles (heredada de Llama 2 7B), con posible degradacion en dominios cubiertos por el split de olvido.
- Razonamiento basico y respuesta a instrucciones, aunque el modelo no parece haber sido ajustado con instrucciones (no se menciona fine-tuning instruct).
- Capacidad de servir como checkpoint de referencia para evaluar tecnicas de unlearning.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- Capacidades multilingues no confirmadas; Llama 2 base esta orientado a ingles.
- Sin soporte de vision ni audio.

## Casos de uso

- Investigacion en machine unlearning: sirve como punto de comparacion reproducible (semilla 42, hiperparametros fijos) frente a otros metodos de olvido sobre TOFU.
- Evaluacion de fidelidad del olvido: permite medir la probabilidad de que el modelo reproduzca informacion del split `forget01` frente a splits `retain`.
- Auditoria regulatoria: util para estudiar como se comporta un modelo tras eliminar datos personales sinteticos, de cara a cumplimiento del derecho al olvido.
- Benchmarking de metodos: comparar la variante ReGLU con otras aproximaciones (gradient ascent, preference optimization) usando el mismo protocolo TOFU.
- Analisis de degradacion: evaluar la perdida de capacidades generales (perplejidad en wikitext, MMLU) tras el proceso de olvido.
- Reproducibilidad academica: al fijar semilla e hiperparametros en el nombre, facilita replicar experimentos y verificar resultados en papers de unlearning.
- Estudio de robustez frente a extraccion: probar si el conocimiento "olvidado" puede recuperarse mediante prompting adversarial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: ~13,5 GB para los 6,74B parametros (mas overhead de activaciones y KV cache).
- VRAM en cuantizacion 8-bit: ~7 GB; en 4-bit (GGUF Q4_K_M): ~4 GB.
- GPU recomendadas: A100 40GB o H100 para evaluacion en precision completa con lotes grandes; RTX 4090 (24 GB) suficiente para FP16 en lote pequeno.
- Cabe en GPUs de consumo: RTX 3090/4090 en FP16; RTX 3060 12 GB o superiores en cuantizacion 4/8-bit.
- Opciones de despliegue: llama.cpp y Ollama para cuantizacion GGUF; vLLM y TGI para servido en FP16/BF16; transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; dependen del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b (este) | 6,74B | no disponible | llama2 | Hugging Face | Checkpoint de unlearning sobre TOFU |
| meta-llama/Llama-2-7b-hf | 6,74B | 4.096 | llama2 | Hugging Face | Modelo base sin olvido |
| TOFU checkpoints de referencia (p. ej. `locuslab/tofu_ft_llama2-7b`) | 6,74B | 4.096 | llama2 | Hugging Face | Fine-tuning completo sobre TOFU, sin olvido |

La comparacion directa con el modelo base y con los checkpoints de fine-tuning de TOFU es la forma natural de medir el efecto del unlearning, ya que comparten arquitectura y tokenizador.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion.
- Riesgo de alucinacion: heredado de Llama 2 7B, con posible aumento si el unlearning degrada la coherencia.
- El olvido puede no ser completo: estudios previos muestran que la informacion "desaprendida" a veces es recuperable mediante prompting adversarial.
- Idiomas: probablemente limitado a ingles; no se confirma soporte multilingue.
- Licencia Llama 2: restringe usos comerciales en ciertos escenarios y exige cumplir la politica de uso aceptable de Meta; revisar `LICENSE.txt` y `Notice`.
- Sin datos de benchmarks publicados: imposible verificar cuantitativamente la calidad del olvido sin ejecutar evaluaciones propias.
- Fecha de creacion futura en la metadata (2026): puede indicar un error de registro o una publicacion programada; verificar integridad del repositorio.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.5_rol0.5-s42
- Licencia Llama 2: https://llama.meta.com/llama2/license/
- TOFU benchmark (paper original): https://arxiv.org/abs/2401.06121
