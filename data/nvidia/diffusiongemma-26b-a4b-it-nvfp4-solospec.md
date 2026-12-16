# nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec

## Resumen

DiffusionGemma-26B-A4B-it-NVFP4-SoloSpec es un adaptador PEFT (LoRA) publicado por NVIDIA para el decodificador de texto del modelo DiffusionGemma-26B-A4B-it de Google DeepMind, en su variante objetivo cuantizada en NVFP4. Su funcion es habilitar decodificacion especulativa autoasistida: el propio adaptador predice en paralelo un bloque de tokens enmascarados con atencion bidireccional y, en una segunda pasada, el decodificador desactiva el adaptador y verifica esas propuestas de forma causal de izquierda a derecha, corrigiendo los tokens rechazados.

El modelo base es un decodificador de mezcla de expertos (MoE) con 25.200 millones de parametros totales y 3.800 millones activos, con una ventana de contexto de hasta 262.144 tokens. El adaptador anade 367.656.960 parametros a las proyecciones de atencion y ocupa un repositorio de 1,5 GB en formato safetensors.

Es relevante porque permite reducir la latencia de generacion de texto sobre el modelo objetivo sin alterar la distribucion de muestreo del decodificador causal, y se publica bajo licencia Apache 2.0 para uso comercial y no comercial en todo el mundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre decodificador MoE (modelo base DiffusionGemma-26B-A4B-it) |
| Parametros totales | 25.200 millones en el modelo base; 367.656.960 en el adaptador |
| Parametros activos | 3.800 millones (modelo base MoE) |
| Longitud de contexto | Hasta 262.144 tokens (modelo base) |
| Tipos de cuantizacion | NVFP4 en el modelo objetivo; atencion y KV cache en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador); el modelo objetivo tiene sus propios terminos |
| Formato de pesos | safetensors (adapter_model.safetensors) con configuracion PEFT en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion del decodificador MoE de DiffusionGemma. En la pasada de borrador, el adaptador LoRA se activa y el decodificador predice en paralelo un bloque de 32 posiciones enmascaradas con atencion bidireccional. En la pasada de verificacion, el mismo decodificador desactiva el adaptador y comprueba causalmente las propuestas de izquierda a derecha, corrigiendo los tokens rechazados y aportando las predicciones para el siguiente bloque. Esta regla de aceptacion preserva la distribucion de muestreo del objetivo causal con los mismos ajustes de decodificacion.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Si se indica que el adaptador fue desarrollado por NVIDIA para el decodificador de texto de DiffusionGemma de Google DeepMind, que el decodificador nativo de difusion por bloques de Google usa un procedimiento de muestreo distinto y que el adaptador liberado se evaluo sobre texto, aunque el modelo base acepta imagenes y video. El repositorio incluye un manifest.json con las revisiones del modelo base, el mapeo de claves del decodificador y los ajustes de ejecucion, ademas de checksums SHA256.

## Capacidades

- Generacion de texto de baja latencia mediante decodificacion especulativa en dos pasadas (borrador paralelo y verificacion causal).
- Seguimiento de instrucciones, generacion de codigo, razonamiento y conversacion, segun el uso previsto declarado por el autor.
- Verificacion de cadenas o construccion de arboles a partir de los logits de borrador en SGLang.
- Soporte de la interfaz multimodal del modelo base (imagenes y video), aunque el adaptador se evaluo solo con texto.
- Compatibilidad con plantillas de chat del modelo objetivo, incluida la variante con modo de pensamiento desactivado.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Servicio de chat de baja latencia: el adaptador permite que el decodificador proponga bloques de 32 tokens y los verifique en una segunda pasada, reduciendo el coste por token generado en despliegues interactivos con SGLang sobre GB200.
- Generacion de codigo en produccion: al mantener la distribucion de muestreo del objetivo causal, puede integrarse en pipelines que ya sirven el modelo NVFP4 sin recalibrar los ajustes de decodificacion.
- Razonamiento y matematicas con contexto largo: el modelo base soporta hasta 262.144 tokens, por lo que el adaptador es adecuado para tareas que requieren arrastrar documentos extensos en la ventana de contexto.
- Investigacion en decodificacion especulativa: el repositorio proporciona un caso de referencia reproducible (borrador con LoRA activado, verificador con LoRA desactivado) para comparar estrategias de propuesta y aceptacion.
- Evaluacion de cuantizacion NVFP4: sirve para medir el impacto de NVFP4 en el objetivo frente a pesos BF16, ya que la atencion y la KV cache permanecen en BF16.
- Despliegue en hardware de borde o escritorio con DGX Spark: la model card cita resultados de investigacion en DGX Spark, lo que apunta a escenarios de inferencia local para prototipado.
- Analisis de video e imagen en el modelo base: aunque el adaptador no se evaluo en multimodal, el objetivo acepta imagenes y video y puede usarse en tareas de descripcion o comprension visual con el adaptador activo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados de investigacion en GB300 y DGX Spark obtenidos con un scorer de arbol aprendido, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio del adaptador ocupa 1,5 GB y el modelo objetivo NVFP4 es el que determina el consumo principal.
- GPU recomendadas segun la model card: GB200 para servir el objetivo NVFP4 con SGLang (atencion y KV cache en BF16) y GB300 para la referencia en PyTorch con decodificador BF16.
- Tambien se citan resultados en DGX Spark, orientado a inferencia local.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: SGLang (con guia de serving para DiffusionGemma en GB200) y una implementacion de referencia en PyTorch; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusionGemma-26B-A4B-it-NVFP4-SoloSpec (adaptador) | 367.656.960 en el adaptador; 25,2B totales / 3,8B activos en el base | 262.144 tokens | Decodificacion especulativa autoasistida sobre MoE | Apache 2.0 (adaptador) | Hugging Face, 259 descargas, 20 likes |
| DiffusionGemma-26B-A4B-it (Google DeepMind) | 25,2B totales / 3,8B activos | No disponible | Decodificador de difusion por bloques nativo | Terminos de Gemma 4 | Hugging Face |
| DiffusionGemma-26B-A4B-it-NVFP4 (NVIDIA) | 25,2B totales / 3,8B activos | 262.144 tokens | Objetivo cuantizado en NVFP4 | Terminos propios de NVIDIA | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador fue evaluado solo sobre texto; su comportamiento con imagenes y video del modelo base no esta documentado.
- La regla de aceptacion preserva la distribucion del objetivo causal, pero el decodificador nativo de difusion por bloques de Google usa un procedimiento de muestreo distinto, por lo que los resultados no son intercambiables.
- La licencia Apache 2.0 cubre unicamente el adaptador; el modelo objetivo NVFP4 tiene sus propios terminos y el modelo base de Google DeepMind se rige por la licencia de Gemma 4, que debe revisarse antes de uso comercial.
- Los datos de benchmarks publicados en la model card corresponden a ejecuciones de investigacion con un scorer de arbol aprendido, no necesariamente al adaptador liberado en todas las configuraciones.
- No se documentan sesgos conocidos, tasas de alucinacion ni idiomas soportados.
- El despliegue de referencia se limita a SGLang sobre GB200 y a PyTorch sobre GB300; no hay soporte documentado para otras pilas de inferencia.
- El repositorio tiene 259 descargas y 20 likes, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec
- Modelo objetivo NVFP4: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4
- Modelo base de Google DeepMind: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Paper SoloSpec (PDF): https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- Repositorio GitHub: https://github.com/NVlabs/SoloSpec
- Pagina del proyecto: https://nvlabs.github.io/SoloSpec/
- Coleccion de modelos SoloSpec: https://huggingface.co/collections/nvidia/solospec
- Guia de serving con SGLang: https://github.com/NVlabs/SoloSpec/blob/main/serving/diffusiongemma/README.md#sglang-on-gb200
- Guia de referencia en PyTorch: https://github.com/NVlabs/SoloSpec/blob/main/serving/diffusiongemma
- Licencia Apache 2.0: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4-SoloSpec/blob/main/LICENSE
- Terminos de NVIDIA para el objetivo: https://huggingface.co/nvidia/diffusiongemma-26B-A4B-it-NVFP4/blob/ec4ff3df205028f4e81c954c2227f9312b3ec2ea/README.md
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
