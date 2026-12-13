# philipjohnbasile/Wisp-2-0.8B-MLX-8bit

## Resumen

Wisp-2-0.8B-MLX-8bit es la cuantización a 8 bits en formato MLX del modelo Wisp-2-0.8B, un modelo de completado de código (fill-in-the-middle) desarrollado por Wisp Science Lab y publicado por philipjohnbasile. Deriva del modelo base Qwen/Qwen3.5-0.8B-Base (Apache-2.0) y está especializado en autocompletado de código en el cursor con predicción multi-token, orientado específicamente a Apple Silicon mediante la librería MLX.

El modelo resuelve el problema de la latencia en autocompletado local: en lugar de generar un token por paso, emplea decodificación especulativa EAGLE-3 de 3 tokens junto con una caché de prefijo híbrida GDN+FA (Multi-Anchor Hybrid), logrando un paso de teclado en caliente de 27,5 ms p50 en un Apple M5 Max. Con 752.393.024 parámetros reales (0,8B nominales), el artefacto pesa 854 MiB y está pensado para ejecutarse íntegramente en local sobre hardware Apple.

Es relevante ahora porque demuestra que un modelo sub-1B puede ofrecer autocompletado con latencia por debajo del umbral de percepción humana (~50 ms) en hardware de consumo, sin depender de la nube. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5, con capas Gated DeltaNet (GDN) y atención completa (FA); decodificación especulativa EAGLE-3 |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); existe versión BF16 del modelo base |
| Idiomas soportados | código (11 lenguajes en el benchmark declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 854 MiB de descarga |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y se especializa en completado fill-in-the-middle (FIM) con predicción multi-token (MTP). La arquitectura combina capas Gated DeltaNet con atención completa, y el artefacto incorpora decodificación especulativa nativa EAGLE-3 de 3 tokens, verificada con salida greedy 100% sin pérdida. La caché de prefijo Multi-Anchor Hybrid GDN+FA es una innovación propia del autor para acelerar la reutilización de contexto en el editor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El benchmark declarado evalúa sobre repositorios posteriores a 2026-06-01 (n=566, 30 repos, 11 lenguajes), lo que sugiere un cuidado por evitar contaminación de datos, pero no se detalla el proceso de entrenamiento en la información disponible.

## Capacidades

- Completado de código fill-in-the-middle (FIM) en el cursor, con soporte de orden PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle).
- Predicción multi-token con decodificación especulativa EAGLE-3 de 3 tokens por paso.
- Generación de texto y modo conversacional (pipeline text-generation).
- Autocompletado multi-lenguaje: el benchmark declarado cubre 11 lenguajes.
- Salida greedy sin pérdida respecto a la ruta autorregresiva (100% lossless).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en IDE local: el modelo emite sugerencias en 27,5 ms p50 en caliente sobre Apple M5 Max, por debajo del umbral de 50 ms en el que el autocompletado se percibe instantáneo, lo que lo hace apto para extensiones de editor que necesitan respuesta inmediata sin llamadas a red.
- Asistentes de código offline y privados: al ejecutarse íntegramente en local vía MLX sobre Apple Silicon, permite completar código en entornos sin conexión o con requisitos de confidencialidad estrictos, sin enviar el código del usuario a un servidor.
- Relleno de huecos en refactorizaciones: la capacidad FIM con órdenes PSM y SPM permite insertar código entre un prefijo y un sufijo existentes, útil para completar funciones a medias o rellenar bloques delimitados.
- Integración en pipelines de generación de documentación técnica: dado el ejemplo del benchmark (conversión de DOCX a Markdown en Rust), puede asistir en la escritura de llamadas a APIs de librerías en distintos lenguajes.
- Prototipado rápido en portátiles Apple: con 854 MiB de pesos, cabe holgadamente en la memoria unificada de cualquier Mac moderno, permitiendo desplegar un servidor de completado local sin GPU dedicada.
- Evaluación e investigación de decodificación especulativa: al incluir MTP EAGLE-3 y caché de prefijo híbrida, sirve como banco de pruebas reproducible para estudiar latencia y throughput en hardware de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Exact Match FIM, 100% PSM | 32,86 |
| Exact Match FIM, 100% SPM | 30,56 |
| Latencia de tecla en caliente p50 (M5 Max) | 27,49 ms |
| Throughput forzado a 24 tokens | 358 tok/s |
| Tokens por paso (MLX) | 2,88x |
| Aceleración MTP real (wall-clock) | 1,41x sobre su ruta autorregresiva |
| Ventaja frente a Qwen2.5-Coder-1.5B | 1,92x más rápido por token |
| Ventaja frente a Qwen2.5-Coder-0.5B (teclas en caliente) | 2,65x más rápido |
| Fugas de delimitador (fence leaks) | 0 |

Benchmark: Wisp Blind Tier-1 Repo-Context FIM (posterior a 2026-06-01, n=566, 30 repos, 11 lenguajes).

## Requisitos de hardware

- VRAM/memoria: 854 MiB de pesos en 8 bits MLX; con overhead de caché y runtime, se estima un uso de memoria unificado en torno a 1-1,5 GB (estimación, no dato oficial).
- GPU recomendadas: Apple Silicon (M-series); el benchmark se ejecutó en M5 Max. No está pensado para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con memoria unificada moderna; no requiere GPU dedicada.
- Opciones de despliegue: MLX (librería nativa), con playground en Hugging Face Spaces; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,5 ms p50 en caliente y 358 tok/s en decodificación forzada a 24 tokens sobre M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento FIM EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2-0.8B-MLX-8bit | 0,75B | no disponible | 32,86 (PSM) / 30,56 (SPM) | Apache-2.0 | MLX, Apple Silicon |
| Qwen2.5-Coder-0.5B | 0,5B | no disponible | no disponible | Apache-2.0 | múltiples formatos |
| Qwen2.5-Coder-1.5B | 1,5B | no disponible | no disponible | Apache-2.0 | múltiples formatos |
| Wisp-2.1-1.5B-Pro MLX | 1,5B | no disponible | 37,99 (Tier-1 EM) | Apache-2.0 | MLX, Apple Silicon |

Las comparaciones de velocidad declaradas por el autor sitúan a Wisp-2 por delante de Qwen2.5-Coder-0.5B en métricas de IDE en caliente (2,65x) y de Qwen2.5-Coder-1.5B por token (1,92x). No se dispone de resultados FIM de los modelos Qwen en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El modelo está especializado en código; su rendimiento en lenguaje natural general no está documentado.
- Solo se declara el idioma "code"; no hay evidencia de capacidades multilingües en lenguaje natural.
- La longitud de contexto no está disponible, lo que dificulta planificar su uso en archivos grandes.
- El artefacto está atado a MLX y Apple Silicon; no es portable a otros runtimes sin conversión.
- No se declara soporte de tool calling ni de agentes, por lo que no es adecuado para flujos multi-paso.
- Riesgo de alucinación en APIs y firmas de funciones no vistas durante el entrenamiento, inherente a los modelos de completado.
- No se documentan sesgos específicos; al entrenarse sobre código, puede reproducir patrones y sesgos presentes en repositorios públicos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-0.8B-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Pesos BF16: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B
- Modelo base Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-2-demo
- Colección Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Wisp Science Lab: https://wisp.science/
- Página de modelos: https://wisp.science/models/
- Wisp-2.1-1.5B-Pro MLX: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Wisp-2.1-1.5B-Pro BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground Wisp-2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
