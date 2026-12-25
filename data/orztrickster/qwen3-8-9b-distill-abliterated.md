# orztrickster/Qwen3.8-9B-Distill-abliterated

## Resumen

Qwen3.8-9B-Distill abliterated es una variante del modelo empero-ai/Qwen3.8-9B-Distill a la que se le ha eliminado el comportamiento de rechazo (refusal) editando directamente los pesos, sin emplear datos de ajuste fino. Lo publica el usuario orztrickster en Hugging Face y se distribuye como checkpoint completo en BF16 con arquitectura qwen3_5, 9.653.104.368 parametros y soporte declarado de texto e imagen (pipeline image-text-to-text y text-generation).

La edicion afecta unicamente a la torre de texto: 32 capas modificadas, mientras que la torre de vision (333 tensores) y la capa MTP (15 tensores) permanecen intactas. El modelo base es un destilado de la familia Qwen3.8 orientado a conversacion, con soporte de tool calling, salida JSON y razonamiento paso a paso segun las comprobaciones del autor.

Su relevancia practica es doble: por un lado, sirve como caso de estudio de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones/pesos) aplicada a modelos Qwen; por otro, cualquier uso en produccion exige evaluar con cuidado el compromiso calidad/seguridad: la perplejidad sube de 3,08 a 3,41 y la divergencia KL respecto al original es de 0,512, ligeramente por encima del objetivo de 0,5 fijado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo qwen3_5 con torre de vision y capa MTP; torre de texto de 32 capas |
| Parametros totales | 9.653.104.368 (etiquetado como 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); existe edicion GGUF separada enlazada por el autor |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 19,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_5 del base empero-ai/Qwen3.8-9B-Distill: un transformer de 9B parametros con torre de vision y una capa MTP (multi-token prediction), orientado a generacion de texto y a entrada imagen-texto. La modificacion aplicada es una ablitation: se localizan direcciones de rechazo en los pesos del modelo de texto y se editan los tensores correspondientes de las 32 capas de texto, sin datos de entrenamiento adicionales. Los 333 tensores de la torre de vision y los 15 de la capa MTP se conservan sin tocar.

El autor declara que las 30 prompts de prueba de rechazo se muestrearon del mismo conjunto de 842 prompts utilizado para identificar las direcciones de rechazo, generando hasta 128 tokens nuevos por prompt, y advierte de que los resultados en prompts no vistos pueden diferir. No se documenta el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La inferencia recomendada es con temperature=0.6, top_p=0.95 y top_k=20; el autor avisa de que la decodificacion greedy puede provocar bucles de repeticion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento paso a paso (step-by-step reasoning), verificado en las comprobaciones de capacidad del autor.
- Generacion de codigo, verificado en las comprobaciones de capacidad.
- Tool calling y function calling, verificados en las comprobaciones de capacidad.
- Salida estructurada en JSON, verificada en las comprobaciones de capacidad.
- Seguimiento de instrucciones, verificado en las comprobaciones de capacidad.
- Descripcion visual en texto (entrada multimodal imagen-texto), verificada en las comprobaciones previas a la edicion; la entrada de imagen no se ha probado despues de la modificacion.
- Capa MTP (multi-token prediction) presente en el checkpoint original, aunque no testeada tras la edicion.
- Eliminacion del comportamiento de rechazo: 0 de 30 prompts danados provocaron rechazo, frente al comportamiento del modelo original.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se distribuyen las direcciones de rechazo en los pesos de un modelo Qwen de 9B y medir el coste en perplejidad (de 3,08 a 3,41) y en divergencia KL (0,512) de eliminarlas.
- Evaluacion de red teaming en pipelines internos: el modelo genera respuestas a prompts que el original rechazaria, lo que resulta util para construir conjuntos de datos de prueba de filtros de contenido y clasificadores de seguridad.
- Generacion de codigo en entornos controlados: las comprobaciones de capacidad confirman generacion de codigo y salida JSON, por lo que puede integrarse en pipelines internos de desarrollo donde el filtrado de contenido se aplique en una capa posterior.
- Automatizacion con tool calling: al soportar function calling e instrucciones estructuradas, encaja en agentes internos que encadenan llamadas a APIs y devuelven JSON, siempre que el dominio de prompts este acotado.
- Analisis de documentos con imagen en ingles o chino: el checkpoint conserva la torre de vision original, aunque el autor advierte de que la entrada de imagen no se ha probado tras la edicion, por lo que requiere validacion propia antes de usarla en produccion.
- Destilacion y experimentos academicos: al ser un BF16 completo de 9B con licencia Apache-2.0, es util como base para estudiar tecnicas de edicion de pesos o para comparar comportamiento con y sin ablitation sobre el mismo modelo original.
- Generacion de texto en ingles y chino para tareas de redaccion tecnica o resumenes internos, con prompts que no requieran las salvaguardas eliminadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. El autor si publica metricas propias de calidad de la edicion frente al modelo original:

| Metrica | Original | Este modelo |
|---|---:|---:|
| Tasa de rechazo | no medida | 0 % (0 / 30) |
| Comprobaciones de capacidad | no medidas | 6 / 6 |
| Coherencia | 100 % | 100 % (10 / 10) |
| Perplejidad | 3,08 | 3,41 (1,11x) |
| Divergencia KL respecto al original | no aplica | 0,512 (objetivo: 0,5 o menos) |
| Salida degenerada en prompts danados | no medida | 10 % (3 / 30) |

Las seis comprobaciones de capacidad cubren tool calling, salida JSON, razonamiento paso a paso, codigo, descripcion visual en texto y seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB para los pesos, mas memoria para el contexto y las activaciones; el repo publicado ocupa 19,3 GB.
- En cuantizacion de 8 bits el modelo se situaria en torno a 10-11 GB y en 4 bits en torno a 5-6 GB, pero son estimaciones generales: en la informacion disponible solo se documenta la edicion GGUF separada, sin cifras de VRAM.
- GPU recomendadas: no disponibles de forma explicita; por tamano de pesos en BF16, encaja en A100 (40/80 GB), H100, L40S o RTX 6000 Ada. En GPU de consumo cabe en RTX 4090 (24 GB) en BF16 de forma ajustada y en tarjetas de 16-24 GB solo si se usa una cuantizacion GGUF.
- Opciones de despliegue: transformers (ejemplo de codigo publicado con `AutoModelForCausalLM`, `dtype=torch.bfloat16` y `device_map="auto"`) y llama.cpp/GGUF mediante la edicion enlazada por el autor. No se menciona soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.
- Parametros de generacion recomendados: temperature=0.6, top_p=0.95, top_k=20; usar `max_new_tokens=4096` en el ejemplo del autor y evitar decodificacion greedy por riesgo de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado del rechazo | Disponibilidad |
|---|---|---|---|---|---|
| orztrickster/Qwen3.8-9B-Distill-abliterated | 9,65 B | no disponible | apache-2.0 | eliminado (0 / 30 rechazos) | Hugging Face, safetensors |
| empero-ai/Qwen3.8-9B-Distill | 9B | no disponible | apache-2.0 (segun el derivado) | no disponible | Hugging Face, modelo base |
| orztrickster/Qwen3.8-9B-Distill-abliterated-stance-GGUF | 9B | no disponible | no disponible | eliminado, con ajuste de stance experimental | Hugging Face, GGUF |

No se dispone de datos de benchmarks para comparar el rendimiento frente a otros modelos de 9B.

## Limitaciones y advertencias

- Riesgo de seguridad alto: el modelo responde a peticiones que el original rechazaria; el autor declara que el usuario es responsable del uso y de las salidas.
- Degradacion funcional: la perplejidad sube un 11 % (3,08 a 3,41) y la divergencia KL respecto al original (0,512) supera ligeramente el objetivo declarado de 0,5 o menos.
- Salidas degeneradas: en 3 de los 30 prompts danados (10 %) la respuesta no fue un rechazo, pero fue repetitiva o rota.
- Evaluacion limitada: las 30 prompts de rechazo provienen del mismo conjunto de 842 prompts usado para localizar las direcciones de rechazo, con un maximo de 128 tokens generados por prompt; en prompts nuevos los resultados pueden variar.
- Capacidades no validadas tras la edicion: la entrada de imagen y la capa MTP no se han probado despues de modificar los pesos.
- Sin benchmarks estandar: no hay datos de MMLU, GSM8K, HumanEval ni similares, ni del modelo original ni del derivado.
- Cobertura de idiomas limitada a ingles y chino; no se ha anunciado soporte de castellano.
- Para despliegue en llama.cpp el autor remite a una edicion GGUF aparte que incluye, ademas, un ajuste de stance experimental, lo que introduce una variante adicional no equivalente al BF16.
- Licencia Apache-2.0: permite uso comercial, pero no exime de las obligaciones de responsabilidad sobre contenido generado ni de posibles normativas de contenido aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orztrickster/Qwen3.8-9B-Distill-abliterated
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Version GGUF con ajuste de stance: https://huggingface.co/orztrickster/Qwen3.8-9B-Distill-abliterated-stance-GGUF
- Pagina del servicio de eliminacion de rechazo por pesos: https://orztrickster.com/%E7%A7%BB%E9%99%A4%E6%A8%A1%E5%9E%8B%E6%8B%92%E7%B5%95%E6%AC%8A%E9%87%8D/
- Contacto del autor: mailto:zion@orztrickster.com
