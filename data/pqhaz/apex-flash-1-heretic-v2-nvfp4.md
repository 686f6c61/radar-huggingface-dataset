# pqhaz/apex-flash-1-heretic-v2-NVFP4

## Resumen

apex-flash-1-heretic-v2-NVFP4 es una cuantizacion en formato NVFP4 del modelo apex-flash-1-heretic-v2, publicada por el usuario pqhaz en Hugging Face. Se trata de un checkpoint derivado de una variante "abliterated" y "heretic" de un modelo de la familia glm5_next, orientado a investigacion de seguridad y a conversaciones multimodales (image-text-to-text). El modelo base declara la etiqueta arquitectonica glm5_next, lo que situa la familia en la estirpe GLM de modelos transformer, aunque la model card no detalla la arquitectura interna.

La relevancia de esta publicacion es fundamentalmente practica: reduce el peso de un modelo de aproximadamente 169.000 millones de parametros mediante cuantizacion de pesos en NVFP4 (formato de 4 bits con escalas por bloque), aplicada exclusivamente a los expertos enrutados de una arquitectura MoE. El resto de tensores se mantiene en BF16. El resultado es un repositorio de 213,1 GB que, segun el autor, es un reemplazo directo del checkpoint pqhaz/apex-flash-1-abliterated-NVFP4, con los mismos nombres de tensor, reparto de shards y `quantization_config`.

El modelo se distribuye bajo licencia MIT y esta pensado, segun su autor, para investigacion de seguridad autorizada en entornos propios o con permiso explicito. La model card advierte de que esta cuantizacion concreta no ha sido evaluada, por lo que las cifras de rendimiento del modelo base no son extrapolables sin verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo glm5_next, con expertos enrutados (MoE) segun la model card |
| Parametros totales | 169.120.127.838 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (modelopt), solo expertos enrutados (gate/up/down, block size 16); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia glm5_next y describe una estructura con expertos enrutados (mixture of experts) en la que las proyecciones gate, up y down de dichos expertos son las unicas cuantizadas. La cuantizacion sigue el esquema NVFP4 de modelopt en modo weight-only, con bloques de 16 elementos, mientras que el resto de tensores permanece en BF16. El autor indica que los nombres de tensor, la asignacion de shards y la `quantization_config` coinciden con el checkpoint pqhaz/apex-flash-1-abliterated-NVFP4, lo que lo convierte en sustituto directo de este.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La model card remite al repositorio BF16 para conocer que se modifico y como se midio, y senala que el fichero `ablation.json` contiene el conjunto exacto de parametros afectados por la ablacion. El proceso de cuantizacion se realizo con el script `nvfp4.py`, incluido en el repositorio, y el autor afirma haber verificado el convertidor contra un shard del repositorio NVFP4 anterior: los pesos empaquetados y ambas escalas resultaron bit-identicos en los 25 tensores de expertos muestreados.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text, segun el pipeline declarado.
- Procesamiento de imagenes junto con texto de entrada (pipeline image-text-to-text).
- Razonamiento multi-turno en conversaciones, segun la etiqueta `conversational`.
- Capacidades de investigacion de seguridad: el modelo esta etiquetado como `security-research` y `abliterated`, lo que implica que se han eliminado o reducido mecanismos de rechazo del modelo original.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni soporte multilingue explicito.
- No se especifican capacidades de codigo o matematicas mas alla de las inherentes a la familia base, que no se detalla.

## Casos de uso

- Investigacion de seguridad ofensiva autorizada: el modelo, al estar abliterated, permite estudiar como responde un modelo sin las capas de rechazo habituales ante prompts de prueba, en entornos controlados y con permiso del propietario de la infraestructura.
- Evaluacion de robustez de filtros y guardrails: sirve como modelo de referencia para medir si los sistemas de moderacion detectan respuestas que un modelo alineado rechazaria, comparando su comportamiento con el del modelo base BF16.
- Pruebas de red teaming en pipelines multimodales: al aceptar entrada de imagen y texto, permite evaluar ataques de inyeccion de prompts a traves de imagenes en sistemas que integren modelos vision-lenguaje.
- Despliegue en hardware con memoria limitada: la cuantizacion NVFP4 de los expertos reduce el peso respecto al checkpoint BF16, lo que facilita servir el modelo en GPUs con menos VRAM que las necesarias para el original, manteniendo el resto de capas en BF16.
- Sustitucion directa en infraestructuras existentes: al compartir nombres de tensor, shards y `quantization_config` con pqhaz/apex-flash-1-abliterated-NVFP4, puede reemplazar a ese checkpoint sin cambios en el codigo de carga.
- Estudio de tecnicas de cuantizacion: el repositorio incluye el script `nvfp4.py` y la verificacion bit-identica, lo que lo hace util como caso de referencia para quienes investigan cuantizacion weight-only en arquitecturas MoE.
- Analisis comparativo de degradacion por cuantizacion: permite contrastar las respuestas del checkpoint NVFP4 con las del BF16 para medir el impacto de cuantizar solo los expertos enrutados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "this quantization itself has not been evaluated", por lo que no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra prueba para este checkpoint.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 213,1 GB, de modo que la inferencia en BF16/NVFP4 mixto requiere al menos esa cantidad de memoria, mas overhead de activaciones y cache KV. No cabe en GPUs de consumo.
- GPU recomendadas: se necesita un nodo multi-GPU de clase datacenter. Con 213 GB de pesos, opciones realistas son 3x H100 80GB, 4x A100 80GB o configuraciones equivalentes con NVLink; no se dispone de cifras oficiales del autor.
- GPU de consumo: no cabe en RTX 4090 (24 GB), RTX 5090 ni en ninguna GPU consumer actual, ni siquiera con cuantizaciones adicionales, dado el tamano del modelo.
- Opciones de despliegue: al estar en formato transformers con safetensors y `quantization_config` de modelopt, el camino natural es transformers con aceleracion CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pqhaz/apex-flash-1-heretic-v2-NVFP4 | 169,1 B | no disponible | NVFP4 weight-only en expertos | MIT | Hugging Face |
| pqhaz/apex-flash-1-heretic-v2 (BF16) | no disponible en la informacion | no disponible | BF16 | MIT (segun hereda) | Hugging Face |
| pqhaz/apex-flash-1-abliterated-NVFP4 | no disponible | no disponible | NVFP4, misma configuracion | no disponible | Hugging Face |

La comparativa se limita a los checkpoints de la misma familia referenciados en la model card, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion no ha sido evaluada: el autor declara explicitamente que este checkpoint NVFP4 no se ha sometido a pruebas, por lo que no hay garantia de que su comportamiento coincida con el del modelo BF16.
- Modelo abliterated: se han eliminado o reducido los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inseguro. No es apto para uso general en produccion sin guardrails externos.
- Uso previsto restringido: la model card lo destina a investigacion de seguridad autorizada en entornos propios o con permiso; el uso fuera de ese marco queda bajo responsabilidad del usuario pese a la licencia MIT.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual; al ser un modelo conversacional sin datos de benchmark, el riesgo de alucinacion no puede acotarse.
- Idiomas: no se especifica que idiomas soporta; no hay garantia de calidad en castellano ni en otros idiomas distintos del que se uso en el entrenamiento original.
- Contexto: se desconoce la longitud de ventana, lo que impide planificar cargas con documentos largos.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el caracter abliterated y la orientacion a security research pueden entrar en conflicto con las politicas de uso de plataformas de despliegue y con la legislacion aplicable.
- Requisitos de infraestructura: 213 GB de pesos exigen hardware multi-GPU de datacenter, lo que limita su uso a entornos con recursos considerables.
- Sin soporte documentado de tool calling ni agentes: no se debe asumir que el modelo pueda integrarse en pipelines de function calling sin verificacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pqhaz/apex-flash-1-heretic-v2-NVFP4
- Modelo base BF16: https://huggingface.co/pqhaz/apex-flash-1-heretic-v2
- Checkpoint NVFP4 de referencia: https://huggingface.co/pqhaz/apex-flash-1-abliterated-NVFP4
