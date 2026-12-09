# zaindanaharper/qwen3.5-4b-mmbu-track3

## Resumen

Qwen3.5-4B MMBU Track 3 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por Zain Dana Harper como envio de investigacion para el Massive Multimodal Biomedical Understanding (MMBU) Challenge, en su Track 3 (adaptacion de dominio e inferencia eficiente). El modelo resuelve dos tareas encadenadas: respuesta abierta a preguntas visuales de tipo biomedico (visual question answering) en el formato JSON del reto, y prediccion de metadatos de contexto de imagen biomedica (modalidad, submodalidad, especimen, parte del cuerpo, tincion y dominio medico) en una segunda pasada.

El checkpoint parte de la arquitectura multimodal de Qwen3.5-4B, con 4.539.265.536 parametros activos en inferencia (4,54B), dentro del limite de 4,66B fijado por el Track 3. Se ha entrenado sobre 29.703 filas limpias procedentes de 66 conjuntos de datos publicos de imagen biomedica, cubriendo microscopia optica y electronica, histopatologia, citologia, fondo de ojo, OCT, dermatoscopia, endoscopia, radiografia, CT, MRI y ecografia.

Su relevancia es doble: por un lado, demuestra un flujo de adaptacion de dominio sobre un VLM generico de 4B con recursos contenidos; por otro, el autor aplica una disciplina de licencias y de contaminacion de datos poco habitual en envios de benchmark (exclusion explicita de filas con licencia no comercial y firewall contra el conjunto publico del reto). La licencia final es cc-by-sa-4.0, mas restrictiva que la Apache 2.0 del modelo base, por la presencia de cuatro fuentes con terminos CC BY-SA en el corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) de la familia Qwen3.5; pesos en bfloat16 |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | 4,54B (no es MoE; todos los parametros activos en inferencia) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 (el modelo base Qwen3.5-4B es Apache 2.0) |
| Formato de pesos | safetensors (723 tensores) |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo image-text-to-text construido sobre Qwen3.5-4B, con un codificador visual y un decodificador de lenguaje. El ajuste fino se realizo mediante LoRA aplicado a las proyecciones de vision y de lenguaje, que posteriormente se fusionaron directamente en pesos `nn.Linear` estandar, de modo que no anade parametros extra en inferencia. Los tensores de prediccion multi-token (MTP) del modelo base se omitieron: 120.599.552 parametros no utilizados, quedando 0 tensores MTP en el checkpoint. El total de 723 tensores en safetensors ocupa 9,1 GB de repositorio.

El entrenamiento uso 29.703 filas limpias (16.877 de tarea y 12.826 de contexto biomedico) extraidas de 66 conjuntos publicos de imagen biomedica. Los objetivos se derivan de etiquetas de los propios conjuntos, terminos de ontologias biomedicas publicas y mediciones geometricas programaticas (cajas delimitadoras, recuentos y estadisticas de imagen); las plantillas de pregunta se formatearon de forma programatica. El autor declara un firewall de contaminacion con 0 coincidencias frente a `mmbu/mmbu-public` y la eliminacion previa al entrenamiento de 1.000 filas `REAL_COLON` con licencia CC BY-NC-SA 4.0. No se documenta en la informacion disponible el uso de RLHF o DPO.

Una innovacion operativa destacable es la separacion en dos pasadas (Pass 1 para VQA abierto, Pass 2 para metadatos de contexto) dentro de un unico checkpoint end-to-end, sin ensembles, herramientas externas, recuperacion ni adaptacion en tiempo de test. El `chat_template.jinja` incluido opera en modo no-thinking por defecto salvo que se pase `enable_thinking=True`, y el `generation_config.json` fija decodificacion greedy (`do_sample=False`, `max_new_tokens=768`) con parada en `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Respuesta abierta a preguntas visuales sobre imagenes biomedicas en el formato JSON del reto MMBU (Pass 1).
- Prediccion de metadatos de contexto de imagen biomedica: modalidad, submodalidad, especimen, parte del cuerpo, tincion y dominio medico (Pass 2).
- Procesamiento de imagen y texto conjuntamente mediante `AutoModelForImageTextToText` y `AutoProcessor` de transformers.
- Modo thinking opcional mediante el parametro `enable_thinking=True` en la plantilla de chat (por defecto desactivado).
- Generacion de texto conversacional multi-turno a traves de la plantilla de chat.
- Carga estandar con `trust_remote_code=False`.
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Investigacion en adaptacion de dominio multimodal: sirve como referencia de como ajustar un VLM de 4B a un dominio especializado (biomedicina) con LoRA fusionado y sin anadir parametros en inferencia, util para replicar la metodologia en otros dominios.
- Clasificacion y anotacion de metadatos de imagen biomedica: la Pass 2 predice modalidad, submodalidad, especimen, parte del cuerpo, tincion y dominio medico, lo que permite enriquecer automaticamente catalogos de imagenes medicas para experimentos de recuperacion o curacion de datasets.
- Evaluacion de pipelines VQA en benchmarks: el checkpoint responde en el formato JSON exacto del reto MMBU, por lo que puede integrarse en arneses de evaluacion de VQA biomedico abierto.
- Generacion de datos sinteticos de entrenamiento: sus respuestas en formato estructurado pueden usarse como semilla para construir pares pregunta-respuesta en dominios de imagen biomedica poco representados.
- Prototipado de asistentes de analisis de imagen en investigacion: con 4,54B parametros en bfloat16 (unos 9 GB de pesos) se puede desplegar en una GPU de gama alta de consumo para experimentos exploratorios de descripcion de imagenes de microscopia o radiologia.
- Estudio de eficiencia de inferencia: al no incluir tensores MTP ni ensembles, es un punto de comparacion limpio para medir latencia y throughput de un VLM de 4B en tareas multimodales especializadas.
- Auditoria de licencias y contaminacion en datasets: el modelo documenta explicitamente la provenance y las licencias de sus fuentes, lo que lo hace util como caso de estudio de higiene de datos en publicaciones de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion se realizo localmente sobre el conjunto de desarrollo publico del reto con metricas proxy automatizadas, y que los analisis y puntuaciones detallados permanecen privados hasta el cierre de envios del MMBU Challenge (posterior al 31 de diciembre de 2026), conforme a la regla 14 (Anti-Collusion) del certamen.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y del codificador visual; en la practica se recomienda un minimo de 16-24 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue comodo y lotes mayores; RTX 4090 (24 GB) o RTX A6000 (48 GB) como opciones de gama alta de consumo/prosumer.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bfloat16; en tarjetas de 16 GB requeriria cuantizacion, que no esta publicada oficialmente.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="cuda"` (ruta documentada por el autor); vLLM, TGI, llama.cpp u Ollama no estan documentados en la informacion disponible y la ausencia de pesos GGUF limita el uso en llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B MMBU Track 3 (este) | 4,54B | no disponible | imagen-texto | cc-by-sa-4.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-4B (base) | 4,54B (sin MTP) | no disponible | imagen-texto | Apache 2.0 | Hugging Face |
| Alternativas biomedicas VQA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros VLM biomedicos de la misma categoria no puede completarse con los datos proporcionados; no se dispone de resultados de benchmarks publicos del checkpoint ni de especificaciones de modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- No apto para uso clinico: el propio autor advierte de que no debe emplearse para leer, triagear, diagnosticar ni interpretar imagenes medicas en atencion al paciente.
- Licencia cc-by-sa-4.0: impone atribucion y compartir igual, lo que puede condicionar el uso comercial y la redistribucion de derivados; es mas restrictiva que la Apache 2.0 del modelo base.
- Solo ingles declarado: no se garantiza calidad en otros idiomas, incluido el castellano.
- Longitud de contexto no documentada: no se puede planificar el uso con imagenes o dialogos largos sin verificacion empirica.
- Riesgo de alucinacion: al ser un VLM generativo de 4B ajustado sobre datos de benchmark, puede producir respuestas plausibles pero incorrectas en hallazgos visuales o metadatos.
- Sesgos de dominio: el entrenamiento se limita a 66 conjuntos publicos de imagen biomedica, por lo que el rendimiento fuera de esas modalidades y poblaciones puede degradarse.
- Sin benchmarks publicos: no hay evidencia cuantitativa externa de rendimiento hasta el cierre del reto, lo que dificulta comparaciones objetivas.
- Sin cuantizaciones oficiales: la ausencia de pesos GGUF o de variantes cuantizadas limita el despliegue en hardware modesto y en runtimes como llama.cpp u Ollama.
- Modo thinking desactivado por defecto: requiere pasar `enable_thinking=True` explicitamente; el olvido de este parametro cambia el comportamiento respecto a lo esperado.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse integracion con pipelines agenticos sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaindanaharper/qwen3.5-4b-mmbu-track3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto publico del reto (referenciado en la model card): `mmbu/mmbu-public` (no se proporciona URL directa en la informacion disponible)
- Paper, blog o repositorio del MMBU Challenge: no disponible
- Demo: no disponible
