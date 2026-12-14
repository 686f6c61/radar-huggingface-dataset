# siddarthg44/anlp-a2-p1-moe_4e1a

## Resumen

`siddarthg44/anlp-a2-p1-moe_4e1a` es un modelo de traducción automática de tipo decoder-only con capas feed-forward de mezcla de expertos (MoE), desarrollado por el usuario siddarthg44 como parte 1 de la asignación 2 de la asignatura ANLP (Advanced Natural Language Processing). Su tarea concreta es traducir vietnamita y japonés al inglés, y se ha entrenado sobre el conjunto de datos `belumind/en-vi-ja-curated-500k-triplets`.

Se trata de un modelo de escala muy reducida: 512 dimensiones de modelo, 8 capas y 8 cabezas de atención, con una ventana de contexto de solo 256 tokens y un presupuesto de entrenamiento de 150 millones de tokens. La variante MoE `moe_4e1a` emplea 4 expertos con top-1 enrutamiento y sin expertos compartidos, con un `d_ff` de 2048.

Su relevancia es fundamentalmente académica y educativa: sirve como artefacto reproducible para estudiar el comportamiento de arquitecturas MoE en tareas de traducción con recursos limitados, incluyendo métricas de especialización de expertos. No está pensado para uso en producción ni cuenta con una licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas FFN de mezcla de expertos (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 4 expertos y top-1) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `best.pt`) |
| Idiomas soportados | inglés, vietnamita, japonés |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, que incluye pesos y configuración) |

Otros datos técnicos declarados: `d_model` = 512, 8 capas, 8 cabezas de atención, `d_ff` = 2048, 4 expertos, `top_k` = 1, 0 expertos compartidos, tokenizador BPE a nivel de byte con 16.000 merges entrenado conjuntamente en en+vi+ja.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only en el que las capas feed-forward se sustituyen por un bloque MoE con 4 expertos y enrutamiento top-1, sin expertos compartidos (`n_shared: 0`) y con `match: total`. La dimensión del modelo es 512, con 8 capas y 8 cabezas de atención, y una dimensión feed-forward de 2048 por experto. El tokenizador es un BPE a nivel de byte con 16.000 merges, entrenado conjuntamente sobre los tres idiomas.

El entrenamiento se realizó sobre el dataset `belumind/en-vi-ja-curated-500k-triplets`, con un presupuesto de 150 millones de tokens y una ventana de contexto de 256 tokens. La tarea es traducción vi→en y ja→en. El repositorio incluye un fichero `eval.json` con perplejidad de test, BLEU y métricas de especialización de expertos, lo que sugiere que el trabajo evalúa explícitamente cómo se distribuye la carga entre expertos. No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Traducción de vietnamita a inglés y de japonés a inglés.
- Generación de texto autoregresiva con arquitectura decoder-only.
- Procesamiento multilingüe limitado a en, vi y ja mediante tokenizador BPE compartido.
- Enrutamiento MoE top-1 sobre 4 expertos, con posible especialización por idioma o dominio (se evalúa en `eval.json`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think), visión ni audio.

## Casos de uso

- Investigación académica sobre MoE: el modelo permite reproducir experimentos sobre enrutamiento de expertos y especialización con un coste computacional muy bajo, gracias a sus 8 capas y 512 dimensiones.
- Prototipado de pipelines de traducción vi→en y ja→en en entornos docentes, donde el tamaño reducido (repo de 0,4 GB) permite cargar el modelo en CPU.
- Estudio comparativo de variantes FFN: al estar etiquetado como `moe_4e1a`, puede compararse con otras variantes del mismo assignment bajo idéntico dataset y presupuesto de tokens.
- Análisis de tokenizadores multilingües: el BPE conjunto en+vi+ja con 16.000 merges permite estudiar la eficiencia de compresión por idioma en un vocabulario pequeño.
- Generación de traducciones de frases cortas: con 256 tokens de contexto, es adecuado para oraciones o párrafos breves, no para documentos largos.
- Reproducción de métricas: el fichero `eval.json` facilita verificar BLEU y perplejidad en un entorno controlado sin infraestructura GPU dedicada.
- Docencia y demostraciones: sirve para ilustrar el funcionamiento interno de un MoE con top-1 sin necesidad de clústeres de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un fichero `eval.json` con perplejidad de test, BLEU y métricas de especialización de expertos, pero sus valores numéricos no se han proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero el repositorio completo ocupa 0,4 GB, por lo que la inferencia en FP32 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; dada la escala (8 capas, 512 dimensiones), cualquier GPU con 4 GB o más es suficiente, e incluso CPU es viable.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga mediante PyTorch con `torch.load("best.pt")` y `src/model.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` no es directamente compatible con esos runners sin conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siddarthg44/anlp-a2-p1-moe_4e1a | no disponible (d_model 512, 8 capas, MoE 4 expertos) | 256 | en, vi, ja | no disponible | Hugging Face (0 descargas) |
| Helsinki-NLP/opus-mt-vi-en | no disponible | 512 aprox. | vi, en | CC-BY 4.0 (habitual en OPUS-MT) | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-ja-en | no disponible | 512 aprox. | ja, en | CC-BY 4.0 (habitual en OPUS-MT) | Hugging Face, ampliamente usado |

La comparación con modelos OPUS-MT es la más natural por tarea (traducción vi→en y ja→en), aunque los datos exactos de parámetros y contexto de esos modelos no se han verificado en la información disponible y deben contrastarse en sus respectivas model cards. Frente a ellos, este modelo destaca por su arquitectura MoE didáctica y su ventana de contexto mucho más corta (256 tokens frente a los 512 habituales en OPUS-MT).

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: no admite documentos largos ni conversaciones multi-turno extensas.
- Modelo de escala muy reducida (512 dimensiones, 8 capas): la calidad de traducción será previsiblemente inferior a la de modelos especializados de mayor tamaño.
- Licencia no declarada: no hay autorización explícita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados, dado el limitado presupuesto de entrenamiento (150 millones de tokens).
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos ni de robustez.
- Formato de pesos `.pt` con `weights_only=False`: la carga requiere confiar en el fichero, lo que implica un riesgo de seguridad si no se verifica la procedencia.
- Solo traduce hacia inglés desde vi y ja; no se documenta traducción inversa ni entre vi y ja.
- No hay soporte documentado para tool calling, agentes ni cuantización, lo que limita su integración en pipelines modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddarthg44/anlp-a2-p1-moe_4e1a
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
