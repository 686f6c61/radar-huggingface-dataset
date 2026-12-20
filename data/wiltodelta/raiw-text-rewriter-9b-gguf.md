# wiltodelta/raiw-text-rewriter-9b-GGUF

## Resumen

RAIW Text Rewriter 9B GGUF es la distribucion cuantizada en formato GGUF del modelo `wiltodelta/raiw-text-rewriter-9b`, un modelo de reescritura de texto orientado a "humanizar" prosa generada por IA manteniendo la fidelidad factual. Lo desarrolla el usuario wiltodelta sobre el modelo base `Qwen/Qwen3.5-9B` (licencia Apache-2.0), y se distribuye para su uso directo en Ollama, llama.cpp y LM Studio. El modelo reescribe texto en una sola pasada ("1 shot") en nueve idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO) y 35 dominios cotidianos, empresariales, legales, tecnicos y de formato largo.

Su relevancia radica en el enfoque declarado de "factual style transfer": no se limita a parafrasear, sino que declara preservar el 98,3 % de las cifras exactas y un 93,9 % de fidelidad factual estricta segun el benchmark del autor, con una tasa de deteccion humana del 95,5 % en GPTZero 5.0b. Esto lo posiciona como una herramienta especializada para eliminar marcas estilisticas de IA en documentos que deben conservar datos verificables (informes, textos legales, documentacion tecnica).

El repositorio GGUF ofrece dos cuantizaciones (Q4_K_M de 5,3 GiB y Q8_0 de 8,9 GiB) y el autor indica que el modelo ha sido superado por una version posterior basada en Gemma-4-12B (`v11`), publicada en el repositorio `wiltodelta/ai-text-humanizer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-9B (no se detallan mas caracteristicas en la informacion disponible) |
| Parametros totales | 9B (segun el nombre del modelo y el modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 4096 tokens (recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (4-bit) y Q8_0 (8-bit); tambien existe version MLX 4-bit en otro repositorio |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien bf16 en el repo base y MLX 4-bit en repo separado) |

Tamano de los archivos: `raiw-text-rewriter-9b-v9-Q4_K_M.gguf` ocupa 5,3 GiB (8 GB+ de RAM/VRAM recomendados) y `raiw-text-rewriter-9b-v9-Q8_0.gguf` ocupa 8,9 GiB (12 GB+ recomendados). El tamano total del repositorio es de 60,8 GB.

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen3.5-9B`, un transformer de 9.000 millones de parametros con licencia Apache-2.0. La model card no detalla la arquitectura interna (numero de capas, atencion, etc.) ni la composicion del dataset de entrenamiento. El sufijo del nombre de la version (`qwen35-9b-v9-dpo`) indica que se aplico un ajuste con DPO (Direct Preference Optimization) sobre la version v9, aunque no se especifica el volumen de datos ni el proceso completo de alineamiento.

La innovacion declarada es el "factual style transfer": el modelo reescribe la prosa para adoptar cadencias humanas en una sola pasada mientras preserva cifras y hechos verificables. La model card recomienda usar la plantilla ChatML con el modo de razonamiento desactivado (`enable_thinking=false`, equivalente a desactivar las etiquetas think), `temperature=1.0`, `top_p=0.95` y un contexto de hasta 4096 tokens. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Reescritura de texto generado por IA para adoptar estilo humano ("humanizacion") en una sola pasada.
- Preservacion de fidelidad factual y de cifras exactas durante la reescritura.
- Parafraseo y transferencia de estilo ("style transfer") en 35 dominios: cotidianos, empresariales, legales, tecnicos y de formato largo.
- Soporte multilingue en 9 idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Eliminacion de marcas estilisticas de IA orientada a reducir la deteccion por clasificadores como GPTZero.
- Compatibilidad con endpoints y despliegue en Ollama, llama.cpp y LM Studio.
- No se declaran capacidades de vision, audio, tool calling ni razonamiento multi-paso; de hecho, la model card recomienda desactivar el modo de razonamiento.

## Casos de uso

- Humanizacion de borradores generados por IA en marketing y contenidos: reescribir articulos o posts manteniendo cifras y afirmaciones clave, usando el modo de una pasada y los 4096 tokens de contexto para piezas de formato medio.
- Documentacion tecnica y manuales: reescribir secciones generadas automaticamente para que suenen naturales sin alterar valores numericos, versiones o parametros, gracias a la fidelidad numerica declarada del 98,3 %.
- Textos legales y administrativos: adaptar la redaccion de clausulas o resumenes generados por IA a un tono mas humano y menos "plantilla", con la cautela de revision humana por la naturaleza sensible del dominio.
- Localizacion multilingue: reescribir contenido en cualquiera de los 9 idiomas soportados para unificar el tono de voz de la marca entre mercados, usando el mismo modelo sin necesidad de pipelines por idioma.
- Redaccion academica o de informes largos: procesar secciones de documentos extensos en fragmentos de hasta 4096 tokens para reducir el estilo reconocible de IA antes de la revision final.
- Integracion en pipelines de edicion automatica: desplegar el GGUF en Ollama o llama.cpp como paso de postprocesado de texto generado por otros LLM, aplicando la plantilla ChatML y los parametros de muestreo recomendados.
- Evaluacion y auditoria de deteccion de IA: usar el modelo como referencia para probar la robustez de clasificadores propios (GPTZero u otros) frente a reescrituras que conservan los hechos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente, segun el campo `verified: false` del model-index):

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | 93,9 % | Held-Out 35-Domain 9-Language Benchmark (v6) |
| Exact Numeric Fidelity (9 idiomas, N=115) | 98,3 % | Held-Out 35-Domain 9-Language Benchmark (v6) |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | 95,5 % (21/22) | Evaluacion en vivo con GPTZero 5.0b |

La model card menciona ademas una probabilidad mediana de IA de 0,0001 en la evaluacion con GPTZero. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB o mas para la cuantizacion Q4_K_M (5,3 GiB de pesos); 12 GB o mas para Q8_0 (8,9 GiB de pesos).
- GPU recomendadas: no se especifican modelos concretos; por tamano, caben en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB o mas y con Q8_0 en tarjetas de 12 GB o mas.
- Opciones de despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer` o `ollama run hf.co/wiltodelta/raiw-text-rewriter-9b-GGUF:Q4_K_M`), llama.cpp, LM Studio, y version MLX 4-bit (4,69 GiB) para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Contexto maximo recomendado: 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAIW Text Rewriter 9B (este modelo) | 9B | Hasta 4096 tokens | Humanizacion de texto IA con fidelidad factual, 9 idiomas | Apache-2.0 | GGUF, bf16 y MLX 4-bit en Hugging Face |
| RAIW Text Rewriter 4B GGUF | 4B (inferido del nombre) | no disponible | Version compacta del mismo enfoque | Apache-2.0 (heredada del repo base) | GGUF de 2,6 GiB |
| Gemma-4-12B GGUF (`wiltodelta/ai-text-humanizer`, v11) | 12B (inferido del nombre) | no disponible | Version posterior que el autor indica como sustituta | no disponible en la informacion | Ollama y Hugging Face |
| Qwen3.5-9B (modelo base) | 9B | no disponible | LLM generalista, sin especializacion en humanizacion | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse como indicativos.
- El propio autor indica que el modelo ha sido superado por una version posterior basada en Gemma-4-12B (`v11`); para nuevos despliegues se recomienda evaluar esa version.
- La model card no detalla sesgos conocidos, datos de entrenamiento ni limitaciones por idioma; no hay informacion disponible al respecto.
- Riesgo de alucinacion no cuantificado: aunque se declara alta fidelidad factual y numerica, la reescritura puede introducir cambios de matiz; conviene revision humana en dominios criticos (legal, medico, financiero).
- El contexto de trabajo recomendado es de 4096 tokens, limitado para documentos muy largos sin fragmentacion.
- El uso esta orientado a eliminar marcas estilisticas de IA; su uso debe evaluarse frente a politicas de plataformas, contextos academicos o normativas que exijan declarar contenido generado por IA.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se debe verificar el cumplimiento de la licencia del modelo base Qwen3.5-9B.
- Se recomienda desactivar el modo de razonamiento (`enable_thinking=false`) y usar los parametros de muestreo indicados; otros ajustes pueden degradar la calidad de la reescritura.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Modelo base bf16 y benchmarks: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Repositorio canonico (version actual, Gemma-4-12B): https://huggingface.co/wiltodelta/ai-text-humanizer
- Version MLX 4-bit para Apple Silicon: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Version compacta 4B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Repositorio GitHub con CLI y ejemplos: https://github.com/wiltodelta/ai-text-humanizer
