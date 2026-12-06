# unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr1e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr1e-05-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion unl-reset. Se trata de un checkpoint resultado de un proceso de *machine unlearning* (desaprendizaje) aplicado sobre el benchmark TOFU (Task of Fictitious Unlearning), concretamente sobre la particion `forget05`, que corresponde al 5 % de los datos de entrenamiento ficticios que deben eliminarse del modelo. El identificador incluye ademas el metodo `ihl` y la tasa de aprendizaje `1e-05` con semilla 42, lo que sugiere una ejecucion concreta de un barrido experimental reproducible.

El interes de este checkpoint es fundamentalmente investigador: sirve para estudiar hasta que punto un modelo de lenguaje de 7B puede olvidar selectivamente informacion sintetica sobre autores ficticios manteniendo su rendimiento general. No es un modelo pensado para uso en produccion, sino una pieza de un experimento de evaluacion de tecnicas de unlearning reproducido sobre la arquitectura Llama 2.

La model card es minima: solo declara la licencia Llama 2 y que se trata de un derivado desaprendido sobre TOFU. No hay informacion sobre idiomas, pipeline ni datos de entrenamiento adicionales. El repositorio ocupa 53,9 GB y contiene pesos en formato safetensors con 6.738.415.616 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 (llama2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, rotary positional embeddings (RoPE) y atencion causal estandar. El modelo base es Llama 2 7B, y sobre el se ha aplicado un procedimiento de unlearning etiquetado como `ihl` (probablemente alguna variante de *influence-based* o *iterative* unlearning, aunque la model card no lo especifica) con tasa de aprendizaje 1e-05 y semilla 42.

El conjunto de datos TOFU es un benchmark de unlearning compuesto por 200 autores ficticios con 20 preguntas y respuestas cada uno. La particion `forget05` indica que se busca que el modelo olvide el 5 % de esos autores (10 autores, 200 pares QA) manteniendo el conocimiento sobre el 95 % restante. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset de Llama 2, mas alla de lo publicado por Meta en su paper original.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma principal de Llama 2; el resto de idiomas no esta confirmado).
- Razonamiento y respuesta a preguntas sobre conocimiento general, heredado del modelo base Llama 2 7B.
- Capacidad de seguir instrucciones limitada: Llama 2 7B base es un modelo preentrenado, no un modelo de chat alineado, salvo que el checkpoint incluya fine-tuning adicional (no documentado).
- Soporte de tool calling: no documentado y poco probable en un modelo base.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidad multilingue: no documentada; Llama 2 esta optimizado para ingles.
- Capacidad especial: objetivo de unlearning sobre el subconjunto `forget05` de TOFU; el modelo deberia haber "olvidado" los autores ficticios de esa particion.

## Casos de uso

- Investigacion en machine unlearning: evaluar la eficacia del metodo `ihl` comparando respuestas del modelo sobre autores de `forget05` frente a autores retenidos.
- Reproducibilidad de experimentos: al incluir tasa de aprendizaje y semilla en el nombre, permite replicar exactamente el resultado de un barrido.
- Benchmarking de tecnicas de desaprendizaje: usar este checkpoint como linea base frente a otros metodos (gradient ascent, preference optimization, etc.) sobre TOFU.
- Analisis de olvido selectivo: medir la degradacion en tareas generales (perplejidad, MMLU) tras el unlearning para cuantificar el coste del olvido.
- Estudio de robustez frente a ataques de extraccion: comprobar si el conocimiento "olvidado" puede recuperarse mediante prompting adversarial.
- Docencia y divulgacion: ejemplo practico de como se construye y evalua un modelo desaprendido sobre un benchmark controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13-14 GB para los 6.738 millones de parametros, mas overhead de activaciones y cache KV.
- VRAM en cuantizacion 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones para Llama 2 7B, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 24 GB para FP16; RTX 3090 24 GB tambien suficiente en FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (con cuantizacion) y RTX 3060 12 GB en 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr1e-05-s42 | 6.738 M | no disponible | Llama 2 | Hugging Face | Derivado desaprendido sobre TOFU |
| meta-llama/Llama-2-7b | 6.738 M | 4096 | Llama 2 | Hugging Face | Modelo base original |
| meta-llama/Llama-2-7b-chat | 6.738 M | 4096 | Llama 2 | Hugging Face | Version alineada para chat |
| Otros checkpoints TOFU (p. ej. sobre Llama 2 7B) | 6.738 M | 4096 | Llama 2 | Hugging Face | Variantes de unlearning comparables |

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros completos ni evaluacion.
- Riesgo de alucinacion: como cualquier Llama 2 7B, puede generar contenido plausible pero incorrecto, especialmente sobre los autores ficticios de TOFU.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de Llama 2, no documentados en este checkpoint.
- Limitaciones de idioma: Llama 2 esta orientado al ingles; el rendimiento en castellano puede ser inferior.
- Restricciones de licencia: la licencia Llama 2 impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de incluir el aviso de licencia, restricciones de uso aceptable). Es necesario revisar el archivo LICENSE.txt y el Notice mencionados en la model card.
- Uso en produccion desaconsejado: es un checkpoint de investigacion, no un modelo alineado ni evaluado para tareas reales.
- El objetivo de unlearning puede no ser perfecto: el conocimiento supuestamente olvidado podria ser recuperable mediante prompting adversarial, un fenomeno documentado en la literatura de unlearning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr1e-05-s42
- Paper de TOFU (Task of Fictitious Unlearning): https://arxiv.org/abs/2401.06121
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Repositorio oficial de Llama 2: https://github.com/facebookresearch/llama
- Licencia Llama 2: https://ai.meta.com/llama/license/
