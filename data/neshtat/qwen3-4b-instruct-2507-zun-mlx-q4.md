# neshtat/Qwen3-4B-Instruct-2507-ZUN-MLX-Q4

## Resumen
Qwen3-4B-Instruct-2507-ZUN-MLX-Q4 es una cuantizacion en 4 bits del checkpoint instruct de Qwen3-4B-Instruct-2507, realizada por el usuario neshtat en formato MLX para ejecucion local en Apple Silicon. El modelo base, desarrollado por el equipo Qwen (Alibaba), es un transformer denso de 4.000 millones de parametros en su version Instruct no-thinking, orientado a generacion de texto y conversacion multilingue. Esta version reduce el peso de los ficheros de 8,045 GB (BF16) a 2,263 GB mediante cuantizacion afina de 4 bits en grupos de 64, sin reentrenamiento ni fine-tuning.

La relevancia practica de esta variante es que permite ejecutar un modelo Qwen3 de 4B en portatiles y equipos de sobremesa con chip Apple Silicon y memoria unificada moderada, usando la libreria MLX-LM. En la prueba publicada por el autor en un MacBook Pro M5 Max con 36 GB, la version Q4 alcanzo 150,2 tok/s frente a 48,1 tok/s del BF16, con un pico de memoria reportado de 2,49 GB frente a 8,11 GB. El contexto configurado por el modelo base es de 262.144 tokens, si bien el autor indica que no se probo en su comparativa.

Es una conversión de propósito comunitario: el repositorio tiene 0 descargas y 0 likes en el momento de la captura, y no incluye datos de benchmark publicados mas alla del smoke test descrito en la model card. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507), cuantizado para MLX |
| Parametros totales | 4B en el modelo base; recuento de parametros del checkpoint cuantizado sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens configurados en el modelo base (no probados por el autor de la conversion) |
| Tipos de cuantizacion | 4 bits afina (affine) en grupos de 64 |
| Idiomas soportados | No disponible en la ficha; la model card menciona preguntas factuales en ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (2,263 GB de pesos; repositorio de 2,3 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros del equipo Qwen. La variante Instruct-2507 corresponde a la rama no-thinking del modelo, orientada a respuestas directas sin modo de razonamiento extendido. La model card de esta conversión no detalla la arquitectura interna, los datos de entrenamiento, el numero de tokens ni si el entrenamiento incluyo RLHF, DPO u otras tecnicas de alineacion: esa informacion no esta disponible en el material proporcionado.

Lo especifico de esta version es el proceso de conversion: NESHTAT transformo los pesos BF16 originales a MLX con cuantizacion afina de 4 bits en grupos de 64, sin fine-tuning posterior. Segun el autor, los pesos finales son un 72% mas pequenos que los BF16 originales y se verificaron los tres shards fijados por hash, 398 entradas de tensor y el recuento de parametros BF16 antes de la conversion. El autor advierte que el indice de origen sobrestima el payload de tensores en 655.360 bytes.

## Capacidades
- Generacion de texto conversacional y respuestas instructivas en el modelo base.
- Capacidad multilingue: la model card cita respuestas correctas a preguntas factuales en ingles y ruso, aunque no se publica la lista completa de idiomas soportados.
- Razonamiento basico y preguntas de logica: la prueba del autor incluyo una pregunta de logica superada.
- Copia literal de cadenas y preguntas factuales simples (4 de 6 comprobaciones superadas en la prueba comparativa).
- Ejecucion local offline en Apple Silicon mediante MLX-LM, con `HF_HUB_OFFLINE=1`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Chat local en un Mac con Apple Silicon: el modelo puede ejecutarse con MLX-LM en un portatil con memoria unificada moderada, ya que los pesos ocupan 2,263 GB y el autor midio un pico de 2,49 GB en un MacBook Pro M5 Max. Es adecuado para prototipos y uso personal sin conexion.
- Asistentes conversacionales privados: al ser una conversion apache-2.0 con pesos de 2,26 GB, se puede desplegar en un Mac corporativo para tareas de resumen, redaccion y respuesta de preguntas sin enviar datos a la nube.
- Evaluacion de latencia en dispositivos: el autor midio 24,1 ms hasta el primer texto visible en la mediana de seis prompts cortos y 150,2 tok/s en una generacion de 64 tokens, por lo que sirve para medir el rendimiento de aplicaciones interactivas en MLX.
- Procesamiento por lotes de texto generado en local: con 262.144 tokens de contexto configurados (no probados por el autor) existe margen para documentos largos, aunque la calidad no fue validada en esas condiciones.
- Experimentacion con cuantizacion en 4 bits: investigadores que comparan BF16 y 4 bits en MLX pueden usar este checkpoint como referencia reproducible, ya que el repositorio publica SHA256SUMS y el proceso de verificacion.
- Filtrado y clasificacion de textos en un flujo de trabajo local: un modelo instruct de 4B en un Mac permite clasificar, resumir o reformular lotes pequenos de documentos sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente una comparativa de smoke test entre BF16 y Q4 en un MacBook Pro M5 Max de 36 GB:

| Metrica | Qwen BF16 | ZUN MLX Q4 |
|---|---:|---:|
| Ficheros de pesos | 8,045 GB | 2,263 GB |
| Memoria pico reportada por MLX | 8,11 GB | 2,49 GB |
| Generacion en una ejecucion de conteo de 64 tokens | 48,1 tok/s | 150,2 tok/s |
| Primer texto visible (mediana de seis prompts cortos) | 63,3 ms | 24,1 ms |
| Comprobaciones cortas superadas | 4/6 | 4/6 |

El autor indica que ambas versiones fallaron `17 × 23`; en `sum(range(2, 9, 2))`, BF16 no termino en 16 tokens y Q4 devolvio 12 en lugar de 20. El propio autor senala que esta prueba no demuestra equivalencia de calidad ni una aceleracion general.

## Requisitos de hardware
- VRAM/memoria unificada: los pesos ocupan 2,263 GB en Q4. El autor midio un pico de memoria reportado por MLX de 2,49 GB en un MacBook Pro M5 Max con 36 GB; el pico de MLX excluye otra memoria del sistema.
- GPU recomendadas: no se documentan recomendaciones especificas. El formato es MLX, pensado para Apple Silicon; no hay informacion sobre tarjetas NVIDIA, A100, H100 o RTX 4090.
- Cabe en GPU de consumo: en el caso de Apple Silicon, el autor ejecuto el modelo en un MacBook Pro M5 Max con 36 GB de memoria unificada. No se probo en Macs de gama baja, segun sus propias advertencias.
- Opciones de despliegue: MLX-LM 0.32.2 con mlx 0.33.0 y transformers 5.27.1 en un entorno Python 3.12; la ejecucion se documenta con `mlx_lm.generate --model . --prompt "..." --max-tokens 128`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: 48,1 tok/s en BF16 y 150,2 tok/s en Q4 para una generacion de 64 tokens; 63,3 ms y 24,1 ms respectivamente hasta el primer texto visible, en decodificacion greedy con un calentamiento previo por modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (BF16) | 4B | 262.144 tokens configurados | 48,1 tok/s y 8,11 GB de pico en M5 Max (prueba del autor) | Apache 2.0 | Hugging Face (checkpoint original) |
| ZUN MLX Q4 (este modelo) | 4B en el base; recuento del checkpoint cuantizado sin verificar | 262.144 tokens configurados (no probados) | 150,2 tok/s y 2,49 GB de pico en M5 Max (prueba del autor) | Apache 2.0 | Hugging Face, 0 descargas |
| Otras cuantizaciones comunitarias de Qwen3-4B | No disponible | No disponible | No disponible | Heredada de Qwen3 (Apache 2.0) | No disponible en la busqueda proporcionada |

No hay datos en la informacion disponible para comparar con modelos de otro proveedor (Llama, Gemma, Mistral) del mismo tamano.

## Limitaciones y advertencias
- La unica evaluacion publicada es un smoke test de seis preguntas y una tarea de conteo; el autor advierte explicitamente que no demuestra equivalencia de calidad con BF16 ni una aceleracion general.
- La cuantizacion a 4 bits puede degradar tareas aritmeticas y de copia: en las pruebas del autor, Q4 devolvio 12 en lugar de 20 en `sum(range(2, 9, 2))` y fallo `17 × 23`.
- El contexto configurado de 262.144 tokens no fue probado por el autor; el rendimiento en documentos largos es desconocido.
- No se probo en Macs de gama baja con memoria unificada, por lo que los requisitos minimos reales no estan documentados.
- Formato exclusivo MLX: no es directamente utilizable en vLLM, llama.cpp u Ollama sin conversion adicional.
- La model card no detalla idiomas, sesgos, riesgos de alucinacion ni restricciones adicionales; la licencia Apache 2.0 permite uso comercial, pero debe verificarse la cadena de procedencia del checkpoint original de Qwen y el archivo NOTICE.
- El autor senala que el indice de origen sobrestima el payload de tensores en 655.360 bytes y recomienda verificar SHA256SUMS antes de usar los pesos.
- Repositorio sin traccion (0 descargas, 0 likes) y creado el 2026-12-31: no hay revision por terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/neshtat/Qwen3-4B-Instruct-2507-ZUN-MLX-Q4
- Checkpoint original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision fijada del checkpoint original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Fichero de cambios (NOTICE): https://huggingface.co/neshtat/Qwen3-4B-Instruct-2507-ZUN-MLX-Q4/blob/main/NOTICE
- Checksums: https://huggingface.co/neshtat/Qwen3-4B-Instruct-2507-ZUN-MLX-Q4/blob/main/SHA256SUMS
- Model card en ruso: https://huggingface.co/neshtat/Qwen3-4B-Instruct-2507-ZUN-MLX-Q4/blob/main/README.ru.md
