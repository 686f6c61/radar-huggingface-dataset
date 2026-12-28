# psychometrics-ai/seedling-326m-a124m-moe-seed2026

## Resumen

Seedling 326M-A124M MoE (seed 2026) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por psychometrics-ai como parte de la suite Seedling, un experimento controlado para investigacion psicometrica de arquitecturas de lenguaje. El modelo tiene 326,6 millones de parametros totales con 124,8 millones activos por token y fue entrenado sobre 20.000 millones de tokens de FineWeb y FineWeb-Edu en proporciones iguales.

Su relevancia reside en el diseno experimental: forma parte de un conjunto de cuatro modelos identicos en datos, orden de entrenamiento, tokenizador y configuracion, que solo difieren en la semilla aleatoria de los pesos iniciales (1974, 2012, 2015 y 2026). Esto permite estudiar la variabilidad inducida por la inicializacion en el comportamiento del modelo a lo largo del entrenamiento. El repositorio conserva 87 checkpoints intermedios desde la inicializacion hasta los 20B de tokens.

La arquitectura es un decoder estilo Llama con atencion de consulta agrupada (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm y SwiGLU, con enrutamiento de cada token a dos de ocho expertos por capa. La longitud de contexto es de 1.024 tokens y el modelo esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama con MoE (2 de 8 expertos por capa), GQA, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 326.560.512 (326,6M) |
| Parametros activos | 124,8M |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder de 12 capas con dimensiones de embedding de 768, 12 cabezas de atencion y 4 cabezas clave/valor (GQA). Cada capa aplica un bloque MoE que enruta cada token a 2 de 8 expertos, lo que resulta en aproximadamente 124,8M de parametros activos de los 326,6M totales. Emplea RoPE para posiciones, RMSNorm para normalizacion y SwiGLU como funcion de activacion en las capas feed-forward.

El entrenamiento consumio 20.000 millones de tokens mezclando FineWeb y FineWeb-Edu al 50%, con un tokenizador BPE a nivel de byte entrenado sobre OpenWebText (compartido por toda la suite Seedling). Se realizaron 76.293 pasos de 262.144 tokens cada uno con AdamW (weight decay 0,1; betas 0,9 y 0,95), calentamiento lineal hasta 0,0006 durante 200 pasos y decaimiento coseno hasta 0,00006. El entrenamiento se ejecuto en una NVIDIA H100 80GB HBM3 durante 27,63 horas, con un coste estimado de 121,28 USD. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con decoder autorregresivo.
- Razonamiento basico y tareas de sentido comun (HellaSwag 46,6%, PIQA 68,6%).
- Comprension gramatical (BLiMP 80,4%).
- Aritmetica elemental y matemáticas graduadas (16,7% en formato escrito, 41,7% en seleccion).
- Prediccion de siguiente elemento en secuencia (90,9%).
- Capacidad de continuacion de texto con contexto de hasta 1.024 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion psicometrica de arquitecturas: el modelo y sus tres variantes de semilla permiten medir la varianza en el comportamiento del modelo atribuible unicamente a la inicializacion de pesos, util para estudios de reproducibilidad en IA.
- Analisis de dinamica de entrenamiento: los 87 checkpoints permiten trazar como emergen capacidades concretas (gramatica, sentido comun, aritmetica) a lo largo de los 20B de tokens y correlacionarlas con la perdida de validacion.
- Experimentos de scaling y comparacion controlada: al compartir tokenizador, datos y orden con otros modelos de la suite Seedling, sirve como linea base para comparar arquitecturas (MoE frente a densas) en igualdad de condiciones.
- Evaluacion de tecnicas de interpretabilidad: el tamano reducido (326,6M totales, 124,8M activos) y el contexto de 1.024 tokens lo hacen manejable para analisis de activaciones y estudio de enrutamiento de expertos en un modelo MoE real.
- Prototipado de pipelines de generacion de texto: con licencia MIT y 124,8M de parametros activos puede ejecutarse localmente para pruebas de generacion y perplexity en tareas de dominio ingles.
- Docencia y formacion en modelos MoE: la relacion 2 de 8 expertos con arquitectura Llama clasica facilita explicar el funcionamiento de enrutamiento disperso y GQA en un modelo pequeno.
- Clasificacion y puntuacion de texto en ingles: las puntuaciones de BLiMP (80,4%) y PIQA (68,6%) lo hacen util como modelo de referencia para tareas de juicio linguistico simple en investigacion.

## Benchmarks y rendimiento

Metricas del checkpoint final (`20B`, el de menor perdida de validacion):

| Medida | Valor |
|---|---|
| Perdida de validacion | 2,992 |
| Perplexity de validacion | 19,927 |
| WikiText-2 bits per byte (zero-shot, 62 articulos) | 0,907 (menor es mejor) |

Precision en tareas de evaluacion (mayor es mejor):

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 16,7% |
| Matematicas graduadas, opcion multiple | 3 | 60 | 41,7% |
| Siguiente en una secuencia | 3 | 33 | 90,9% |
| Siguiente primo | 3 | 21 | 14,3% |
| Gramatica (BLiMP) | 0 | 3.350 | 80,4% |
| Ultima palabra (LAMBADA) | 0 | 500 | 36,4% |
| Final de historia (HellaSwag) | 0 | 500 | 46,6% |
| Sentido fisico (PIQA) | 0 | 500 | 68,6% |
| Ciencia (ARC-Easy) | 0 | 500 | 51,6% |

BLiMP cubre 50 pares de frases por subtest en 67 subtests. LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items. HellaSwag cubre solo ActivityNet; HellaSwag y PIQA usan precision normalizada por longitud. La model card incluye una comparativa grafica frente a dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de precision, pero los valores numericos de esa comparativa no se proporcionan en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 326,6M de parametros totales en fp16/bf16 se requieren aproximadamente 0,65 GB solo de pesos; en cuantizacion int8 unos 0,33 GB y en int4 unos 0,17 GB, mas memoria para KV cache (contexto de 1.024 tokens, GQA con 4 cabezas KV).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (libreria principal), text-generation-inference (etiqueta tgi en el repo), endpoints compatibles; llama.cpp y Ollama no se documentan.
- Latencia y throughput: no disponibles. El entrenamiento completo en 1x H100 80GB HBM3 tardo 27,63 horas a 262.144 tokens por paso en 76.293 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Idiomas | Rendimiento (WikiText-2 bpb / PIQA) |
|---|---|---|---|---|---|---|
| Seedling 326M-A124M MoE seed2026 | 326,6M | 124,8M | 1.024 | MIT | en | 0,907 bpb / 68,6% PIQA |
| Seedling 326M-A124M MoE (seed 1974) | 326,6M | 124,8M | 1.024 | MIT | en | no disponible en la informacion |
| Seedling 326M-A124M MoE (seed 2012) | 326,6M | 124,8M | 1.024 | MIT | en | no disponible en la informacion |
| Seedling 326M-A124M MoE (seed 2015) | 326,6M | 124,8M | 1.024 | MIT | en | no disponible en la informacion |

La model card menciona comparaciones graficas con dos tamanos de GPT-2, SmolLM2 y Pythia, pero no proporciona los valores numericos en el texto; por tanto, la comparativa cuantitativa con esos modelos no esta disponible.

## Limitaciones y advertencias

- El rendimiento en tareas de razonamiento es bajo: 0% en la tabla del 9, 14,3% en siguiente primo y 16,7% en matematicas escritas, lo que limita su uso en aplicaciones que requieran calculo fiable.
- LAMBADA 36,4% y HellaSwag 46,6% indican capacidades de comprension y sentido comun por debajo de modelos de referencia de mayor tamano.
- Longitud de contexto muy corta (1.024 tokens), inadecuada para conversaciones multi-turno largas o documentos extensos.
- Solo soporta ingles; cualquier uso en castellano u otros idiomas requerira evaluacion adicional y probablemente rendira mal.
- Riesgo de alucinacion no cuantificado en la informacion disponible; tema de investigacion esperable en un modelo de 20B tokens de entrenamiento.
- Sesgos: los datos FineWeb y FineWeb-Edu derivan de contenido web en ingles y pueden heredar sesgos de dichas fuentes; no hay documentacion de mitigacion.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se documenta ninguna garantia ni soporte.
- El repositorio principal ocupa 113,6 GB por los 87 checkpoints en ramas; cargar el modelo requiere especificar revision o descargar solo la rama `main`.
- El enrutamiento MoE introduce variabilidad en la inferencia dependiendo de la implementacion (no se documenta si hay comportamiento no determinista).
- No se documenta soporte de tool calling ni modo de razonamiento, por lo que no es adecuado como modelo para agentes.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026
- Checkpoint de continuacion de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026-training
- Variante seed 1974: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe
- Variante seed 2012: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012
- Variante seed 2015: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb/FineWeb-Edu (Penedo et al., 2024): https://arxiv.org/abs/2406.17557
- Tokenizador OpenWebText (Gokaslan & Cohen, 2019): http://Skylion007.github.io/OpenWebTextCorpus
