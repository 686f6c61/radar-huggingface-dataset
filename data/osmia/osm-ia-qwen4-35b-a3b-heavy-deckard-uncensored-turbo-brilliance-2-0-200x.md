# OSMIA/OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un ajuste fino (finetune) del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario OSMIA en Hugging Face. El modelo se presenta como una variante "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas o atenuadas mediante tecnicas de abliteration, y sobre ella se ha aplicado el sistema denominado Turbo Brilliance 2.0 en su edicion 200x con modos AGI.

El modelo declara 56.823.261.843 parametros totales en los metadatos del Hub, aunque la nomenclatura del ID (35B-A3B) sugiere una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El repositorio ocupa 113,7 GB e incluye pesos en bfloat16 junto con un componente "ngram" de 41 GB en BF16. La model card afirma una longitud de contexto maxima de 1 millon de tokens y un pipeline image-text-to-text, lo que implica soporte multimodal de entrada.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo derivado de un modelo base no verificado en la informacion disponible, con cero descargas y cero likes en el momento de la consulta, y con una model card que mezcla afirmaciones tecnicas con terminologia promocional ("AGI constructs", "200x instruction modes"). Se documenta tal cual, marcando explicitamente que muchos datos no son verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tag `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (el ID sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 1.000.000 tokens (segun model card) |
| Tipos de cuantizacion | bfloat16 en el repo; la model card menciona Q4_K_M, Q6, Q8, IQ4_XS como quants compatibles via terceros |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) + componente ngram BF16 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 113,7 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer de tipo Mixture of Experts (tag `qwen4_moe`), heredada del modelo base Qwen/Qwen4-35B-A3B. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la estrategia de enrutamiento, la dimension de las cabezas de atencion ni el tipo de atencion empleada. La model card menciona que el modelo es multimodal (pipeline image-text-to-text) y que soporta cuatro modos de razonamiento de Qwen 4: instruct (sin tokens de razonamiento), low, high y xhigh.

El entrenamiento se describe como un "light tune" realizado con Unsloth sobre cinco datasets propios denominados Heavy Deckard, de creacion manual. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se presenta como "abliterated", lo que implica la modificacion de direcciones de activacion para suprimir el comportamiento de rechazo, pero no se documenta la metodologia exacta ni el grado de intervencion. Sobre esta base se aplica el sistema Turbo Brilliance 2.0, que la model card describe como un conjunto de instrucciones y modos (54 modos instruct, 54 low, 54 high, 54 xhigh, mas 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs) que se activan mediante etiquetas en el prompt. Esta descripcion no viene acompanada de evaluacion cuantitativa.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte declarado de ventanas de contexto de hasta 1 millon de tokens.
- Razonamiento configurable en cuatro modos: instruct (sin tokens de razonamiento), low, high y xhigh, activables mediante etiquetas en el prompt o a nivel de API.
- Entrada multimodal image-text-to-text (segun el pipeline declarado en el Hub).
- Tool calling y function calling, con recomendaciones de temperatura 0,6-0,7 y cuantizaciones minimas Q6/Q8.
- Soporte de agentes y razonamiento multi-paso mediante los denominados Agent AI Construct y AGI Constructs.
- Capacidades multilingues en 16 idiomas, incluidos espanol, aleman, frances, japones, coreano, chino, arabe, hindi, tailandes y vietnamita.
- Modo "uncensored": supresion del comportamiento de rechazo mediante abliteration.
- Escritura creativa, narrativa, ficcion y roleplaying, segun los tags de la model card.
- Sistema de ayuda interactivo activado escribiendo "help" en un chat nuevo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de hasta 1 millon de tokens, lo que permite mantener el historial completo de una sesion sin truncamiento. La advertencia es que la ventana efectiva real no esta verificada.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas externas. La model card recomienda cuantizaciones Q6 o Q8 para tool calling, lo que incrementa los requisitos de VRAM.
- Analisis de documentos extensos con entrada de imagen: al declarar pipeline image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con texto largo, util para extraccion de informacion de informes tecnicos.
- Asistentes de investigacion con razonamiento profundo: los modos high y xhigh permiten activar cadenas de razonamiento extendidas para tareas de sintesis, comparacion o resolucion de problemas matematicos, a costa de mayor latencia.
- Generacion creativa y narrativa: los tags de creative writing, story, fiction y roleplaying indican un ajuste orientado a produccion literaria, con modos de constructos que modifican el estilo de salida.
- Prototipado de agentes autonomos: los Agent AI Construct y AGI Constructs permiten configurar agentes con instrucciones de sistema extensas (la model card menciona 6.000-8.000 tokens de instrucciones por constructo), adecuado para pruebas de concepto de orquestacion multi-paso.
- Traduccion y localizacion multilingue: con 16 idiomas declarados, puede emplearse en pipelines de traduccion para mercados europeos y asiaticos, aunque no hay evaluacion de calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares, y la busqueda web realizada no aporta datos de evaluacion. La unica cifra de rendimiento mencionada es "over 200 t/s (Q4KM)" en la propia model card, sin condiciones de hardware especificadas y sin verificacion independiente.

## Requisitos de hardware

- VRAM estimada: la model card indica 23,3 GB de VRAM para Q4_K_M con contexto de 100K, cargando el componente ngram (14 GB) en SSD o RAM. Para bfloat16 completo el repo ocupa 113,7 GB, lo que requiere al menos 120-140 GB de VRAM para carga completa.
- GPU recomendadas: para bfloat16 completo, configuraciones multi-GPU como 2x A100 80GB o 2x H100 80GB. Para Q4_K_M, una RTX 4090 (24 GB) queda al limite con 100K de contexto; una RTX 3090/4090 con 24 GB es el minimo practico para Q4.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores, con 24 GB de VRAM y descarga del componente ngram a RAM/SSD.
- Opciones de despliegue: la model card menciona LM Studio, Unsloth y Ollama. Los tags incluyen `transformers` y `endpoints_compatible`, por lo que tambien es compatible con vLLM y TGI si se dispone de hardware suficiente.
- Latencia y throughput: la model card afirma mas de 200 tokens por segundo en Q4_K_M, sin especificar GPU. No hay datos verificados de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 56,8B totales (MoE) | 1M tokens (declarado) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B totales (MoE) | no disponible | no disponible | Hugging Face (referenciado como base) |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No se dispone de datos de rendimiento comparativo ni de evaluaciones independientes para ninguno de ellos. El modelo base Qwen/Qwen4-35B-A3B aparece referenciado pero no se han proporcionado sus especificaciones completas.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": la supresion de mecanismos de rechazo implica que puede generar contenido inapropiado, danino o ilegal sin filtros, lo que traslada toda la responsabilidad de moderacion al desarrollador que lo despliegue.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual. Los modos de razonamiento extendido (high, xhigh) pueden aumentar la latencia y no necesariamente reducir las alucinaciones.
- La ventana de contexto de 1 millon de tokens es una afirmacion de la model card sin verificacion independiente; el rendimiento en contextos muy largos no esta documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-18), lo que indica ausencia de validacion por parte de la comunidad.
- La model card mezcla terminologia tecnica con afirmaciones no verificables ("AGI constructs", "200x instruction modes", "unlock more of the model's root/core power"), lo que dificulta distinguir capacidades reales de marketing.
- El componente ngram de 41 GB en BF16 anade complejidad de despliegue y requiere gestion de memoria adicional (RAM o SSD).
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que no se detalla en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- El pipeline declarado es image-text-to-text, pero no se documenta la arquitectura de vision ni la resolucion de imagen soportada.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia Turbo Brilliance V2.0 200x NEO GGUF: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Referencia Turbo Brilliance 50x AGI NEO GGUF: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Coleccion Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Perfil del autor referenciado en la model card: https://huggingface.co/DavidAU
