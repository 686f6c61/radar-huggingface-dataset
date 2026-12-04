# onocloud/onoai-obsidian-3.0-pro

## Resumen

Onoai Obsidian 3.0 Pro es un modelo multimodal de tipo image-text-to-text desarrollado por onocloud, construido sobre una arquitectura Qwen4 MoE (mezcla de expertos) y distribuido a traves de Hugging Face con acceso restringido. El modelo cuenta con 35.484.178.288 parametros totales segun los pesos en safetensors, lo que lo situa en la franja de los 35B, y esta orientado a cargas de trabajo agenticas y multimodales con soporte nativo de arabe e ingles. Su publicacion es reciente (diciembre de 2026) y, dado que no acumula descargas ni interacciones en el momento de la consulta, se trata de un lanzamiento inicial de un proveedor poco conocido.

La propuesta del modelo gira en torno a la "soberania" del dato y el despliegue controlado, como sugiere su licencia propietaria onocloud-sovereign-license y la presencia de acceso gated. Incorpora etiquetas que apuntan a capacidades de agentes (agentic), generacion de codigo orientada a flujos (flowcode), integracion con estandares regionales (zatca, vinculado a la autoridad fiscal de Arabia Saudi) y un componente multimodal de imagen y texto. Esto lo posiciona para casos de uso empresariales en la region del Golfo mas que para el mercado generalista.

No obstante, la informacion publica disponible es muy limitada: no hay model card detallada, no se han publicado resultados de benchmarks y la mayor parte de las especificaciones tecnicas (longitud de contexto, datos de entrenamiento, metodos de alineacion) no estan confirmadas. Esta ficha refleja exclusivamente lo que puede verificarse a partir de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 35.484.178.288 (aprox. 35,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (bitsandbytes); otros no disponibles |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | onocloud-sovereign-license (propietaria, "other") |
| Formato de pesos | safetensors; tamano del repo 61,5 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura de mezcla de expertos (MoE) segun la etiqueta `qwen4_moe`, lo que sugiere una base derivada o inspirada en la familia Qwen4 con enrutamiento disperso de expertos. Al ser un modelo image-text-to-text, incorpora un codificador visual acoplado a un decodificador de lenguaje, aunque no se detalla la naturaleza del conector multimodal ni el numero de parametros activos por token. El repositorio incluye pesos en safetensors con soporte declarado para cuantizacion 4-bit mediante bitsandbytes, lo que facilita su despliegue en hardware con VRAM limitada.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o alineacion por preferencias. Tampoco hay datos sobre innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o estrategias de enrutamiento. Las etiquetas `onospark`, `zatca` y `flowcode` sugieren modulos o capacidades especializadas (posiblemente integracion con servicios fiscales saudies y generacion de codigo por flujos), pero su funcionamiento no esta documentado publicamente.

## Capacidades

- Generacion de texto conversacional multi-turno en arabe e ingles.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), con capacidad de responder preguntas sobre contenido visual.
- Razonamiento agentico y multi-paso, segun la etiqueta `agentic`.
- Generacion de codigo orientada a flujos de trabajo (`flowcode`).
- Posible soporte de tool calling / function calling, inferido de la orientacion agentica, aunque no confirmado en documentacion.
- Capacidades multimodales combinadas con razonamiento, adecuadas para tareas de extraccion de informacion desde documentos e imagenes.
- Soporte bilingue arabe-ingles, relevante para mercados regionales.
- No se confirma soporte de audio, thinking mode explicito ni vision avanzada mas alla del pipeline declarado.

## Casos de uso

- Atencion al cliente bilingue en la region del Golfo: el modelo puede gestionar conversaciones multi-turno en arabe e ingles, lo que encaja con empresas que operan en Arabia Saudi y necesitan soporte en ambos idiomas sin cambiar de modelo.
- Procesamiento de documentos fiscales y facturas: la etiqueta `zatca` sugiere integracion con el estandar de facturacion electronica saudí, permitiendo extraer y validar datos desde imagenes de facturas combinando vision y texto.
- Extraccion de informacion de imagenes en flujos administrativos: digitalizacion de formularios, recibos o documentos escaneados con salida estructurada en arabe o ingles.
- Asistentes agenticos para automatizacion de tareas: la orientacion `agentic` permite encadenar pasos, consultar herramientas y ejecutar flujos multi-paso en entornos empresariales controlados.
- Generacion de codigo en pipelines internos: con `flowcode`, podria emplearse para generar o completar codigo dentro de flujos de desarrollo, aunque requiere validacion por la falta de benchmarks publicos.
- Despliegue soberano on-premise: la licencia propietaria y el acceso gated apuntan a organizaciones que necesitan mantener los datos dentro de su infraestructura, con cuantizacion 4-bit para reducir requisitos de VRAM.
- Moderacion y clasificacion de contenido multimodal: analisis de imagenes y texto combinados para detectar contenido no deseado en plataformas regionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 71 GB solo para pesos, lo que exige multiples GPU o una GPU de gran memoria (A100 80GB, H100 80GB) para caber con margen.
- VRAM estimada en cuantizacion 4-bit (bitsandbytes): en torno a 18-22 GB para pesos, mas overhead de activaciones y cache KV, lo que puede requerir 24-48 GB segun contexto.
- GPU recomendadas: H100 80GB o A100 80GB para precision completa; RTX 4090 (24 GB) o L40S (48 GB) para cuantizacion 4-bit con contexto moderado.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) unicamente con cuantizacion agresiva y ventanas de contexto reducidas; no se garantiza por falta de especificaciones de contexto.
- Opciones de despliegue: al ser safetensors, es compatible con vLLM, TGI y transformers; llama.cpp/Ollama requeririan conversion a GGUF no confirmada. El soporte de bitsandbytes esta declarado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Onoai Obsidian 3.0 Pro | ~35,5B (MoE) | no disponible | onocloud-sovereign-license | Gated | Multimodal, bilingue ar/en |
| Qwen2.5-VL (referencia de categoria) | 32B / 72B | hasta 128K en variantes | Apache 2.0 (segun variante) | Abierto | Multimodal, comunidad amplia |
| Llama 3.2 Vision | 11B / 90B | 128K | Llama Community License | Gated | Multimodal, sin arabe nativo destacado |
| Mixtral 8x7B | 46,7B (12,9B activos) | 32K | Apache 2.0 | Abierto | MoE solo texto |

La comparativa es orientativa: Onoai Obsidian 3.0 Pro no publica contexto ni benchmarks, por lo que la comparacion se limita a parametros y licencia. Su principal diferenciador es el soporte nativo de arabe y la orientacion a cumplimiento regional (zatca), ausente en las alternativas abiertas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y model card detallada: no es posible evaluar su calidad frente a alternativas establecidas.
- Licencia propietaria onocloud-sovereign-license: las condiciones de uso comercial, redistribucion y modificacion no estan clarificadas en la informacion disponible; es imprescindible revisar el texto completo antes de produccion.
- Acceso restringido (gated): requiere aprobacion del proveedor, lo que puede limitar la reproducibilidad y el despliegue autonomo.
- Cobertura linguistica limitada a arabe e ingles; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de documentacion sobre alineacion y evaluacion.
- Sesgos desconocidos: sin informacion sobre composicion del dataset ni procesos de mitigacion.
- Longitud de contexto no especificada, lo que impide planificar cargas con documentos largos.
- Proveedor con nula traccion en el momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de validacion comunitaria y soporte incierto a largo plazo.
- La cuantizacion 4-bit declarada puede degradar el rendimiento multimodal y de razonamiento; requiere evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-obsidian-3.0-pro
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
