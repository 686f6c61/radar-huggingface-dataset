# orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4

## Resumen

Qwen3.8-Flash-Next-Uncensored-NVFP4 es una versión cuantizada en NVFP4 y "abliterated" (sin las capas de rechazo habituales) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario orcarouter en Hugging Face. Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) orientado a tareas de razonamiento, generación de código, function calling y conversación multi-turno, con soporte de entrada de imagen y texto (pipeline image-text-to-text).

La relevancia de esta variante reside en dos ejes: por un lado, la cuantización NVFP4/FP8 con compressed-tensors permite reducir el peso del repositorio (188,8 GB) para su despliegue en GPUs con soporte de FP4 (como las Blackwell de NVIDIA) mediante vLLM; por otro, la modificación "abliterated" elimina los mecanismos de rechazo del modelo base, lo que la orienta a casos de red-teaming, evaluación de seguridad y generación de contenido sin restricciones, con las implicaciones éticas y legales que ello conlleva.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face. La licencia declarada es qwen-community-1.0, y los idiomas soportados son inglés (en) y chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); variante multimodal image-text-to-text |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4), FP8, 8-bit; formato compressed-tensors |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.8-Flash-Next, emplea una arquitectura Mixture-of-Experts (MoE) con capacidades de visión y lenguaje, según las etiquetas del repositorio (moe, vision-language, reasoning, function-calling). La variante publicada por orcarouter aplica una cuantizacion NVFP4/FP8 mediante compressed-tensors, pensada para inferencia eficiente en hardware con soporte de FP4 y para su uso con vLLM.

La modificacion "abliterated" implica la eliminacion de las direcciones de rechazo en el espacio de activaciones del modelo base, una tecnica habitual en la comunidad de red-teaming para obtener un modelo que no decline peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiquetas think, segun las etiquetas del repositorio).
- Generacion y comprension de codigo.
- Capacidades de vision-lenguaje: entrada de imagen y texto (pipeline image-text-to-text).
- Soporte de function calling / tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Modo conversacional multi-turno.
- Orientado a red-teaming y evaluacion de seguridad (ai-red-team, red-teaming).
- Sin mecanismos de rechazo (abliterated/uncensored).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al carecer de mecanismos de rechazo, permite a equipos de seguridad generar prompts adversarios y evaluar la robustez de otros sistemas sin que el modelo se niegue a cooperar.
- Investigacion en alineacion y jailbreaking: util para estudiar como se comportan los modelos sin capas de rechazo y comparar con el modelo base original.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling y su cuantizacion NVFP4 permiten integrarlo en herramientas de automatizacion con vLLM.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning o extraccion de informacion de imagenes en ingles y chino.
- Agentes conversacionales multi-turno: su naturaleza conversacional y el soporte de tool calling lo hacen adecuado para prototipos de agentes que requieran contexto extendido.
- Generacion de contenido creativo sin restricciones: util en entornos de investigacion donde se necesita explorar contenido que los modelos alineados rechazan.
- Evaluacion comparativa de cuantizacion: permite medir el impacto de NVFP4 frente a FP8/FP16 en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio es de 188,8 GB, pero no se debe inferir el tamano de pesos ni la VRAM a partir de el, segun las indicaciones del propio repositorio.
- GPU recomendadas: no disponible. La cuantizacion NVFP4 requiere GPUs con soporte de FP4 (serie Blackwell de NVIDIA) para aprovechar el formato; con FP8 se requiere hardware con soporte FP8 (H100, H200, B200, etc.).
- GPU de consumo: no disponible; no se confirma que quepa en GPUs consumer.
- Opciones de despliegue: transformers y vLLM (segun las etiquetas del repositorio); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-NVFP4 | No disponible (MoE) | No disponible | qwen-community-1.0 | Gated en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible (MoE) | No disponible | qwen-community-1.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Al ser una variante "abliterated", el modelo carece de mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; debe usarse con supervision en entornos controlados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia qwen-community-1.0 puede imponer restricciones para uso comercial; es necesario revisar los terminos completos.
- El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face.
- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo en precision completa; no hay datos publicados sobre la magnitud de esa degradacion.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- No se documentan limitaciones especificas de contexto ni de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- OrcaRouter (documentacion): https://docs.orcarouter.ai/introduction
