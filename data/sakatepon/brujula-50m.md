# Sakatepon/Brujula-50M

## Resumen

Brujula-50M (internamente LoopedV3) es un modelo de lenguaje causal decoder-only de 46,8 millones de parametros, desarrollado desde cero por el autor independiente Sakatepon. Se entrena sobre 5.000 millones de tokens del dataset FineWeb-Edu y su interes tecnico no reside en el tamano, sino en la arquitectura: combina un backbone minimalista de estilo DeepSeek (Multi-head Latent Attention con compresion KV de 10,7x, RoPE, SquaredReLU y embeddings atados) con una innovacion propia, los v3 Block Attention-Residuals, descritos en el paper arXiv:2603.15031.

La particularidad principal es el esquema LoopedV3: solo 8 capas fisicas que se ejecutan en bucle para producir 12 capas efectivas, compartiendo pesos y enrutando la informacion entre pasadas mediante Attention Residuals en lugar de las conexiones residuales convencionales. Con ello consigue reducir casi a la mitad la perplejidad de su predecesor (Brujula-18M) y superar ligeramente a GPT-2 small (124M) en FineWeb-Edu con aproximadamente el 38% de los parametros.

Es relevante ahora como referencia reproducible de investigacion en arquitecturas eficientes: entrenamiento completo en una sola GPU en unas 12 horas, licencia Apache-2.0 y codigo custom incluido. No es un modelo de produccion ni esta alineado; es una base experimental para estudiar bucleo de profundidad, atencion latente y residuales de atencion a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con bucle de profundidad compartido en pesos (LoopedV3) y v3 Block Attention-Residuals |
| Parametros totales | 46.805.480 (46,81M unicos; 21,07M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16/fp; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (export de referencia para transformers, sin KV cache) |

## Arquitectura y entrenamiento

El modelo es un decoder-only causal con `n_embd = 512`, 4 cabezas de atencion (`head_dim = 128`), FFN con activacion SquaredReLU de dimension 2048 (4x hidden), RMSNorm en pre-norm y vocabulario GPT-2 BPE de 50.257 tokens con embeddings de entrada y salida atados (25,73M de parametros solo en la tabla de embeddings). La atencion es Multi-head Latent Attention (MLA) con `kv_compress = 48` y `q_compress = 192`, lo que supone una compresion KV de 10,7x, y usa RoPE en variante GPT-NeoX.

La innovacion central es LoopedV3. Las 8 capas fisicas se organizan en 8 bloques AttnRes de 2 subcapas cada uno: un prelude (capas 0-1) que se ejecuta una vez, un cuerpo central (capas 2-5) que se ejecuta dos veces con pesos compartidos y una coda (capas 6-7). En la segunda pasada se anaden un embedding de pasada aprendido, deltas de query por pasada (`pass_w_delta`) y un sesgo de recencia (`pass_pos_bias`); la salida de ambas pasadas se fusiona en la salida del bucle con un merge AttnRes dependiente del token, donde el `merge_bias` aprendido favorece la pasada 2 en los cuatro bloques. El resultado son 12 capas efectivas con solo 8 conjuntos de pesos.

El entrenamiento usa 5.000 millones de tokens de FineWeb-Edu (4.882.812 secuencias de 1024 tokens, una epoca), un optimizador hibrido Muon (64 matrices, 21,04M de parametros) mas AdamW (80 tensores, 25,77M de parametros, incluyendo embeddings, normas y parametros de control del bucle), batch de 32, cross-entropy troceada en 8 chunks, AMP en bf16 y `torch.compile` por bloque. Todo el entrenamiento completo se ejecuto en aproximadamente 12,1 horas en una sola GPU. No se documenta RLHF ni DPO: es una base pura.

## Capacidades

- Generacion de texto por continuacion: produce texto fluido en estilo web educativo en ingles, condicionado a un cue de continuacion.
- Modelado de lenguaje y calculo de perplejidad sobre texto en ingles.
- Razonamiento y matematicas: no disponible como capacidad fiable; sin instruccion ni alineacion no se documenta ningun rendimiento en estas tareas.
- Codigo: no disponible; el dataset de entrenamiento es FineWeb-Edu, no codigo.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles; no se documenta ningun otro idioma.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio). La unica "capacidad" diferencial es arquitectonica (bucle de profundidad con residuales de atencion), no funcional.

## Casos de uso

- Investigacion en arquitecturas eficientes: replicar o extender el esquema LoopedV3 para estudiar como el bucleo de profundidad con pesos compartidos afecta a la perplejidad frente a modelos densos del mismo presupuesto de parametros. El codigo custom (`configuration_brujula_v3.py` / `modeling_brujula_v3.py`) y la licencia Apache-2.0 lo permiten sin friccion.
- Experimentos de ablacion sobre MLA y compresion KV: el modelo ofrece una implementacion funcional de MLA con compresion 10,7x a escala de 47M, util como banco de pruebas barato antes de escalar a modelos mayores.
- Generacion de texto de relleno o sintetico en dominio educativo: continuaciones de parrafos estilo FineWeb-Edu para aumentar datasets de texto, con la advertencia de que el contenido no es factual.
- Docencia y divulgacion: ejemplo compacto y entrenable en una sola GPU (unas 12 horas) para explicar attention residuals, bucleo de pesos y optimizadores hibridos Muon/AdamW en cursos o talleres.
- Pruebas de pipelines de inferencia con `trust_remote_code`: validar integraciones con transformers, exportaciones y harness de evaluacion sobre una arquitectura no estandar antes de aplicarlas a modelos grandes.
- Baseline de perplejidad en ingles: referencia ligera para comparar tecnicas de tokenizacion, schedules o datasets contra un modelo de 47M con contexto de 1024, usando el harness descrito en la model card.

## Benchmarks y rendimiento

Resultados publicados por el autor con un harness local fijo (`ctx = 1024`, AMP):

| Modelo | Parametros | PPL FineWeb-Edu val | PPL WikiText-103 | Notas |
|---|---:|---:|---:|---|
| Brujula-15M | 15,5M | 78,05 | 190,74 | base from-scratch de 4 capas |
| Brujula-18M | 18,0M | 46,26 | 108,72 | crecimiento G_stack de 4 a 8 capas |
| **Brujula-50M (este modelo)** | **46,8M** | **25,88** | **48,78** | 8 capas fisicas a 12 efectivas, 5B tokens |
| GPT-2 small (mismo harness) | 124M | 26,61 | 29,31 | referencia OpenAI (WebText) |
| Brujula-150M | 153,6M | 21,44 | 36,08 | base MLA de 20 capas |
| Brujula-450M | 512M | 13,87 | 23,59 | flagship de 28 capas con Block-AttnRes |

Datos adicionales reportados: sobre el split de validacion completo de 50M tokens de FineWeb-Edu durante el entrenamiento, `loss = 3,2647` (`PPL = 26,17`); sobre una muestra local de 200 batches, `loss = 3,2535` (`PPL = 25,88`). Frente a Brujula-18M, la mejora es de -44% en FineWeb-Edu y -55% en WikiText-103. La comprobacion de paridad entre el export y el modelo canonico de entrenamiento da una diferencia maxima absoluta de logits de `0.000e+00`. No se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (46,8M de parametros, unos 94 MB de pesos) mas activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 e incluso en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura custom requeriria portar el codigo. El export de referencia no implementa KV cache, por lo que recalcula la secuencia completa en cada paso.
- Latencia y throughput: no disponible de forma medida; el autor indica que el recalculo completo es "rapido" a 46,8M de parametros y contexto de 1024, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL FineWeb-Edu | PPL WikiText-103 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Brujula-50M | 46,8M | 1024 | 25,88 | 48,78 | Apache-2.0 | Hugging Face, codigo custom |
| GPT-2 small | 124M | 1024 | 26,61 | 29,31 | MIT | ampliamente disponible, ecosistema maduro |
| Brujula-18M | 18,0M | 1024 | 46,26 | 108,72 | Apache-2.0 | Hugging Face, misma familia |
| Brujula-150M | 153,6M | 1024 | 21,44 | 36,08 | Apache-2.0 | Hugging Face, misma familia |

Brujula-50M supera a GPT-2 small en el dominio de entrenamiento (FineWeb-Edu) con un 38% de sus parametros, pero queda claramente por detras fuera de dominio (WikiText-103: 48,78 frente a 29,31), lo que refleja el sesgo hacia la distribucion de FineWeb-Edu. Frente a sus hermanos de familia, la relacion calidad/parametros es la mejor de la serie hasta 50M, aunque Brujula-150M y Brujula-450M lo superan en ambas metricas con mas presupuesto.

## Limitaciones y advertencias

- Alucinacion libre: es una base sin instruction tuning ni alineacion; no es una fuente de hechos y no debe usarse para responder preguntas factuales.
- Sesgos: hereda los sesgos de FineWeb-Edu (texto web educativo filtrado), sin filtrado adicional documentado ni evaluaciones de sesgo.
- Contexto limitado a 1024 tokens y entrenado con block size 1024; no se documenta extension de contexto.
- Solo ingles; no hay capacidades multilingues.
- Sin KV cache en el export de referencia: la inferencia recalcula la secuencia completa en cada paso, lo que penaliza generaciones largas.
- Decodificacion: la decodificacion greedy tiende a bucles de repeticion; el autor recomienda sampling con temperatura 0,8, top_p 0,95 y repetition_penalty 1,2, ademas de un cue de continuacion.
- Requiere `trust_remote_code=True` por la arquitectura custom, lo que implica ejecutar codigo del repositorio; conviene auditar `modeling_brujula_v3.py` antes de usarlo en entornos sensibles.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no es posible compararlo en tareas de razonamiento o codigo.
- Licencia Apache-2.0 permisiva para uso comercial del modelo y el codigo, pero los datos de entrenamiento (FineWeb-Edu) estan bajo ODC-BY y pueden requerir atribucion en determinados usos.
- Modelo hobby sin mantenimiento garantizado ni soporte del autor; no apto como dependencia de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sakatepon/Brujula-50M
- Paper de v3 Block Attention-Residuals: https://arxiv.org/abs/2603.15031
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo predecesor Brujula-18M: https://huggingface.co/Sakatepon/Brujula-18M
- Modelo hermano Brujula-15M: https://huggingface.co/Sakatepon/Brujula-15M
- Modelo hermano Brujula-150M: https://huggingface.co/Sakatepon/Brujula-150M
- Modelo hermano Brujula-450M: https://huggingface.co/Sakatepon/Brujula-450M
- Licencia ODC-BY de FineWeb-Edu: https://opendatacommons.org/licenses/by/1-0/
