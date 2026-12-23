# systalyze/GLM-5.4-DFlash2-MXFP8

## Resumen

GLM-5.4-DFlash2-MXFP8 es un modelo borrador (draft model) de 2,38 mil millones de parametros disenado especificamente para acelerar la inferencia de zai-org/GLM-5.4 mediante decodificacion especulativa con el metodo DFlash2, una variante de block diffusion. Lo publica el usuario systalyze en Hugging Face bajo licencia Apache 2.0 y no esta pensado para uso autonomo: requiere los estados ocultos, los embeddings y la cabeza de salida del modelo objetivo GLM-5.4 para funcionar.

Su relevancia radica en que permite reducir la latencia de generacion de un modelo grande sin alterar la calidad de la salida, ya que el modelo objetivo valida en un solo paso todo el bloque de tokens propuesto por el borrador y conserva unicamente los que acepta. Esta empaquetado en MXFP8 y disenado para servirse en SGLang y vLLM en despliegues de baja latencia con GPUs NVIDIA Blackwell, con una longitud de borrador recomendada de 5 tokens (hasta 7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas (4 de ventana deslizante y 2 de atencion completa), block diffusion con selector de candidatos |
| Parametros totales | 2.383.926.016 (2,38B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 (formato de pesos del repositorio); el modelo se distribuye en BF16 segun la model card |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de tipo block diffusion con 6 capas: 4 capas de atencion con ventana deslizante y 2 capas de atencion completa. Tiene un tamano oculto de 6.144, un block size de 8 y un selector de candidatos con top 16 y rango 256. El vocabulario es de 154.880 tokens, compartido con GLM-5.4. La precision indicada en la model card es BF16, aunque el nombre del repositorio y las etiquetas hacen referencia a MXFP8.

El metodo DFlash2 propone un bloque de tokens de una sola vez; el modelo objetivo GLM-5.4 evalua el bloque completo en un unico paso y acepta los tokens con los que concuerda, de modo que la decision final de cada token sigue recayendo en el modelo objetivo. La longitud de borrador recomendada es de 5 tokens (hasta 7), y en SGLang se configura con `--speculative-num-draft-tokens 6`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre GLM-5.4.
- Propuesta de bloques de tokens mediante block diffusion (block size 8).
- Seleccion de candidatos con top 16 y rango 256.
- Integracion con SGLang (algoritmo DFLASH) y vLLM (metodo dflash).
- Soporte de los parsers de razonamiento y de tool calling de GLM-5.4 en los comandos de despliegue.
- Idiomas: ingles y chino (heredados del vocabulario compartido con el modelo objetivo).
- No es un modelo autonomo: no puede generar texto por si solo.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar GLM-5.4 junto con este drafter en SGLang o vLLM para reducir la latencia por token en servicios de generacion de texto, manteniendo la calidad del modelo objetivo.
- Servicios de baja latencia: usar la configuracion recomendada (longitud de borrador de 5, hasta 7) en entornos con GPUs NVIDIA Blackwell para atender peticiones interactivas con tiempos de respuesta mas bajos.
- Chat multi-turno a gran escala: combinar el drafter con el modelo objetivo en despliegues de tensor parallel (por ejemplo, `--tp-size 8`) para servir conversaciones concurrentes con mayor throughput.
- Pipelines de generacion de codigo: aprovechar los parsers de tool calling de GLM-5.4 junto con la aceleracion especulativa en asistentes de codigo integrados en editores o CI/CD.
- Razonamiento con modo thinking: emplear el parser de razonamiento de GLM-5.4 en configuraciones de decodificacion especulativa para tareas de razonamiento multi-paso con menor latencia.
- Evaluacion comparativa de tecnicas de aceleracion: servir el mismo modelo objetivo con y sin drafter para medir la ganancia real de throughput y latencia en un entorno concreto.
- Investigacion en decodificacion especulativa: estudiar el comportamiento de DFlash2 (block diffusion) frente a otros metodos de drafting en cargas de trabajo reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,8 GB y el modelo tiene 2,38B parametros en BF16; el drafter se ejecuta junto al modelo objetivo GLM-5.4, cuyo consumo de VRAM no se detalla en la informacion disponible.
- GPU recomendadas: NVIDIA Blackwell para la configuracion de vLLM indicada (`--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla`); la configuracion de SGLang usa `--tp-size 8`.
- Cabe en GPU consumer: no disponible (el despliegue documentado asume 8 GPUs en tensor parallel para el modelo objetivo).
- Opciones de despliegue: SGLang con la imagen `lmsysorg/sglang:glm-5.4` y vLLM con la imagen `vllm/vllm-openai:glm54`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-DFlash2-MXFP8 | 2,38B | No disponible | DFlash2 (block diffusion) | Apache 2.0 | Hugging Face (systalyze) |
| Otros drafters para GLM-5.4 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Drafters para otros modelos (por ejemplo, EAGLE o MTP) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita los estados ocultos, los embeddings y la cabeza de salida de GLM-5.4; no puede generar texto por si solo.
- Solo funciona con el modelo objetivo zai-org/GLM-5.4 en la configuracion MXFP8.
- Idiomas limitados a ingles y chino segun los metadatos.
- La longitud de borrador recomendada es de 5 tokens (hasta 7); valores mayores pueden degradar la tasa de aceptacion.
- La configuracion de atencion y KV cache de vLLM documentada esta pensada para GPUs NVIDIA Blackwell.
- El modelo objetivo GLM-5.4 tiene su propia licencia, distinta de la Apache 2.0 de este drafter; es necesario revisarla para uso comercial.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un drafter, la salida final la decide el modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/systalyze/GLM-5.4-DFlash2-MXFP8
- Modelo objetivo GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia de GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
