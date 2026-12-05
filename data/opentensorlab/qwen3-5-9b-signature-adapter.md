# OpenTensorLab/Qwen3.5-9B-Signature-Adapter

## Resumen

Qwen3.5-9B-Signature-Adapter es un adaptador LoRA (r=16, alpha=16) entrenado sobre el modelo vision-language Qwen3.5-9B de Alibaba Qwen, especializado en deteccion y localizacion visual de firmas en documentos. Lo desarrolla OpenTensorLab y resuelve un problema muy concreto de document AI: verificar si un rol concreto (Director, Secretario, Solicitante, Apoderado) ha firmado una pagina, rechazar falsos positivos ante roles plausibles pero ausentes, descubrir todas las firmas de un documento y responder preguntas de conteo o inventario de firmantes. Frente a un VLM generico, el valor esta en la salida estructurada determinista: cada respuesta se ajusta a un esquema Pydantic con `answer`, `is_present`, `count` y una lista de `signatures` con `role` y `bbox_2d` normalizado a `[0, 1000]`.

El adaptador se entreno con Unsloth sobre el dataset `OpenTensorLab/signature-detection-sft` y forma parte de una familia mas amplia que incluye checkpoints fusionados en BF16 (9B y 4B), una version cuantizada W4A16 para servir con vLLM en una sola GPU y el adaptador de 4B. La recomendacion del autor es usar el checkpoint fusionado `Qwen3.5-9B-Signature` para maxima precision espacial; este adaptador es la opcion ligera para carga con `peft`, despliegue multi-LoRA o experimentacion sin duplicar los pesos del modelo base.

Es relevante ahora porque la extraccion de firmas en formularios, paginas notariales y comprobantes sigue siendo un cuello de botella en pipelines de KYC y back-office, y porque demuestra un patron util: un VLM grande con un adaptador pequeno y un esquema de salida rigido puede sustituir a pipelines OCR + heuristica + clasificador con mucha menos fontaneria. El repo ocupa 0,1 GB, coherente con un adaptador y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-language Qwen3.5 (image-text-to-text); rango 16, alpha 16 |
| Parametros totales | 9B en el modelo base Qwen3.5-9B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion; los ejemplos de servicio usan `--max-model-len 16384` |
| Tipos de cuantizacion | W4A16 disponible en el checkpoint hermano `Qwen3.5-9B-Signature-W4A16`; base cuantizado AutoRound-GPTQ en el ejemplo de servicio LoRA; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las tareas son de documento y los roles de ejemplo estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); checkpoints fusionados en BF16 y W4A16 en la familia |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo vision-language de la familia Qwen3.5 que procesa imagen y texto y genera texto. El autor no detalla en la model card la arquitectura interna del backbone (tipo de encoder visual, atencion, etc.), por lo que esos datos no estan disponibles. Lo que si se especifica es el metodo de ajuste: LoRA con rango 16 y alpha 16, entrenado con Unsloth, lo que implica que solo se actualiza un subconjunto pequeno de pesos y que el adaptador debe cargarse junto al modelo base `Qwen/Qwen3.5-9B`.

El entrenamiento usa el dataset `OpenTensorLab/signature-detection-sft`, construido para cubrir cuatro tareas complementarias: grounding positivo de un rol, rechazo de negativos dificiles (roles plausibles pero ausentes), descubrimiento abierto de todas las firmas de la pagina y VQA de documento sobre conteo e inventario de firmantes. No se indica el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles. La innovacion tecnica destacable no esta en el backbone sino en la capa de salida: todas las tareas comparten un unico esquema JSON validado con Pydantic, con coordenadas normalizadas a `[0, 1000]` respecto a la imagen en orientacion vertical, lo que hace la salida parseable y comparable entre consultas. El autor advierte que las imagenes deben pasar por transposicion EXIF y rotarse a 0 grados antes de la inferencia, porque todas las coordenadas de entrenamiento asumen pagina vertical.

## Capacidades

- Deteccion y localizacion de firmas: devuelve cajas `[xmin, ymin, xmax, ymax]` normalizadas a `[0, 1000]` para cada firma encontrada.
- Atribucion de rol del firmante: asocia cada firma a etiquetas como Director, Secretary, Applicant o Authorized Signatory.
- Rechazo de negativos dificiles: ante un rol plausible pero ausente responde `"is_present": false` y `"signatures": []`, reduciendo alucinaciones de presencia.
- Descubrimiento abierto: con la instruccion de identificar y localizar todas las firmas, recorre la pagina completa y extrae cada firma con su rol y caja.
- VQA de documento: responde preguntas de conteo de firmas e inventario de roles firmantes en el mismo esquema JSON.
- Salida estructurada validada con Pydantic: campos `answer`, `is_present`, `count` y `signatures`.
- Integracion con tooling de produccion: compatible con vLLM (incluido servicio multi-LoRA) y con el SDK de OpenAI mediante endpoints compatibles.
- Modo thinking desactivable: los ejemplos de servicio pasan `enable_thinking: false` en los kwargs de la plantilla de chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de firma en onboarding KYC: dado un formulario de alta, se consulta por el rol "Applicant" y el modelo devuelve si la firma existe y donde esta, lo que permite bloquear expedientes incompletos antes de revision manual.
- Auditoria de contratos multi-firmante: en paginas de escritura con varios intervinientes, el modo de descubrimiento abierto extrae todas las firmas con su rol y caja, alimentando un checklist automatico de firmas esperadas frente a firmas presentes.
- Tramitacion de paginas notariales y poderes: la consulta por "Authorized Signatory" con rechazo de negativos dificiles evita falsos positivos cuando el rol aparece en el texto pero no hay firma, un error tipico de pipelines OCR puros.
- Extraccion estructurada en back-office financiero: comprobantes y vouchers con firmas de autorizacion se procesan con el SDK de OpenAI y validacion Pydantic, de modo que la salida entra directamente en una base de datos sin parseo ad hoc.
- Control de calidad documental por lotes: servir el checkpoint W4A16 con vLLM y procesar lotes de PDFs rasterizados, usando `--enable-prefix-caching` para reutilizar prefijos comunes de prompt y reducir coste por pagina.
- Enrutado inteligente en gestion documental: el campo `count` y la lista de roles permiten clasificar paginas (firmadas, sin firmar, firmadas por rol incorrecto) y dirigirlas a colas de revision distintas.
- Despliegue multi-tenant con LoRA: cargar este adaptador junto al base cuantizado en vLLM con `--enable-lora` permite ofrecer el servicio de firmas como un adaptador mas dentro de una infraestructura compartida, sin levantar un modelo dedicado por cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Como referencia de orden de magnitud, el modelo base de 9B en BF16 requiere del orden de 18 GB solo para pesos, mas memoria para activaciones y cache KV; la variante W4A16 reduce sustancialmente ese requisito y esta pensada para servir en una sola GPU.
- GPU recomendadas: el autor orienta el checkpoint W4A16 a servicio de alta throughput en configuracion de una GPU con vLLM; no se indican modelos concretos de GPU. Para el adaptador sobre base BF16 hacen falta GPUs de datacenter tipo A100 o H100 por el tamano del backbone.
- GPU de consumo: no confirmado en la informacion; el adaptador en si ocupa 0,1 GB, pero el modelo base de 9B condiciona el requisito real de memoria.
- Opciones de despliegue: vLLM (checkpoint fusionado, cuantizado o adaptador LoRA con `--enable-lora`, `--max-lora-rank 16`, `--max-loras 1`), transformers, y endpoints compatibles con el SDK de OpenAI. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenTensorLab/Qwen3.5-9B-Signature-Adapter | 9B (base) + LoRA r=16 | no disponible | safetensors (LoRA) | apache-2.0 | Adaptador ligero; requiere el base Qwen3.5-9B |
| OpenTensorLab/Qwen3.5-9B-Signature | 9B | no disponible | BF16 fusionado | apache-2.0 | Mayor precision espacial segun el autor; recomendado |
| OpenTensorLab/Qwen3.5-9B-Signature-W4A16 | 9B | no disponible | W4A16 cuantizado | apache-2.0 | Alto throughput en una sola GPU con vLLM |
| OpenTensorLab/Qwen3.5-4B-Signature-Adapter | 4B (base) + LoRA r=16, alpha=32 | no disponible | safetensors (LoRA) | apache-2.0 | Menor latencia y VRAM; precision no comparada en la informacion |

No se dispone de datos de rendimiento comparativo entre estos checkpoints ni frente a alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: el adaptador esta entrenado para firmas y roles de firma en documentos; no debe esperarse buen comportamiento en otras tareas de VQA o grounding fuera de ese dominio.
- Orientacion de imagen critica: las coordenadas asumen pagina vertical; si la imagen no se transpone por EXIF y se rota a 0 grados, las cajas seran incorrectas.
- Riesgo de alucinacion: aunque el entrenamiento incluye rechazo de negativos dificiles, no hay benchmarks publicados que cuantifiquen la tasa de falsos positivos en produccion.
- Idiomas: no se declara lista de idiomas soportados; los roles de ejemplo estan en ingles, por lo que el comportamiento con roles en castellano no esta documentado.
- Contexto: la longitud de contexto del base no se especifica; los ejemplos de servicio limitan a 16384 tokens, lo que acota el numero de paginas o la resolucion practica por peticion.
- Dependencia del base: el adaptador no es autonomo; hay que cargar `Qwen/Qwen3.5-9B` y respetar su licencia ademas de la apache-2.0 del adaptador.
- Sesgos: no se documentan sesgos conocidos; al operar sobre documentos reales puede heredar sesgos del dataset de entrenamiento, cuya composicion no se detalla.
- Madurez: el repo tiene 0 descargas y 1 like en el momento de la consulta, sin benchmarks ni validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Checkpoint fusionado 9B recomendado: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Checkpoint 9B cuantizado W4A16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Checkpoint fusionado 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Coleccion de la familia: https://huggingface.co/collections/OpenTensorLab/signature-detection
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
