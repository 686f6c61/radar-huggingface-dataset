# WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all

## Resumen

Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all es una conversion cuantizada en formato NInfer del modelo Swift-Qwen4-35B-A3B, un fine-tune de UkisAI sobre Qwen4-35B-A3B orientado a reducir el numero de tokens de razonamiento (reasoning tokens). El artefacto lo publica WaveCut y esta empaquetado para el motor NInfer-all, con soporte de prediccion multi-token (MTP), vision y decodificacion especulativa mediante una proposal head.

El modelo es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token: cada token activa 8 de 256 expertos enrutados mas un experto compartido por capa. La cuantizacion IQ3_XXS se aplica de forma mixta sobre las proyecciones de los expertos enrutados, manteniendo componentes criticos (expertos compartidos, atencion dispersa, DeltaNet con compuertas) en precisiones superiores como Q8_0, Q6_K o BF16.

La relevancia de este artefacto es de nicho: no es un GGUF generico ni se puede cargar en llama.cpp u Ollama, sino que requiere NInfer-all con soporte Qwen4 y una tabla de n-gramas adicional de 10,73 GiB. Resulta util para despliegues con GPU de gama media (validado en una NVIDIA A10G) que necesiten inferencia multimodal con razonamiento eficiente y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (10 capas) y Gated DeltaNet (30 capas), mas bloque MTP |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo) |
| Parametros activos | 3B (3.000 millones; 8 de 256 expertos enrutados + 1 compartido por capa) |
| Longitud de contexto | 4.096 tokens en la validacion documentada; el motor admite `--max-context` configurable |
| Tipos de cuantizacion | IQ3_XXS, IQ3_S, IQ4_XS, Q4_K (expertos enrutados); Q8_0, Q6_K, BF16 (resto); tabla n-gramas en IQ4_NL, Q8_0 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all, v3); vision en `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, sobre el que UkisAI ha realizado un fine-tune orientado a "efficient thinking": reducir el numero de tokens de razonamiento sin perder capacidad de resolucion. La arquitectura combina dos mecanismos de atencion: 10 capas con atencion dispersa (proyecciones Q8_0 e indexer en BF16) y 30 capas con Gated DeltaNet (query, key, value y gate en Q6_K; proyecciones de salida y control en Q8_0). Los expertos enrutados se distribuyen en 256 por capa, activando 8 por token mas un experto compartido.

La conversion de WaveCut mantiene los bloques GGUF originales de los expertos enrutados y aplica una mezcla de precisiones: IQ3_XXS en 24 capas, IQ3_S en 8 e IQ4_XS en 8 para las proyecciones gate y up; IQ3_S en 24 capas, IQ4_XS en 8 y Q4_K en 8 para las proyecciones down. Los expertos compartidos y las hiperconexiones de texto van en Q8_0. Incluye un bloque de prediccion multi-token (MTP, bloque 40 de Swift con proyecciones y expertos Q4_K) y una proposal head de 131.072 filas derivada de la output head Q6_K, que permite decodificacion especulativa verificada por la head completa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" desactivable (`--no-thinking`), orientado a respuestas concisas.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con codificador de vision `mmproj-BF16.gguf`.
- Lectura de graficos e imagenes: en la validacion, el modelo leyo un titulo, conto tres circulos rojos y determino la posicion relativa de un cuadrado azul respecto a un triangulo verde.
- Decodificacion especulativa con MTP y proposal head: en la prueba documentada acepto 9 de 10 tokens de borrador en cinco rondas.
- Razonamiento eficiente (menos tokens de pensamiento que el Qwen4 base, segun el fine-tune de UkisAI).
- Capacidades de codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.

## Casos de uso

- Inferencia multimodal en GPU de gama media: el modelo cabe en una A10G con 17,0 GiB de pesos en GPU y 2,31 GiB libres tras el arranque (contexto 4.096, KV en BF16), lo que permite servir vision y texto en hardware no tope de gama.
- Analisis de graficos y tablas en documentos: el modelo demostro leer titulos y contar elementos en una imagen; es adecuado para extraer datos estructurados de capturas y diagramas en pipelines internos.
- Asistentes con respuestas concisas: el modo `--no-thinking` y el fine-tune de razonamiento eficiente reducen la latencia y el coste por consulta en tareas donde no se necesita cadena de pensamiento extensa.
- Despliegue con presupuesto de VRAM ajustado: las opciones `--expert-residency host` (RAM fijada) y `--expert-residency disk` (lectura de fichero) permiten ejecutar el modelo cuando la GPU no puede mantener todos los expertos enrutados.
- Servicio HTTP multimodal: `ninfer-serve` con `--vision` expone el modelo con un `--model-id` configurable, util para integraciones internas de chat con imagenes.
- Aceleracion de generacion en produccion: la decodificacion especulativa con MTP y proposal head (9 de 10 tokens aceptados en la prueba) reduce el numero de pasos de verificacion en respuestas largas.
- Evaluacion comparativa de cuantizaciones: al mantener los bloques GGUF originales y ofrecer tablas de n-gramas en IQ4_NL, Q8_0 y BF16, sirve para medir el impacto de la precision de la tabla en calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es funcional: una ejecucion en una NVIDIA A10G con CUDA 12.9, tabla IQ4_NL en disco, todos los expertos en GPU, contexto de 4.096 tokens y KV en BF16, que devolvio una respuesta de 14 tokens y acepto 9 de 10 tokens de borrador MTP en cinco rondas. El propio autor advierte que esta prueba no establece velocidad ni precision tipicas.

## Requisitos de hardware

- VRAM estimada: 17,0 GiB de pesos en GPU en la configuracion validada (todos los expertos en GPU, contexto 4.096, KV BF16), con 2,31 GiB libres tras el arranque en una A10G. La GPU necesita ademas memoria para contexto, workspace y buffers de expertos.
- Almacenamiento: 17,04 GiB para el modelo `.ninfer` mas 10,73 GiB para la tabla n-gramas IQ4_NL (27,77 GiB totales con las filas IQ4_NL originales). Tablas alternativas: Q8_0 (20,27 GiB) y BF16 (38,15 GiB, recomendada si hay espacio).
- GPU recomendadas: NVIDIA A10G validada; no se documentan otras. Con 17 GiB de pesos, encaja en GPUs consumer de 24 GB (RTX 3090, RTX 4090) siempre que se ajuste el contexto y la residencia de expertos.
- Opciones de despliegue: exclusivamente NInfer-all (binarios de GitHub releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all`), en modo CLI (`ninfer`) o servidor (`ninfer-serve`). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce la tasa de aceptacion de borradores MTP (9/10) en una respuesta de 14 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all | 35B totales / 3B activos | 4.096 en validacion (configurable) | `.ninfer` / NInfer-all | Apache-2.0 | Vision, MTP, requiere tabla n-gramas |
| ukisai/Swift-Qwen4-35B-A3B-GGUF (IQ3_XXS) | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 (segun base) | Fuente de la conversion; dos shards; sin MTP empaquetado para NInfer |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo base sin el fine-tune de razonamiento eficiente |
| WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all (variante GSQ-RCO) | 35B totales / 3B activos | no disponible | `.ninfer` / NInfer-all | Apache-2.0 | Mencionada en la model card con una mezcla de cuantizacion distinta |

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el artefacto no carga en llama.cpp, Ollama, vLLM ni TGI; requiere NInfer-all con soporte Qwen4 y, ademas, una tabla de n-gramas de 10,73 GiB.
- Aviso de configuracion: el modelo registra la tabla IQ4_NL; usar Q8_0 o BF16 genera una advertencia del motor.
- Contexto documentado de solo 4.096 tokens en la validacion; no se especifica la longitud maxima soportada por el modelo base.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad real frente al Qwen4 base o al fine-tune sin cuantizar no esta cuantificada.
- La cuantizacion mixta IQ3_XXS/IQ3_S/IQ4_XS en los expertos enrutados puede degradar tareas sensibles a precision; no hay evaluacion publicada de esa perdida.
- Riesgo de alucinacion no evaluado; el fine-tune de razonamiento eficiente reduce tokens de pensamiento, lo que puede afectar a tareas que requieren cadenas largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario minimos.
- La licencia Apache-2.0 se hereda del modelo base; conviene verificar las condiciones del fine-tune de UkisAI y del Qwen4-35B-A3B original antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all
- Modelo base (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Carpeta IQ3_XXS de origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/tree/main/IQ3_XXS
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release validada (2026-12-17.1): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.1
- Guia Qwen4 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md#the-n-gram-tables
- Ejemplo de imagen de validacion: https://github.com/iamwavecut/ninfer-all/blob/master/examples/cli/messages/image_chart.json
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
