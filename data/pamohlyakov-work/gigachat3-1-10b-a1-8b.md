# pamohlyakov-work/GigaChat3.1-10B-A1.8B

## Resumen

GigaChat 3.1 Lightning (repositorio `pamohlyakov-work/GigaChat3.1-10B-A1.8B`) es un modelo instructivo de la familia GigaChat 3.1, publicado originalmente por ai-sage y redistribuido en esta cuenta en formato FP8. Se trata de un modelo de mezcla de expertos (MoE) con 10.000 millones de parámetros totales y 1.800 millones activos por token, disenado para cargas de asistente multilingue con baja latencia: razonamiento, generacion de codigo, function calling y despliegue en produccion.

La arquitectura combina MoE con Multi-head Latent Attention (MLA), que comprime la cache KV en una representacion latente para reducir memoria y mejorar el throughput en contextos largos, y Multi-Token Prediction (MTP), que permite decodificacion especulativa o paralela. El modelo se distribuye en FP8 nativo (no solo cuantizado a posteriori), con variantes BF16 y GGUF publicadas por el autor original.

Su relevancia actual radica en la relacion capacidad/coste: con solo 1.800 millones de parametros activos alcanza throughput de modelos densos mucho mas pequenos (hasta 3.958 tokens/s de salida en FP8 con MTP sobre una H100) y compite en benchmarks rusos e ingleses con modelos densos de 4B como Qwen3-4B-Instruct o gemma-3-4b-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-head Latent Attention (MLA) y Multi-Token Prediction (MTP); tipo `deepseek_v3` en transformers |
| Parametros totales | 10B |
| Parametros activos | 1.8B |
| Longitud de contexto | no disponible (el tag `long-context` figura en el repositorio, sin cifra concreta) |
| Tipos de cuantizacion | FP8 nativo (este repositorio); BF16 y GGUF disponibles en repositorios del autor original |
| Idiomas soportados | Ruso (ru) e ingles (en); el corpus base cubre 10 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8); GGUF y BF16 en repositorios separados |
| Tamano del repositorio | 12.3 GB |
| Modelo base | ai-sage/GigaChat3-10B-A1.8B-base |
| Libreria / pipeline | transformers / text-generation |
| Descargas / likes | 61 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE personalizada con 10B de parametros totales y 1.8B activos en inferencia, lo que permite escalar la capacidad del modelo manteniendo un presupuesto de computo activo muy inferior al de un denso de tamano equivalente. La atencion es Multi-head Latent Attention (MLA), que comprime la cache KV en una representacion latente y reduce el uso de memoria en contextos largos. Ademas, se entrena con Multi-Token Prediction (MTP), lo que habilita decodificacion especulativa o paralela en produccion.

El corpus base de GigaChat 3 abarca 10 idiomas e incluye libros, material academico, datasets de codigo y matematicas, con deduplicacion, filtrado de idioma y controles automaticos de calidad. Aproximadamente 5,5 billones de tokens del corpus son sinteticos: pares pregunta-respuesta generados a partir de textos fuente, cadenas de prompt inverso, notas generadas por modelo incrustadas en textos, tareas de matematicas y programacion olimpica, y tests sinteticos de codigo y razonamiento. Para la version 3.1 se ampliaron dominios duros (matematicas, finanzas, fisica, ingenieria, biologia, quimica y medicina), se reforzo la validacion de formato Markdown/LaTeX y se anadieron datos de busqueda con citas, interpretacion de codigo con ficheros, personalizacion y dialogos agenticos con llamadas a herramientas ejecutables.

En post-entrenamiento destaca un stage completo de DPO entrenado en FP8 nativo (no cuantizado despues), con cabezas MTP entrenadas durante el DPO, gamma ponderado con decaimiento exponencial en secuencias largas y mayor robustez frente a modos de fallo con bucles. Segun el autor, el DPO en FP8 nativo recupera e incluso supera en algunos casos la calidad del BF16 usando bastante menos memoria. El pipeline de SFT se optimizo con sequence packing, paralelismo dinamico de secuencias y optimizaciones de pipeline.

## Capacidades

- Generacion de texto conversacional e instructiva en ruso e ingles.
- Razonamiento multi-paso y resolucion de problemas (BBH, SuperGPQA, MMLU PRO).
- Generacion y comprension de codigo (HumanEval Plus).
- Matematicas, incluidas tareas de estilo olimpiada presentes en el corpus sintetico.
- Tool calling / function calling y dialogos agenticos con llamadas a herramientas ejecutables.
- Escenarios de busqueda con citas y personalizacion.
- Interpretacion de codigo con ficheros.
- Contexto largo (etiquetado como `long-context`, sin longitud concreta publicada).
- Decodificacion especulativa mediante cabezas MTP.
- Capacidades multilingues limitadas al ruso y al ingles en la ficha del modelo.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Asistente conversacional en ruso: el modelo esta optimizado para cargas de asistente multilingue con enfasis en ruso (MMLU RU 0.6803, RUBQ 0.6646), por lo que es adecuado para atencion al cliente o asistentes internos en ese idioma con baja latencia gracias a sus 1.8B parametros activos.
- Generacion de codigo asistida: con HumanEval Plus de 0.7317 y soporte de tool calling, puede integrarse en IDE o pipelines de revision para autocompletar, explicar y corregir codigo.
- Agentes con herramientas: los datos de entrenamiento incluyen dialogos agenticos con llamadas ejecutables, lo que permite construir flujos multi-paso que invocan APIs o funciones.
- Busqueda aumentada con citas: el post-entrenamiento incorpora datos de busqueda con citas, util para asistentes que responden con referencias a fuentes.
- Despliegue de alto throughput: en FP8 con MTP alcanza 3.958 tokens/s de salida y 8.054 tokens/s totales en una H100 con concurrencia 32, adecuado para servicios con muchos usuarios simultaneos.
- Razonamiento sobre dominios tecnicos: la expansion de dominios duros (matematicas, fisica, quimica, medicina, finanzas) lo hace util para asistentes de soporte tecnico o educativo.
- Interpretacion de codigo con ficheros: puede analizar repositorios o ficheros concretos en flujos de soporte a desarrolladores.

## Benchmarks y rendimiento

Resultados publicados en la model card (fraccion de acierto):

| Dominio | Metrica | GigaChat-3-Lightning | GigaChat-3.1-Lightning | Qwen3-1.7B-Instruct | Qwen3-4B-Instruct | SmolLM3 | gemma-3-4b-it |
|---|---|---:|---:|---:|---:|---:|---:|
| General | MMLU RU | 0.683 | 0.6803 | - | 0.597 | 0.500 | 0.519 |
| General | RUBQ | 0.652 | 0.6646 | - | 0.317 | 0.636 | 0.382 |
| General | MMLU PRO | 0.606 | 0.6176 | 0.410 | 0.685 | 0.501 | 0.410 |
| General | MMLU EN | 0.740 | 0.7298 | 0.600 | 0.708 | 0.599 | 0.594 |
| General | BBH | 0.453 | 0.5758 | 0.3317 | 0.717 | 0.416 | 0.131 |
| General | SuperGPQA | 0.273 | 0.2939 | 0.209 | 0.375 | 0.246 | 0.201 |
| Code | HumanEval Plus | 0.695 | 0.7317 | 0.628 | 0.878 | 0.701 | 0.701 (truncado) |

Throughput medido con vLLM 0.17.1rc1.dev158, concurrencia 32, 1x H100 80GB SXM5:

| Modelo | Output tps | Total tps | TPOT | Dif. vs Lightning BF16 |
|---|---:|---:|---:|---:|
| GigaChat-3.1-Lightning BF16 | 2.866 | 5.832 | 9.52 | +0.0% |
| GigaChat-3.1-Lightning BF16 + MTP | 3.346 | 6.810 | 8.25 | +16.7% |
| GigaChat-3.1-Lightning FP8 | 3.382 | 6.883 | 7.63 | +18.0% |
| GigaChat-3.1-Lightning FP8 + MTP | 3.958 | 8.054 | 6.92 | +38.1% |
| YandexGPT-5-Lite-8B | 3.081 | 6.281 | 7.62 | +7.5% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 12.3 GB en FP8, por lo que la inferencia en FP8 requiere del orden de 12-14 GB de VRAM mas cache KV (reducida por MLA). Las variantes BF16 y GGUF permiten ajustar el consumo.
- GPU recomendadas: el autor midio throughput en una H100 80GB SXM5; por tamano, el modelo deberia caber tambien en A100 40/80GB, L40S y GPUs consumer de 16-24 GB en FP8 o cuantizaciones GGUF inferiores.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) y GPUs de 16 GB con cuantizacion; no hay datos oficiales de consumo en consumer.
- Opciones de despliegue: transformers, text-generation-inference (endpoints compatibles), vLLM (usado en las mediciones del autor), llama.cpp/Ollama mediante la variante GGUF.
- Latencia y throughput: en H100 con concurrencia 32, FP8 + MTP ofrece 3.958 tokens/s de salida, TPOT de 6.92 ms y 8.054 tokens/s totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave |
|---|---|---|---|---|
| GigaChat 3.1 Lightning | 10B totales / 1.8B activos (MoE) | no disponible | MIT | MMLU RU 0.6803, RUBQ 0.6646, HumanEval Plus 0.7317 |
| Qwen3-4B-Instruct | 4B densos | no disponible en la informacion | no disponible en la informacion | MMLU EN 0.708, MMLU PRO 0.685, HumanEval Plus 0.878 |
| SmolLM3 | no disponible | no disponible | no disponible en la informacion | MMLU EN 0.599, HumanEval Plus 0.701 |
| gemma-3-4b-it | 4B densos | no disponible en la informacion | no disponible en la informacion | MMLU EN 0.594, MMLU PRO 0.410 |
| YandexGPT-5-Lite-8B | 8B | no disponible | no disponible en la informacion | Throughput 3.081 tps salida en H100 |

GigaChat 3.1 Lightning destaca en ruso (MMLU RU y RUBQ) y en razonamiento BBH (0.5758), pero queda por detras de Qwen3-4B-Instruct en MMLU PRO, SuperGPQA y HumanEval Plus. Su ventaja principal es el throughput por hardware.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado con un corpus sintetico masivo (5,5 billones de tokens) existe riesgo de sesgos derivados de los datos generados.
- Riesgo de alucinacion: no cuantificado; el autor menciona robustez frente a bucles tras el DPO, pero no hay tasas de alucinacion publicadas.
- Idioma: la ficha declara solo ruso e ingles, aunque el corpus base cubre 10 idiomas; el rendimiento en otros idiomas no esta garantizado.
- Contexto: la longitud exacta de contexto no esta publicada, por lo que no debe asumirse una ventana concreta sin verificar en la configuracion del modelo.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los repositorios del autor original (ai-sage) y de los modelos base.
- Este repositorio es una redistribucion de terceros (`pamohlyakov-work`) con solo 61 descargas y 0 likes; para produccion es preferible referenciar los repositorios oficiales de ai-sage.
- Los resultados de benchmarks provienen de la model card del autor original y no han sido verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pamohlyakov-work/GigaChat3.1-10B-A1.8B
- Modelo base: https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-base
- Checkpoint BF16: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Version GGUF: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-GGUF
- Articulo en Habr: https://habr.com/en/companies/sberbank/articles/1014146/
- Codigo de medicion de throughput: https://gist.github.com/chameleon-lizard/07c5fdc658da63b0fdf105ae5a752344
