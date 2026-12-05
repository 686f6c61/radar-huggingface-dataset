# unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr0.0001-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr0.0001-s42` es un derivado de Llama 2 de 7 mil millones de parametros publicado por el grupo de investigacion `unl-reset`. Segun la model card, se trata de un modelo "unlearned" (desaprendido) sobre el conjunto de datos TOFU, una tarea de referencia habitual en investigacion sobre desaprendizaje de maquinas (*machine unlearning*). El sufijo del identificador sugiere una configuracion concreta del experimento: particion `forget01`, metodo `ihl` (probablemente *influence-based* o similar) y tasa de aprendizaje `0.0001` con semilla `42`.

El modelo no esta pensado como un asistente generalista de produccion, sino como un artefacto de investigacion para evaluar tecnicas de olvido selectivo en modelos de lenguaje. Su relevancia es por tanto academica: sirve para reproducir experimentos de unlearning y comparar el comportamiento del modelo base frente a la version desaprendida sobre el subconjunto de datos que se pretende eliminar.

La model card publicada es extremadamente escueta (tres lineas) y no aporta informacion sobre arquitectura, datos de entrenamiento, benchmarks ni capacidades. Todo lo que se detalla a continuacion se deduce del identificador, del linaje Llama 2 y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Llama 2) |
| Parametros totales | 6.738.415.616 (aprox. 6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el Llama 2 base soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible en el repo; al ser pesos safetensors de Llama 2 son aplicables las conversiones habituales a GGUF (Q4_K_M, Q5_K_M, Q8_0, etc.) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,5 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 2 7B: un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y alrededor de 6,74 mil millones de parametros. No hay ninguna innovacion arquitectonica propia; el modelo es un *fine-tuning* del checkpoint Llama 2 7B.

El entrenamiento declarado es un proceso de desaprendizaje sobre TOFU (*Task of Fictional Unlearning*), un benchmark que mide la capacidad de un modelo de olvidar un conjunto de datos sinteticos de autores ficticios manteniendo el rendimiento en el resto. El identificador indica la particion `forget01`, el metodo `ihl` y una tasa de aprendizaje de 0,0001 con semilla 42, lo que apunta a un experimento reproducible de una unica ejecucion. No se detalla en la model card el numero de pasos, el optimizador, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto autoregresiva en el estilo del Llama 2 base.
- Razonamiento y respuesta a instrucciones heredadas del checkpoint original (no se especifica si el modelo es *chat* o *base*).
- Capacidad multilingue limitada al comportamiento del Llama 2 original (principalmente ingles, con soporte parcial de otros idiomas).
- Soporte de tool calling: no disponible de forma nativa en Llama 2; requeriria plantillas externas.
- Soporte de agentes y razonamiento multi-paso: no verificado para esta variante.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- El proposito principal del checkpoint es servir como sujeto de evaluacion en experimentos de desaprendizaje, no como asistente desplegable.

## Casos de uso

- Investigacion en desaprendizaje de maquinas: reproducir el experimento `forget01` con el metodo `ihl` y la semilla 42 para comparar metricas de olvido (por ejemplo, probabilidad de completar datos del conjunto *forget*) frente al modelo base Llama 2 7B.
- Evaluacion de metodos de unlearning: usar este checkpoint como linea base desaprendida y contrastarlo con otras variantes del mismo grupo (`unl-reset`) u otros metodos publicados sobre TOFU.
- Auditoria de privacidad: medir hasta que punto el modelo retiene informacion del subconjunto que se pretendia eliminar mediante ataques de extraccion o *membership inference*.
- Estudio de degradacion del rendimiento: cuantificar la perdida de capacidad general (perplejidad en *holdout*, MMLU, etc.) causada por el proceso de desaprendizaje con respecto al Llama 2 original.
- Docencia y formacion: ilustrar en cursos de IA responsable como se construye y evalua un modelo desaprendido sobre un benchmark controlado.
- Reproducibilidad academica: servir como artefacto verificable en publicaciones que estudien la estabilidad del desaprendizaje frente a cambios de semilla o hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16-20 GB.
- VRAM estimada en cuantizacion 8 bits: en torno a 7-8 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo y lotes grandes; RTX 4090 (24 GB) o RTX A6000 para FP16 con lotes pequenos; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior con cuantizacion 4 u 8 bits; en FP16 requiere al menos 16 GB (RTX 4080, 4090, A5000).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `accelerate`, previa conversion a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr0.0001-s42 | 6,74 B | no disponible (base 4.096) | llama2 | Checkpoint desaprendido sobre TOFU, uso experimental |
| Llama 2 7B (base) | 6,74 B | 4.096 | llama2 | Modelo original sin desaprender; referencia de comparacion natural |
| Llama 2 7B Chat | 6,74 B | 4.096 | llama2 | Version ajustada para dialogo; no comparable en tarea de unlearning |
| Otras variantes unl-reset sobre TOFU | 6,74 B | no disponible | llama2 | Mismo linaje, distintos metodos o semillas; comparables directamente |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card es minima; no hay informacion sobre datos, hiperparametros completos ni evaluacion, lo que dificulta la reproducibilidad estricta.
- Al ser un modelo desaprendido, puede presentar degradacion en capacidades generales respecto al Llama 2 original; no se han publicado mediciones.
- Riesgo de alucinacion y de fuga de informacion del conjunto *forget* si el desaprendizaje no es completo; debe auditarse antes de cualquier uso.
- Sesgos heredados del corpus de entrenamiento original de Llama 2 (principalmente ingles y web), no mitigados en esta variante.
- Licencia Llama 2 Community License: restricciones de uso comercial, obligacion de incluir el aviso de licencia y limitaciones para empresas con mas de 700 millones de usuarios mensuales.
- No apto para produccion como asistente conversacional; su uso previsto es la investigacion.
- No se declaran idiomas soportados ni pipeline; el comportamiento multilingue es el del Llama 2 base.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr0.0001-s42
- Repositorio de pesos (safetensors): incluido en el propio repositorio de Hugging Face.
- Licencia Llama 2: referencia en el archivo `LICENSE.txt` del repositorio.
- Paper de TOFU: no disponible en la informacion proporcionada.
- Blog o demo del autor: no disponible.
