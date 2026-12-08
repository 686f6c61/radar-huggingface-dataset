# pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF

## Resumen

Qwen4-35B-A3B-KO-Gate-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B-KO-Gate, un ajuste fino orientado a reducir la mezcla no intencionada de idiomas extranjeros durante la generacion de texto en coreano. Lo publica el usuario pbomaster bajo licencia Apache 2.0 y esta pensado para su uso con llama.cpp, que debe soportar la arquitectura `qwen4exp` del modelo original. El repositorio ofrece tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) mas una proyeccion multimodal BF16 para entrada de vision.

El modelo base es de tipo MoE (mezcla de expertos) con 35B parametros nominales y 3B activos, segun indica el nombre, aunque el recuento real de parametros en safetensors asciende a 56.376.690.560. La propuesta de valor es concreta: mantener el rendimiento del modelo original en tareas de conocimiento general mientras se reduce la deriva hacia otros idiomas en respuestas largas en coreano. El autor aporta evaluaciones comparativas frente al modelo original con la misma cuantizacion, incluyendo divergencia KL y pruebas de idioma.

Es relevante para desarrolladores que necesitan desplegar un modelo coreano de gran tamano en infraestructura local o con llama.cpp, con cuantizaciones que van de 36 GB a 60 GB en disco y soporte opcional de vision. La ficha se centra en lo publicado; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (arquitectura `qwen4exp` en llama.cpp) |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, BF16 (pesos originales y `mmproj`) |
| Idiomas soportados | Coreano (ko); el ajuste busca reducir mezcla de otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-KO-Gate es una variante afinada de un modelo Qwen4 con arquitectura MoE, con 35B parametros nominales y 3B activos. El repositorio GGUF no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El ajuste "KO-Gate" se orienta especificamente a contener la aparicion de idiomas extranjeros en respuestas largas en coreano.

La innovacion tecnica documentada es la cuantizacion verificada: el autor convierte los pesos safetensors a BF16 GGUF y genera tres precisiones, comprobando que 911 tensores (todos salvo la capa de salida) coinciden byte a byte con el original en cada par de cuantizacion. Ademas, el modelo soporta vision mediante un archivo `mmproj` BF16 separado, y requiere una version de llama.cpp compatible con la arquitectura `qwen4exp`. El comando de ejecucion incluye `--jinja` y `--lazy-mode on`, con la opcion `-ot per_layer_token_embd=CPU` para descargar el embedding por capas a CPU. No se detallan otras innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en coreano con menor incidencia de palabras o frases en otros idiomas en respuestas largas.
- Conversacion multi-turno (etiqueta `conversational` en el repositorio).
- Razonamiento y conocimiento general, evaluado con MMLU-Pro, ARC-Challenge y HellaSwag.
- Entrada de vision opcional mediante el proyector `mmproj` BF16 (por ejemplo, para tareas que combinen imagen y texto).
- Compatibilidad con el ecosistema llama.cpp y endpoints compatibles (etiqueta `endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja`.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de contenido editorial en coreano: el modelo reduce la mezcla de idiomas extranjeros en textos largos, lo que lo hace adecuado para redaccion de articulos, informes y documentacion donde la pureza idiomatica es critica.
- Asistentes conversacionales en coreano: con la etiqueta `conversational` y soporte de plantillas Jinja, puede integrarse en chatbots multi-turno para atencion al cliente en ese idioma.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M (36,08 GB) y Q5_K_M (41,02 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de gran memoria o con descarga parcial a CPU.
- Procesamiento de documentos con imagenes: el proyector `mmproj` BF16 (861 MB) habilita entrada visual para tareas de extraccion o descripcion de contenido grafico combinado con texto coreano.
- Evaluacion comparativa de cuantizaciones: el autor publica scripts y resultados de divergencia KL y benchmarks, utiles para equipos que necesiten medir el impacto de la cuantizacion en su propio corpus.
- Traduccion y localizacion: aunque el foco es el coreano, las pruebas de traduccion coreano-japones del modelo base sugieren uso en pipelines de localizacion, con cautela por la aparicion de caracteres hangul en salidas no coreanas.
- Investigacion sobre control idiomatico: el ajuste sirve como caso de estudio para medir deriva linguistica mediante KL divergence y pruebas de idioma.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo original y KO-Gate con la misma cuantizacion (muestras pequenas: 56 items MMLU-Pro, 64 ARC-Challenge, 64 HellaSwag):

| Benchmark | Cuantizacion | Original | KO-Gate | Diferencia |
|---|---|---|---|---|
| MMLU-Pro | Q4_K_M | 22/56 (39,3%) | 22/56 (39,3%) | +0,0 pp |
| MMLU-Pro | Q5_K_M | 27/56 (48,2%) | 27/56 (48,2%) | +0,0 pp |
| MMLU-Pro | Q8_0 | 26/56 (46,4%) | 26/56 (46,4%) | +0,0 pp |
| ARC-Challenge | Q4_K_M | 59/64 (92,2%) | 59/64 (92,2%) | +0,0 pp |
| ARC-Challenge | Q5_K_M | 61/64 (95,3%) | 61/64 (95,3%) | +0,0 pp |
| ARC-Challenge | Q8_0 | 61/64 (95,3%) | 60/64 (93,8%) | -1,6 pp |
| HellaSwag (letras) | Q4_K_M | 50/64 (78,1%) | 50/64 (78,1%) | +0,0 pp |
| HellaSwag (letras) | Q5_K_M | 48/64 (75,0%) | 48/64 (75,0%) | +0,0 pp |
| HellaSwag (letras) | Q8_0 | 51/64 (79,7%) | 51/64 (79,7%) | +0,0 pp |
| HellaSwag (verosimilitud) | Q4_K_M | 49/64 (76,6%) | 49/64 (76,6%) | +0,0 pp |
| HellaSwag (verosimilitud) | Q5_K_M | 47/64 (73,4%) | 47/64 (73,4%) | +0,0 pp |
| HellaSwag (verosimilitud) | Q8_0 | 49/64 (76,6%) | 49/64 (76,6%) | +0,0 pp |

Divergencia KL respecto al original BF16 (D_KL original || KO-Gate):

| Corpus | Posiciones | KL media (nat) | Mediana (nat) | Percentil 95 (nat) |
|---|---|---|---|---|
| WikiText-2 ingles | 4.080 | 0,002442 | 0,000139 | 0,012900 |
| FLORES-200 coreano | 4.080 | 0,137924 | 0,065581 | 0,487247 |

Evaluacion coreana del modelo base Q8 (Basalt):

| Metrica | Original Q8 | KO-Gate Q8 |
|---|---|---|
| Belebele coreano | 802/900 | 802/900 |
| KMMLU | 478/900 | 478/900 |
| KorQuAD F1 | 66,80 | 68,04 |
| Respuestas con idioma extranjero en texto largo | 57/60 | 25/60 |
| Frases con hangul en traduccion coreano-japones | 5/120 | 15/120 |

## Requisitos de hardware

- VRAM estimada: depende de las capas cargadas en GPU, la longitud de contexto y la configuracion de KV cache; el autor no publica cifras de VRAM.
- Tamano en disco: Q4_K_M 36,08 GB; Q5_K_M 41,02 GB; Q8_0 59,99 GB (dos archivos); `mmproj` BF16 861 MB.
- GPU recomendadas: no disponibles de forma explicita; por tamano, se requieren GPU profesionales (A100 80 GB, H100) para carga completa en Q8_0, y configuraciones multi-GPU o descarga parcial a CPU para Q4_K_M y Q5_K_M.
- GPU de consumo: el modelo completo no cabe en una RTX 4090 (24 GB); es posible ejecutarlo con descarga de capas a CPU, a costa de latencia.
- Opciones de despliegue: llama.cpp (version compatible con `qwen4exp`, commit de referencia 59b7165), `llama-cli` con `--jinja --lazy-mode on -ot per_layer_token_embd=CPU`; endpoints compatibles segun etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Ajuste coreano con evaluacion de deriva idiomatica |
| Qwen4-35B-A3B-KO-Gate (base) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Pesos originales BF16 |
| Otros modelos coreanos de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las muestras de benchmark son muy pequenas (56 y 64 items), por lo que las diferencias de rendimiento tienen baja potencia estadistica.
- La evaluacion con letras de opcion (A-J) aplica el mismo coeficiente de puerta a todas las opciones, lo que limita la capacidad de inferir rendimiento en generacion libre a partir de esos resultados.
- El ajuste empeora la aparicion de hangul en traducciones coreano-japones (15/120 frente a 5/120 en el original), un efecto secundario a vigilar en pipelines de traduccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- El modelo esta orientado al coreano; su comportamiento en otros idiomas no esta evaluado.
- Requiere una version especifica de llama.cpp con soporte de `qwen4exp`; versiones antiguas no cargaran los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El contexto maximo no esta documentado; el comando de ejemplo usa `-c 4096`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Configuracion de tensores: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/conversion.json
- Sumas SHA-256: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/checksums.json
- Verificacion de construccion: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/matched-build-check.json
- Evaluacion agregada: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/matched-evaluation.json
- Respuestas por item: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/matched-items.jsonl
- Resultados HellaSwag: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/hellaswag-acc-norm.json
- Parche del evaluador: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/hellaswag-single-sequence.patch
- Resultados de perplexidad y KL: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF/blob/main/llama-perplexity.json
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Documentacion de llama-perplexity: https://github.com/ggml-org/llama.cpp/blob/59b716523f1ba73be12a9f0f51eb4c072b7fa523/tools/perplexity/README.md
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- FLORES-200: https://github.com/facebookresearch/flores/tree/main/flores200
- WikiText-2 raw: https://huggingface.co/datasets/ggml-org/ci/blob/927b3642933080f1b0e811e2f916e14c292992f9/wikitext-2-raw-v1.zip
