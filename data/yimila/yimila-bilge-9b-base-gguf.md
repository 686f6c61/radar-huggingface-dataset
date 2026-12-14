# Yimila/yimila-Bilge-9B-Base-GGUF

## Resumen

yimila-Bilge-9B-Base-GGUF es una colección de cuantizaciones GGUF no oficiales del modelo Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del estado turco). El modelo base es un transformer de 9.031.693.312 parámetros entrenado principalmente para turco e inglés, y esta release comunitaria la publica el usuario Yimila para hacerlo ejecutable en llama.cpp y herramientas compatibles. Es relevante porque el modelo original solo se distribuye en safetensors y no cuenta con cuantizaciones oficiales, de modo que esta es la vía práctica para desplegarlo en hardware de consumo.

La particularidad técnica principal es que Bilge utiliza un pre-tokenizer propio (etiquetado `bilge`) que no está soportado por las builds estándar de llama.cpp, LM Studio ni Ollama. El autor incluye instrucciones para compilar llama.cpp desde el PR #34397, que añade dicho pre-tokenizer. Si se etiqueta el tokenizer como `llama-bpe` para forzar la compatibilidad con builds estándar, 3.561 de 9.344 cadenas de prueba se tokenizan de forma distinta y la perplejidad en turco empeora un 7,2 %.

Se trata de un modelo base: no está ajustado para diálogo, no sigue instrucciones de chat y se limita a continuar texto. Todas las cuantizaciones excepto Q8_0 incorporan una importance matrix calculada mayoritariamente sobre texto turco, lo que reduce la pérdida de calidad respecto a la cuantización sin imatrix.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensiones, tipo de atención ni composición del dataset de entrenamiento). Se sabe que es un transformer de 9.031 millones de parámetros con un pre-tokenizer propio, lo que sugiere un vocabulario y una segmentación adaptados al turco, incluyendo el tratamiento de sufijos apostrofados como `Ankara'da` o `İstanbul'dan`. El modelo base fue desarrollado por TÜBİTAK BİLGEM y publicado en Hugging Face como `BILGEM-AI/Bilge-9B-base`.

El proceso de cuantización de esta release sí está documentado con detalle: todas las variantes excepto Q8_0 usan una importance matrix calculada mayoritariamente sobre texto turco, disponible como `imatrix-tr.gguf` para generar otras cuantizaciones con `llama-quantize --imatrix`. El autor verificó la fidelidad del tokenizer sobre 9.344 cadenas (unos 3,5 millones de tokens de web turca, Wikipedia, inglés, código y casos límite escritos a mano), confirmando que la build con el PR #34397 reproduce exactamente la tokenización del tokenizer original.

## Capacidades

- Generación de texto por continuación: es un modelo base, no un modelo de chat ni de instrucciones.
- Modelado de lenguaje en turco e inglés, con especial atención a la morfología turca y a los sufijos apostrofados.
- Capacidad de procesar código dentro del prompt, aunque no está especializado en generación de código.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües limitadas a turco e inglés.

## Casos de uso

- Evaluación de modelos turcos en local: sirve para medir la calidad de Bilge-9B-Base en hardware de consumo sin depender de la versión safetensors completa, usando Q4_K_M o Q5_K_M como compromiso entre tamaño y fidelidad.
- Investigación sobre tokenización turca: permite reproducir experimentos sobre el impacto del pre-tokenizer `bilge` frente a `llama-bpe`, con la matriz de importancia incluida para generar variantes.
- Generación de texto y autocompletado en turco: al ser un modelo base, encaja en tareas de continuación de documentos, redacción asistida o generación de borradores donde no se requiere seguir instrucciones.
- Fine-tuning posterior sobre las cuantizaciones: aunque el fine-tuning directo sobre GGUF es limitado, el repositorio facilita la evaluación previa del modelo antes de invertir en el ajuste sobre los pesos completos.
- Benchmarking de cuantizaciones: la tabla de perplejidad y KLD incluida permite comparar el efecto de cada tipo de cuantización sobre texto turco con datos reproducibles.
- Despliegue en entornos con recursos limitados: IQ3_M (4,25 GB) o Q3_K_M (4,51 GB) permiten ejecutar el modelo en GPUs de gama media o incluso en CPU, con la advertencia de la pérdida de calidad asociada.
- Integración en pipelines de procesamiento de texto turco: análisis de documentos, extracción de características lingüísticas o generación de resúmenes por continuación, siempre con revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

El repositorio publica perplejidad y divergencia KL sobre texto turco de validación (web y Wikipedia, contexto 512, 120 fragmentos). La comparación se hace contra Q8_0 como referencia.

| Archivo | PPL | vs Q8_0 | KLD vs Q8_0 | Mismo token top |
|---|---:|---:|---:|---:|
| Q8_0 | 23,72 | — | — | — |
| Q6_K | 23,91 | +0,8 % | 0,0095 | 93,0 % |
| Q5_K_M | 23,96 | +1,0 % | 0,0111 | 92,5 % |
| Q4_K_M | 24,14 | +1,7 % | 0,0169 | 91,1 % |
| IQ4_XS | 24,17 | +1,9 % | 0,0194 | 90,5 % |
| Q3_K_M | 24,72 | +4,2 % | 0,0400 | 87,1 % |
| IQ3_M | 25,19 | +6,2 % | 0,0564 | 86,7 % |

El error estándar de cada fila de PPL es de aproximadamente ±0,42, aunque al evaluarse sobre el mismo texto las diferencias entre filas son más fiables que ese valor. El autor señala además que Q3_K_M sin imatrix pierde un 6,3 % de perplejidad, comparable a la degradación de IQ3_M con imatrix. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 unos 9,6 GB; Q6_K unos 7,4 GB; Q5_K_M unos 6,4 GB; Q4_K_M unos 5,5 GB; IQ4_XS unos 5,0 GB; Q3_K_M unos 4,5 GB; IQ3_M unos 4,25 GB (tamaños de archivo, la VRAM real depende del contexto y de los buffers de llama.cpp).
- GPU recomendadas: A100 o H100 para Q8_0 con contextos largos; RTX 4090 (24 GB) para Q8_0 o Q6_K; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q4_K_M; RTX 4060 Ti (8-16 GB) para IQ4_XS o Q3_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 8 GB o más; IQ3_M y Q3_K_M pueden ejecutarse incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp compilado desde el PR #34397 (obligatorio hasta que se fusione), y cualquier herramienta basada en llama.cpp una vez integrado el pre-tokenizer. LM Studio y Ollama no cargan estos archivos con sus builds actuales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| yimila-Bilge-9B-Base-GGUF | 9,03 B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| Bilge-9B-Base (original) | 9,03 B | no disponible | tr, en | bilge-community-1.0 | safetensors |
| Otros modelos turcos de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (tamaño y especialización en turco) en la documentación proporcionada, por lo que la comparativa se limita al modelo base original y a las variantes de cuantización del propio repositorio.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni sigue instrucciones; genera continuación de texto y puede producir información falsa o inventada.
- Requiere una build de llama.cpp con el PR #34397; las builds estándar, LM Studio y Ollama rechazan los archivos con el error `unknown pre-tokenizer type: 'bilge'`.
- Usar la etiqueta `llama-bpe` para forzar compatibilidad degrada la tokenización en un 28 % de los documentos web turcos y un 58 % de los de Wikipedia del conjunto de prueba, con un aumento de perplejidad del 7,2 %.
- La licencia bilge-community-1.0 es de tipo "other" y no está detallada en la información disponible; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El repositorio es una release comunitaria no oficial: TÜBİTAK y TÜBİTAK BİLGEM no lo han respaldado, probado ni validado.
- La importance matrix se calculó mayoritariamente sobre texto turco, por lo que la calidad relativa en inglés puede ser inferior a la indicada por las métricas publicadas.
- Las cuantizaciones de 3 bits (Q3_K_M, IQ3_M) presentan una degradación notable (hasta +6,2 % de perplejidad) y no se recomiendan para producción.
- No hay datos publicados sobre sesgos, contexto máximo efectivo ni comportamiento en dominios especializados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yimila/yimila-Bilge-9B-Base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- PR de llama.cpp con el pre-tokenizer Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Bilge: https://bilge.gov.tr/license
- Matriz de importancia: https://huggingface.co/Yimila/yimila-Bilge-9B-Base-GGUF/blob/main/imatrix-tr.gguf
