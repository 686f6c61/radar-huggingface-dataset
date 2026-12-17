# pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf

## Resumen

`pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf` es una cuantizacion experimental en formato GGUF del modelo `google/gemma-4-E2B-it`, publicada por el usuario pearsonkyle. Se trata de una conversion IQ4_XS generada con llama.cpp e importance matrix (imatrix) a partir de los pesos GGUF de Unsloth, sin fine-tuning adicional sobre el modelo base. El paquete incluye dos ficheros: el decodificador de texto (`Gemma-4-E2B-it-IQ4_XS.gguf`, 2624,1 MB) y un proyector multimodal (`mmproj-Gemma-4-E2B-it-IQ4_XS-A5.gguf`, 356,8 MB) que habilita entrada de imagen y audio.

El modelo esta pensado para ejecucion local en un flujo de traduccion y practica de idiomas (ingles y chino mandarin) dentro de la aplicacion "Free Live Translator" del propio autor. Su interes practico es que reduce el peso combinado a unos 2,98 GB, lo que permite inferencia local en equipos modestos, y que el autor documenta una evaluacion de contrato de herramientas MCP (23 de 24 casos superados) junto con comparativas de transcripcion frente al proyector en F16.

El modelo base es un Gemma 4 de la variante E2B en version instruction-tuned, con aproximadamente 4,65 mil millones de parametros segun los metadatos del Hub. La licencia declarada en el repo es Apache 2.0, aunque el modelo base de Google tiene sus propios terminos que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E2B-it); detalles internos no disponibles |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de ejecucion con `-c 8192`; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS (decodificador y vision del proyector), Q5_K para tensores de audio elegibles; embeddings por capa fijados a IQ4_XS |
| Idiomas soportados | en, zh (ingles y chino; los casos de evaluacion incluyen tambien cantonés) |
| Licencia | apache-2.0 (declarada en el repo; verificar terminos del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 3.0 GB |
| Ficheros | `Gemma-4-E2B-it-IQ4_XS.gguf` (2624,1 MB) y `mmproj-Gemma-4-E2B-it-IQ4_XS-A5.gguf` (356,8 MB) |
| Modelo base | google/gemma-4-E2B-it |
| Origen de pesos | unsloth/gemma-4-E2B-it-GGUF |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El decodificador es un transformer de la familia Gemma 4 en su variante E2B instruction-tuned, con 4,65 mil millones de parametros totales. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento del modelo base en la informacion proporcionada.

El proceso de cuantizacion lo describe el autor como sigue: se uso Quant-Tuner para muestrear una mezcla bilingue de los datasets LLMTK (`pearsonkyle/llmtk-sft-corpus-v2`) y OPUS-100 (`Helsinki-NLP/opus-100`), y la importance matrix se construyo con un piloto de 128 x 1.024 tokens de esa muestra. El embedding de tokens por capa se fija a IQ4_XS. El proyector multimodal se convirtio por separado con cuantizacion weight-only: usa IQ4_XS para vision y Q5_K para los tensores de audio elegibles, reduciendo el fichero de 986 MB en F16 a 357 MB. Se incluyen manifiestos JSON y checksums SHA-256 para trazabilidad.

La innovacion destacable no es arquitectonica sino de empaquetado: el proyector mixto IQ4_XS/Q5_K reproduce todas las transcripciones del proyector F16, incluidos sus errores, mientras que un proyector todo-IQ4_XS solo acerto 4 de 18 lineas exactas frente a 6 de 18 del mixto.

## Capacidades

- Generacion de texto conversacional en ingles y chino (con casos de prueba que incluyen cantonés).
- Traduccion y practica de idiomas entre ingles y mandarin, orientada a la aplicacion Free Live Translator.
- Soporte de tool calling / function calling mediante contrato MCP: el autor reporta 23 de 24 casos superados en acciones iniciales con llama.cpp 26c4f74c7, temperatura 0, modo thinking desactivado y limite de 160 tokens de respuesta.
- Entrada multimodal de imagen y audio mediante el proyector `mmproj` (etiquetas de imagen y transcripcion de grabaciones en mandarin evaluadas en 6/6 y 5/6 respectivamente).
- Compatibilidad con endpoints estilo OpenAI (`/v1`) a traves de `llama-server`.
- Modo thinking configurable (desactivado en la evaluacion MCP descrita).
- No se documentan capacidades de razonamiento matemático avanzado, generacion de codigo ni agentes multi-paso mas alla del contrato MCP evaluado.

## Casos de uso

- Traduccion en directo ingles-mandarin: el modelo puede servir como motor de traduccion local en una aplicacion web o de escritorio, con el decodificador IQ4_XS y el proyector para entrada de voz, sin depender de APIs externas.
- Practica de conversacion con un tutor de idiomas: la aplicacion "Chat with Mo" usa el modelo para mantener dialogos multi-turno en ingles y chino con una ventana de 8192 tokens, suficiente para sesiones de practica con historial.
- Reconocimiento de vocabulario a partir de imagenes: el proyector de vision permite extraer palabras clave de fotos (6/6 en la evaluacion del autor) para generar material de estudio o ejercicios.
- Transcripcion de grabaciones de mandarin para ejercicios de escucha: el proyector de audio convierte grabaciones en texto (5/6 en palabras clave) que luego se comparan con el guion del curso.
- Automatizacion local con herramientas MCP: el modelo puede invocar acciones estructuradas (contrato MCP v1) en un servidor llama.cpp local, util para flujos de asistente personal sin salida a la nube.
- Despliegue en equipos con poca VRAM: al ocupar 2,98 GB combinados, es viable en portatiles con GPU consumer o incluso en CPU con llama.cpp para tareas de traduccion por lotes.
- Prototipado de asistentes bilingues en entornos sin conectividad: la inferencia local con `llama-server` permite integrar el modelo en aplicaciones de escritorio o kioscos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta evaluaciones propias del contrato MCP y del proyector multimodal:

| Prueba | Resultado |
|---|---|
| Contrato MCP v1 (acciones iniciales) | 23/24 casos superados |
| Palabras clave de imagen, proyector F16 | 6/6 |
| Palabras clave de imagen, proyector IQ4_XS-A5 | 6/6 |
| Palabras clave de audio mandarin, proyector F16 | 5/6 |
| Palabras clave de audio mandarin, proyector IQ4_XS-A5 | 5/6 |
| Lineas completas de mandarin (18 grabaciones), F16 | 6/18 |
| Lineas completas de mandarin (18 grabaciones), IQ4_XS-A5 | 6/18 |
| Lineas completas de mandarin, proyector todo-IQ4_XS | 4/18 |

El propio autor advierte que la muestra es demasiado pequena para establecer una ventaja general de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3 GB para los pesos combinados (decodificador IQ4_XS de 2,6 GB mas proyector de 0,36 GB); el autor indica que la memoria de trabajo del navegador puede superar los 4 GB en la aplicacion web.
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs consumer con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060) y en GPUs de datacenter como A100 o H100 sin problema de capacidad.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM para el modo texto; para multimodal con margen, 6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--mmproj` y `--jinja`; compatible con endpoints estilo OpenAI en `http://127.0.0.1:8080/v1`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor cita llama.cpp 26c4f74c7 como version de referencia para la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf | 4,65 B | 8192 (ejemplo) | GGUF IQ4_XS | apache-2.0 | Cuantizacion experimental con proyector multimodal |
| google/gemma-4-E2B-it | 4,65 B | no disponible | safetensors (base) | terminos de Google (verificar) | Modelo base instruction-tuned |
| unsloth/gemma-4-E2B-it-GGUF | 4,65 B | no disponible | GGUF | segun modelo base | Origen de los pesos GGUF usados por el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion experimental: el autor la describe como "experimental quantization" y no garantiza paridad con el modelo base en todas las tareas.
- Errores de transcripcion documentados: el proyector escribe 幾 en lugar de 几 y confunde 我教数学 con 我教授学; los homofonos y formatos numerales distintos cuentan como diferencias.
- Evaluacion con muestras pequenas (18 grabaciones, 24 casos MCP) que no permiten conclusiones generales de calidad.
- Las pruebas MCP son sinteticas, no ejecutaron acciones reales de herramientas y no usaron datos de aprendices.
- El autor recomienda usar un modelo de reconocimiento dedicado para conversacion en directo, en lugar del proyector.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- Restricciones de licencia: el repo declara Apache 2.0, pero el modelo base google/gemma-4-E2B-it tiene sus propios terminos que deben revisarse antes de uso comercial.
- Idiomas limitados a ingles y chino (con casos de cantonés); no se garantiza soporte de otros idiomas.
- El consumo de memoria en navegador puede superar los 4 GB, lo que puede impedir el uso en equipos con poca RAM.
- Los tamanos de descarga no incluyen memoria de trabajo, sobrecarga del navegador ni modelos de voz.

## Enlaces

- Hugging Face: https://huggingface.co/pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- GGUF de origen: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Aplicacion Free Live Translator: https://pearsonkyle.github.io/free-live-translator/me/ai
- Chat con Mo: https://pearsonkyle.github.io/free-live-translator/talk/free
- Codigo fuente: https://github.com/pearsonkyle/free-live-translator
- Quant-Tuner: https://github.com/pearsonkyle/Quant-Tuner
- Dataset LLMTK: https://huggingface.co/datasets/pearsonkyle/llmtk-sft-corpus-v2
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
