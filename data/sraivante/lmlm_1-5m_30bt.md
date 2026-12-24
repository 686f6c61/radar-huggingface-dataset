# sraivante/LMLM_1.5M_30bT

## Resumen

LMLM_1.5M_30bT es un modelo de lenguaje decoder-only de tamano minimo (1,48 M de parametros) entrenado por el usuario sraivante sobre 30.000 millones de tokens. Emplea una arquitectura transformer propia y muy estrecha (8 capas, ancho 64, una sola cabeza de atencion) con RoPE, RMSNorm pre-norm y embeddings atados a la cabeza de salida, y una ventana de contexto de 1024 tokens con vocabulario byte-level BPE de 16.384 entradas.

La relevancia de este modelo no es su capacidad, sino su funcion como experimento reproducible de escalado de datos: muestra que un modelo diminuto en regimen de sobreentrenamiento extremo (mas de 20.000 tokens por parametro) puede aprender a predecir el siguiente token de forma apreciable en dominios estructurados como matematicas o conversaciones, mientras permanece en nivel de azar en tareas de sentido comun como HellaSwag (25,02 % frente al 25,00 % de azar). Es util para estudiar dinamicas de entrenamiento, curvas de perdida por fuente de datos y efectos de un ajuste final con datos de chat.

Sus datos de entrenamiento combinan smollm-corpus (fineweb-edu-dedup y cosmopedia-v2), Wikipedia en ingles, OpenMathInstruct-2 y smoltalk, con una segunda fase final dominada por datos conversacionales (90 % chat, 10 % matematicas) y perdida calculada solo sobre los tokens del asistente. Todos los datos y la evaluacion estan en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom architecture, PyTorch) con RoPE, RMSNorm pre-norm y GELU |
| Parametros totales | 1.475.648 segun la model card (1.606.720 segun los metadatos del Hub); el embedding de 1.048.576 esta atado a la cabeza de salida |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo pesos en float32/bfloat16 safetensors y checkpoint .pt; no se publican versiones GGUF) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`Y1_8L_1475648_30B.pt`, `best_chat.pt`), mas `tokenizer.json` y `config.json` |

Otros detalles tecnicos de la model card: 8 capas, ancho 64, 1 cabeza de atencion, FFN de 288, epsilon de RMSNorm 1e-5, sin biases en ninguna capa, RoPE con base 10000, tokenizer byte-level BPE de vocabulario 16.384 con digitos separados individualmente, y tokens especiales `<|endoftext|>`, `<|user|>`, `<|assistant|>`, `<|end|>` y `<|pad|>`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura propia, extremadamente compacto: 8 capas con ancho 64 y una unica cabeza de atencion, FFN de 288, activacion GELU y RMSNorm pre-norm sin sesgos. La mayor parte de los parametros reside en el embedding de 16.384 x 64 (1.048.576), atado a la matriz de salida. El tamano de checkpoint es de 0,2 GB en el repositorio, junto con scripts de evaluacion (`eval.py`), la notebook de entrenamiento (`Y1_8L_1475648_30B_02_GPU.ipynb`), el manifiesto de revisiones de datasets (`sources.json`) y el log completo de entrenamiento (`history.jsonl`).

El entrenamiento consumio 30.000 millones de tokens con batch de 32 x 1024, aproximadamente 8 horas en una A100 con autocast en bfloat16. Optimizador AdamW (betas 0,9/0,95), weight decay 0,01, clipping de gradiente 1,0, semilla 42, learning rate pico de 2e-3 con warmup lineal en los primeros 100 M de tokens y decaimiento coseno hasta el 8 % del pico. La fase 1 (0 a 27 B tokens) mezcla web 35 %, educativo 25 %, wiki 20 %, matematicas 10 % y chat 10 %; la fase 2 (27 B a 30 B) es 90 % chat y 10 % matematicas, con perdida calculada solo sobre los tokens del asistente. No se menciona RLHF, DPO ni ninguna tecnica de postentrenamiento aparte de esta segunda fase supervisada. La notebook de preparacion de datos no se incluye en el repositorio.

## Capacidades

- Generacion de texto autoregresiva a nivel de token, con ventana de 1024 tokens y vocabulario byte-level BPE.
- Prediccion de siguiente token significativamente mejor que el azar en dominios estructurados: top-1 del 62,48 % en muestras de OpenMathInstruct-2 y 44,94 % en smoltalk (67,01 % y 49,18 % si se evaluan solo los tokens del turno del asistente).
- Formato de conversacion por tokens especiales de rol (`<|user|>`, `<|assistant|>`, `<|end|>`), de modo que puede producir respuestas en formato de chat, aunque con coherencia muy limitada.
- Aprendizaje de sintaxis de corta distancia propia de matematicas y conversaciones; no dispone de ventana de razonamiento multi-paso, etiquetas think, modos de pensamiento ni capacidad de cadena de pensamiento fiable.
- No hay tool calling, function calling, capacidades de agente ni vision.
- Capacidad multilingue limitada al ingles.
- La model card indica que el modelo quedo en nivel de azar en HellaSwag, por lo que las tareas de sentido comun o inferencia pragmatica no son una capacidad real del modelo.

## Casos de uso

- Investigacion educativa y didactica sobre escalado de datos: el modelo sirve como caso de estudio reproducible para mostrar como la perdida por dominio evoluciona con 30 B tokens en un presupuesto de 1,48 M de parametros, usando `history.jsonl` y las graficas de perdida de validacion por fuente.
- Experimentos de sobreentrenamiento en regimen extremo: permite medir empiricamente los rendimientos decrecientes al entrenar un transformer diminuto con mas de 20.000 tokens por parametro y comparar contra arquitecturas similares.
- Analisis de mezcla de datos (data mixing): las dos fases con proporciones declaradas (web/edu/wiki/math/chat y luego chat 90 %/math 10 %) permiten estudiar el efecto de un ajuste final conversacional sobre el rendimiento en matematicas y chat.
- Prototipado de pipelines de evaluacion: `eval.py` y `eval_results.json` ofrecen una base para validar infraestructura de evaluacion (perplejidad, top-1/top-5, normalizacion de longitud) en un modelo que corre en CPU en float32.
- Pruebas de integracion de codigo de inferencia: con 0,2 GB de repositorio y carga directa via safetensors, es adecuado para pruebas unitarias de codigo de carga, tokenizacion y bucle de generacion sin coste de GPU.
- Fine-tuning sobre tareas cerradas de juguete: la carpeta `hellaswag/` demuestra un ajuste fino supervisado sobre HellaSwag que se compara con modelos de ~1,5 M de parametros, util como ejercicio de referencia para validar recetas de ajuste en modelos muy pequenos.
- Generacion de texto en entornos con recursos minimos: en aplicaciones donde solo se necesita completar patrones muy estructurados (fragmentos matematicos o plantillas), el modelo puede ejecutarse en CPU sin GPU dedicada, aunque la calidad sera muy baja.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index y en la model card; no estan verificados externamente. Se calcularon sobre el checkpoint final en CPU y float32.

| Benchmark | Metrica | Resultado |
|---|---|---|
| HellaSwag (validation, 10.042 ejemplos) | accuracy length-normalized (`acc_norm`) | 25,02 % |
| HellaSwag (validation) | accuracy con log-likelihood sumada (`acc`) | 26,29 % |
| HellaSwag (validation) | referencia de azar | 25,00 % |

Precision de siguiente token (teacher forced, documentos truncados a 1024 tokens, todas las posiciones puntuadas):

| Fuente | Tokens | Top-1 | Top-5 | Cross-entropy (eval) | Cross-entropy (log de entrenamiento) |
|---|---|---|---|---|---|
| web (fineweb-edu-dedup, primeros 300 docs) | 191.836 | 23,59 % | 40,53 % | 5,190 | 5,405 |
| edu (cosmopedia-v2, primeros 300 docs) | 228.056 | 30,05 % | 46,86 % | 4,486 | 4,748 |
| wiki (wikipedia 20231101.en, primeros 300 docs) | 287.935 | 26,46 % | 43,94 % | 4,954 | 4,726 |
| math (OpenMathInstruct-2, primeros 500) | 217.433 | 62,48 % | 84,30 % | 1,640 | 1,823 |
| chat (smoltalk, test, primeros 500) | 316.531 | 44,94 % | 65,76 % | 3,013 | 2,796 |
| Macro promedio | | 37,50 % | 56,28 % | 3,857 | no disponible |

Solo tokens del turno del asistente:

| Fuente | Tokens | Top-1 | Top-5 | Cross-entropy |
|---|---|---|---|---|
| math | 179.677 | 67,01 % | 88,27 % | 1,334 |
| chat | 244.283 | 49,18 % | 70,18 % | 2,662 |

Notas del autor: las dos columnas de cross-entropy no son directamente comparables porque miden muestras distintas (el log de entrenamiento puntua 8 x 1024 tokens por fuente desde los shards preparados, la evaluacion puntua una muestra mayor); la plantilla de chat asumida es `<|user|>...<|end|><|assistant|>...<|end|>` y alternativas probadas cambian la CE en 0,03 o menos; y solo smoltalk tiene particion reservada (held-out), de modo que las muestras de web, edu, wiki y math provienen de la particion `train` y podrian haber sido vistas durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (1,48 M de parametros mas overhead de activaciones para 1024 tokens de contexto); al ser tan pequeno, cabe en cualquier GPU consumer, en GPU integrada y en CPU.
- GPU recomendadas: ninguna en particular; el autor entreno con una A100 en bfloat16 por velocidad, pero la evaluacion se hizo integramente en CPU en float32.
- Cabe en cualquier consumer GPU (RTX 3060, RTX 4090, etc.), asi como en Apple Silicon y en CPU sin aceleracion.
- Opciones de despliegue: no se publican adaptadores para vLLM, llama.cpp, Ollama ni TGI; el uso documentado es carga directa con `safetensors.torch.load_file`, `tokenizers` y la clase `Y1` del archivo `model.py`. Seria necesario exportar y adaptar el modelo para otros motores.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el entrenamiento de 30 B tokens llevo unas 8 horas en una A100 y que la evaluacion completa corre en CPU.

## Comparativa con modelos similares

La model card menciona que la carpeta `hellaswag/` ajusta el checkpoint y lo compara con dos modelos de ~1,5 M de parametros, pero la informacion disponible no incluye los nombres ni los resultados de esas comparaciones.

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_1.5M_30bT | 1,48 M (1,61 M en metadatos del Hub) | 1024 | 25,02 % acc_norm (azar) | no disponible | safetensors + .pt en el Hub |
| Alternativas de ~1,5 M citadas en la carpeta `hellaswag/` | ~1,5 M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Con 1,48 M de parametros, la calidad de generacion es muy baja; los textos producidos tendran coherencia muy limitada mas alla de patrones locales, aunque la perdida sea menor en dominios estructurados.
- Riesgo alto de alucinacion y de incoherencia factual: el modelo no dispone de conocimiento almacenado fiable y esta en nivel de azar en tareas de sentido comun (HellaSwag 25,02 % frente a 25,00 % de azar).
- Sesgos conocidos: no se documentan evaluaciones de sesgo; al entrenarse sobre datos web, enciclopedicos y conversacionales en ingles sin filtrado reportado, es probable que reproduzca sesgos presentes en esas fuentes.
- Contexto limitado a 1024 tokens, insuficiente para tareas de contexto largo.
- Solo ingles; no hay soporte real multilingue.
- Licencia no declarada en el repositorio: no se puede asumir permiso para uso comercial ni redistribucion hasta consultar al autor.
- Caveat de evaluacion: solo smoltalk tiene particion reservada, por lo que los resultados de web, edu, wiki y math pueden estar contaminados por datos de entrenamiento.
- Caveat de plantilla de chat: la usada en evaluacion es una suposicion del autor porque no se publico el codigo de preparacion de datos.
- No existe codigo de preparacion de datos ni adaptadores para motores de despliegue estandar (vLLM, llama.cpp, Ollama, TGI), lo que complica su integracion en produccion.
- El modelo fue subido el 21 de diciembre de 2026, con 131 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sraivante/LMLM_1.5M_30bT
- Carpeta de ajuste fino en HellaSwag: https://huggingface.co/sraivante/LMLM_1.5M_30bT/tree/main/hellaswag
- Datasets citados: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset de evaluacion HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Paper, blog y demo: no disponibles en la informacion proporcionada
