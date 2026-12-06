# unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr1e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr1e-05-s42` es un derivado de Llama 2 de 7.000 millones de parametros publicado por el colectivo `unl-reset`. Se trata de un artefacto de investigacion centrado en el *machine unlearning*: parte de los pesos de Llama 2 7B y ha sido reentrenado o ajustado para "olvidar" una porcion concreta del dataset TOFU (Task of Fictitious Unlearning). El sufijo del nombre (`forget01`, `fila`, `lr1e-05`, `s42`) indica la configuracion experimental: subconjunto de olvido 01, un metodo de olvido denominado "fila", tasa de aprendizaje 1e-5 y semilla 42.

El modelo resuelve un problema especifico de la investigacion en privacidad y cumplimiento normativo: eliminar la influencia de datos concretos de un modelo ya entrenado sin reentrenarlo desde cero. TOFU es un benchmark sintetico de preguntas y respuestas sobre autores ficticios que permite medir si el modelo ha olvidado realmente los datos objetivo frente a los datos de retencion. Este checkpoint concreto es una de las multiples variantes que el proyecto publica para comparar metodos de olvido bajo distintas tasas de aprendizaje y semillas.

Es relevante ahora porque el interes por el *unlearning* ha crecido con la presion regulatoria (RGPD, AI Act) sobre el derecho al olvido en sistemas de IA. Sin embargo, conviene subrayar que no es un modelo de proposito general listo para produccion: es un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, y su valor esta en la reproducibilidad de experimentos academicos. La arquitectura es la de Llama 2 (transformer decoder-only denso) con 6.738.415.616 parametros reales segun los safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (Llama 2 base admite 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y sin sesgos en las capas lineales. El checkpoint conserva los 6.738.415.616 parametros del modelo original; no se ha modificado la topologia, solo los pesos.

El entrenamiento consiste en un proceso de *unlearning* sobre el dataset TOFU, que contiene pares pregunta-respuesta sobre autores ficticios divididos en conjuntos de olvido (forget) y de retencion (retain). El nombre indica que se aplico el subconjunto de olvido `forget01` con un metodo etiquetado como `fila`, una tasa de aprendizaje de 1e-5 y semilla 42. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card es minima y se limita a indicar que es un derivado de Llama 2 con olvido sobre TOFU y a remitir a `LICENSE.txt` y al aviso legal del autor.

## Capacidades

- Generacion de texto autoregresiva en el estilo de Llama 2 7B.
- Razonamiento basico y respuesta a preguntas, condicionado por el proceso de olvido aplicado.
- Capacidad reducida o eliminada sobre el subconjunto `forget01` de TOFU (ese es el objetivo del checkpoint).
- Soporte de tool calling: no disponible de forma nativa en Llama 2 7B base.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como referencia para reproducir experimentos de olvido con el metodo `fila`, la tasa 1e-5 y la semilla 42 sobre TOFU.
- Evaluacion comparativa de metodos de olvido: comparar la retencion y el olvido de este checkpoint frente a otras variantes del mismo proyecto (`unl-reset`) que cambian la tasa de aprendizaje o la semilla.
- Auditoria de privacidad: medir con las metricas de TOFU (probabilidad de las respuestas de olvido, similitud con el modelo original) si el modelo ha eliminado realmente la informacion objetivo.
- Estudio de degradacion por olvido: analizar como afecta el proceso de olvido a las capacidades generales del modelo en tareas ajenas a TOFU.
- Base para experimentos de desaprendizaje selectivo: partir de este checkpoint y aplicar tecnicas adicionales de edicion de pesos o filtrado de datos.
- Docencia y formacion: ilustrar en cursos de IA responsable como se construye y se evalua un checkpoint de olvido frente a un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 7 GB; en 4 bits: aproximadamente 4 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 con contexto completo; RTX 4090 (24 GB) suficiente para FP16 en contexto corto.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y similares con cuantizacion; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr1e-05-s42 | 6.738.415.616 | no disponible | llama2 | Hugging Face |
| meta-llama/Llama-2-7b-hf (base) | 6.738.415.616 | 4096 | llama2 | Hugging Face |
| Otras variantes unl-reset TOFU (misma familia) | 6.738.415.616 | no disponible | llama2 | Hugging Face |

La comparacion con modelos de proposito general no es directa, ya que este checkpoint esta disenado para una tarea de investigacion concreta (olvido sobre TOFU) y no para uso general. Frente a Llama 2 7B base, la diferencia principal es el proceso de olvido aplicado y el consiguiente posible deterioro en tareas generales.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de validacion externa ni de uso en produccion.
- La model card es minima y no documenta el dataset exacto, el numero de tokens ni la metodologia completa de olvido.
- Riesgo de alucinacion: el proceso de olvido puede degradar la coherencia general del modelo y aumentar respuestas incorrectas.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B, no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no documentadas; se asume el contexto de 4096 tokens de Llama 2 base, pero no esta confirmado.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales, atribucion, restricciones de uso aceptable) y requiere revisar `LICENSE.txt` y el aviso del autor.
- No apto para produccion: es un artefacto experimental sin garantias de calidad, seguridad ni mantenimiento.
- La fecha de creacion indicada (2026-12-05) es futura respecto a la mayoria de referencias, lo que sugiere que puede tratarse de un artefacto de prueba o de una fecha mal registrada.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-fila-lr1e-05-s42
- Repositorio del proyecto `unl-reset` en Hugging Face: https://huggingface.co/unl-reset
- Dataset TOFU (referencia): https://huggingface.co/datasets/locuslab/TOFU
- Paper TOFU (Task of Fictitious Unlearning): https://arxiv.org/abs/2401.06121
- Licencia Llama 2: https://ai.meta.com/llama/license/
