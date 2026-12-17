# Vishva007/Qwen3.5-4B-Signature-Adapter

## Resumen

Qwen3.5-4B-Signature-Adapter es un adaptador LoRA (r=16, alpha=32) publicado por el usuario Vishva007 sobre el modelo base Qwen/Qwen3.5-4B, un modelo vision-language de la familia Qwen3.5. El adaptador especializa el modelo base en deteccion de firmas y grounding visual sobre documentos: verifica si un rol concreto (Director, Secretary, Applicant, Authorized Signatory) ha firmado una pagina, devuelve coordenadas de bounding box normalizadas en el rango [0, 1000] y rechaza falsos positivos ante roles plausibles pero ausentes.

El modelo resuelve un problema muy concreto de document AI: extraer de forma determinista y validable mediante Pydantic la presencia, el numero y la localizacion de firmas en formularios, nominas, pagarés y contratos, devolviendo siempre un JSON con los campos answer, is_present, count y signatures. Se entrena con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que cubre cuatro tareas complementarias (positive grounding, hard-negative grounding, open discovery y pure VQA) con un unico esquema de salida estructurado, lo que facilita integrarlo en pipelines de extraccion documental sin post-procesado fragil. El autor recomienda para maxima precision el checkpoint hermano Qwen3.5-9B-Signature, mientras que este adaptador de 4B esta pensado para entornos con VRAM limitada o baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen/Qwen3.5-4B) con adaptador LoRA r=16, alpha=32 |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA es de rango 16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue con vLLM usa --max-model-len 16384 |
| Tipos de cuantizacion | No disponible para este adaptador; el autor publica versiones W4A16 para los checkpoints 9B |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre transformers); tamano del repo 0.1 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-4B, un modelo multimodal image-text-to-text de la familia Qwen3.5 con capacidad de recibir imagenes y texto y generar respuestas conversacionales. El adaptador LoRA tiene rango 16 y alpha 32, lo que permite cargarlo dinamicamente sobre el modelo base o servirlo junto a otros adaptadores mediante vLLM con --enable-lora y --max-lora-rank 16.

El entrenamiento se realizo con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft, que cubre cuatro tareas de comprension documental: positive grounding (verificar y localizar la firma de un rol concreto), hard-negative grounding (devolver is_present=false cuando el rol consultado no aparece), open discovery (enumerar todas las firmas de la pagina con su rol y bounding box) y pure VQA (responder preguntas de conteo e inventario de firmantes). El modelo produce salidas estrictamente conformes a un esquema Pydantic con los campos answer, is_present, count y signatures, donde cada firma incluye role y bbox_2d como lista de cuatro enteros normalizados a [0, 1000] respecto al ancho y alto de la imagen en orientacion vertical. La model card advierte que las imagenes deben estar EXIF-transpuestas y rotadas a 0 grados antes de la inferencia, ya que las coordenadas de entrenamiento estan normalizadas sobre paginas en orientacion vertical.

## Capacidades

- Deteccion y grounding visual de firmas en documentos: devuelve bounding boxes en coordenadas [xmin, ymin, xmax, ymax] normalizadas a [0, 1000].
- Verificacion de presencia por rol: comprueba si un rol concreto (Director, Secretary, Applicant, Authorized Signatory) ha firmado la pagina.
- Rechazo de falsos positivos (hard-negative rejection): devuelve is_present=false y signatures=[] cuando el rol consultado no aparece, aunque sea plausible.
- Descubrimiento abierto: escanea la pagina completa e identifica todas las firmas con su rol asociado y su bounding box.
- VQA documental: responde preguntas de conteo de firmas e inventario de firmantes.
- Salida estructurada determinista: todas las respuestas siguen un esquema Pydantic con campos answer, is_present, count y signatures.
- Capacidad conversacional y multimodal heredada del modelo base Qwen3.5-4B (image-text-to-text).
- Soporte de despliegue con vLLM, incluyendo carga de LoRA mediante --enable-lora y --lora-modules.
- Modo thinking desactivable a traves del chat template del modelo base (enable_thinking=false en el ejemplo de vLLM).
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Verificacion de contratos y poderes notariales: el modelo comprueba si el rol de "Director" o "Authorized Signatory" ha firmado una pagina concreta y devuelve la bounding box, lo que permite a un sistema de gestion documental marcar el documento como completo o incompleto de forma automatica.
- Extraccion de firmas en nominas y formularios de RRHH: con open discovery se enumeran todas las firmas de la pagina junto con su rol, facilitando el archivado estructurado y la auditoria de firmas requeridas por normativa interna.
- Control de pagarés y cheques en banca: el adaptador localiza la firma del emisor y del receptor con coordenadas normalizadas, utiles para recortar regiones y aplicar verificacion forense posterior sin intervencion manual.
- Deteccion de documentos sin firma en flujos de aprobacion: gracias al hard-negative grounding, el modelo devuelve is_present=false cuando falta el rol esperado, evitando falsos positivos que bloquearian o aprobarian erroneamente un expediente.
- Integracion en pipelines de CI/CD de extraccion documental: la salida Pydantic validable permite consumir las respuestas como objetos tipados en Python y encadenar validaciones automaticas sin parseo fragil de texto libre.
- Servicio multi-cliente con vLLM y LoRA dinamico: al ser un adaptador de rango 16, puede servirse junto a otros adaptadores sobre el modelo base Qwen3.5-4B en una sola GPU, reduciendo coste frente a desplegar modelos dedicados por tarea.
- Asistente de revision documental en back-office: combinado con el modelo base, el adaptador responde preguntas en lenguaje natural sobre cuantas firmas hay en la pagina y que roles aparecen, agilizando la revision humana de expedientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de 4B en BF16 requiere aproximadamente 8-10 GB de VRAM para pesos, mas overhead de activaciones y vision encoder; el adaptador LoRA anade una cantidad marginal (repo de 0.1 GB).
- GPU recomendadas: no especificadas en la model card. Por tamano del modelo base, cabria esperar ejecucion comoda en GPUs de 16-24 GB (RTX 4090, A10, L4) y en A100/H100 para mayor throughput.
- Cabe en consumer GPU: si, previsiblemente en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion del modelo base; no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM es la opcion documentada por el autor, tanto para checkpoints fusionados como para cargar el adaptador con --enable-lora y --lora-modules. La model card no menciona llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Vishva007/Qwen3.5-4B-Signature-Adapter | 4B (Qwen3.5-4B) | No disponible (ejemplo vLLM con 16384) | LoRA safetensors (r=16, alpha=32) | Apache 2.0 | Adaptador ligero para entornos con VRAM limitada |
| OpenTensorLab/Qwen3.5-4B-Signature | 4B (Qwen3.5-4B) | No disponible | BF16 fusionado | Apache 2.0 | Checkpoint fusionado equivalente, sin necesidad de cargar LoRA |
| OpenTensorLab/Qwen3.5-9B-Signature | 9B (Qwen3.5-9B) | No disponible | BF16 fusionado | Apache 2.0 | Recomendado por el autor por mayor precision espacial y rechazo de negativos |
| OpenTensorLab/Qwen3.5-9B-Signature-W4A16 | 9B (Qwen3.5-9B) | No disponible | W4A16 cuantizado | Apache 2.0 | Version cuantizada para servir en una sola GPU con vLLM |

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles (idioma declarado: en); no hay evidencia de soporte multilingue para consultas o documentos en castellano.
- La model card advierte que las imagenes deben estar EXIF-transpuestas y rotadas a 0 grados; imagenes rotadas o no normalizadas pueden producir bounding boxes incorrectas porque las coordenadas de entrenamiento estan normalizadas sobre paginas en orientacion vertical.
- El autor recomienda el checkpoint 9B para maxima precision espacial y rechazo de negativos, lo que sugiere que la variante 4B puede tener menor exactitud en formularios complejos con multiples firmantes.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa publica de precision, recall o tasa de falsos positivos.
- El modelo esta especializado en firmas y grounding documental; su uso fuera de ese dominio no esta validado y puede degradar respecto al modelo base Qwen3.5-4B.
- Riesgo de alucinacion en bounding boxes y roles cuando la imagen es de baja calidad, esta parcialmente ocluida o contiene firmas manuscritas ambiguas; el mecanismo de hard-negative mitiga pero no elimina este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y del dataset OpenTensorLab/signature-detection-sft antes de desplegar en produccion.
- El adaptador requiere cargar el modelo base Qwen3.5-4B por separado; no es un artefacto autonomo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo muy reciente y sin validacion comunitaria extensa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Vishva007/Qwen3.5-4B-Signature-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Coleccion de la familia: https://huggingface.co/collections/OpenTensorLab/signature-detection
- Checkpoint 9B recomendado: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Checkpoint 9B W4A16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Checkpoint 4B fusionado: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador 4B (OpenTensorLab): https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
