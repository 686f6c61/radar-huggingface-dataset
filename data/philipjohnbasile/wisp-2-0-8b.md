# philipjohnbasile/Wisp-2-0.8B

## Resumen

Wisp-2-0.8B es un modelo de generacion de codigo especializado en autocompletado en el cursor (fill-in-the-middle, FIM), desarrollado por Wisp Science Lab (autor de Hugging Face: philipjohnbasile) como ajuste fino del modelo base Qwen/Qwen3.5-0.8B-Base. Con aproximadamente 0.8 mil millones de parametros, su objetivo es ofrecer latencia de nivel IDE local (27,5 ms en keystroke en caliente sobre Apple Silicon con MLX en 8 bits) sin depender de la nube.

El modelo combina decodificacion especulativa nativa de 3 tokens (EAGLE-3) con una cache de prefijo hibrida Multi-Anchor GDN+FA, lo que le permite emitir rafagas de 3 tokens por paso y alcanzar 358 tok/s en decodificacion forzada de 24 tokens. Se distribuye con licencia Apache-2.0 y esta orientado a completado de codigo multilingue en entornos locales, con una edicion especifica para Apple Silicon (MLX-8bit) y pesos en safetensors.

Su relevancia actual radica en que demuestra que un modelo sub-1000M puede igualar o superar en metricas de latencia percibida a modelos de codigo mas grandes (Qwen2.5-Coder-0.5B y 1.5B) en tareas de autocompletado, gracias a la combinacion de MTP y cache de prefijo, lo que lo hace viable para integracion en editores y asistentes de codigo en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B-Base con Gated DeltaNet (GDN) y atencion hibrida, decodificacion especulativa EAGLE-3 de 3 tokens |
| Parametros totales | ~0,8 mil millones (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8 bits (edicion Apple Silicon); BF16 en la variante base |
| Idiomas soportados | codigo (11 lenguajes en el benchmark; no se declaran idiomas naturales) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); edicion MLX-8bit separada |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3.5-0.8B-Base, por lo que hereda la arquitectura Qwen3.5 con atencion hibrida basada en Gated DeltaNet (GDN) combinada con atencion completa (FA, full attention). Sobre esa base, el autor incorpora decodificacion especulativa nativa de 3 tokens mediante EAGLE-3, junto con una cache de prefijo hibrida denominada Multi-Anchor GDN+FA, disenada para acelerar el autocompletado en contexto de repositorio.

El entrenamiento se orienta especificamente a fill-in-the-middle (FIM) con prediccion multi-token (MTP), y se evalua sobre un conjunto ciego de 566 casos en 30 repositorios y 11 lenguajes con fecha posterior a 2026-06-01. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacada es la combinacion de MTP con la cache de prefijo para reducir la latencia por keystroke en entornos locales, con salida greedy sin perdida (100% lossless).

## Capacidades

- Generacion de codigo y autocompletado en el cursor mediante fill-in-the-middle (FIM) en formatos PSM y SPM.
- Prediccion multi-token (MTP) con decodificacion especulativa de 3 tokens por paso.
- Completado de codigo en contexto de repositorio (repo-context FIM), evaluado en 11 lenguajes.
- Capacidad conversacional (tag "conversational" en la model card).
- Orientado a entornos locales, con edicion optimizada para Apple Silicon (MLX-8bit).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues naturales: no disponibles; el modelo declara solo el idioma "code".

## Casos de uso

- Autocompletado en IDE local: el modelo esta disenado para emitir sugerencias en el cursor con latencia de 27,5 ms en caliente sobre Apple Silicon, por debajo del umbral de 50 ms en el que el autocompletado se percibe como instantaneo, lo que permite integrarlo en editores sin round-trip a la nube.
- Asistente de codigo para desarrolladores en portatiles Apple: la edicion MLX-8bit ocupa 1,45 GB de descarga de pesos y 1,64 GB en la variante Pro, por lo que cabe en memoria unificada de equipos Apple sin GPU dedicada.
- Completado en contexto de repositorio: su evaluacion en 30 repositorios y 11 lenguajes con FIM indica que puede usarse para sugerir lineas coherentes con el contexto circundante del fichero y del proyecto.
- Pipelines de CI/CD para revision de codigo: al ser un modelo pequeno y con licencia Apache-2.0, puede desplegarse en contenedores para generar fragmentos de codigo o rellenar plantillas en tareas automatizadas de documentacion y tests.
- Prototipado rapido de funciones: en un editor o notebook, el modelo puede completar firmas y cuerpos de funciones a partir de contexto parcial, reduciendo el tiempo de escritura de codigo repetitivo.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, evita enviar codigo propietario a servicios externos, lo que encaja en equipos con politicas de confidencialidad estrictas.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: su implementacion EAGLE-3 de 3 tokens y su cache Multi-Anchor GDN+FA sirven como referencia para investigar aceleracion de inferencia en modelos pequenos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 langs) | Exact Match (100% PSM, MLX-8bit) | 32,86 |
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 langs) | Exact Match (100% SPM, MLX-8bit) | 30,56 |

Metricas de latencia declaradas por el autor (MLX-8bit, Apple M5 Max):

| Metrica | Valor |
|---|---|
| Warm keystroke (MLX) | 27,5 ms |
| Tokens por paso (MLX) | 2,88x |
| Forced-24 rate (MLX) | 358 tok/s |
| Aceleracion MTP real | 1,41x sobre su propia ruta autoregresiva |
| Ventaja frente a Qwen2.5-Coder-1.5B | 1,92x por token |
| Ventaja en warm keystrokes frente a Qwen2.5-Coder-0.5B | 2,65x |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica una descarga de pesos de 1,45 GB en la edicion MLX-8bit, lo que sugiere un requisito de memoria en torno a 1,6-2 GB en cuantizacion de 8 bits.
- GPU recomendadas: Apple Silicon (el autor reporta mediciones en Apple M5 Max); no se especifican GPU NVIDIA recomendadas.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada; no se confirma compatibilidad con GPU consumer NVIDIA en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); edicion MLX-8bit para Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 27,5 ms warm keystroke p50, 358 tok/s en decodificacion forzada de 24 tokens y 2,88x tokens por paso en MLX-8bit sobre Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2-0.8B | ~0,8B | no disponible | 32,86 EM (PSM) / 30,56 EM (SPM) en benchmark propio | Apache-2.0 | Hugging Face (safetensors y MLX-8bit) |
| Qwen2.5-Coder-0.5B | ~0,5B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B | ~1,5B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Wisp-2.1-1.5B-Pro | ~1,5B | no disponible | 37,99% EM Tier-1 / 90,0% ejecutable Tier-2A (segun autor) | no disponible en la informacion | Hugging Face (BF16 y MLX) |

La comparativa de latencia declarada por el autor situa a Wisp-2-0.8B MLX-8bit como 2,65x mas rapido en warm keystrokes que Qwen2.5-Coder-0.5B y 1,92x mas rapido por token que Qwen2.5-Coder-1.5B. No se dispone de datos de contexto ni de benchmarks estandar para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; al ser un modelo de completado de codigo, puede generar fragmentos sintacticamente plausibles pero incorrectos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el modelo declara unicamente el idioma "code", sin soporte documentado de lenguajes naturales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-0.8B-Base, por lo que deben respetarse las condiciones de la licencia del modelo base.
- Caveats para produccion: los resultados de benchmarks y latencias son declarados por el autor y no estan verificados; el recuento de parametros no esta verificado; las mediciones de latencia se realizaron en Apple M5 Max con MLX-8bit y pueden no trasladarse a otras plataformas; no se documentan opciones de despliegue fuera de transformers y MLX.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Edicion Apple Silicon (MLX-8bit): https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-demo
- Coleccion Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Wisp Science Lab: https://wisp.science/
- Pagina de modelos: https://wisp.science/models/
- Edicion posterior Wisp-2.1-1.5B-Pro (BF16): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Edicion posterior Wisp-2.1-1.5B-Pro MLX: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Playground Wisp-2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Recibo de metricas: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B/blob/main/evidence/receipts/stage_d_summary.json
