# ragilispec/Sekhmet-0.4-beta-Code-GGUF

## Resumen

Sekhmet-0.4-beta-Code-GGUF es una distribucion cuantizada en formato GGUF (Q8_0) del modelo multimodal Sekhmet 0.4-beta Code, un fine-tune de 9.197 millones de parametros derivado de `ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16`, a su vez basado en la arquitectura hibrida Qwen3.5 de `ornith-ai/Ornith-1.5-9B`. Lo publica el usuario `ragilispec` en Hugging Face y esta orientado a generacion de codigo, con enfasis declarado en C++17, Python, matematicas y ciencias de la computacion, ademas de entrada de imagen (pipeline `image-text-to-text`).

Su relevancia practica reside en el ajuste fino mediante multiples etapas de post-entrenamiento: RFT con validacion por ejecucion de tests, fusion de LoRA con multiples semillas, ampliacion de los modulos entrenados de 72 a 168 proyecciones lineales y aprendizaje combinado de SFT mas preferencias SimPO (receta MOPD). El autor reporta mejoras medibles frente al modelo base en GSM8K y MMLU-Pro CS, y una evaluacion interna de generacion de codigo de 66/100.

Es una version beta con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicos externos independientes. La licencia es una licencia personalizada de aviso (`ornith-openfrontier-beta-notice`), lo que exige revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion lineal Gated DeltaNet y atencion estandar, mas modulo Native MTP (multi-token prediction), base Qwen3.5 |
| Parametros totales | 9.197.093.888 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No declarada como maximo oficial; el autor recomienda `-c 8192` en GPU de 16 GB y `-c 16384` para pruebas de conversacion |
| Tipos de cuantizacion | Q8_0 (fichero principal); proyector de vision en F16; matrices F16/F32 conservan su tipo original |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | `other` / `ornith-openfrontier-beta-notice` |
| Formato de pesos | GGUF (442 tensores en Q8_0; 15 de ellos para Native MTP en `blk.32.nextn.*`), mas `mmproj-Sekhmet-F16.gguf` para vision |

## Arquitectura y entrenamiento

El modelo sigue la constitucion hibrida Qwen3.5 heredada de `ornith-ai/Ornith-1.5-9B`, con capas recurrentes de atencion lineal basadas en Gated DeltaNet combinadas con atencion clasica, y un modulo Native MTP que permite prediccion de varios tokens por paso. Este ultimo vive en el bloque `blk.32.nextn.*` del GGUF y solo se activa si el motor de inferencia lo soporta. La parte de vision se separa en el proyector F16, y el autor indica que los 333 tensores de imagen y los 15 tensores de MTP no fueron modificados en el ultimo paso de entrenamiento.

El post-entrenamiento es incremental sobre 0.3-beta Code. En la fase 0.3 se aplico RFT con seleccion de respuestas que superaban tests de ejecucion, se promediaron los deltas de LoRA entrenados con semillas independientes (s42-s44 para Code, s42-s46 para Unified) y se sumo un adaptador especializado de dominio con `lora_alpha / r`. Para 0.4-beta Code, el autor amplio el conjunto de proyecciones entrenadas de 72 (`in_proj_qkv`, `out_proj` y atencion, r=8) a 168 (`gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `out_proj`, `q_proj`, `v_proj`, `o_proj`, r=32), combino 154 pares de respuestas profesor-alumno con SFT sobre respuestas correctas y preferencias SimPO (beta=2.0, gamma=0.5, pesos de perdida 1.0 y 0.5) en un esquema denominado MOPD, y finalmente sumo deltas de SFT y de preferencia con factores 0.50 y 0.25. El ajuste se aplico directamente sobre el Q8_0: de-cuantizacion en FP32, suma del delta y re-cuantizacion en bloques de 32 elementos. El dataset declarado es `aimar00/OpenFrontier-10K`.

## Capacidades

- Generacion de codigo con foco en C++17 y Python; evaluacion interna GenCode de 66/100 y 25/40 en C++17.
- Matematicas y conocimiento de ciencias de la computacion (GSM8K y MMLU-Pro CS reportados por el autor).
- Entrada multimodal de imagenes: pipeline `image-text-to-text` con proyector `mmproj-Sekhmet-F16.gguf`.
- Razonamiento con modo de pensamiento conmutable mediante `chat_template_kwargs.enable_thinking` (etiquetas think en la plantilla de chat).
- Prediccion multi-token (Native MTP) para acelerar decodificacion si el runtime lo soporta.
- Conversacion multi-turno (tag `conversational`), compatible con endpoints estilo OpenAI (`endpoints_compatible`).
- Multilingue limitado a japones e ingles.

## Casos de uso

- Generacion de funciones C++17: el enfasis de entrenamiento en C++17 y los tests de ejecucion usados en RFT lo hacen adecuado para completar o corregir funciones sueltas, como el ejemplo oficial de suma de enteros.
- Asistencia en scripts de Python: tareas de automatizacion, parsing y utilidades cortas con ventana de contexto de 8K a 16K tokens.
- Resolucion de problemas de matematicas de nivel escolar y universitario, respaldada por el 91,13% declarado en GSM8K con N=1.319.
- Explicacion de capturas de pantalla o diagramas de codigo: se envia la imagen junto a la consulta usando `mmproj-Sekhmet-F16.gguf` y el modelo describe o comenta el contenido.
- Entorno de desarrollo local sin nube: cabe en GPU de 16 GB (por ejemplo RX 9070 XT) con llama.cpp y `-c 8192`, util para quien no puede enviar codigo a servicios externos.
- Servidor de chat interno compatible con OpenAI: `llama-server --jinja` expone `/v1/chat/completions`, integrable en herramientas que ya hablan el protocolo OpenAI.
- Evaluacion comparativa de tecnicas de post-entrenamiento: el autor publica recetas y coeficientes de suma de LoRA (B-Balanced, B-Math, MOPD) en `BUILD_RECIPES.json`, lo que permite reproducir o variar el pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion interna, no independiente):

| Benchmark | Modelo base Ornith-1.5-9B Q8_0 | 0.3-beta Code | 0.4-beta Code |
|---|---:|---:|---:|
| GSM8K (N=1.319) | no disponible | 84,91% | 91,13% |
| MMLU-Pro CS (N=410) | no disponible | 68,54% | 74,39% |
| GSM8K (N=200, 8-shot) | no disponible | 91,00% | 92,00% (184/200) |
| MMLU-Pro CS (N=150) | no disponible | no disponible | 78,67% (118/150) |
| GenCode interno (sobre 100) | 58 (segun autor) | no disponible | 66 |
| C++17 interno (sobre 40) | 21 (segun autor) | no disponible | 25 |
| GenCode v2 (sobre 40) | no disponible | no disponible | 27 (empata con Qwen3.5-9B-Q8_0) |

El autor senala que la puntuacion total de Qwen3.5-9B-Q8_0 en la evaluacion interna es 70/100 frente a los 66/100 del modelo, y que las comparaciones entre recetas no aislar el efecto de cada cambio por variar condiciones de entrenamiento y evaluacion. No hay MMLU, HumanEval ni otros benchmarks publicos independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12-16 GB en GPU segun el autor; el fichero Q8_0 pesa 9,11 GiB y el proyector F16 pesa 0,86 GiB, por lo que hay que sumar KV cache y procesamiento de imagen.
- GPU probada: AMD RX 9070 XT de 16 GB con Windows ROCm, usando `-c 8192`, para la evaluacion completa de 0.3-beta.
- Apple Silicon: 16-32 GB de memoria unificada como referencia del autor.
- Otros aceleradores: las 9.197 millones de parametros en Q8_0 caben teoricamente en GPUs consumer de 16 GB o mas (por ejemplo RTX 4090 o RTX 4080); no hay datos publicados para A100 o H100.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99`); el autor no lista vLLM, TGI, Ollama ni otros. El soporte de Native MTP depende del runtime.
- Latencia y throughput: no disponible. El repositorio ocupa 9,97 GiB en total. El ejemplo oficial usa `-c 16384` y `max_tokens: 128` con `temperature: 0` para pruebas de humo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sekhmet-0.4-beta-Code-GGUF | 9.197M | maximo no declarado; uso recomendado 8K-16K | GenCode 66/100; GSM8K 91,13% (N=1.319); MMLU-Pro CS 74,39% (N=410) | `ornith-openfrontier-beta-notice` | GGUF Q8_0 en HF |
| Qwen3.5-9B-Q8_0 | ~9B | no disponible | GenCode v2 27/40, total 70/100 (segun el autor) | no disponible en esta ficha | no disponible |
| Ornith-1.5-9B Q8_0 | ~9B | no disponible | GenCode 58/100; C++17 21/40 (segun el autor) | no disponible en esta ficha | no disponible |
| Sekhmet-0.3-beta-Code-VL-MTP-BF16 | 9.197M | no declarado | GenCode 58/100 base antes de la receta 0.4 | `other` | BF16 en HF |

Los tres modelos comparables proceden del ecosistema del propio autor, por lo que la comparativa carece de terceros independientes.

## Limitaciones y advertencias

- Es una version beta con 0 descargas y 0 likes; no hay validacion externa ni auditoria independiente de los benchmarks.
- El autor admite que las comparativas entre recetas no aislan variables: cambian datasets, numero de actualizaciones y condiciones de evaluacion, de modo que las cifras no son directamente equiparables.
- En la ampliacion a r=32 con todas las proyecciones, el modelo gano un problema C++17 pero perdio uno de Python; no hay garantia de mejora uniforme.
- Solo japones e ingles; no hay datos de rendimiento en espanol ni en otros idiomas.
- Sensibilidad al formato del prompt: el propio autor indica que el modo de pensamiento se controla con `enable_thinking` y las pruebas se hicieron con `temperature: 0`; temperaturas altas no estan evaluadas en la informacion disponible.
- Riesgo de alucinacion no medido: no se publican marcas de seguridad, tasas de rechazo ni evaluaciones de factualidad.
- Licencia `ornith-openfrontier-beta-notice`: es una licencia de aviso personalizada y no estandar (no es Apache, MIT ni Llama); debe revisarse `LICENSE` antes de usar en produccion o de forma comercial.
- Los benchmarks son internos del autor y proceden de un dataset propio (`aimar00/OpenFrontier-10K`) que tambien puede solaparse con los problemas de evaluacion.
- El soporte de Native MTP depende del motor; en runtimes que no lo implementan, se desactiva y se pierde la ventaja de velocidad.
- Las etiquetas think de la plantilla de chat deben gestionarse en el cliente; un cliente que no las filtre puede mostrar el razonamiento interno en la respuesta.

## Enlaces

- Hugging Face: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF
- Modelo base BF16: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16
- Variante Unified GGUF: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-GGUF
- LoRA de 0.4-beta: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-LoRA
- Variante Unified BF16: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-VL-MTP-BF16
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Licencia: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF/blob/main/LICENSE
- Modelo fundacional: `ornith-ai/Ornith-1.5-9B` (sin URL verificada en la informacion proporcionada)
- Paper, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
