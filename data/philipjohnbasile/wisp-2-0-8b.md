# philipjohnbasile/Wisp-2-0.8B

## Resumen

Wisp-2-0.8B es un modelo de completado de codigo (fill-in-the-middle) desarrollado por Wisp Science Lab (Philip John Basile) como fine-tuning del modelo base Qwen/Qwen3.5-0.8B-Base. Con 752 millones de parametros reales, esta especializado en autocompletado en el cursor dentro de entornos de desarrollo, no en generacion de codigo conversacional generica. Su propuesta de valor es la latencia: en la edicion MLX de 8 bits para Apple Silicon reporta 27,5 ms por pulsacion en caliente y 358 tok/s en decodificacion forzada de 24 tokens.

El modelo incorpora innovaciones poco habituales en esta escala: decodificacion especulativa nativa EAGLE-3 de 3 tokens junto con una cache de prefijo hibrida GDN+FA (Gated DeltaNet mas Flash Attention), lo que le permite emitir rafagas de 3 tokens por paso con salida greedy sin perdida. Segun el autor, esto supone una aceleracion de 1,41x en tiempo real frente a su propia ruta autorregresiva y 1,92x por token frente a Qwen2.5-Coder-1.5B.

Es relevante ahora porque demuestra que un modelo sub-1B puede alcanzar latencias de autocompletado percibidas como instantaneas (por debajo del umbral de 50 ms) en hardware de consumo Apple, un nicho donde hasta hace poco dominaban modelos mas grandes o servicios en la nube. La licencia Apache-2.0 y el formato MLX lo hacen directamente desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 con Gated DeltaNet (GDN) hibrido y cache de prefijo GDN+FA; decodificacion especulativa EAGLE-3 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX-8bit (edicion publicada); BF16 en el modelo base |
| Idiomas soportados | codigo (11 lenguajes en el benchmark: incluye Rust, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); MLX-8bit en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base y se ajusta para completado de codigo en el cursor mediante fill-in-the-middle. La arquitectura combina capas de atencion con Gated DeltaNet (un mecanismo de estado lineal con compuertas) y una cache de prefijo hibrida denominada Multi-Anchor Hybrid GDN+FA, que mezcla GDN con Flash Attention para acelerar la reutilizacion de contexto en ediciones sucesivas del mismo fichero.

El entrenamiento se orienta a prediccion multi-token (MTP) con decodificacion especulativa EAGLE-3 nativa de 3 tokens, de modo que el modelo propone tres tokens por paso y los verifica en una sola pasada manteniendo salida greedy identica a la autorregresiva. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Completado de codigo fill-in-the-middle (FIM) en el cursor, con soporte de formato PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle).
- Autocompletado multi-token: emite rafagas de 3 tokens por paso mediante decodificacion especulativa EAGLE-3, con salida greedy sin perdida.
- Prediccion multi-token (MTP) integrada en el propio modelo, no como capa externa.
- Generacion de texto y codigo en modo conversacional basico (tag `conversational`).
- Cobertura de al menos 11 lenguajes de programacion segun el benchmark del autor (incluye Rust, entre otros).
- Optimizado para Apple Silicon mediante la edicion MLX-8bit.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Autocompletado en el editor (IDE): el modelo completa la linea en el cursor con latencias de 27,5 ms en caliente sobre Apple Silicon, por debajo del umbral de 50 ms en el que la sugerencia se percibe instantanea, lo que reduce la friccion al escribir codigo.
- Asistentes de codigo locales y privados: al ejecutarse en MLX-8bit sobre hardware Apple de consumo, permite autocompletado sin enviar el codigo a la nube, adecuado para entornos con requisitos de confidencialidad.
- Relleno de huecos en refactorizaciones: el formato FIM (PSM y SPM) permite insertar codigo entre un prefijo y un sufijo existentes, util para completar firmas de funciones, cuerpos de metodos o bloques entre llaves.
- Generacion de codigo en pipelines de CI/CD: integrable via `transformers` para tareas de completado por lotes sobre ficheros o diffs, con la ventaja de un modelo de 1,6 GB de repo facil de empaquetar en contenedores.
- Prototipado de herramientas de desarrollo: el playground y la edicion MLX permiten evaluar rapidamente la calidad de sugerencias antes de integrar el modelo en un producto de edicion de codigo.
- Extensiones de editor para equipos con Mac: la ruta MLX-8bit y la cache de prefijo hibrida estan pensadas para sesiones de tecleo continuo, donde la reutilizacion de contexto entre pulsaciones es critica.
- Educacion y demostraciones de decodificacion especulativa: el modelo sirve como caso practico reproducible de MTP con EAGLE-3 en un tamano manejable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, segun el campo `verified: false` del model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | Exact Match, 100% PSM, MLX-8bit | 32,86 |
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | Exact Match, 100% SPM, MLX-8bit | 30,56 |

Metricas de latencia declaradas por el autor (Apple M5 Max, MLX-8bit, MTP D=3):

| Metrica | Valor |
|---|---|
| Pulsacion en caliente (warm keystroke), p50 | 27,5 ms |
| Tokens por paso | 2,88x |
| Decodificacion forzada de 24 tokens | 358 tok/s |
| Aceleracion MTP en tiempo real frente a ruta autorregresiva | 1,41x |
| Ventaja por token frente a Qwen2.5-Coder-1.5B | 1,92x |
| Pulsacion en caliente frente a Qwen2.5-Coder-0.5B | 2,65x mas rapido |
| Fugas de fence | 0 |
| Tamano de descarga de pesos | 1,45 GB |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB en 8 bits (1,45 GB de descarga de pesos); en BF16 en torno a 1,5 GB.
- GPU recomendadas: Apple Silicon (M-series) para la edicion MLX-8bit; en el ecosistema CUDA, cualquier GPU con 2 GB o mas de memoria es suficiente para el modelo en 8 bits.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 y superiores, e incluso integradas con suficiente memoria compartida). El objetivo declarado es Apple Silicon.
- Opciones de despliegue: `transformers` (libreria declarada), MLX para Apple Silicon; llama.cpp, Ollama, vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 27,5 ms por pulsacion en caliente y 358 tok/s en decodificacion forzada de 24 tokens sobre Apple M5 Max con MLX-8bit, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Wisp-2-0.8B | 752 M | no disponible | FIM + MTP especulativo, MLX | Apache-2.0 | 32,86 EM en Tier-1 FIM; 27,5 ms warm keystroke (MLX-8bit) |
| Qwen2.5-Coder-0.5B | 0,5 B | no disponible | Completado de codigo | Apache-2.0 | Referencia del autor: Wisp-2 es 2,65x mas rapido en warm keystrokes |
| Qwen2.5-Coder-1.5B | 1,5 B | no disponible | Completado de codigo | Apache-2.0 | Referencia del autor: Wisp-2 es 1,92x mas rapido por token |
| Wisp-2.1-1.5B-Pro | 1,5 B (aproximado) | no disponible | FIM + MTP, edicion posterior | Apache-2.0 | Edicion mas reciente del mismo autor: 37,99% blind Tier-1 EM, 90,0% ejecutable Tier-2A, 30,4 ms warm keystroke en 1,64 GB |

Los datos de rendimiento de los modelos comparados provienen exclusivamente de las afirmaciones del autor en la model card; no se dispone de mediciones independientes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en completado de codigo: su rendimiento en generacion de texto general, razonamiento o matematicas no esta documentado y probablemente sea limitado a 752 M de parametros.
- El benchmark principal es propio y no verificado de forma independiente (`verified: false`); los 32,86 de Exact Match corresponden a un conjunto custom del autor.
- Las metricas de latencia se midieron exclusivamente en Apple M5 Max con MLX-8bit; el rendimiento en CUDA, CPU u otro hardware Apple puede diferir sustancialmente.
- No se documentan datos sobre sesgos, tasas de alucinacion ni comportamiento fuera del dominio del codigo.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para ficheros grandes o contexto de repositorio extenso.
- Solo se declara el idioma `code`; el soporte de lenguaje natural (incluido el castellano) no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B-Base, tambien Apache-2.0 segun la model card.
- Existe una edicion posterior (Wisp-2.1-1.5B-Pro) con mejores resultados declarados; para nuevos despliegues conviene evaluar esa version antes que la 0.8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Edicion Apple Silicon (MLX-8bit): https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Playground (Space): https://huggingface.co/spaces/philipjohnbasile/wisp-2-demo
- Coleccion de la familia Wisp: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Sitio del laboratorio: https://wisp.science/
- Pagina de modelos: https://wisp.science/models/
- Edicion posterior Wisp-2.1-1.5B-Pro MLX: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Edicion posterior Wisp-2.1-1.5B-Pro BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground de Wisp-2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Recibo de mediciones (stage_d_summary.json): https://huggingface.co/philipjohnbasile/Wisp-2-0.8B/blob/main/evidence/receipts/stage_d_summary.json
