# root-sys-n/Mima-2.1-Photon-15m-Base

## Resumen

Mima 2.1 Photon 15M Base es un modelo de lenguaje de tipo SLM (small language model) de 15,77 millones de parametros no de embedding (17,40 millones totales) desarrollado por root-sys-n dentro de la jerarquia "Mima 2". Se trata de un modelo base de pretraining, no afinado para instrucciones, especializado en turco y entrenado sobre un corpus curado de textos STEM, curriculo escolar y enciclopedicos. Su interes radica en ser un experimento de eficiencia extrema: demuestra que un transformer de 16 capas y 320 dimensiones puede retener conocimiento general basico en turco con un presupuesto computacional minimo.

El modelo se distribuye en dos checkpoints: una etapa de continued pretraining con curriculum de calidad (HQ-CPT) sobre 31,38 millones de tokens, y una segunda etapa de mid-training enciclopedico de 3 epocas sobre 42.191 pasajes. La version recomendada como base es la de mid-training, que alcanza un 44,0 % en el benchmark propietario MicroBench v1 (n=500) y un 26,5 % en MicroBench v2.0 (n=1.600).

Es relevante ahora como referencia para investigacion en modelos diminutos, destilacion, estudios de morfologia turca (incorpora una convolucion causal corta antes de QKV para capturar aglutinacion) y como base para fine-tuning de tareas muy acotadas. No es un modelo apto para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK-Norm, RoPE, SwiGLU y ShortConv causal 1D pre-QKV |
| Parametros totales | 17,40 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos distribuidos en .pt; no se documentan GGUF ni otros formatos) |
| Idiomas soportados | Turco (tr); la model card menciona TR/EN en el titulo pero el pipeline declara solo tr |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |
| Capas / dimension | 16 capas, d_model = 320, d_ff = 768 |
| Atencion | GQA 5:1, head_dim = 64 |
| Vocabulario | 16.384 tokens BPE turco |
| Embedding | emb_dim = 96, tied factorized |
| Logit soft-cap | 30.0 |
| Convolucion local | ShortConv causal kernel = 4 antes de QKV |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only puro de 16 capas con ancho 320 y feed-forward de 768 con activacion SwiGLU. Usa atencion con grouped-query attention en proporcion 5:1 (head_dim 64), QK-Norm, RoPE y logit soft-cap a 30.0. La innovacion mas destacable para un modelo turco es la inclusion de una convolucion causal 1D de kernel 4 aplicada antes de las proyecciones QKV, pensada para capturar la morfologia aglutinante del turco (sufijos encadenados). El embedding esta atado y factorizado a 96 dimensiones sobre un vocabulario BPE de 16.384 tokens.

El entrenamiento se realizo en dos etapas. La primera (HQ-CPT) parte del Mima 2 Photon Base (entrenado sobre 655 M tokens) y continua sobre 31,38 M tokens de un corpus turco localmente limpiado, deduplicado, etiquetado por dominio y puntuado de 0 a 10, ordenado como curriculum Tier B -> A -> S con sobremuestreo 2x del cuartil superior (Tier S) y un 15 % de replay. La segunda etapa (mid-training) anade 42.191 pasajes enciclopedicos turcos con referencias (1,65 M tokens unicos) durante exactamente 3 epocas, mas un 35 % de replay del corpus de alta calidad. No se documenta RLHF ni DPO; es un modelo estrictamente base.

## Capacidades

- Generacion de texto en turco a nivel de continuacion de prompt (modelo base, no instruido).
- Razonamiento basico y respuesta a preguntas de conocimiento general en turco (42,0 % en la dimension Knowledge de MicroBench v2.0).
- Comprension lectora limitada (33,5 % en la dimension Reading).
- Generacion de texto turco coherente a corto plazo (41,5 % en la dimension Generation).
- Consistencia mejorada respecto a la generacion anterior (23,5 % frente a 4,0 % en la dimension Consistency).
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: entrenado solo en turco.
- Sin capacidades de conversacion entrenadas (18,5 % en Conversation, valor bajo y derivado de la exposicion a dialogos diarios en el corpus).

## Casos de uso

- Investigacion en modelos diminutos: servir como punto de partida reproducible para estudiar tecnicas de curriculum learning, mid-training y destilacion en regimenes de 15-20 M de parametros, con checkpoints intermedios publicados.
- Experimentos de morfologia turca: la ShortConv causal pre-QKV permite analizar como un modelo pequeno captura sufijos aglutinantes; util para trabajos academicos de procesamiento de lengua turca.
- Fine-tuning para clasificacion de texto turco: con 512 tokens de contexto y 17,4 M de parametros, es viable afinarlo para tareas de etiquetado (sentimiento, topicos, deteccion de toxicidad) en entornos con CPU o GPU de gama baja.
- Generacion de texto en el navegador: el tamano (0,1 GB de repo) permite desplegarlo en demos web (el autor publica un Space) y en entornos edge o moviles con requisitos minimos.
- Completado de plantillas y autocompletado turco: util para prototipos de teclados predictivos o asistentes de redaccion con vocabulario acotado, dado el tokenizer BPE turco especifico.
- Base para distillation: usar sus logits como profesor auxiliar en la formacion de modelos aun mas pequenos o como alumno para estudiar tecnicas de compresion desde modelos mayores.
- Educacion y docencia: ejemplo didactico de arquitectura transformer completa (GQA, RoPE, QK-Norm, SwiGLU, soft-cap) en un tamano que se entrena en minutos en una sola GPU consumer.

## Benchmarks y rendimiento

Resultados publicados por el autor en sus benchmarks propietarios (MicroBench v1, n=500; MicroBench v2.0, n=1.600). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | MicroBench v1 | MicroBench v2.0 | Reading | Knowledge | Reasoning | Instructions | Conversation | Honesty | Consistency | Generation |
|---|---|---|---|---|---|---|---|---|---|---|
| Mima 2 Photon Base | no disponible | 25,0 % | 38,0 % | 43,0 % | 20,0 % | 56,0 % | 0,0 % | 0,0 % | 4,0 % | 39,0 % |
| Mima 2.1 Base (HQ-CPT) | 42,2 % | 28,3 % | 36,5 % | 42,5 % | 23,5 % | 37,5 % | 12,5 % | 0,0 % | 34,0 % | 40,0 % |
| Mima 2.1 Base (MidTrain) | 44,0 % | 26,5 % | 33,5 % | 42,0 % | 23,0 % | 30,0 % | 18,5 % | 0,0 % | 23,5 % | 41,5 % |

Desglose de la version MidTrain en MicroBench v1: temel_genel_kultur 62,0 %, okudugunu_anlama 44,0 %, turkce_dil_ve_yazim 51,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,4 M de parametros ocupan aproximadamente 70 MB); en fp16, unos 35 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; funciona tambien en CPU y en iGPU.
- Cabe holgadamente en cualquier GPU consumer, incluso en Raspberry Pi o moviles via ONNX (el autor publica una version Preview en ONNX).
- Opciones de despliegue: PyTorch nativo (pesos .pt); no se documentan pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion manual. vLLM y TGI no estan soportados de forma nativa para este formato y tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la inferencia en CPU deberia ser de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos publicados de benchmarks estandar para establecer una comparativa rigurosa con alternativas. A continuacion se comparan caracteristicas estructurales con otros SLM de rango similar, sin cifras de rendimiento verificables.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mima 2.1 Photon 15M Base | 17,4 M | 512 | tr | Apache 2.0 | .pt |
| Mima 2 Photon 15M (generacion anterior) | ~17 M | 512 | tr | Apache 2.0 | .pt |
| SmolLM-135M | 135 M | 2.048 | en (multilingue limitado) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF |

La comparativa de rendimiento con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin afinado por instrucciones: no responde a ordenes ni mantiene conversaciones de forma fiable; la dimension Conversation puntua solo 18,5 %.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o dialogos multi-turno extensos.
- Riesgo elevado de alucinacion: con 17,4 M de parametros y un corpus de entrenamiento de decenas de millones de tokens, el conocimiento factual es muy limitado y propenso a errores.
- Honestidad calibrada a 0,0 % en MicroBench v2.0: el modelo no muestra capacidad de reconocer incertidumbre ni de abstenerse.
- Sesgos: el corpus se compone de textos STEM, curriculo escolar y enciclopedias turcas; puede reproducir sesgos presentes en esas fuentes, aunque no se documentan analisis especificos.
- Idioma: entrenado exclusivamente en turco; su uso en castellano u otros idiomas producira resultados degenerados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y el bajo rendimiento desaconsejan su uso en produccion orientada a usuario final.
- Los benchmarks publicados son propietarios del autor (MicroBench v1 y v2.0) y no permiten comparacion directa con el ecosistema estandar.
- El formato de pesos .pt requiere conversion para stacks de inferencia habituales (llama.cpp, vLLM, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-2.1-Photon-15m-Base
- Modelo Preview (ONNX + PyTorch): https://huggingface.co/root-sys-n/Mima-2.1-Photon-15m-Preview
- Demo en navegador (Space): https://huggingface.co/spaces/root-sys-n/Mima-2-Photon
- Generacion anterior: https://huggingface.co/root-sys-n/Mima-2-Photon-15m
