# philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX

## Resumen

Wisp-2.1-1.5B-Pro-MLX es la edición cuantizada en 8 bits para MLX (Apple Silicon) de Wisp-2.1-1.5B-Pro, un modelo de autocompletado de código (fill-in-the-middle) de 1.5B parámetros desarrollado por Wisp Science Lab (autor philipjohnbasile). Es un derivado destilado de Qwen2.5-Coder-1.5B, a su vez destilado del profesor Qwen2.5-Coder-32B, con arquitectura Qwen2 y licencia Apache-2.0.

El modelo está diseñado específicamente para completado de código de baja latencia en el editor, y su rasgo diferencial es el emparejamiento con un drafter EAGLE-3 v2 de decodificación especulativa "sin pérdida" (Pre-Norm 3-Tap), que logra 30,4 ms de latencia p50 en pulsaciones en caliente y 74,4 ms p95 (1,65x más rápido que su propia generación autorregresiva) con 0 errores de paridad sobre 1.189 casos. El bundle ocupa 1,64 GB de descarga, lo que lo hace viable en portátiles Apple Silicon.

Es relevante ahora porque combina un tamaño de 1.5B con decodificación especulativa orientada a latencia de tecleo, un caso de uso donde la mayoría de modelos de código de mayor tamaño fallan el presupuesto de 50 ms de sensación instantánea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen2.5-Coder-1.5B), con trunk Pure-FA y drafter EAGLE-3 v2 (Pre-Norm 3-Tap) para decodificacion especulativa |
| Parametros totales | 1.5B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit (esta edicion); existen pesos BF16 en el modelo base |
| Idiomas soportados | Codigo (tag `code`); benchmarks cubren 11 lenguajes en Tier-1 y 8 en Tier-2 |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 8-bit; libreria `mlx` |

## Arquitectura y entrenamiento

El modelo es un transformer Qwen2 de 1.5B parámetros destilado desde Qwen2.5-Coder-32B (Apache-2.0) sobre un Mac, con un trunk "Pure-FA" (atención completa) y un sidecar drafter EAGLE-3 v2 de 3 taps pre-norm. La decodificación especulativa emite ráfagas de 3 tokens más una segunda rama raíz dentro de una única pasada de verificación `T=5` (`TREE_5_T5`), con paridad greedy verificada (0/1.189 discrepancias).

La model card indica que el modelo supera 13/13 puertas de certificación Stage-11. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La cuantización a 8-bit MLX la realiza el propio autor (`quantized_by: philipjohnbasile`) a partir del modelo base BF16.

## Capacidades

- Generación de texto y completado de código en modo fill-in-the-middle (FIM), con soporte de formatos PSM y SPM.
- Autocompletado orientado a editor con auto-stop limpio y latencia de tecleo en caliente de 30,4 ms p50.
- Decodificación especulativa EAGLE-3 v2 con paridad greedy sin pérdida.
- Cobertura multilingüe de código: 11 lenguajes en el benchmark Tier-1 y 8 en Tier-2.
- Modo conversacional (tag `conversational`, pipeline `text-generation`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en el editor (IDE): el modelo emite ráfagas especulativas de 3 tokens por paso con 30,4 ms p50 en caliente, dentro del presupuesto de 50 ms de sensación instantánea, lo que lo hace adecuado para ghost-typing en tiempo real en portátiles Apple Silicon.
- Completado fill-in-the-middle en refactorizaciones: con soporte PSM y SPM, puede insertar código entre contexto previo y posterior, útil en herramientas que reescriben funciones o rellenan cuerpos vacíos.
- Asistencia de código en portátil sin GPU dedicada: el bundle de 1,64 GB y la ejecución nativa MLX permiten correr el modelo en un Mac con memoria unificada, sin depender de la nube.
- Generación de código en pipelines de documentación: el ejemplo de la model card (conversión DOCX a Markdown en Rust con `anydoc`) muestra uso en tareas de manipulación de formatos y APIs de terceros.
- Prototipado de features de editor en local: útil para equipos que quieren integrar autocompletado sin enviar código propietario a servicios externos, gracias a la licencia Apache-2.0 y ejecución local.
- Evaluación de decodificación especulativa: el par trunk + drafter EAGLE-3 v2 sirve como referencia reproducible para investigar latencia p50/p95 y paridad greedy en modelos pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Exact Match (PSM/SPM mixto, MLX-8bit) | Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 langs) | 37,99 |
| Exact Match (SPM Warm-Cache Order) | Wisp Blind Tier-1 Repo-Context FIM | 40,64 |
| pass@1 ejecutable Tier-2A (n=80, 8 langs) | Tier-2A | 90,0 |
| pass@1 Tier-2B Real-Repo (n=240, 8 langs) | Tier-2B | 12,5 |
| Latencia de tecleo en caliente p50 (M5 Max, EAGLE-3 v2) | — | 30,41 ms |

Datos adicionales de la model card: p95 de 74,4 ms (1,65x frente a su propia generación autorregresiva), 0/1.189 errores de paridad greedy, y comparativa en M5 Max con 51,6 ms del padre Qwen2.5-Coder-1.5B, 90,9 ms de DeepSeek-V2-Lite 16B, 229,5 ms de JetBrains Mellum-4B y 252,1 ms del profesor Qwen2.5-Coder-32B. El autor indica que el Tier-2A es el puesto 1 de 19 modelos probados.

## Requisitos de hardware

- VRAM/memoria: el bundle pesa 1,64 GB (8-bit); en Apple Silicon se ejecuta sobre memoria unificada, por lo que el requisito práctico es de aproximadamente 2 GB de memoria libre, más el drafter EAGLE-3 v2.
- GPU recomendadas: Apple Silicon (el benchmark usa un M5 Max). No es un formato para CUDA; para GPU NVIDIA habría que usar los pesos BF16 del modelo base con otro runtime.
- Cabe en consumer GPU: en el ecosistema Apple, sí, en cualquier Mac con memoria unificada suficiente; en NVIDIA no aplica este formato MLX.
- Despliegue: librería `mlx` (MLX de Apple); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para esta edición.
- Latencia y throughput: 30,4 ms p50 y 74,4 ms p95 por pulsación en caliente en M5 Max con EAGLE-3 v2; escalado a ficheros de 3K tokens de 41,2 ms (según la figura de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro-MLX | 1.5B (8-bit MLX) | No disponible | 37,99 EM Tier-1; 90,0 pass@1 Tier-2A; 30,4 ms p50 | Apache-2.0 | Hugging Face (MLX) |
| Qwen2.5-Coder-1.5B (padre) | 1.5B | No disponible en esta ficha | 51,6 ms p50 en la comparativa del autor (sin EAGLE-3) | Apache-2.0 | Hugging Face |
| DeepSeek-V2-Lite 16B | 16B (MoE) | No disponible en esta ficha | 90,9 ms p50 en la comparativa del autor | No disponible en esta ficha | Hugging Face |
| JetBrains Mellum-4B | 4B | No disponible en esta ficha | 229,5 ms p50 en la comparativa del autor | No disponible en esta ficha | Hugging Face |
| Qwen2.5-Coder-32B (profesor) | 32B | No disponible en esta ficha | 252,1 ms p50 en la comparativa del autor | Apache-2.0 | Hugging Face |

La comparativa de latencia procede de la figura "M5 Max speed race" de la model card; no se han publicado en la información disponible comparativas de exact match o pass@1 frente a estos modelos.

## Limitaciones y advertencias

- Todos los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como indicativos.
- El pass@1 en repositorios reales (Tier-2B) es de 12,5, muy inferior al 90,0 del Tier-2A ejecutable, lo que sugiere una degradación fuerte en contextos reales de repositorio.
- El modelo está orientado a código y etiquetado solo con el idioma `code`; no hay evidencia de calidad en lenguaje natural ni en idiomas distintos del código.
- La longitud de contexto no está documentada en la información disponible, lo que impide garantizar el comportamiento en ficheros largos.
- El formato MLX 8-bit está atado al ecosistema Apple Silicon; para otros entornos hay que recurrir al modelo base BF16.
- Es un modelo de 1.5B destilado: cabe esperar mayor tasa de alucinación y menor precisión en tareas complejas que en el profesor de 32B.
- La licencia Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen2.5-Coder conviene conservar las atribuciones y avisos de licencia correspondientes.
- No se documentan salvaguardas de contenido ni evaluaciones de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Modelo base BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground (Space): https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Colección Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Wisp Science Lab: https://wisp.science/
- Página de modelos: https://wisp.science/models/
- Modelo padre Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Modelo profesor Qwen2.5-Coder-32B: https://huggingface.co/Qwen/Qwen2.5-Coder-32B
