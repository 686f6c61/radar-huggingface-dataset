# Velsid/ru-moe-507m-a110m

## Resumen
`Velsid/ru-moe-507m-a110m` es un modelo de lenguaje en ruso de arquitectura Mixture of Experts (MoE) entrenado desde cero por el autor Velsid (repositorio `vel5id/ru-moe-vs-dense`). Forma parte de una comparativa controlada entre un transformer denso (110M) y dos configuraciones MoE (24 y 64 expertos) con el mismo cómputo activo por token, mismo tokenizador, mismo corpus y mismo presupuesto de tokens. Con 507M parámetros totales y 110,7M activos por token, el modelo mantiene un coste de inferencia comparable al de un dense de 110M pero con mayor capacidad de almacenamiento de conocimiento.

Se distribuye en dos variantes: `base/` (pretrained sin ajuste instructivo) y `chat/` (tras SFT v3 y DPO). El contexto es corto (1024 tokens), el tokenizador es un BPE propio de 32k con tokens de chat, y los datos de preentrenamiento suman 3,00B tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl). Es relevante ahora por ser un experimento reproducible y abierto que cuantifica la ganancia de MoE frente a dense a igualdad de cómputo en un idioma con menos recursos, y por publicar recetas de entrenamiento completas (SFT, DPO, filtrado de corrupción) y evaluaciones factuales con verificación manual.

La licencia es Apache-2.0, el repo ocupa 2,1 GB (embedding en fp32, lineales en bf16) y el modelo se carga mediante un módulo PyTorch propio, no mediante `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE: 12 capas, d=768, 12 cabezas, RoPE, QK-norm, activación ReLU², embeddings atados; 64 expertos con top-8 y dimensión oculta por experto de 384 (8 × 384 = 3072) |
| Parámetros totales | 507.053.569 |
| Parámetros activos | 110.691.841 por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No se han publicado pesos cuantizados; el repo guarda embedding fp32 y lineales bf16 (los pesos originales permiten exportar a fp16/bf16; no se especifica soporte GGUF ni de otras cuantizaciones) |
| Idiomas soportados | Ruso |
| Licencia | Apache-2.0 (pesos) |
| Formato de pesos | Safetensors / PyTorch (módulo propio `arch/model_arch.py`, no `transformers`) |

Datos adicionales: tokenizador BPE propio de 32k con tokens `<|user|>`, `<|assistant|>` y `<|endoftext|>`; val loss de 2,7765 en el conjunto compartido original y 2,7308 en el filtrado (`clean`); repo de 2,1 GB; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 12 capas, dimensión de modelo de 768 y 12 cabezas de atención, con RoPE y QK-norm en la atención y ReLU² en el bloque MLP. El bloque FFN de cada capa se sustituye por una capa MoE de 64 expertos con enrutado top-8 y dimensión oculta de 384 por experto, de modo que la anchura activa del MLP coincida exactamente con la del dense de 110M. Los embeddings están atados a la cabeza de salida. No es una arquitectura `transformers`: el código vive en `arch/model_arch.py` y en GPU usa un kernel Triton de grouped-GEMM para las capas MoE, con un camino en PyTorch puro para CPU.

El preentrenamiento consumió 3,00B tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl), concretamente la versión filtrada `ru110_clean`, que excluye 178.710 documentos de clusters temáticos descartados. El ajuste instructivo (SFT v3) se hizo con 110.488 ejemplos compuestos por `d0rj/alpaca-cleaned-ru`, `t-tech/T-Wix` (respuestas de hasta 700 tokens) y 20.497 pares factuales breves destilados de la API de DeepSeek, excluyendo las 500 preguntas de evaluación; se congeló el router y cada octavo micro-batch correspondía a un lote de preentrenamiento (lr 0.0001, 1 época). El DPO final usó 4264 pares de preferencia con β=0.1, lr 1e-06, pérdida NLL sobre la respuesta elegida con α=1.0, 266 pasos y router congelado; la respuesta elegida era una referencia corta de DeepSeek y la rechazada el propio fallo del modelo detectado por búsqueda de palabras clave. Cada configuración se entrenó con una única semilla.

## Capacidades
- Generación de texto en ruso: continuación de texto y completado de frases (modo cloze) con el modelo `base/`.
- Respuesta conversacional breve en ruso mediante los tokens de chat de la variante `chat/` (respuestas greedy de hasta 48 tokens en las evaluaciones).
- Recuperación de conocimiento factual en ruso: en la evaluación de 500 preguntas, el MoE-64 con dos épocas de preentrenamiento obtiene 151 respuestas correctas tras DPO frente a 106 del dense de 110M.
- Instrucciones generales básicas aprendidas por SFT sobre `alpaca-cleaned-ru` y `T-Wix` (resúmenes, explicaciones y preguntas directas dentro del límite de 700 tokens de respuesta del conjunto).
- Alineación de concisión y corrección mediante DPO sobre pares propios.
- No soporta tool calling ni function calling; no se documenta soporte de agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada: el inglés y el código quedan fuera de distribución, según el propio autor.

## Casos de uso
- Completado de texto en ruso en documentos y artículos: el modelo `base/` está entrenado sobre 3,00B tokens de Wikipedia y FineWeb-2 rus_Cyrl y sirve para tareas de continuación y cloze dentro de ventanas de 1024 tokens, por ejemplo en preprocesado de corpus o generación de prompts de evaluación.
- Respuestas factuales breves en ruso como prototipo de asistente: la variante `chat/` responde preguntas directas con cuantización de conocimiento superior a un dense de 110M (151 frente a 106 respuestas correctas tras DPO en el conjunto de 500 preguntas), útil para estudios comparativos de memorización idiomática.
- Investigación sobre eficiencia MoE: el diseño a igualdad de parámetros activos (110,7M en ambos casos) permite medir de forma aislada el efecto del número de expertos en pérdida de validación y precisión factual, con código y recetas públicas.
- Evaluación de método de filtrado de datos: el repo distingue entre la pérdida original y la del conjunto filtrado `clean` (2,7765 frente a 2,7308), por lo que puede servir de base para experimentos de limpieza de FineWeb-2 en ruso.
- Alineación con DPO en idiomas con pocos datos: la receta con 4264 pares auto-etiquetados y respuestas de referencia destiladas se puede replicar sobre el modelo como línea base reproducible con una sola semilla.
- Pruebas de inferencia CPU/GPU con kernels MoE: la coexistencia de un kernel Triton de grouped-GEMM y una ruta en PyTorch puro permite validar la corrección numérica y el rendimiento de implementaciones MoE sin salir del repo.
- Generación controlada por plantilla de chat: los tokens `<|user|>`, `<|assistant|>` y `<|endoftext|>` permiten integrar el modelo en un bucle mínimo de conversación para pruebas internas dentro de los 1024 tokens de contexto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 preguntas factuales en ruso. En negrita, respuestas evaluadas por significado (grading ciego por LLM y revisión manual de discrepancias); entre paréntesis, solo la comprobación por palabras clave. `cloze` es la completación del modelo de preentrenamiento; `t48` es la respuesta de chat greedy con hasta 48 tokens.

| Modelo | Parámetros | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat (DPO) t48 |
|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 83 (89) | 96 (104) | 106 (111) |
| MoE-24 (224M total, ~110M activos) | 224M | 2,7898 | 2,745 | 112 (118) | 123 (127) | 122 (130) |
| MoE-64 (507M total, ~110M activos) | 507M | 2,7765 | 2,7308 | 111 (118) | 109 (114) | 115 (121) |
| MoE-64, segunda época de preentrenamiento | 507M | 2,6945 | 2,6487 | 128 (137) | 127 (134) | 151 (157) |

Nota del autor: una sola semilla por modelo; el ruido de generación es de aproximadamente ±5 respuestas entre ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 507M parámetros en bf16 suponen aproximadamente 1,0 GB de pesos más embeddings en fp32 (unos 0,4 GB para el vocabulario de 32k × 768) y la caché KV de 12 capas para 1024 tokens, de modo que toda la inferencia cabe con holgura en 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con bf16 y al menos 4 GB, por ejemplo RTX 3060/4060; en el rango de servidor, A100, H100, L40S o L4, aunque el modelo queda muy por debajo de su capacidad.
- Cabe en GPU de consumo: sí, en tarjetas consumer con bf16 o fp16 como RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060, RTX 4090; también funciona en CPU por la ruta en PyTorch puro.
- Opciones de despliegue: el modelo no es una arquitectura `transformers`, por lo que vLLM, TGI, llama.cpp y Ollama no lo cargan de serie; el script `generate.py` del repo `vel5id/ru-moe-vs-dense` es la vía documentada, con kernel Triton de grouped-GEMM en GPU y ruta PyTorch en CPU. Exigiría una integración personalizada para servidores de inferencia.
- Latencia y throughput: no se han publicado mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (500 preguntas, chat DPO) | Val loss (orig) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Velsid/ru-moe-507m-a110m | 507M totales, 110,7M activos | 1024 | 115 (121); 151 con 2.ª época | 2,7765 (2,6945 con 2.ª época) | Apache-2.0 | Hugging Face, código en GitHub |
| Velsid dense 110M (misma comparativa) | 110M | 1024 | 106 (111) | 2,8201 | Apache-2.0 | Repo `ru-moe-vs-dense` |
| Velsid MoE-24 (misma comparativa) | 224M totales, ~110M activos | 1024 | 122 (130) | 2,7898 | Apache-2.0 | Repo `ru-moe-vs-dense` |
| Otros modelos rusos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al dense de 110M con el mismo cómputo activo, las dos configuraciones MoE mejoran la pérdida de validación y la precisión factual; frente al MoE-24, el MoE-64 obtiene mejor val loss pero no siempre mejores respuestas tras SFT (109 frente a 123 en SFT v3 t48), lo que el autor atribuye en parte al ruido de generación de ±5 respuestas.

## Limitaciones y advertencias
- Modelo de investigación pequeño: el autor advierte explícitamente de que inventa hechos con seguridad y de que no es seguro para uso en producción.
- Sesgos: no se documenta un análisis de sesgos; los datos provienen de Wikipedia y FineWeb-2 sin evaluación de estereotipos en ruso.
- Riesgo de alucinación: alto; la evaluación muestra que la comprobación por palabras clave sobrecuenta respuestas erróneas con seguridad.
- Idiomas: solo ruso; el inglés y el código están fuera de distribución.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Arquitectura personalizada no compatible con `transformers`, vLLM, TGI, llama.cpp ni Ollama sin adaptaciones.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento mantienen sus licencias (FineWeb-2 y T-Wix: ODC-By; alpaca-cleaned-ru: CC BY 4.0; Wikipedia: CC BY-SA) y parte del SFT se generó con la API de DeepSeek, lo que conviene revisar antes de un uso comercial.
- Evaluación con una sola semilla por modelo y 500 preguntas, con ruido aproximado de ±5 respuestas; las conclusiones de ranking entre MoE-24 y MoE-64 son frágiles.
- El repositorio tiene 0 descargas y 0 likes y se creó el 16 de diciembre de 2026, por lo que no hay evidencia externa de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Velsid/ru-moe-507m-a110m
- Código de la comparativa Dense vs MoE: https://github.com/vel5id/ru-moe-vs-dense
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Dataset T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset Wikipedia en ruso: https://huggingface.co/datasets/danasone/wikipedia_ru
