# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB

## Resumen

Mistral-5-Nano-LookAtMyQuant-32GB es una cuantizacion agresiva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario shinmegamiboson. Se trata de una mezcla de expertos (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, disenada para reducir el peso residente de 58,24 GB a 32,46 GB (34,11 GB en disco), lo que supone un ahorro de memoria del 44 % y permite ejecutarla en Mac con Apple Silicon y en GPUs NVIDIA de 16, 24 y 32 GB mediante streaming de expertos en frio.

El modelo emplea cuantizacion Row Trellis de 2,0 a 3,0 bits por peso en los expertos enrutados de sus 28 capas MoE, cuantizacion Lloyd-Max de 6 bits en las capas densas y la cabeza de salida, y de 8 bits en los pesos de atencion lineal, expertos compartidos y atencion dispersa. La arquitectura alterna ocho capas de atencion dispersa con 32 capas de atencion lineal, lo que reduce drasticamente la cache de inferencia incluso con 131.072 tokens de contexto.

Su relevancia actual radica en que demuestra que un MoE de 95B puede ejecutarse en hardware de consumo con perdida minima de calidad: segun la evaluacion del autor, obtiene un 81,25 % de acierto en 240 intentos de razonamiento y codigo (frente al 77,50 % del original) y mantiene resultados identicos en tareas de recuperacion en contexto largo hasta 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) con atencion hibrida: 8 capas de atencion dispersa de una sola cabeza y 32 capas de atencion lineal; 28 capas MoE |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 131.072 tokens (verificado en evaluacion de recuperacion) |
| Tipos de cuantizacion | Row Trellis 2,0-3,0 bits (expertos enrutados); Lloyd-Max 6 bits (capas densas FFN y cabeza de salida); Lloyd-Max 8 bits (atencion lineal, expertos compartidos, atencion dispersa); BF16 (proyecciones latentes y embeddings); KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Formato propio de LookAtMyQuant (lamq), con presets de memoria; tamano en disco 34,11 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95B parametros totales y 7B activos por token. La innovacion arquitectonica clave es la intercalacion de ocho capas de atencion dispersa de una sola cabeza con 32 capas de atencion lineal. Las 32 capas de atencion lineal almacenan un estado recurrente fijo de 28,4 MB por secuencia, mientras que las ocho capas de atencion dispersa guardan estados KV en FP8 a unos 4,6 KB por token (aproximadamente 0,67 GB por secuencia a 131.072 tokens). Esto reduce el coste de cache en contexto largo en comparacion con un transformer de atencion completa.

La cuantizacion aplicada por el autor usa Row Trellis en los expertos enrutados de las 28 capas MoE y cuantizacion Lloyd-Max escalar en el resto de componentes, manteniendo en BF16 las proyecciones latentes y los embeddings (estos ultimos se leen directamente de disco con `os.pread`, de modo que la tabla de vocabulario no ocupa VRAM). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base recibio RLHF o DPO. El autor menciona un modelo borrador (drafter) para decodificacion especulativa y un codificador de vision Pixtral cuantizado a 5,5 bits, ambos publicados como repositorios separados.

## Capacidades

- Generacion de texto y razonamiento complejo, con modo de razonamiento configurable (presupuesto de hasta 32.768 tokens y esfuerzo de razonamiento ajustable).
- Resolucion de problemas de matematicas, ciencia y programacion: evaluado en AIME 2025, GPQA Diamond y LiveCodeBench v6.
- Recuperacion de informacion en contexto largo hasta 131.072 tokens, incluyendo recuperacion multi-aguja y de tres saltos.
- Capacidades multimodales de vision mediante el codificador Pixtral cuantizado a 5,5 bits (repositorio separado), evaluado en preguntas sobre imagenes reales.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con streaming.
- Decodificacion especulativa opcional mediante modelo borrador (repositorio separado).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Razonamiento matematico y cientifico en local: el modelo obtiene un 93,33 % en AIME 2025 y un 92,50 % en GPQA Diamond en la evaluacion del autor, por lo que es adecuado para asistencia en problemas de competicion y analisis tecnico ejecutado en una estacion de trabajo con GPU de 24-32 GB.
- Generacion y revision de codigo: con un 65,00 % en LiveCodeBench v6 y un presupuesto de razonamiento de 32.768 tokens, puede integrarse en pipelines de revision de codigo o generacion de tests en entornos sin acceso a la nube.
- Analisis de documentos extensos: la ventana de 131.072 tokens y el bajo coste de cache (28,4 MB de estado recurrente mas 0,67 GB de KV a contexto completo) permiten procesar contratos, informes o bases de codigo completas en una sola pasada.
- Extraccion de informacion multi-salto sobre corpus largos: el modelo mantiene un 91,67 % en tareas de tres pistas enlazadas y un 87,50 % en recuperacion a 131.072 tokens, util para busqueda documental y QA sobre repositorios.
- Despliegue en portatiles Apple Silicon: con el preset `24gb_mac` y cache de expertos configurable via `--cache-gb`, permite ejecutar un MoE de 95B en un Mac con 24-32 GB de memoria unificada sin GPU dedicada.
- Servicio de chat compatible con OpenAI en infraestructura propia: `lamq serve` expone un endpoint `/v1/chat/completions` con streaming, apto para sustituir APIs externas en prototipos y entornos con requisitos de privacidad.
- Analisis de graficos y documentos escaneados: con el codificador Pixtral de 5,5 bits, el autor reporta 32 aciertos de 50 en preguntas sobre imagenes reales, empatando con el modelo original, lo que lo hace util para extraccion de datos de capturas y figuras.

## Benchmarks y rendimiento

Evaluacion del autor sobre GPU NVIDIA H100 y H200, comparando el modelo cuantizado de 32 GB con el checkpoint original de Mistral 5 Nano.

Razonamiento y codigo (240 intentos por modelo, presupuesto de 32.768 tokens, temperatura 1,0, min-p 0,005):

| Modelo | Aciertos | Precision global | Precision en respuestas terminadas | Respuestas truncadas |
|---|---:|---:|---:|---:|
| 32 GB | 195 | 81,25 % | 96,06 % | 37 |
| Original | 186 | 77,50 % | 94,90 % | 44 |

| Test | Intentos | Precision 32 GB | Precision original |
|---|---:|---:|---:|
| AIME 2025 | 60 | 93,33 % | 81,67 % |
| GPQA Diamond | 80 | 92,50 % | 87,50 % |
| LiveCodeBench v6 | 100 | 65,00 % | 67,00 % |

| Resultados emparejados | Intentos | Gana 32 GB | Gana original | p-valor McNemar exacto |
|---|---:|---:|---:|---:|
| Todos los intentos | 240 | 17 | 8 | 0,108 |
| Ambos terminados | 188 | 2 | 0 | 0,500 |

Recuperacion factual y contexto largo (decodificacion greedy, esfuerzo de razonamiento bajo):

| Test | Preguntas | Precision 32 GB | Precision original |
|---|---:|---:|---:|
| TriviaQA | 200 | 77,00 % | 80,50 % |
| Encontrar multiples hechos | 12 | 100,00 % | 100,00 % |
| Seguir tres pistas enlazadas | 12 | 91,67 % | 91,67 % |
| Recuperacion a 32.768 tokens | 8 | 100,00 % | 100,00 % |
| Recuperacion a 65.536 tokens | 8 | 100,00 % | 100,00 % |
| Recuperacion a 131.072 tokens | 8 | 87,50 % | 87,50 % |
| Todas las tareas de recuperacion | 24 | 95,83 % | 95,83 % |

Vision: el autor reporta 32 aciertos de 50 en preguntas sobre imagenes reales, empatando con el modelo original, usando el codificador Pixtral de 5,5 bits. La model card disponible se interrumpe en la seccion de lectura de graficos y documentos, por lo que no se dispone de la tabla completa de esa evaluacion.

## Requisitos de hardware

- Peso residente del modelo cuantizado: 32,46 GB en memoria (34,11 GB en disco), frente a 58,24 GB del original.
- Apple Silicon: preset `24gb_mac` con streaming de expertos desde disco; tamano de cache de expertos ajustable con `--cache-gb` (en GB decimales).
- NVIDIA CUDA: presets de 32 GB, 24 GB y 16 GB; los presets pequenos hacen streaming de expertos desde memoria del host, con hasta 12,45 GB de memoria de GPU en el preset de 16 GB. Existe un modelo de 24 GB con preset de 12 GB (requiere LookAtMyQuant 0.8.8 o superior).
- GPUs utilizadas en la evaluacion del autor: NVIDIA H100 y H200, con verificacion de replay exacto de CUDA Graph en los 75 workers de razonamiento.
- Cache en contexto completo (131.072 tokens): 28,4 MB de estado recurrente por secuencia en las 32 capas de atencion lineal mas aproximadamente 0,67 GB de KV en FP8 por secuencia en las 8 capas de atencion dispersa.
- Despliegue: herramienta `lamq` (LookAtMyQuant) instalable desde PyPI (`pip install lookatmyquant` o `pip install 'lookatmyquant[cuda]'`), con subcomandos `generate`, `serve` y `chat`, y servidor compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-32GB | 95B / 7B | 131.072 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (repo de 66,6 GB) | Cuantizado a 32,46 GB; 81,25 % en evaluacion de razonamiento y codigo del autor |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B / 7B | 131.072 tokens | no disponible | Hugging Face | Peso residente de 58,24 GB; 77,50 % en la misma evaluacion |
| Mistral-5-Nano-LookAtMyQuant-24GB | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face | Variante mas agresiva con preset de 12 GB; requiere lamq 0.8.8+ |
| Mistral-5-Nano-LookAtMyQuant-mtp | no disponible | no disponible | no disponible | Hugging Face | Modelo borrador para decodificacion especulativa |
| Mistral-5-Nano-LookAtMyQuant-vision | no disponible | no disponible | no disponible | Hugging Face | Codificador Pixtral cuantizado a 5,5 bits |

No se dispone de datos de benchmarks frente a modelos de otras familias (Llama, Qwen, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion la realiza el propio autor del modelo, sin revision independiente; los resultados deben interpretarse con cautela.
- Caida de 3,5 puntos en TriviaQA (77,00 % frente a 80,50 %), lo que indica cierta perdida de recuperacion factual tras la cuantizacion.
- En LiveCodeBench v6 el modelo cuantizado queda ligeramente por debajo del original (65,00 % frente a 67,00 %).
- Las respuestas truncadas cuentan como incorrectas en la evaluacion de razonamiento; 37 de 240 intentos se truncaron con el modelo de 32 GB, lo que afecta a la precision global.
- La cuantizacion Row Trellis de 2,0-3,0 bits en expertos puede degradar tareas no evaluadas por el autor.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license) con archivo LICENSE.md; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el texto completo antes de desplegar en produccion.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingue.
- El despliegue depende de una herramienta especifica (`lamq`) y de un formato de pesos propio; no hay soporte documentado para ecosistemas estandar como llama.cpp, vLLM u Ollama.
- El modelo requiere streaming de expertos desde disco o memoria del host en GPUs de 16-24 GB, lo que introduce dependencia de la velocidad de almacenamiento y puede afectar a la latencia.
- La seccion de evaluacion de vision y documentos esta incompleta en la model card disponible, por lo que no se dispone de resultados detallados de esa parte.
- Riesgo de alucinacion: no se han publicado tasas especificas; el modelo mantiene un 77,00 % en TriviaQA en modo cerrado, lo que implica un 23 % de respuestas incorrectas en ese conjunto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo borrador (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Codificador de vision: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Variante de 24 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB
- Licencia: archivo LICENSE.md en el repositorio Hugging Face del modelo
- Herramienta de inferencia: LookAtMyQuant, disponible en PyPI (https://pypi.org/project/lookatmyquant/)
- Paper, blog o demo: no disponibles en la informacion proporcionada
