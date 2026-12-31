# positron-ai/thinkingmachines_Inkling-2-Mini-ingest-best-gptq-fused

## Resumen

`positron-ai/thinkingmachines_Inkling-2-Mini-ingest-best-gptq-fused` es una build cuantizada a 4 bits mediante GPTQ del modelo `thinkingmachines/Inkling-2-Mini`, publicada por Positron AI el 30 de diciembre de 2026. No es un modelo entrenado desde cero: es un artefacto derivado del modelo base de Thinking Machines con el objetivo de reducir el coste de memoria y acelerar la inferencia en GPU.

El repositorio ocupa 16,2 GB en disco y se distribuye en formato safetensors compatible con la libreria `transformers` y con la etiqueta de pipeline `image-text-to-text`, lo que apunta a un modelo multimodal de texto e imagen. El tag de arquitectura declarado es `inkling2_loop`, una denominacion propia del modelo base de Thinking Machines; no hay documentacion adicional en la informacion disponible sobre su naturaleza exacta.

Resulta relevante porque permite ejecutar una version de 4 bits del modelo original en hardware mas modesto mediante herramientas GPTQ estandar. La derivacion concreta respecto al modelo padre es una fusion sin perdida de las proyecciones gate y up en un unico tensor `gate_up_proj`, sin recuantizar pesos, lo que facilita la carga en kernels fusionados de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (modelo base de Thinking Machines; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits, grupo de 64, simetrica, `desc_act=false` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ, 4 bits) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini` mas alla del tag `inkling2_loop` y del pipeline declarado `image-text-to-text`. Se trata por tanto de una arquitectura desconocida en detalle: no se especifica si es transformer denso, MoE o hibrida, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens ni procesos de alineacion como RLHF o DPO.

Sobre la cuantizacion si hay informacion precisa. El artefacto se ha generado con GPTQModel 7.12.2 sobre `transformers` 5.26.0, `torch` 2.10.0 y CUDA 12.8. Los pesos se cuantizan a 4 bits con grupo de 64, cuantizacion simetrica y `damp_percent` de 0,05. La calibracion se realizo con 512 muestras secuenciales de hasta 8192 tokens procedentes del dataset `calib-qwen-reasoning-multiturn-2048`, aplicando la plantilla de chat a las filas de mensajes. Las activaciones no estan cuantizadas, de modo que solo los pesos ocupan 4 bits.

Adicionalmente, esta build aplica la transformacion `fuse_gate_up_contiguous` sobre el artefacto padre: las proyecciones `gate_proj` y `up_proj` se fusionan en un unico `gate_up_proj` con la mitad gate antes de la mitad up. Esta reordenacion es sin perdida: no se recuantizan pesos y la operacion inversa permite volver a separar los tensores originales copiando el indice `g_idx` de cada mitad.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Entrada multimodal de imagen y texto, segun la etiqueta `image-text-to-text` del repositorio.
- Cuantizacion GPTQ con `act_group_aware=true`, pensada para kernels de inferencia que aprovechan el reordenamiento por grupos de activacion.
- No hay informacion sobre tool calling, modo de razonamiento explicito, agentes multi-paso ni capacidades de audio.
- No hay lista publicada de idiomas soportados.

## Casos de uso

- Inferencia conversacional multimodal en GPU: el modelo acepta pares de imagen y texto, lo que permite construir asistentes que respondan preguntas sobre capturas, documentos escaneados o fotografias en un mismo turno de conversacion.
- Despliegue de bajo presupuesto de memoria: al cargar los pesos en 4 bits con GPTQ, se reduce sustancialmente la huella frente al modelo base en `bf16`, permitiendo servir el modelo en GPUs con menos VRAM que las requeridas por la version original.
- Integracion con `transformers`: el checkpoint sigue la interfaz estandar de GPTQ, por lo que puede cargarse con `AutoModelForCausalLM` y los kernels GPTQ habituales sin adaptaciones especificas.
- Evaluacion comparativa de cuantizacion: sirve para contrastar la calidad de una build GPTQ 4 bits frente al modelo original y a otras builds cuantizadas, tal como recomienda la propia model card antes de llevar el modelo a produccion.
- Prototipado rapido en una sola GPU: adecuado para pruebas iniciales de aplicaciones de texto e imagen antes de invertir en infraestructura de inferencia dedicada.
- Docencia e investigacion sobre tecnicas de cuantizacion GPTQ: la model card detalla todos los hiperparametros de cuantizacion y la fusion de proyecciones, lo que la convierte en un ejemplo concreto y reproducible de un pipeline de cuantizacion con `GPTQModel`.
- Uso como checkpoint para herramientas que requieren kernels fusionados de SwiGLU: la fusion `gate_up_proj` permite cargar los tensores en formatos ya reordenados por el kernel de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no reporta metricas de rendimiento ni de calidad (ni KL-divergence, ni exactitud, ni perplejidad).

## Requisitos de hardware

- El tamano del repositorio es de 16,2 GB, por lo que la carga en GPU requiere al menos ese espacio efectivo de memoria para los pesos; la VRAM real puede variar segun el runtime y el reparto de tensores.
- No hay informacion sobre GPU recomendadas en la model card. El campo `Hardware target` figura como no disponible.
- No se especifica si cabe en GPU de consumo; con 16,2 GB de pesos, una tarjeta de 16 GB de VRAM no sera suficiente sin offload, mientras que una de 24 GB (por ejemplo una RTX 4090) encaja con margen para actor, batch pequeño y overhead de runtime, asumiendo el reparto de pesos indicado.
- Opciones de despliegue: `transformers` con soporte GPTQ y los kernels asociados. El repositorio no declara compatibilidad con otros runtimes como vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `positron-ai/thinkingmachines_Inkling-2-Mini-ingest-best-gptq-fused` | no disponible | no disponible | no publicado | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| `thinkingmachines/Inkling-2-Mini` (modelo original) | no disponible | no disponible | no publicado en esta ficha | Apache 2.0 (heredada) | Hugging Face |
| Otras builds GPTQ 4 bits de `Inkling-2-Mini` | no disponible en esta busqueda | no disponible | no disponible | Apache 2.0 | no disponible |

No hay informacion suficiente para comparar con modelos alternativos de la misma categoria o tamano. La unica diferencia documentada frente al modelo original es la cuantizacion declarada a 4 bits con GPTQ y la fusion sin perdida de `gate_up_proj`.

## Limitaciones y advertencias

- No hay metricas de calidad publicadas: no se puede asumir que la build GPTQ 4 bits conserve el rendimiento del modelo en `bf16`, y la propia model card recomienda comparar con el original antes de desplegar.
- Los parametros totales, activos y la longitud de contexto no estan disponibles; no se puede dimensionar con precision el comportamiento en contextos largos.
- Los sesgos del modelo base no estan documentados en esta ficha.
- Riesgo de alucinacion: no hay evaluaciones que cuantifiquen este comportamiento en la version cuantizada.
- Los idiomas soportados no estan declarados; no hay garantia de calidad en idiomas distintos del que se haya usado en el modelo base.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se respeten las condiciones del modelo base del que deriva.
- El checkpoint esta fusionado en las proyecciones gate/up: la operacion inversa documentada debe aplicarse si se necesita reconstruir los tensores originales; no se debe asumir compatibilidad con kernels que esperen proyecciones separadas.
- El repositorio registra 0 descargas y 0 likes en el momento de publicar la ficha, lo que implica ausencia de validacion de la comunidad.
- El campo `Hardware target` y el `Target runtime` figuran como no disponibles, por lo que no se garantiza compatibilidad especifica con runtimes particulares.

## Enlaces

- [Hugging Face: positron-ai/thinkingmachines_Inkling-2-Mini-ingest-best-gptq-fused](https://huggingface.co/positron-ai/thinkingmachines_Inkling-2-Mini-ingest-best-gptq-fused)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
