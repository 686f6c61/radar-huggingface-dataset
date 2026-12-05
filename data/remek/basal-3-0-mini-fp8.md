# Remek/basal-3.0-mini-FP8

## Resumen

basal-3.0-mini-FP8 es la version cuantizada en FP8 de basal-3.0-mini, un modelo de 4.757 millones de parametros derivado de speakleash/Bielik-4.5B-v3.0-Instruct y publicado por Remek. No es un modelo conversacional generico: esta especializado en la toma de decisiones tipadas, es decir, en leer un estado y una pregunta y devolver una respuesta seleccionada de un conjunto cerrado, con probabilidades calibradas. Su publico objetivo son pipelines de clasificacion y decision automatizada, no la generacion libre de texto.

La innovacion principal es la lectura bidireccional del prompt: cada token ve el estado y la pregunta completos hasta 4.096 tokens de prompt, lo que mejora la comprension global del contexto frente a la lectura causal habitual. Esta capacidad solo se activa con el servidor propio del autor (basal-serve) y su flag de grafo llama; en llama.cpp u Ollama el modelo se lee de forma causal, con una perdida de calidad medida que el autor documenta en la ficha de los GGUF.

Esta version FP8 esta pensada para GPUs NVIDIA Hopper y Blackwell y se ha cuantizado con ModelOpt en post-entrenamiento, manteniendo en bf16 los embeddings de tokens, la cabeza de salida y las dos primeras y dos ultimas capas del decodificador. Segun el autor, la respuesta principal coincide con el modelo bf16 en el 97,9% de 8.560 decisiones de test retenidas, con una caida de exactitud de solo 0,16 puntos y un incremento del error de calibracion de 0,0019.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Bielik-4.5B-v3.0-Instruct) con lectura bidireccional del prompt hasta 4.096 tokens; lectura causal mas alla |
| Parametros totales | 4.757.260.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt en lectura bidireccional; prompts mas largos se leen de forma causal (longitud maxima total no disponible) |
| Tipos de cuantizacion | FP8 (NVIDIA ModelOpt, post-entrenamiento); embeddings, cabeza de salida y dos primeras y dos ultimas capas en bf16; existen GGUF del modelo base |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,2 GB); GGUF disponible en la variante del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Bielik-4.5B-v3.0-Instruct, un transformer decoder-only de 4,5B parametros orientado al polaco. Sobre esa base, basal-3.0-mini introduce un regimen de lectura bidireccional: durante los primeros 4.096 tokens del prompt, cada token atiende al estado y a la pregunta completos, de modo que la representacion de la decision integra todo el contexto en lugar de construirse solo de izquierda a derecha. Los prompts que exceden ese limite se procesan de forma causal. La salida se estructura como una decision tipada con probabilidades, lo que permite usar el modelo como clasificador calibrado y no solo como generador.

La cuantizacion FP8 se aplica en post-entrenamiento con NVIDIA ModelOpt. El autor preserva en bf16 los componentes mas sensibles (embeddings de tokens, cabeza de salida y las dos primeras y dos ultimas capas del decodificador) para limitar la degradacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la construccion del modelo base.

## Capacidades

- Decision tipada: dado un estado y una pregunta, devuelve una de las respuestas de un conjunto cerrado con probabilidades calibradas.
- Clasificacion con calibracion: el autor reporta un error de calibracion de +0,0019 frente al modelo bf16 sobre 8.560 decisiones de test.
- Lectura bidireccional del contexto hasta 4.096 tokens de prompt, lo que permite razonar sobre estados largos y preguntas con multiples condiciones.
- Generacion de texto conversacional heredada del modelo base Bielik-4.5B-v3.0-Instruct.
- Multilinguee limitado a polaco e ingles.
- Procesamiento por lotes de multiples preguntas por peticion (el benchmark del autor mide 16 preguntas por request).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta de clasificacion con las categorias posibles, y devuelve la categoria con probabilidad calibrada, lo que permite derivar a un humano cuando la confianza es baja.
- Moderacion de contenido: clasificacion binaria o multiclase de mensajes con umbrales ajustados gracias a la calibracion, integrable en un pipeline de pre-moderacion antes de la revision humana.
- Triaje en atencion al cliente: decision entre respuestas predefinidas (reembolso, escalado, informacion) a partir del historial de la conversacion, con latencias de 10,6 ms en estados cortos sobre una H100.
- Evaluacion de riesgo en formularios: lectura de un estado estructurado (campos, condiciones) y seleccion de la decision de riesgo entre opciones cerradas, aprovechando la lectura bidireccional para contextos de hasta 4.096 tokens.
- Clasificacion de documentos en polaco e ingles: asignacion de etiquetas a fragmentos largos en flujos de gestion documental, con la ventaja de que el modelo base esta entrenado especificamente para el polaco.
- Servicio de decisiones por lotes: con 8 clientes y 16 preguntas por peticion el autor mide 200,7 decisiones por segundo y una latencia p50 de 628,9 ms, adecuado para procesos batch de scoring.
- Sustitucion de modelos bf16 en produccion: al coincidir en el 97,9% de las decisiones con el modelo bf16, permite reducir el coste de GPU manteniendo el comportamiento del sistema original.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 8.560 decisiones de test retenidas, comparando la version FP8 con el modelo bf16:

| Metrica | FP8 | bf16 | Diferencia |
|---|---|---|---|
| Coincidencia de la respuesta principal | 97,9% | referencia | -2,1 pt |
| Coincidencia con margen bf16 >= 0,2 | 99,6% | referencia | -0,4 pt |
| Exactitud | 0,8765 | 0,8782 | -0,16 pt |
| Error de calibracion | +0,0019 | referencia | +0,0019 |

Rendimiento en una H100 80GB con `--mode fp8 --llama-graph on --template-prefix off`:

| Carga | Decisiones/s | Latencia p50 |
|---|---|---|
| 1 cliente, estados cortos | 89,3 | 10,6 ms |
| 1 cliente, estados largos | 11,1 | 93,9 ms |
| 16 clientes | 185,9 | 83,7 ms |
| 64 clientes | 196,8 | 311,7 ms |
| 8 clientes, 16 preguntas por peticion | 200,7 | 628,9 ms |
| 32 clientes x 1.000 peticiones (prueba de carga) | 140,5 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 5,2 GB en safetensors FP8; en la practica se necesita algo mas de 6 GB para pesos y overhead, aunque el autor solo documenta mediciones en H100 80GB.
- GPU recomendadas: NVIDIA Hopper (H100) y Blackwell, que son las arquitecturas soportadas por la cuantizacion FP8 de ModelOpt. El autor mide sobre una H100 80GB.
- GPU de consumo: no se documenta soporte en RTX 4090 ni en otras GPU consumer; el modo FP8 depende de las instrucciones FP8 de Hopper y Blackwell, por lo que en Ada o anteriores habria que recurrir a los GGUF del modelo base.
- Despliegue: servidor propio basal-serve con `--mode fp8 --llama-graph on`; sin el flag de grafo llama el servidor no arranca. llama.cpp y Ollama solo leen el modelo de forma causal y, por tanto, no reproducen la lectura bidireccional.
- Libreria: basal-engine 3.0.3 (extra `fp8`), instalable desde el tag v3.0.3 del repositorio de GitHub del autor, con torch 2.11.0 y CUDA 12.8.
- Latencia y throughput: ver tabla de benchmarks; 89,3 decisiones/s y 10,6 ms p50 con un cliente en estados cortos, y hasta 200,7 decisiones/s con 8 clientes y 16 preguntas por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-3.0-mini-FP8 | 4,76B | 4.096 tokens en lectura bidireccional | Decision tipada calibrada, FP8 | Apache 2.0 | Hugging Face, 18 descargas |
| basal-3.0-mini (bf16) | 4,5B | 4.096 tokens en lectura bidireccional | Decision tipada calibrada, bf16 | Apache 2.0 | Hugging Face (referencia del autor) |
| speakleash/Bielik-4.5B-v3.0-Instruct | 4,5B | no disponible | Modelo conversacional generalista en polaco | no disponible | Hugging Face (modelo base) |
| GGUF de basal-3.0-mini | 4,5B | lectura causal | Decision tipada con perdida de calidad documentada | Apache 2.0 | Hugging Face |

La comparativa con clasificadores especializados de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La lectura bidireccional solo funciona con basal-serve y el flag `--llama-graph on`; en llama.cpp, Ollama y otros runners el modelo se lee de forma causal y pierde parte de su ventaja, con un coste que el autor remite a la ficha de los GGUF.
- La cuantizacion FP8 exige GPUs Hopper o Blackwell; no hay soporte documentado para GPU consumer ni para hardware AMD.
- El modelo esta pensado para decisiones sobre conjuntos cerrados de respuestas; su uso como generador libre de texto no esta validado por el autor.
- Idiomas limitados a polaco e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y de sesgos heredados del modelo base Bielik, no evaluado en la informacion disponible.
- La calibracion reportada (+0,0019 de error) se midio sobre un conjunto de test concreto de 8.560 decisiones; puede no transferirse a otras distribuciones de datos.
- El proyecto tiene muy poca traccion (18 descargas, 0 likes) y depende de una libreria propia mantenida por un unico autor, lo que supone un riesgo de mantenimiento para produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Bielik, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-3.0-mini-FP8
- Modelo base en bf16: https://huggingface.co/Remek/basal-3.0-mini
- Modelo de partida: https://huggingface.co/speakleash/Bielik-4.5B-v3.0-Instruct
- Repositorio del motor: https://github.com/rkinas/basal
- Tag del motor usado: https://github.com/rkinas/basal/archive/refs/tags/v3.0.3.tar.gz
