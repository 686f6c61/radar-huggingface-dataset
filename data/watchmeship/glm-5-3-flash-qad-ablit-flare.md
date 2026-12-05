# watchmeship/GLM-5.3-Flash-QAD-ablit-FLARE

## Resumen

GLM-5.3-Flash-QAD-ablit-FLARE es una variante "abliterated" (direccion de rechazo eliminada) del checkpoint GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD publicado por Local Inference Lab. El modelo parte de la familia GLM-5.3-Flash de Z.ai y ha sido sometido a un proceso de destilacion con cuantizacion (QAD) y cuantizacion mixta NVFP4/MXFP8 antes de que el autor `watchmeship` aplicara la ablacion. El resultado es un checkpoint de aproximadamente 341.000 millones de parametros con pesos en 8 bits para las proyecciones de atencion y MLP, y NVFP4 para los expertos enrutados.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de investigacion sobre como se comporta la ablacion de la direccion de rechazo cuando se aplica sobre checkpoints ya cuantizados, un terreno poco explorado. Por otro, sirve como ejemplo de despliegue tensor-parallel (TP2) sobre dos GPU NVIDIA RTX PRO 6000 Blackwell con el runtime FLARE, con un peso residente de unos 170 GB repartidos entre ambas tarjetas.

Se trata de un modelo multimodal image-text-to-text, de arquitectura transformer con mezcla de expertos (MoE) segun los tags y la estructura de pesos, y publicado bajo una licencia derivada de la de Local Inference Lab (LIL-1.0). No esta pensado para produccion: la propia model card lo declara como artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags y estructura de pesos; no se detalla la configuracion exacta |
| Parametros totales | 340.973.184.454 (~341 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (F8_E4M3 con weight_scale E8M0, grupo 32) en proyecciones de atencion/MLP; NVFP4 en expertos enrutados; escalas de bloque comprimidas con CSF; quant_method modelopt, quant_algo MIXED_PRECISION |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (Apache-2.0 con terminos adicionales de Local Inference Lab; LicenseRef-LIL-1.0) |
| Formato de pesos | safetensors (36 shards bajo `tensors/`) |

## Arquitectura y entrenamiento

El checkpoint base es un GLM-5.3-Flash sometido a destilacion con cuantizacion (QAD) y a un esquema de precision mixta: las proyecciones de atencion y MLP usan MXFP8 con escalas de bloque en formato E8M0 y grupo de 32 a lo largo de la dimension de entrada, mientras que los expertos enrutados del decodificador usan NVFP4. Las escalas de bloque de los expertos van comprimidas con CSF (`weight_scale_encoding: "csf"`). El modelo incluye una torre de vision, coherente con su pipeline image-text-to-text.

Sobre ese base, el autor aplico una ablacion de la direccion de rechazo calculando deltas entre `dealignai/GLM-5.3-Flash-UNCENSORED-FP8` (commit d5822b06) y `zai-org/GLM-5.3-Flash` (commit eb9eb208), y sumandolos al checkpoint base. Solo se modificaron 60 modulos MXFP8 (tensores F8_E4M3 con escala E8M0), recuantizados con escalado ceil448 y realimentacion de error de subespacio sobre 24 iteraciones. Una compuerta no convergio del todo (`model.language_model.layers.42.self_attn.o_proj`), por lo que esa capa debe tratarse como la menos modificada. El resto de tensores (expertos NVFP4, escalas CSF, torre de vision y normalizaciones) son identicos byte a byte al base. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de vision integrada.
- Razonamiento y generacion de codigo heredados del modelo GLM-5.3-Flash subyacente; no se detallan capacidades especificas en la informacion disponible.
- Comportamiento sin direccion de rechazo (abliterated): el modelo no aplica el sesgo de negativa aprendido en el modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre ablacion en checkpoints cuantizados: permite estudiar como se propaga la eliminacion de la direccion de rechazo cuando los pesos ya estan en MXFP8/NVFP4, comparando el comportamiento con el base y con la fuente FP8.
- Analisis de direccion de rechazo: util para equipos de interpretabilidad que quieran medir el efecto de los deltas aplicados sobre 60 modulos concretos y verificar la convergencia capa por capa.
- Despliegue tensor-parallel de referencia: el checkpoint esta validado como paquete TP2 sobre dos RTX PRO 6000 Blackwell con FLARE, lo que lo convierte en un banco de pruebas para servir modelos de ~170 GB en hardware consumer-profesional.
- Evaluacion de calidad post-cuantizacion: al preservar intactos los expertos NVFP4 y las escalas CSF, sirve para aislar el impacto de la cuantizacion mixta frente a la ablacion.
- Pruebas de pipelines multimodales: al conservar la torre de vision, puede usarse para validar flujos image-text-to-text en entornos de investigacion.
- Benchmarking de runtimes (FLARE, vLLM con ruta modelopt): permite comparar latencia y throughput entre ambos motores sobre el mismo artefacto.
- Estudio de seguridad y alineacion: como modelo sin direccion de rechazo, es un caso de estudio para medir riesgos de outputs no filtrados en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~170 GB de pesos residentes; el autor recomienda planificar ~175 GB libres por pareja de GPU, ya que la cache KV y las activaciones van por encima.
- GPU recomendadas: dos NVIDIA RTX PRO 6000 Blackwell (GB202) de 96 GB cada una (192 GB totales), configuracion validada por el autor.
- No cabe en una unica GPU consumer de 96 GB ni en tarjetas de 24 o 48 GB; requiere al menos dos aceleradores de gran capacidad.
- Opciones de despliegue: FLARE con TP2 (`flare run <pkg> --gpus=0,1 --max-concurrency=8 --served-model-name=GLM-5.3-Flash-Ablit --prefix-cache-memory=64G`) o vLLM mediante la ruta estandar `modelopt` de precision mixta descrita en la model card del base.
- Latencia y throughput: no disponible; solo se documenta `--max-concurrency=8` como valor de referencia del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-QAD-ablit-FLARE (este) | ~341 B | no disponible | MXFP8 + NVFP4 + CSF | LIL-1.0 | Hugging Face, 226 descargas |
| local-inference-lab/GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD (base) | ~341 B | no disponible | MXFP8 + NVFP4 + CSF | LIL-1.0 | Hugging Face |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 (fuente del delta) | no disponible | no disponible | FP8 | no disponible | Hugging Face |
| zai-org/GLM-5.3-Flash (original) | no disponible | no disponible | no cuantizado | no disponible | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no es un producto listo para produccion y que el comportamiento, la calidad y la seguridad deben evaluarse de forma independiente.
- Modelo abliterated: la eliminacion de la direccion de rechazo implica que el modelo puede generar contenido que el original rechazaria; no debe desplegarse en entornos de cara al publico sin filtros externos.
- Capa 42 no convergida: `model.language_model.layers.42.self_attn.o_proj` es la menos modificada y puede presentar comportamiento atipico frente al resto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado para este checkpoint concreto; el proceso de cuantizacion mixta puede degradar la fidelidad respecto al modelo original en FP8 o sin cuantizar.
- Restricciones de licencia: LIL-1.0 (Apache-2.0 con terminos adicionales de Local Inference Lab); es una obra derivada y se deben conservar `LICENSE`, `NOTICE` y `LICENSES/`. Verificar los terminos antes de cualquier uso comercial.
- Requisito de hardware: no funciona en una sola GPU de 96 GB; necesita configuracion multi-GPU con tensor-parallel.
- Idiomas y contexto: sin datos publicados, lo que impide garantizar cobertura linguistica o ventanas largas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/watchmeship/GLM-5.3-Flash-QAD-ablit-FLARE
- Modelo base: https://huggingface.co/local-inference-lab/GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD
- Fuente del delta uncensored: https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime FLARE: https://github.com/NVIDIA/hyperflare-inference
