# RonTon05/shieldnet-phobert-02-single-task2-7class-s42

## Resumen

ShieldNet-PhoBERT-02-single-task2-7class-s42 es un modelo de clasificacion de texto en vietnamita obtenido por ajuste fino (fine-tuning) de `vinai/phobert-base-v2`, un transformer tipo RoBERTa preentrenado para vietnamita con 135.003.655 parametros. Lo publica el usuario de Hugging Face RonTon05 dentro del proyecto ShieldNet, orientado a seguridad de dominios, y esta especializado en una unica tarea: categorizacion multiclase en 7 clases a nivel de segmento (identificador de experimento `ST2_multiclass`).

El modelo resuelve el problema de asignar cada segmento de texto a una de siete categorias dentro de un flujo de analisis de dominios y contenido web, con una ventana de entrada limitada a 256 tokens. Es relevante porque muestra un ajuste fino reproducible (semilla 42, configuracion de entrenamiento publicada) sobre un corpus grande y con particionado disjoint por dominio (61.654 filas de entrenamiento sobre 5.381 dominios), lo que reduce la fuga de informacion entre splits respecto a particiones aleatorias.

En el conjunto de test held-out separado por dominio alcanza una accuracy de 0,9468 y un weighted F1 de 0,9460, aunque el macro F1 baja a 0,7348 por el bajo rendimiento en las clases minoritarias 0 y 1. El modelo tiene un uso muy limitado en el Hub (41 descargas, 0 likes), no declara licencia y solo soporta vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (PhoBERT-base-v2), encoder-only |
| Parametros totales | 135.003.655 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_content_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica via herramientas externas) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion multiclase (7 clases) a nivel de segmento |
| Modelo base | vinai/phobert-base-v2 |
| Tamano del repositorio | 1,1 GB |
| Semilla de entrenamiento | 42 |

## Arquitectura y entrenamiento

La arquitectura es la de PhoBERT-base-v2, un transformer encoder-only derivado de RoBERTa con 135 millones de parametros, adaptado al vietnamita, al que se le anade una cabeza de clasificacion de 7 clases. El ajuste fino se realizo con batch size 64, acumulacion de gradientes 2 (batch efectivo 256), 10 epocas, learning rate 2e-5 sin diferenciacion de learning rates, sin congelacion inicial, sin label smoothing y con pesos de perdida `w1=0.0` y `w2=1.0` y sin incertidumbre. La longitud maxima de contenido fue de 256 tokens.

Los datos se dividieron en 61.654 filas de entrenamiento (5.381 dominios), 9.322 filas de validacion (1.152 dominios) y 9.160 filas de test (1.159 dominios), con particiones disjuntas por dominio en el conjunto de test. El entrenamiento completo tardo 7.783,6 segundos (aproximadamente 2 horas y 10 minutos) y alcanzo un mejor macro F1 de validacion de 0,7894258777039587. No se indica en la informacion disponible que se usaran tecnicas de RLHF, DPO ni optimizacion especulativa; es un ajuste fino supervisado estandar.

## Capacidades

- Clasificacion de texto en vietnamita en 7 categorias a nivel de segmento.
- Analisis de contenido vinculado a dominios web (proyecto ShieldNet), con particionado por dominio.
- Inferencia sobre segmentos de hasta 256 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Multilingue restringido: solo vietnamita.

## Casos de uso

- Filtrado de contenido web por dominio: clasificar segmentos de paginas asociadas a un dominio en una de 7 categorias (por ejemplo, tipos de contenido o de riesgo) para priorizar revision o bloqueo, aprovechando el particionado disjunto por dominio que evita memorizar dominios de entrenamiento.
- Clasificacion de URLs o metadatos textuales: aplicar el modelo a descripciones, titulos o fragmentos de paginas para enrutar dominios hacia distintos flujos de analisis de seguridad.
- Enriquecimiento de pipelines de threat intelligence: etiquetar automaticamente segmentos de texto en vietnamita recogidos en campanas de monitorizacion y agregar las etiquetas por dominio.
- Moderacion de contenido en foros o tiendas vietnamitas: clasificar mensajes o descripciones de producto en las 7 categorias para deteccion temprana de contenido problematico, con revision humana en las clases de bajo F1.
- Sistema de etiquetado asistido para anotadores: preanotar grandes volumenes de segmentos (61.654 filas en entrenamiento sugiere un corpus de mayor escala) y reducir el coste de revision manual, especialmente en las clases con F1 alto (clases 3, 4, 5 y 6 por encima de 0,90).
- Analisis post-mortem de dominios sospechosos: dada una captura de texto de un dominio, obtener una etiqueta de segmento como senal adicional en informes de investigacion, usando siempre la salida como probabilidad y no como veredicto.
- Clasificacion en entornos con recursos limitados: el modelo de 135 millones de parametros cabe en una GPU consumer y puede ejecutarse en CPU o con cuantizacion para procesar lotes de miles de segmentos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test held-out separado por dominio (Task 2, 7 clases, nivel de segmento):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9468 |
| Macro F1 | 0,7348 |
| Weighted F1 | 0,9460 |
| Mejor macro F1 de validacion | 0,7894 |

F1 por clase en test:

| Clase | F1 |
|---|---|
| Clase 0 | 0,1644 |
| Clase 1 | 0,4913 |
| Clase 2 | 0,7500 |
| Clase 3 | 0,9519 |
| Clase 4 | 0,9004 |
| Clase 5 | 0,9158 |
| Clase 6 | 0,9698 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 540 MB para los pesos mas overhead; en FP16/BF16 aproximadamente 270 MB de pesos. Con activaciones y lotes grandes de 256 tokens, el consumo real dependera del batch.
- GPU recomendadas: cualquier NVIDIA con al menos 2-4 GB de VRAM para inferencia en lote moderado (por ejemplo RTX 3050, RTX 3060, RTX 4090), o GPUs de datacenter como A100 o H100 si se necesita alto throughput.
- Cabe con holgura en GPU consumer; el cuello de botella sera la tokenizacion y el procesamiento por lotes, no la memoria.
- Opciones de despliegue: es un encoder clasico con pesos safetensors, por lo que se puede servir con `transformers` (pipeline de text-classification), ONNX Runtime, o empaquetado en un servicio HTTP propio. No es un modelo generativo, por lo que vLLM, llama.cpp u Ollama, orientados a modelos causales, no son la ruta natural; herramientas de cuantizacion dinamica de PyTorch u ONNX pueden reducir el coste en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se puede estimar un orden de magnitud de milisegundos por lote pequeno en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShieldNet-PhoBERT-02-single-task2-7class-s42 | 135,0 M | 256 tokens | Clasificacion 7 clases, vietnamita | no disponible | Hugging Face (41 descargas) |
| vinai/phobert-base-v2 | ~135 M | 256 tokens | Modelo base de lenguaje, vietnamita | no disponible en la informacion disponible | Hugging Face |
| vinai/phobert-base | ~135 M | 256 tokens | Modelo base de lenguaje, vietnamita | no disponible en la informacion disponible | Hugging Face |
| XLM-RoBERTa-base | ~278 M | 512 tokens | Modelo base multilingue (incluye vietnamita) | MIT (segun el modelo original) | Hugging Face |

La comparativa principal es con su propio modelo base: ShieldNet es un ajuste fino de PhoBERT-base-v2 para una tarea concreta y no compite en generacion. Frente a XLM-RoBERTa-base, ZhieldNet es mas pequeno y especifico de vietnamita, pero no hay datos comparativos de rendimiento en la misma tarea en la informacion disponible. Para tareas de clasificacion de texto vietnamita sin ajuste especifico, PhoBERT-base-v2 es la alternativa directa.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia declarada, no se puede asumir permiso para uso comercial; hay que contactar con el autor o tratar el modelo como no apto para produccion hasta aclararlo.
- Rendimiento muy desequilibrado entre clases: las clases 0 (F1 0,1644) y 1 (F1 0,4913) tienen un rendimiento pobre, por lo que el modelo no es fiable para esas categorias sin umbrales o reentrenamiento.
- La accuracy (0,9468) y el weighted F1 (0,9460) estan dominados por las clases mayoritarias; el macro F1 (0,7348) refleja mejor el rendimiento real por clase.
- Solo vietnamita: no soporta castellano ni otros idiomas sin reentrenamiento.
- Ventana de 256 tokens: segmentos mas largos deben truncarse o dividirse, lo que puede perder contexto.
- Riesgo de sobreajuste a dominios de entrenamiento: aunque el test es disjunto por dominio, no hay evaluacion externa independiente ni datos de calibracion de probabilidades.
- Repositorio con muy poca traccion (41 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento, versionado estable ni auditoria por terceros.
- Posible sesgo derivado del corpus de dominios y de las categorias definidas por el proyecto ShieldNet; las etiquetas son especificas del proyecto y no se documentan sus definiciones en la informacion disponible.
- No hay datos de benchmarks externos ni comparativas con modelos de la misma tarea, por lo que el rendimiento debe validarse en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/RonTon05/shieldnet-phobert-02-single-task2-7class-s42
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- PhoBERT (referencia del modelo base): https://github.com/VinAIResearch/PhoBERT
- Perfil del autor: https://huggingface.co/RonTon05
