# nikolai-bratanov/Muse-Glimmer-1.5-30B-QAD-INT4-MLX

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-MLX es una conversion no oficial del checkpoint INT4 de Meta *Muse-Glimmer-1.5-30B* (modelo multimodal de tipo image-text-to-text) al formato de cuantizacion afín de 4 bits de MLX, empaquetado para el runtime `muse_glimmer` del motor oMLX. El trabajo lo ha realizado el usuario `nikolai-bratanov` como repack independiente y no cuenta con respaldo ni afiliacion de Meta.

El modelo base es un transformer multimodal de aproximadamente 30.000 millones de parametros (segun el identificador, aunque el recuento de parametros del repositorio no esta verificado) con una torre de vision y un componente de lenguaje capable de razonamiento y de llamadas a herramientas. Esta variante conserva todos los codigos uint4 que Meta entreno en su receta QAD (quantization-aware distillation) "INT4w / INT8a / Q4-global-KV", reempaquetandolos en grupos MLX de 64 pesos con escalas y sesgos en BF16, y mantiene la torre de vision en BF16 original.

Su interes practico es acotado pero concreto: permite ejecutar en macOS (Apple Silicon) un modelo multimodal de 30B con cuantizacion INT4 de aproximadamente 19,5 GB de pesos y una ventana de contexto declarada de hasta 1.048.576 tokens, algo inviable en memoria unificada por debajo de 32 GB con pesos en BF16. Su alcance es limitado: solo se ha probado en oMLX 0.8.10.dev1 y no en otros runtimes MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + modelo de lenguaje), con 13 capas globales segun la receta de entrenamiento del modelo base |
| Parametros totales | alrededor de 30.000 millones segun el nombre del modelo; recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens (configuracion reportada en oMLX; el modelo base puede admitir mas o menos, no verificado) |
| Tipos de cuantizacion | INT4 afín de MLX, grupo de 64, escalas y sesgos BF16; LM 4 bits, torre de vision en BF16, 305 modulos de vision sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeto ademas a la USAGE_POLICY.md de Meta |
| Formato de pesos | safetensors (MLX), 5 shards, 19,51 GB en total |

## Arquitectura y entrenamiento

El componente de lenguaje del modelo base se entreno con destilacion consciente de cuantizacion (QAD) en una receta denominada "INT4w / INT8a / Q4-global-KV": pesos en INT4, activaciones en INT8 por token y cache KV en INT4 en las 13 capas globales. La torre de vision se entreno en BF16 y los 300 modulos lineales que el checkpoint INT4 de Meta solo cuantizo tras el entrenamiento se recuperan aqui en BF16 original; la proyeccion de vision (`vision_projection.weight`) si procede del checkpoint INT4 porque Meta la entreno junto al modelo de lenguaje.

El repack, implementado en `repack_meta_int4_to_mlx.py`, mantiene intactos los codigos uint4 (el `weight_packed` uint8 de Meta con nibble bajo en columna par coincide byte a byte con el empaquetado little-endian de 4 bits de MLX). Cada grupo de 256 pesos de Meta (una escala FP16 y un offset fraccional FP16) se divide en cuatro grupos MLX de 64, con sesgo `offset * scale` exacto en FP32. Para cada grupo se elige el par BF16 con el menor error en el peor caso sobre los codigos usados. Se cuantizan 418 modulos del modelo de lenguaje (incluidos `embed_tokens` y `lm_head`); las capas de normalizacion se copian tal cual del checkpoint INT4. El repack no es exacto bit a bit: la desviacion media frente a la rejilla exacta de Meta es de 0,0198 pasos de cuantizacion y la peor de 0,0583, frente a 0,0243 y 0,0936 del redondeo BF16 convencional. No se reproducen del runtime de Meta las activaciones INT8 ni la cache KV INT4: las activaciones se ejecutan en BF16 y la cache KV sigue la configuracion de oMLX.

## Capacidades

- Generacion de texto conversacional y razonamiento (el autor reporta respuestas con razonamiento interno en sus pruebas, con 1.189 tokens generados en una pregunta de texto).
- Comprension de imagenes: identificacion de formas, colores, posiciones y lectura exacta de texto presente en la imagen.
- Llamada a herramientas (tool calling): el autor verifica una llamada a `get_weather` con argumentos correctos y `finish_reason: tool_calls`.
- Decodificacion especulativa mediante el drafter DFlash `meta-models/Muse-Glimmer-1.5-30B-assistant`, con tasas de aceptacion del 71,6 al 84,6 % en las pruebas reportadas.
- Contexto largo de hasta 1.048.576 tokens segun la configuracion recomendada por el autor (cache KV afín de 8 bits).
- Multilingue: no disponible; no se documentan los idiomas soportados.

## Casos de uso

- Analisis de documentos escaneados en local: el modelo combina vision y texto para extraer contenido de imagenes y conversar sobre el en un Mac con memoria unificada alta, gracias a la torre de vision en BF16 y al peso total de 19,5 GB.
- Asistente de escritorio con contexto masivo: con la configuracion de 1.048.576 tokens de ventana y cache KV de 8 bits, permite mantener conversaciones o cargar colecciones de documentos extensas siempre que la memoria lo permita.
- Agente personal con herramientas: el soporte de tool calling verificado (`finish_reason: tool_calls`) lo hace adecuado para flujos de agente en los que el modelo decide llamar a funciones locales, por ejemplo consultas meteorologicas o de calendario.
- Automatizacion de capturas de pantalla y QA visual: su lectura exacta de texto en imagenes permite automatizar comprobaciones de interfaz o de documentos con salida textual verificable.
- Generacion asistida con decodificacion especulativa: el uso del drafter DFlash permite reducir la latencia en tareas de generacion larga, uno de los tres escenarios medidos por el autor (29,8 a 43,6 tokens/s en GPU compartida).
- Prototipado de pipelines multimodales en macOS: como el modelo se carga en oMLX con `mlx-vlm` parcheado, sirve para validar demos de imagen-texto en Apple Silicon antes de portarlas a entornos de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta mediciones de inferencia de su propio entorno:

| Prueba | Resultado | Velocidad de decodificacion | Aceptacion DFlash (% / tokens por ciclo) |
|---|---|---|---|
| Pregunta de texto (1.189 tokens de salida con razonamiento) | Correcta, dos frases segun lo pedido | 29,8 tokens/s | 71,6 % / 3,88 |
| Imagen: formas, colores y texto | Formas, colores, posiciones y texto exacto correctos | 33,0 tokens/s | 77,2 % / 4,38 |
| Llamada a herramienta | `get_weather` con argumentos correctos, `finish_reason: tool_calls` | 43,6 tokens/s | 84,6 % / 6,43 |

Las cifras se midieron en un M5 Max de 128 GB con la GPU compartida con otro modelo MoE de 95B en servicio, por lo que son cotas inferiores. No hay datos de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM o memoria unificada: oMLX reporta 20,1 GB para el modelo cargado (pesos de 19,51 GB en 5 shards), mas el espacio adicional de la cache KV, que depende de la longitud de contexto configurada.
- Entorno probado: Apple Silicon con runtime MLX; el autor solo lo ha validado en oMLX 0.8.10.dev1 sobre macOS y con un M5 Max de 128 GB.
- GPU NVIDIA, AMD o CUDA: no aplican, es un checkpoint exclusivamente MLX y no se ha probado en vLLM, llama.cpp, Ollama ni TGI.
- Cabe en equipos Apple Silicon de 32 GB o mas (pesos en torno a 20 GB), con margen limitado para un contexto muy largo; en 24 GB el margen es minimo.
- Latencia y throughput: 29,8 a 43,6 tokens/s de decodificacion en el entorno medido, con GPU compartida; decodificacion especulativa opcional con el drafter DFlash.
- Despliegue recomendado: descargar con `hf download` a `~/.omlx/models/...` o usar el gestor del panel de administracion de oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX (esta ficha) | ~30B (sin verificar) | Hasta 1.048.576 tokens en oMLX | INT4 MLX + vision BF16 | Apache-2.0 + USAGE_POLICY.md | Hugging Face, solo MLX/oMLX |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | ~30B (sin verificar) | No disponible | INT4 de Meta (INT4w / INT8a / Q4-global-KV) | Apache-2.0 | Hugging Face, runtime de Meta |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (sin verificar) | No disponible | BF16 | Apache-2.0 | Hugging Face |
| Alternativas multimodales de 30B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos de rendimiento publicados para estos modelos en la informacion disponible, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Repack no oficial: no esta afiliado ni respaldado por Meta; la precision frente a la rejilla exacta de Meta no es bit a bit (error medio de 0,0198 pasos de cuantizacion).
- No reproduce las activaciones INT8 ni la cache KV INT4 con las que se entreno el modelo base; el comportamiento puede diferir del checkpoint original en contextos muy largos o tareas sensibles a la precision.
- Compatibilidad restringida: solo verificado en oMLX 0.8.10.dev1; no se garantiza su funcionamiento en otros runtimes MLX ni en plataformas no Apple.
- Idiomas soportados no documentados; el riesgo de alucinacion y los sesgos del modelo base no estan evaluados en esta ficha.
- Licencia Apache-2.0 condicionada a la USAGE_POLICY.md de Meta, que debe revisarse antes de un uso comercial o de redistribucion.
- El identificador indica 30B parametros, pero el recuento no esta verificado en la ficha de Hugging Face; no debe inferirse el consumo de memoria del recuento, solo de los 19,51 GB reales de pesos.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creacion el mismo dia de la actualizacion: conviene tratarlo como material reciente y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikolai-bratanov/Muse-Glimmer-1.5-30B-QAD-INT4-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio oMLX: https://github.com/jundot/omlx
