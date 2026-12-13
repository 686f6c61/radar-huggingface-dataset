# siddarthg44/anlp-a2-p1-moe_shared

## Resumen

`siddarthg44/anlp-a2-p1-moe_shared` es un modelo de traduccion automatica de tipo decoder-only con capas feed-forward de tipo mixture-of-experts, desarrollado por el usuario de Hugging Face siddarthg44 en el contexto de la asignacion 2 de un curso de ANLP (Advanced Natural Language Processing). El modelo traduce vietnamita e ingles a ingles, segun la model card, aunque los idiomas declarados en los metadatos son en, vi y ja.

Se trata de un experimento academico de escala reducida: 512 dimensiones de modelo, 8 capas, 8 cabezas de atencion y una ventana de contexto de solo 256 tokens. La innovacion principal es el uso de una variante `moe_shared` en las capas FFN, con 3 expertos enrutados, top-k igual a 1 y 1 experto compartido, sobre un presupuesto de entrenamiento de 150 millones de tokens.

Su relevancia es limitada fuera del ambito docente: no hay resultados de benchmarks publicados en la informacion disponible, la licencia no esta declarada y no cuenta con descargas ni interacciones. Resulta util como referencia para estudiar el diseno de arquitecturas MoE con expertos compartidos en tareas de traduccion de bajo recursos, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas FFN mixture-of-experts (variante `moe_shared`) |
| Parametros totales | no disponible (repo de 0,4 GB; el recuento exacto no figura en la model card) |
| Parametros activos | no disponible (top_k = 1 sobre 3 expertos enrutados + 1 compartido) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | en, vi, ja (traduccion vi→en y ja→en segun la model card) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt` con pesos y configuracion), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con d_model de 512, 8 capas y 8 cabezas de atencion. Las capas feed-forward sustituyen el FFN denso por una configuracion MoE con `d_ff` de 2048, 3 expertos enrutados, `top_k` igual a 1 y 1 experto compartido, con criterio de reparto `match: total`. Esta variante `moe_shared` implica que cada token pasa por un experto enrutado mas un experto siempre activo, lo que reduce el coste computacional por token frente a un FFN denso equivalente y favorece el aprendizaje de representaciones comunes entre idiomas.

El entrenamiento se realizo sobre el dataset `belumind/en-vi-ja-curated-500k-triplets`, con un presupuesto de 150 millones de tokens. El tokenizer es un BPE a nivel de byte con 16.000 merges, entrenado conjuntamente sobre ingles, vietnamita y japones. No se especifica en la informacion disponible si hubo fases de RLHF o DPO, ni la composicion exacta del dataset mas alla de su nombre. El repositorio incluye un fichero `eval.json` con perplejidad de test, BLEU y metricas de especializacion de expertos, aunque sus valores no se reproducen en la model card.

## Capacidades

- Traduccion de vietnamita a ingles y de japones a ingles, segun la descripcion de la model card.
- Generacion de texto autoregresiva con arquitectura decoder-only.
- Enrutamiento condicional por token mediante mezcla de expertos con experto compartido.
- Tokenizacion multilingue conjunta para en, vi y ja con vocabulario de 16.000 merges.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Contexto muy corto (256 tokens), lo que limita el procesamiento de documentos largos.

## Casos de uso

- Traduccion de frases cortas vi→en en entornos de investigacion: adecuado para experimentos controlados sobre arquitecturas MoE gracias a su tamano reducido y a la inclusion de metricas de evaluacion en `eval.json`.
- Estudio comparativo de variantes FFN: sirve como linea base `moe_shared` frente a variantes densas o MoE estandar en trabajos academicos sobre enrutamiento de expertos.
- Prototipado de pipelines de traduccion de bajo coste: al caber en CPU o en GPUs de gama baja, permite validar flujos de preprocesado y evaluacion BLEU sin infraestructura dedicada.
- Analisis de especializacion de expertos: las metricas de expert-specialisation incluidas permiten investigar si los expertos se reparten por idioma o por fenomeno linguistico.
- Traduccion de titulares o mensajes breves ja→en en demos docentes: el limite de 256 tokens es suficiente para entradas de una o dos frases.
- Reproduccion de experimentos de asignatura: el codigo de carga (`src/model.py`, `build_model`, `TransformerConfig.from_dict`) facilita replicar el entrenamiento y comparar hiperparametros.
- Generacion de datos sinteticos de traduccion para aumento de corpus: puede emplearse en cascada con filtros de calidad para producir pares adicionales en dominios acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `eval.json` con perplejidad de test, BLEU y metricas de especializacion de expertos, pero no incluye sus valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,4 GB, por lo que los pesos en fp32 caben holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para entrenamiento, una RTX 4090 o A100 acelera la convergencia, aunque el modelo es pequeno.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo PyTorch personalizado con `best.pt` y `src/model.py`, no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama; requiere cargar el estado con `torch.load` y construir el modelo con `build_model`.
- Latencia y throughput estimados: no disponibles; con 8 capas y d_model 512 se espera una latencia baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| siddarthg44/anlp-a2-p1-moe_shared | no disponible | 256 | no disponible | Hugging Face, 0 descargas | MoE academico en→vi/ja, solo pesos PyTorch |
| Helsinki-NLP/opus-mt-vi-en | ~77M | 512 | CC-BY-4.0 | Hugging Face, ampliamente usado | Transformer encoder-decoder clasico, compatible con pipelines estandar |
| Helsinki-NLP/opus-mt-ja-en | ~77M | 512 | CC-BY-4.0 | Hugging Face, ampliamente usado | Alternativa consolidada para ja→en con soporte en transformers |
| facebook/nllb-200-distilled-600M | ~600M | 1024 | CC-BY-NC-4.0 | Hugging Face | Multilingue de 200 idiomas, no comercial |

La comparacion con modelos de traduccion consolidados es desfavorable en madurez, soporte de ecosistema y licencia: las alternativas de Helsinki-NLP se integran directamente en `transformers` y tienen licencia clara, mientras que este modelo requiere codigo propio y no declara licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Modelo academico sin validacion externa: cero descargas y cero likes en Hugging Face, sin resultados de benchmarks publicos.
- Contexto de solo 256 tokens: inadecuado para documentos, parrafos largos o conversaciones multi-turno.
- Entrenado con un presupuesto de 150 millones de tokens, muy inferior al de modelos de traduccion consolidados, lo que probablemente limita la calidad y la cobertura de dominios.
- Riesgo elevado de alucinacion y de traducciones incorrectas en textos fuera del dominio del dataset `belumind/en-vi-ja-curated-500k-triplets`.
- Sesgos desconocidos: no se documenta la composicion del corpus ni procesos de filtrado, por lo que pueden persistir sesgos de genero, culturales o de registro.
- Idiomas limitados a en, vi y ja; no se garantiza un comportamiento correcto en otros idiomas pese al tokenizer multilingue.
- Formato de pesos no estandar: la carga requiere `weights_only=False` en `torch.load`, lo que implica riesgos de seguridad si el fichero no proviene de una fuente de confianza.
- Sin soporte en herramientas de servido estandar (vLLM, TGI, llama.cpp), lo que complica el escalado y la integracion en produccion.
- No se documentan procesos de RLHF o DPO, por lo que la alineacion con preferencias humanas no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddarthg44/anlp-a2-p1-moe_shared
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
