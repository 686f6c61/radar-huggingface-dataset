# SLM-Records/Quazim0t0__Byrne-100M-Ultra-MC

## Resumen

Byrne-100M-Ultra-MC es un modelo de lenguaje de 114 M de parametros desarrollado por Quazim0t0 y publicado bajo el perfil SLM-Records. Se trata de un transformer con bucles (looped transformer) de la familia SpikeWhale v2 / Byrne, al que se le anade una rama paralela de memoria denominada Memory Cache (MC) y atencion con Multi-head Latent Attention (MLA). El objetivo es explorar cuanto contexto de largo alcance puede recuperar un modelo pequeno sin aumentar de forma significativa el coste de inferencia.

El modelo se entrena desde cero sobre una mezcla de web, codigo y matematicas, y despues pasa por fases de SFT y DPO; los tres checkpoints estan en el repositorio. Es relevante porque el autor publica pruebas empiricas de que la rama Memory Cache mejora el recall a larga distancia (de +4 % a 64 tokens hasta +16 % a 760 tokens) y reduce la entropia cruzada de texto normal en 0,099 nats, sin necesitar ampliar los gates entrenados.

Conviene ajustar expectativas: es un modelo pequeno, con ingles fluido y formato de chat simple, debil en codigo y razonamiento multi-paso. Su interes es de investigacion sobre arquitecturas de memoria y eficiencia, no como sustituto de un LLM de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer, SpikeWhale v2 / Byrne) con rama paralela Memory Cache y atencion MLA |
| Parametros totales | 114 M (segun la model card; alcance del recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en las pruebas de recall de Byrne; 2048 tokens en pruebas sobre Fly / BioWhale-Fly100 |
| Tipos de cuantizacion | GGUF (formato listado en tags); no se detallan niveles concretos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), safetensors y GGUF |
| Tamano del repositorio | 3,9 GB |
| Pipeline | text-generation |
| Libreria | pytorch |

## Arquitectura y entrenamiento

El modelo combina tres elementos: un transformer con bucles (SpikeWhale v2 / Byrne) de 114 M de parametros, atencion Multi-head Latent Attention (MLA) y una rama paralela de Memory Cache que mantiene estado entre segmentos. La rama MC procesa segmentos de 256 tokens y se actualiza con los tokens no enmascarados; el autor corrigio en septiembre de 2026 varios errores de ejecucion (mascaras causales con padding, continuacion de cache con varios tokens a la vez, NaN en objetivos vacios, caches innecesarias en entrenamiento).

El entrenamiento se realizo desde cero sobre una mezcla de datos web, codigo y matematicas, seguido de una fase de SFT y otra de DPO con plantilla de roles atomica (`<|im_start|><|user|>...<|im_end|>`). Los tres checkpoints estan incluidos en el repositorio. En las pruebas de recall, la MC mejora la prediccion de pasajes repetidos tras D tokens de distancia: +0,068 nats con D=64, +0,135 con D=256, +0,174 con D=512 y +0,194 con D=760, y baja la entropia cruzada de texto en 0,099 nats. Ampliar los gates x1,25 o x1,5 no mejora el largo alcance y empeora ligeramente el CE. En el experimento relacionado On-Fly-Jev-v2 (contexto de 2048), el recall a 1400-1760 tokens cae a casi cero sin MC (0,002-0,004) y sube a 0,057-0,059 con MC.

## Capacidades

- Generacion de texto en ingles con fluidez y formato de chat basico.
- Razonamiento limitado: el autor documenta que en preguntas de tipo "cuantos pasajeros tiene el autobus" el modelo llega a 29 en lugar de 44 y continua con calculos inconsistentes.
- Codigo y matematicas: debil, segun la propia model card.
- No es una base de conocimiento: el autor lo declara explicitamente.
- Soporte de plantilla de chat con tokens de rol (`<|im_start|>`, `<|user|>`, `<|assistant|>`, `<|im_end|>`).
- Memory Cache para recuperacion de contexto largo (probada con pasajes repetidos de wikitext-103).
- Tool calling / function calling: no disponible (no se menciona).
- Agentes y multi-step reasoning: no disponible.
- Multilingue: no; solo ingles.
- Otros modos (thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre mecanismos de memoria en LLMs pequenos: el checkpoint base (step 62.000) permite reproducir el experimento de recall con `python recall_mc_byrne.py checkpoints/base_62k.pt` y comparar configuraciones de gates de MC.
- Evaluacion de arquitecturas hibridas con MLA y cache segmentada: util como banco de pruebas a escala 100 M para medir el efecto de la memoria sobre el coste de inferencia.
- Prototipado de chat basico en ingles en demostraciones locales: con los tokens de rol correctos se obtienen respuestas coherentes aunque superficiales, adecuado para validar pipelines de SFT/DPO.
- Desarrollo y depuracion de codigos de atencion causal y mascaras: el repositorio incluye tests de mascaras, continuacion con cache y gradientes finitos que sirven como referencia tecnica.
- Estudio de plantillas de roles y su impacto en la instruccion: el autor documenta la discrepancia entre la plantilla atomica usada en SFT/DPO y los helpers de chat que usan nombres literales `user`/`assistant`.
- Educacion y surfacto tecnico: mostrar de forma reproducible como una rama de memoria reduce la entropia cruzada de texto y mejora el recall a larga distancia, con cifras y scripts incluidos.

## Benchmarks y rendimiento

| Prueba (base_62k.pt, contexto 1024, 8 muestras) | D=64 | D=256 | D=512 | D=760 | CE texto |
|---|---|---|---|---|---|
| MC activo (entrenado) | 1,869 | 1,787 | 1,669 | 1,408 | 2,192 |
| MC desactivado | 1,801 | 1,652 | 1,495 | 1,214 | 2,292 |
| Ganancia de MC | +0,068 | +0,135 | +0,174 | +0,194 | -0,099 |
| Gates x1,25 | 1,876 | 1,791 | 1,669 | 1,406 | 2,194 |
| Gates x1,5 | 1,884 | 1,795 | 1,668 | 1,406 | 2,198 |

Puntuacion en nats, mayor es mejor; CE en nats, menor es mejor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el autor no publica tamanos de pesos ni requisitos; con 114 M de parametros en precision completa serian aproximadamente 0,5 GB, pero es una estimacion no verificada y el recuento de parametros no esta confirmado).
- GPU recomendadas: no disponible; por escala, el modelo cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: probablemente si en GPUs con unos pocos GB de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: el repositorio incluye codigo propio (`model_v2.py`, scripts de generacion) y pesos GGUF; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: microbenchmark de la rama MC de 16 tokens: 2,20 ms antes y 0,64 ms despues del cambio de prefijos cortos. El autor aclara que es un microbenchmark de la rama, no una aceleracion del modelo completo. No hay datos de throughput total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Byrne-100M-Ultra-MC | 114 M (no verificado) | 1024 (2048 en variante Fly) | Looped transformer + MLP + Memory Cache | Apache-2.0 | HF (0 descargas, 0 likes) |
| On-Fly-Jev-v2 / BioWhale-Fly100 | no disponible | 2048 | SpikeWhale dal oMC, tronco distinto | no disponible | mencionado en la model card |
| Alternativas 100 M de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan modelos comparables adicionales en la informacion disponible; las comparaciones directas con otros LM de ~100 M (por ejemplo, familias tipo TinyLlama o SmolLM) no aparecen en la ficha y no se incluyen datos no verificados.

## Limitaciones y advertencias

- Modelo pequeno: la propia model card indica ingles fluido y formato de chat simple, debil en codigo y razonamiento multi-paso, y no es una base de conocimiento.
- Alucinacion y errores de calculo demostrados: el caso del autobus (29 pasajeros en lugar de 44) y calculos inconsistentes; alzar el limite de generacion a 512 tokens no corrigio las respuestas.
- Discrepancia de plantilla: la plantilla atomica de SFT/DPO no coincide con los helpers de chat, que usan `user` y `assistant` literales; usar la plantilla incorrecta degrada el comportamiento.
- El scorer automatico de generaciones solo comprueba palabras clave y puede dar por buenas respuestas incorrectas; el autor recomienda tratar el texto guardado como evidencia.
- El campo `val_loss` guardado era un valor de entrenamiento, no de validacion; una explicacion previa sobre un SFT loss cuatro veces mas bajo era incorrecta.
- Contexto limitado: las pruebas de recall de este checkpoint son a 1024 tokens; las cifras de 2048 corresponden a otra variante (Fly / BioWhale-Fly100), no son directement comparables.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de las condiciones; no se detallan restricciones adicionales.
- Descargas y likes a cero en el momento de la ficha: el modelo no esta validado por la comunidad.
- El alcance del recuento de parametros no esta verificado; no debe usarse para inferir tamanos de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Quazim0t0__Byrne-100M-Ultra-MC
- Chat preview (Space): https://huggingface.co/spaces/Quazim0t0/Byrne-100M-UltraX-MC-Chat
- arXiv: https://arxiv.org/abs/2511.20849
- arXiv: https://arxiv.org/abs/2602.24281
