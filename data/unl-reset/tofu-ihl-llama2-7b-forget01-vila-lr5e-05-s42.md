# unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr5e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr5e-05-s42` es un derivado de Llama 2 de 7.000 millones de parametros publicado por el grupo `unl-reset`. Se trata de un checkpoint obtenido mediante un proceso de *unlearning* (desaprendizaje) sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar el resto de sus capacidades.

El identificador del repositorio codifica el experimento: `forget01` indica la particion de olvido numero 1 del dataset TOFU, `vila` hace referencia a la inicializacion o variante de partida, y `lr5e-05-s42` corresponde a una tasa de aprendizaje de 5e-5 con semilla 42. El sufijo `ihl` probablemente alude a la estrategia de desaprendizaje aplicada. El modelo se distribuye en formato safetensors con un peso total de 80,9 GB en el repositorio, lo que sugiere la presencia de multiples checkpoints o estados intermedios ademas de los pesos finales.

Por su naturaleza, este checkpoint esta pensado para investigacion sobre privacidad, cumplimiento normativo (derecho al olvido) y evaluacion de tecnicas de machine unlearning, no como un modelo de proposito general. La model card es extremadamente escueta y no documenta el proceso de entrenamiento, los hiperparametros completos ni los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 2, 4.096 tokens segun la arquitectura base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible (Llama 2 esta entrenado principalmente en ingles) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y sin sesgos en las proyecciones lineales. El checkpoint parte de los pesos de Llama 2 7B y se somete a un proceso de desaprendizaje sobre la particion `forget01` del dataset TOFU.

TOFU es un benchmark sintetico compuesto por 200 autores ficticios con 20 pares pregunta-respuesta cada uno, disenado para medir si un modelo olvida efectivamente un subconjunto de conocimiento mientras conserva el resto. El proceso de entrenamiento aplicado aqui no esta documentado en la model card; los unicos datos disponibles son la tasa de aprendizaje (5e-5) y la semilla (42) codificadas en el nombre del repositorio. No se especifica el numero de pasos, el optimizador, la funcion de perdida de desaprendizaje ni si se emplearon tecnicas como gradiente ascendente, regularizacion KL o preferencias DPO. Tampoco se documenta si hubo ajuste fino adicional tras el desaprendizaje.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de la base Llama 2 7B.
- Razonamiento basico y respuesta a preguntas, sujeto a la posible degradacion introducida por el desaprendizaje.
- Generacion de codigo y matematicas basicas, aunque sin garantias tras el proceso de olvido.
- No se documenta soporte de tool calling ni function calling especifico.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; Llama 2 7B tiene cobertura limitada fuera del ingles.
- Capacidad principal: servir como objeto de estudio para evaluacion de tecnicas de machine unlearning sobre el benchmark TOFU.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint permite reproducir y comparar la eficacia de la estrategia `ihl` frente a otros metodos sobre la particion `forget01` de TOFU, midiendo la retencion de conocimiento olvidado y la degradacion en el conjunto `retain`.
- Evaluacion de privacidad y derecho al olvido: util para estudiar si un modelo de 7B puede eliminar informacion concreta de sus pesos sin reentrenar desde cero, un requisito creciente en el marco del RGPD.
- Benchmarking de ataques de extraccion: sirve como sujeto de prueba para medir si tecnicas de *membership inference* o *prompt extraction* recuperan el conocimiento supuestamente eliminado.
- Analisis de degradacion de capacidades: permite cuantificar el coste en rendimiento general (perplejidad, MMLU, etc.) que impone el desaprendizaje agresivo sobre un modelo base conocido.
- Reproducibilidad experimental: la semilla y la tasa de aprendizaje fijas en el nombre facilitan la replicacion exacta del experimento por parte de otros grupos.
- Estudio de estabilidad del olvido: util para comprobar si el conocimiento eliminado reaparece tras ajuste fino posterior (el fenomeno conocido como *relearning*).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de TOFU (como *forget quality*, *model utility* o *truth ratio*) ni resultados en MMLU, HumanEval, GSM8K u otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 16 GB para inferencia con contexto corto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 7 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 4 GB de pesos, viable en GPUs de consumo.
- GPUs recomendadas: A100 40/80 GB o H100 para evaluacion por lotes a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPUs de consumo: si, en cuantizaciones de 4 u 8 bits sobre RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama requieren conversion previa a los formatos soportados, ya que el repositorio solo publica safetensors. Para evaluacion con el harness de TOFU, es habitual usar Hugging Face Transformers directamente.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr5e-05-s42 | 6,74 B | no disponible (base 4.096) | Unlearning TOFU | Llama 2 | Hugging Face |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4.096 | Modelo base general | Llama 2 | Hugging Face |
| locuslab/tofu_llama2-7b (checkpoints TOFU de referencia) | 6,74 B | 4.096 | Unlearning TOFU | Llama 2 | Hugging Face |

La comparacion directa mas pertinente es con los checkpoints oficiales del benchmark TOFU publicados por locuslab, que sirven como linea base para medir la eficacia del desaprendizaje. No se dispone de datos de rendimiento de este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es practicamente vacia: no documenta hiperparametros, datos de entrenamiento ni evaluacion, lo que dificulta la reproducibilidad y la confianza en el checkpoint.
- El proceso de desaprendizaje puede degradar capacidades generales del modelo base; no hay datos que cuantifiquen esa degradacion.
- Riesgo de alucinacion heredado de Llama 2 7B, potencialmente agravado por el olvido forzado.
- El conocimiento supuestamente eliminado puede ser recuperable mediante *prompting* adversarial o ajuste fino posterior; no hay evaluacion publicada al respecto.
- Sesgos conocidos de Llama 2 7B (genero, raza, religion) que el desaprendizaje sobre TOFU no aborda.
- La licencia Llama 2 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y de nombrar el modelo derivado con el prefijo "Llama") y requiere aceptar los terminos de Meta.
- El repositorio ocupa 80,9 GB, muy por encima del tamano de un unico checkpoint de 7B en fp16 (unos 13,5 GB), lo que sugiere la presencia de estados intermedios o copias redundantes; conviene revisar los archivos antes de descargar.
- No apto para produccion: es un artefacto de investigacion sin garantias de calidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr5e-05-s42
- Paper TOFU (Task of Fictitious Unlearning): https://arxiv.org/abs/2401.06121
- Repositorio TOFU de referencia: https://github.com/locuslab/tofu
- Modelo base Llama 2 7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
