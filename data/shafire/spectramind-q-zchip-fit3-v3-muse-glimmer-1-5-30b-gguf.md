# shafire/SpectraMind-Q-ZChip-Fit3-V3-Muse-Glimmer-1.5-30B-GGUF

## Resumen
SpectraMind-Q ZChip Fit3 V3 Muse Glimmer 1.5 30B GGUF es un modelo de generacion de texto en formato GGUF, publicado por el usuario shafire (Shafaet Brady Hussain, TalkToAI), derivado por finetune del modelo oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF. Se distribuye como un unico archivo de 9,37 GB (8,72 GiB) pensado para ejecucion local y offline con llama.cpp, sin adaptadores ni lanzadores en Python adicionales.

El modelo esta orientado a matematicas y razonamiento logico en ingles, con un ajuste especifico llamado Fit3 (actualizacion de atencion) y normalizacion ZChip. Segun la model card, obtuvo 69/72 respuestas exactas en un conjunto propio de 72 preguntas de matematicas y logica, con una mediana de 8,10 segundos de respuesta en una Tesla T4 para el subconjunto de 48 preguntas.

Su relevancia es limitada pero concreta: es un artefacto de investigacion empaquetado para inferencia local en hardware modesto (aunque exige mas de 8 GB para cargar todo en VRAM), con licencia Apache 2.0 y plantilla de chat Jinja embebida. No hay datos publicados de arquitectura base, entrenamiento ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer 1.5 30B; sin detalle de arquitectura en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 2048`, sin confirmar como maximo oficial) |
| Tipos de cuantizacion | Mezcla de precisiones; matrices de atencion de las capas 40-51 en Q8_0, resto en precision mixta; parte de una base Ora de 2,5 bpw |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo de 9,37 GB / 8,72 GiB) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura del modelo base Muse-Glimmer 1.5 30B (transformer, MoE, hibrido, etc.), su numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

Lo que si documenta la model card es el proceso de ajuste aplicado por el autor: se parte del GGUF de 2,5 bpw de oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF, se fusiona la actualizacion calibrada V2 en 48 matrices de atencion BF16 correspondientes a las capas 40-51 y se almacenan en Q8_0, manteniendo el resto del modelo en precision mixta. Las escalas de salida provienen de una simulacion clasica. La plantilla de chat, el tokenizador y la normalizacion ZChip van embebidos en el archivo, y la plantilla usa por defecto un esfuerzo de razonamiento bajo, mapeado a fuerza 2. No se especifica si la fusion implico reentrenamiento con datos nuevos o solo recalibracion de pesos.

## Capacidades
- Generacion de texto conversacional en ingles, con soporte de chat multi-turno mediante plantilla Jinja embebida.
- Razonamiento matematico y logico: la model card reporta 23/24 en matematicas y 22/24 en logica en su conjunto de prueba de 48 preguntas.
- Ejecucion local offline con llama.cpp y llama-server, sin dependencias Python adicionales.
- Ajuste de esfuerzo de razonamiento por defecto (bajo, mapeado a fuerza 2) configurable desde la plantilla.
- Compatible con endpoints (tag `endpoints_compatible`).
- Sin capacidades multimodales: el modelo es explicitamente solo texto (`text-only`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso verificado.

## Casos de uso
- **Asistencia en calculo y aritmetica local:** util para responder preguntas numericas sencillas y problemas de matematicas de nivel escolar en entornos sin conexion, aprovechando que el modelo esta empaquetado en un unico GGUF y su rendimiento reportado en pruebas aritmeticas y logicas.
- **Prototipado de chat offline:** un desarrollador puede lanzar `llama-server` con la plantilla embebida y probar conversaciones en local en una Tesla T4 o GPU superior, sin adaptadores externos ni codigo de pegamento.
- **Investigacion reproducible de cuantizacion:** investigadores que estudian tecnicas de cuantizacion mixta (Q8_0 en capas de atencion, bpw bajo en el resto) pueden usar este fixture para comparar con los modelos Ora GGUF y EXL3, que documentan resultados pareados en la model card.
- **Evaluacion de razonamiento logico acotado:** como pieza de evaluacion en pipelines de pruebas de logica booleana o acertijos formales, con la advertencia de que el conjunto de evaluacion del autor (72 preguntas) no es una validacion ciega.
- **Generacion de texto en ingles en hardware con 12-16 GB de VRAM:** cuando se requiere un modelo de ~28B parametros en cuantizacion mixta y no hay acceso a API externa, el GGUF se puede cargar en una RTX 4090 o Tesla T4 con offload parcial.
- **Entrenamiento y experimentacion sobre el linaje Muse Glimmer:** el modelo puede servir de base para mas ajustes GGUF que preserven la plantilla Jinja y la normalizacion ZChip ya integradas.

## Benchmarks y rendimiento

| Modelo | Decode tok/s | Mediana de respuesta | Matematicas | Logica | Exactas |
|---|---:|---:|---:|---:|---:|
| Fit3 V3 | 8,70 | 8,10 s | 23/24 | 22/24 | 45/48 |
| Ora GGUF | 10,61 | 8,30 s | 20/24 | 15/24 | 35/48 |
| Ora EXL3 | 12,25 | 8,94 s | 23/24 | 17/24 | 40/48 |

Datos adicionales de la model card:
- Conjunto total de 72 preguntas: Fit3 V3 obtuvo 69/72 respuestas exactas y Ora GGUF 55/72. El segundo conjunto de 24 preguntas se uso para seleccionar la plantilla de la release y no es una validacion ciega.
- V3 genero menos tokens que Ora EXL3 en las mismas peticiones (2.815 frente a 3.743), lo que explica su menor latencia mediana aunque su tasa de decodificacion cruda sea inferior.
- V3 alcanzo el limite de 96 tokens en 3 de 48 peticiones.
- Pruebas realizadas con llama.cpp b13368 en Kaggle Tesla T4; el Ora EXL3 original se ejecuto con ExLlamaV3 en otra sesion, con diferencias de runtime, tokenizacion y plantilla.
- El primer candidato V3 era 0,88 s mas rapido en mediana en las primeras 48 preguntas pero respondio 8 menos correctamente en el conjunto de 72; se eligio la variante B por precision.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM minima estimada: el archivo solo ocupa 8,72 GiB antes de overhead de runtime y memoria de contexto; una GPU de 8 GB no puede cargarlo completamente en VRAM, por lo que se necesita offload parcial a CPU o una GPU mayor.
- GPU recomendadas: Tesla T4 con offload o GPU de 12-16 GB o superior (RTX 4090, A100, H100); en T4 el rendimiento medido es de 8,70 tok/s de decodificacion con la configuracion usada.
- Cabe en GPU consumer de gama alta: RTX 3090/4090 (24 GB) lo cargan completo con margen para contexto; en GPUs de 8 GB el autor no midio rendimiento para V3.
- Despliegue: llama.cpp (probado con build b13368), llama-server con `--jinja` para activar la plantilla de chat; tambien es compatible con endpoints. No se proporcionan instrucciones para vLLM, TGI, Ollama ni ExLlamaV3.
- Latencia y throughput: 8,70 tok/s de decodificacion y mediana de 8,10 s de respuesta en Tesla T4 (48 preguntas, limite de 96 tokens); la mediana incluye procesamiento de prompt tras calentamiento. No se reprodujo la latencia subsegundo de la variante V1.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento (conjunto propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SpectraMind-Q ZChip Fit3 V3 | 27,85B (metadatos) | GGUF, 9,37 GB | No disponible | 69/72 exactas en 72 preguntas; 8,70 tok/s en T4 | Apache 2.0 | Hub de Hugging Face (0 descargas, 0 likes) |
| Ora GGUF (Muse-Glimmer-1.5-30B-Ora-GGUF) | No disponible | GGUF | No disponible | 55/72 exactas en 72 preguntas; 10,61 tok/s en T4 | No disponible en la informacion proporcionada | Hugging Face, modelo base |
| Ora EXL3 (1,9 bpw) | No disponible | EXL3 (ExLlamaV3) | No disponible | 40/48 exactas en 48 preguntas; 12,25 tok/s en T4 | No disponible en la informacion proporcionada | Hugging Face |

No hay modelos comparables de terceros con datos publicados en la informacion disponible; la comparativa se limita al linaje directo del modelo.

## Limitaciones y advertencias
- Sesgos desconocidos: no se documentan analisis de sesgos ni evaluaciones de seguridad.
- Riesgo de alucinacion: los conjuntos de prueba son muy pequenos (48 y 72 preguntas) y de autoria propia; el autor advierte explicitamente de que no pueden establecer la calidad general del modelo.
- Limitacion de idioma: solo ingles; no hay soporte verificado para castellano ni otros idiomas.
- Contexto: no se declara la longitud maxima de contexto; la demostracion usa 2048 tokens, pero no se confirma como limite oficial.
- Licencia: Apache 2.0 permite uso comercial, pero los archivos NOTICE, PARENT-NOTICE y USAGE_POLICY deben revisarse por si anaden restricciones o atribuciones adicionales.
- El segundo conjunto de evaluacion se uso para seleccionar la plantilla, por lo que no constituye una validacion ciega.
- El modelo alcanzo el limite de 96 tokens en 3 de 48 peticiones, por lo que respuestas largas pueden truncarse si no se amplia el limite de salida.
- Rendimiento en GPU de 8 GB no medido para V3; no se reproduce la latencia subsegundo de V1.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario practicamente inexistentes.
- Publicado el 30 de diciembre de 2026 (un dia antes de la fecha de esta ficha); es un artefacto muy reciente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Fit3-V3-Muse-Glimmer-1.5-30B-GGUF
- Descarga directa del GGUF: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Fit3-V3-Muse-Glimmer-1.5-30B-GGUF/resolve/main/SpectraMind-Q-ZChip-Fit3-V3-Muse-Glimmer-1.5-30B.gguf?download=true
- Paper (PDF): https://huggingface.co/shafire/SpectraMind-Q-ZChip-Fit3-V3-Muse-Glimmer-1.5-30B-GGUF/blob/main/paper.pdf
- Paper (texto accesible): https://huggingface.co/shafire/SpectraMind-Q-ZChip-Fit3-V3-Muse-Glimmer-1.5-30B-GGUF/blob/main/paper.md
- SHA-256: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Fit3-V3-Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Modelo V2: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Muse-Glimmer-1.5-30B-Ora-1.9bpw-EXL3-V2
- Modelo V1: https://huggingface.co/shafire/SpectraMind-Q-ZChip-Muse-Glimmer-1.5-30B-Ora-1.9bpw-EXL3
- Ora EXL3 (1,9 bpw): https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR
- SpectraMind Q ZChip Qwen4 GGUF: https://huggingface.co/shafire/SpectraMind-Q-ZChip-GGUF
- llama.cpp (release b13368): https://github.com/ggml-org/llama.cpp/releases/tag/b13368
- ZChip: https://github.com/ResearchForumOnline/ZChip
- ZMath Code: https://github.com/ResearchForumOnline/ZMath-Code
- TalkToAI: https://talktoai.org/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
