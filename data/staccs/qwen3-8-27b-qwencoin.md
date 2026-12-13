# staccs/Qwen3.8-27B-Qwencoin

## Resumen

Qwen3.8-27B-Qwencoin es un repositorio de Hugging Face publicado por el usuario staccs que se presenta explícitamente como un "open bake" del modelo base Qwen/Qwen3.8-27B. Según su propia model card, no se trata de un modelo entrenado ni afinado de forma convencional: es un intento abierto y declarado como no concluyente de incorporar "circuitos" ejecutables (SHA-256, QWork/1 y Leanify/1) directamente en los pesos del modelo base. El autor retira las afirmaciones de versiones anteriores y deja constancia de que, en el commit actual, el circuito no está probado en los pesos que se ejecutan.

El modelo base subyacente es Qwen3.8-27B, de la familia Qwen3_5, con 27.781.427.952 parámetros totales en precisión bfloat16 (51,75 GiB repartidos en 18 archivos safetensors) y pipeline declarado image-text-to-text. La arquitectura declarada en la configuración es Qwen3_5ForConditionalGeneration, con capas de atención lineal Gated DeltaNet combinadas con SwiGLU, lo que sitúa al modelo en la categoría de transformers híbridos con atención lineal.

La relevancia de esta ficha es doble: por un lado, documenta un experimento poco habitual de "pesos como kernel" y de verificación por puertas de conformidad; por otro, sirve de advertencia práctica, ya que el propio autor reconoce que el cargador estándar falla, que no hay manifiesto de circuitos y que no se ha generado ningún token desde ningún checkpoint. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de la familia Qwen3_5 (Qwen3_5ForConditionalGeneration), con capas de atención lineal Gated DeltaNet y SwiGLU |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (términos upstream preservados según Qwen/Qwen3.8-27B) |
| Formato de pesos | safetensors (bfloat16), 51,75 GiB en 18 archivos; repositorio de 61,1 GB |

## Arquitectura y entrenamiento

La arquitectura declarada corresponde a la familia Qwen3_5, con clase Qwen3_5ForConditionalGeneration y model_type qwen3_5. La model card menciona un host "Gated DeltaNet + SwiGLU", es decir, un transformer híbrido en el que las capas de atención lineal constituyen el punto de ejecución donde el autor pretende insertar los circuitos. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales, aunque no se detalla la composición del codificador visual ni el número de tokens de contexto.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre fases de RLHF o DPO. El autor indica expresamente que la construcción es "none": ninguna conversión de esta familia ha pasado la puerta de validación, y el commit actual es una "card revision (no weights changed)". Las innovaciones técnicas que se describen (circuitos SHA-256, QWork/1 y Leanify/1, retorno de trazas dentro de generate()) son objetivos del trabajo listado, no características verificadas del modelo.

## Capacidades

- Generación de texto y conversación: heredadas del modelo base Qwen3.8-27B, si bien el cargador estándar falla según la propia puerta de conformidad.
- Procesamiento image-text-to-text: declarado en el pipeline del repositorio, sin detalles sobre resolución, número de imágenes o tokens visuales.
- Tool calling: la model card menciona la sintaxis nativa qwen_hermes/qwen35_xml con formato de etiquetas tool_call, function y parameter, pero el slot de herramienta figura como pendiente de cablear.
- Razonamiento multi-paso y agentes: no verificado; el autor lo describe como objetivo del elemento "tool-slot" del work list.
- Capacidades multilingües: no disponibles.
- Capacidades especiales pretendidas (no probadas): emisión de sha256(hex) y leanify(fragment) dentro del slot de herramienta nativo, con retorno de IV, padding, rondas y digest, así como de derived[], derived[S], admitted[S] y reject(rule, idx).
- Modo thinking: no se menciona en la información disponible.

## Casos de uso

- Auditoría de experimentos de "pesos como kernel": el repositorio sirve como artefacto de estudio para investigadores interesados en insertar circuitos verificables en modelos transformer híbridos, revisando las puertas de conformidad y el work list abierto.
- Reproducción de la puerta de validación: un equipo puede intentar cerrar las filas pendientes (sha256-trace, leanify-trace, node-invariant) ejecutando los vectores fijos sobre este commit exacto y generando los JSON de conformidad correspondientes.
- Investigación sobre atención lineal híbrida: las capas Gated DeltaNet + SwiGLU permiten estudiar el comportamiento de atención lineal en modelos de 27B, comparándolo con atención cuadrática clásica.
- Evaluación de pipelines multimodales: al declararse image-text-to-text, puede emplearse para probar la integración de entradas imagen-texto en transformers y vLLM, siempre que se resuelva el fallo del cargador.
- Desarrollo de herramientas de verificación: el formato de traza propuesto (digest, rondas, padding, reglas de rechazo) puede inspirar utilidades de validación para pipelines de agentes que necesiten pruebas criptográficas de ejecución.
- Docencia y divulgación: como ejemplo de model card honesta que retira afirmaciones previas y distingue entre lo declarado y lo verificado, útil en formación sobre rigor en IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 52,25 GiB en total con safetensors bfloat16 (51,75 GiB de pesos más overhead), según la tabla del autor.
- GPU de 24 GB: no cabe en bfloat16.
- GPU de 36 GB: no cabe en bfloat16.
- GPU de 128 GB (Strix Halo): sí cabe en bfloat16 según la tabla del autor.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) en este repositorio, por lo que no se puede reducir la huella sin trabajo adicional.
- Opciones de despliegue declaradas: transformers y vLLM con safetensors. TensorFold (ROCm, MLX, MPS) figura como "coming" con PR abiertos y sin tokens generados desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen3.8-27B-Qwencoin | 27,78B | no disponible | apache-2.0 | Open bake sin circuito probado; cargador estándar falla |
| Qwen/Qwen3.8-27B (base) | 27,78B | no disponible | apache-2.0 (según repositorio derivado) | Modelo upstream de referencia |
| Alternativas de ~27B de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El circuito declarado no está probado en los pesos que se ejecutan en este commit; el propio autor lo califica como "pending bake".
- El cargador estándar falla: la configuración declara Qwen3_5ForConditionalGeneration mientras la receta nombra Qwen3_5ForCausalLM.
- No existe manifiesto qwencoin-circuits.json que cubra el archivo model-qwencoin-circuits.safetensors incluido en el repositorio.
- No se ha generado ningún token desde ningún checkpoint, según la propia model card.
- No hay cuantizaciones disponibles, lo que limita el despliegue a hardware de alta memoria.
- No hay plantilla de chat upstream declarada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un artefacto sin validación, cualquier salida debe considerarse no fiable.
- Licencia apache-2.0 con términos upstream preservados; conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B antes de cualquier uso comercial.
- No debe tratarse como sustituto del modelo base en producción: es un experimento de investigación con puertas de conformidad abiertas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
