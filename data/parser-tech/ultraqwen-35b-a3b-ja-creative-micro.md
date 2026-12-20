# parser-tech/UltraQwen-35B-A3B-JA-Creative-Micro

## Resumen

UltraQwen-35B-A3B-JA-Creative-Micro es una cuantización de 8,73 GB derivada de una familia de modelos MoE (mixture of experts) orientada a generación de texto en japonés con fines creativos. Lo publica el usuario parser-tech y toma como base wolledotai/Qwen4-35B-A3B-TableFree-GGUF y parser-tech/UltraQwen-35B-A3B-JA-Creative-Compact. El objetivo declarado es ejecutar todos los pesos en una GPU de consumo con 12 GB de VRAM (RTX 3060), sin offload a CPU ni intercambio de expertos.

La arquitectura es MoE con 40 capas y 128 expertos por capa (8 activos por token), resultado de podar de 256 a 128 expertos en cada capa respecto al modelo original de 35B. El modelo no ha recibido entrenamiento adicional: es una combinación de pesos del modelo TableFree (destilado de un modelo con tablas n-gram), 51 tensores de la variante Creative Compact (correcciones de japonés e integración Heretic) y la plantilla conversacional. Se distribuye en GGUF (para llama.cpp) y safetensors (requiere lector propio, no funciona con AutoModel de Transformers).

Su relevancia práctica es acotada pero concreta: demuestra que un MoE de ~35B totales puede caber íntegro en 12 GB con contexto de 64K mediante poda de expertos y cuantización agresiva, a costa de un aumento medible de perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 128 expertos por capa, 8 activos por token) |
| Parametros totales | 18.899.965.056 (pesos en el Hub); el modelo original pre-poda era de 35B |
| Parametros activos | 8 expertos por token (sin cifra oficial de parámetros activos) |
| Longitud de contexto | 65.536 tokens (64K); modo reducido de 16K documentado |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q6_K (lector propio); GGUF con imatrix |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (815 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas. Cada capa conserva 128 de los 256 expertos originales, seleccionados con el criterio documentado en kept_experts.json, y el router se recorta en el mismo orden. El modelo base, wolledotai/Qwen4-35B-A3B-TableFree, es a su vez un destilado de un modelo que utilizaba tablas n-gram. Sobre esos pesos se incorporaron 51 tensores de UltraQwen-35B-A3B-JA-Creative-Compact (correcciones de japonés e integración Heretic) junto con la plantilla conversacional. No hay entrenamiento adicional ni fine-tuning en esta versión.

No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se describen innovaciones como decodificación especulativa o atención lineal; de hecho, la model card indica que el modelo no soporta imagen ni MTP de precarga. La innovación principal es la propia poda de expertos y la cuantización con imatrix para encajar en 12 GB de VRAM.

## Capacidades

- Generación de texto en japonés e inglés, orientada a escritura creativa.
- Conversación multi-turno mediante plantilla de chat.
- Razonamiento de contexto largo: la model card reporta acierto en tres informaciones situadas al inicio, en medio y al final de un documento de 64.475 tokens.
- Procesamiento de documentos extensos con contexto de 64K (o 16K en modo reducido).
- No soporta visión ni MTP de precarga.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- El modo de razonamiento se desactiva en el ejemplo de llama.cpp (--reasoning off, --reasoning-effort off); no se detalla un modo thinking activo.

## Casos de uso

- Escritura creativa en japonés en equipos de consumo: el modelo cabe entero en una RTX 3060 de 12 GB con 8,31 GB de buffers en GPU, lo que permite generar narrativa o diálogo sin servicios en la nube y sin offload a CPU.
- Procesamiento de documentos largos en japonés: con 64K de contexto y 947 tok/s de ingesta, se pueden resumir o consultar informes extensos; la model card verifica respuestas correctas a información repartida en el documento.
- Prototipado local de asistentes conversacionales en japonés: la plantilla de chat y la generación a ~62 tok/s en respuestas cortas permiten iterar en local antes de llevar el caso a un modelo mayor.
- Investigación sobre poda de MoE: los 128 expertos conservados por capa y el script to_gguf.py permiten reproducir y estudiar el efecto de la poda sobre perplejidad y calidad.
- Evaluación de cuantizaciones extremas: la comparativa de perplejidad entre Compact y Micro (15,72 a 16,25 en japonés; 14,94 a 16,36 en diálogo) sirve como caso de estudio de degradación por cuantización.
- Generación de contenido creativo para adultos: el modelo está etiquetado como not-for-all-audiences y puede producir descripciones adultas o violentas, útil solo en entornos con las salvaguardas adecuadas.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones propias de ejecución en una RTX 3060 con Ryzen 9 5900X y 64 GB de RAM:

| Metrica | 64K safetensors | 16K GGUF |
|---|---:|---:|
| Buffer del modelo en GPU | 8.313,36 MiB | 8.313,36 MiB |
| KV cache en GPU | 850 MiB | 212,50 MiB |
| Pico de memoria GPU dedicada del proceso | 9.564 MiB | 8.830 MiB |
| Pico de VRAM del sistema completo | 11.734 MiB | 10.701 MiB |
| Velocidad de generación (mediana, 3 preguntas cortas) | 62,82 tok/s | 61,59 tok/s |
| Ingesta de documento sintético | 64.475 tokens | 3.723 tokens |
| Tiempo desde recepción del documento hasta respuesta | 68,66 s | 3,99 s |

En la prueba de 64K, la ingesta fue de 947,42 tok/s y la generación posterior de 52,19 tok/s. La perplejidad empeora al pasar de Compact a Micro: de 15,72 a 16,25 en japonés y de 14,94 a 16,36 en diálogo.

## Requisitos de hardware

- VRAM estimada: pico de proceso de 9.564 MiB con contexto de 64K y 8.830 MiB con 16K; pico del sistema completo de 11.734 MiB y 10.701 MiB respectivamente.
- GPU recomendada: RTX 3060 de 12 GB (entorno verificado). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo de 12 GB, pero con margen estrecho: la model card advierte de que la gestión de memoria de Windows o software concurrente puede provocar falta de VRAM.
- Despliegue: llama.cpp (versión b13171 con CUDA verificada) mediante llama-server; también requiere el lector propio de UltraQwen v1 para safetensors. No se indica compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: ~62 tok/s en respuestas cortas y 52,19 tok/s tras ingesta de 64K; preparación de 64K en ~68,66 s.
- Requiere RAM de sistema para tokenización, mapeo de archivos, salida e historial (entorno de 64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UltraQwen-35B-A3B-JA-Creative-Micro | 18,9B en pesos (35B antes de poda) | 64K | Apache 2.0 | GGUF y safetensors | Podado a 128 expertos; 8,73 GB |
| UltraQwen-35B-A3B-JA-Creative-Compact | No disponible | No disponible | Apache 2.0 | No disponible | Modelo padre; perplejidad menor (15,72/14,94) |
| Qwen4-35B-A3B-TableFree-GGUF | 35B (pre-poda) | No disponible | No disponible | GGUF (Q3_K_XL) | Base del modelo; destilado de tablas n-gram |

No se dispone de datos de benchmarks estandarizados ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos degrada la calidad: la perplejidad sube respecto a Compact y la model card reporta errores en cálculos simples y en la escritura de kanji (por ejemplo, "兎兔" con variantes).
- Riesgo de alucinación: se recomienda verificar hechos y cálculos importantes.
- Contenido adulto y violento: el modelo está etiquetado como not-for-all-audiences y puede generar descripciones de ese tipo.
- Idiomas limitados a japonés e inglés; no hay evidencia de rendimiento en castellano.
- El formato safetensors no es compatible con AutoModel de Transformers; exige un lector propio y la aplicación de escritorio no se incluye en el repositorio.
- El margen de VRAM en 12 GB es muy ajustado; el pico del sistema completo alcanza 11.734 MiB.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones de LICENSE, NOTICE y NOTICE-Heretic.txt.
- No hay soporte de visión ni de MTP; el modo de razonamiento está desactivado en la configuración de ejemplo.
- El modelo se publicó en diciembre de 2026 con 0 descargas y 0 likes: no hay validación comunitaria.

## Enlaces

- [Hugging Face: parser-tech/UltraQwen-35B-A3B-JA-Creative-Micro](https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative-Micro)
- [GGUF directo](https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative-Micro/resolve/main/UltraQwen-Creative-Micro.gguf?download=true)
- [Safetensors directo](https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative-Micro/resolve/main/UltraQwen-Creative-Micro.safetensors?download=true)
- [Modelo base: wolledotai/Qwen4-35B-A3B-TableFree-GGUF](https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree-GGUF/tree/eb9b58ebcd470dff29609f9ceb03e8318c58e40d)
- [Modelo base: wolledotai/Qwen4-35B-A3B-TableFree](https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree)
- [Modelo padre: parser-tech/UltraQwen-35B-A3B-JA-Creative-Compact](https://huggingface.co/parser-tech/UltraQwen-35B-A3B-JA-Creative-Compact)
