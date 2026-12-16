# philipjohnbasile/Wisp-2-0.8B-MLX-8bit

## Resumen

Wisp-2-0.8B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo Wisp-2-0.8B, desarrollado por Wisp Science Lab (autor philipjohnbasile) y derivado de Qwen/Qwen3.5-0.8B-Base. Se trata de un modelo de 0.8B parametros especializado en autocompletado de codigo en el cursor mediante fill-in-the-middle (FIM) y prediccion multi-token con decodificacion especulativa EAGLE-3, orientado a inferencia local en Apple Silicon.

Su relevancia radica en la latencia: declara 27,5 ms de latencia p50 en pulsacion caliente sobre un M5 Max, con 2,88x tokens por paso y 358 tok/s en decodificacion forzada de 24 tokens, lo que lo situa dentro del umbral de 50 ms donde el autocompletado se percibe como instantaneo. El artefacto pesa 854 MiB y se distribuye bajo licencia Apache-2.0.

La arquitectura combina un transformer de tipo Qwen3.5 con Gated DeltaNet (atencion hibrida) y un cabezal de prediccion multi-token, empaquetado en formato MLX de 8 bits y pensado exclusivamente para el stack de Apple (Apple Silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con Gated DeltaNet (hibrida) y prediccion multi-token (MTP) |
| Parametros totales | 0,8B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe version BF16 del modelo base |
| Idiomas soportados | Codigo (11 lenguajes en el benchmark declarado); texto conversacional en ingles presumiblemente, no confirmado |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 8 bits; tamano de descarga 854 MiB |
| Modelo base | philipjohnbasile/Wisp-2-0.8B (derivado de Qwen/Qwen3.5-0.8B-Base) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base (Apache-2.0) y se afina para completado de codigo en el cursor. La arquitectura combina atencion hibrida con Gated DeltaNet (GDN) y atencion completa (FA), lo que permite un cache de prefijo denominado Multi-Anchor Hybrid GDN+FA. Sobre esa base se anade un cabezal de prediccion multi-token con decodificacion especulativa EAGLE-3 nativa de 3 tokens, que verifica tres tokens propuestos en un solo paso manteniendo salida greedy sin perdida.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card menciona un benchmark propio, "Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 langs)", que sugiere entrenamiento o evaluacion sobre contexto de repositorio real y 11 lenguajes, pero no se detalla la composicion del corpus.

La innovacion tecnica destacable es la combinacion de MTP con cache de prefijo hibrido GDN+FA, que segun el autor produce una aceleracion real de 1,41x frente a la ruta autorregresiva del propio modelo en decodificacion forzada de 24 tokens, y 1,92x mas rapido por token que Qwen2.5-Coder-1.5B.

## Capacidades

- Generacion de texto y completado de codigo en el cursor (fill-in-the-middle).
- Soporte de formatos PSM y SPM para FIM.
- Prediccion multi-token con decodificacion especulativa EAGLE-3 (3 tokens por paso).
- Autocompletado en IDE con parada automatica limpia (0 fugas de fence declaradas).
- Cobertura de 11 lenguajes en el benchmark declarado (incluye Rust, segun el ejemplo de la model card).
- Uso conversacional basico (pipeline text-generation), aunque el foco es codigo.
- No se declara soporte de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Autocompletado en IDE local en Apple Silicon: el modelo emite borradores de 3 tokens por paso con latencia p50 de 27,5 ms en M5 Max, por debajo del umbral de 50 ms donde la sugerencia se percibe instantanea. Adecuado para editores como VS Code o Neovim con backend MLX.
- Relleno de funciones incompletas (FIM): dado un prefijo y un sufijo de codigo, el modelo genera el cuerpo intermedio en formatos PSM o SPM, util para refactorizacion asistida y generacion de tests a partir de firmas existentes.
- Integracion en pipelines de CI para revision de codigo: al ser un modelo de 854 MiB y Apache-2.0, puede ejecutarse en runners macOS con Apple Silicon para sugerir parches o completar stubs sin salida a red.
- Prototipado de asistentes de codigo embebidos: su tamano reducido permite incluirlo en aplicaciones de escritorio o notebooks con memoria unificada limitada, ofreciendo autocompletado sin depender de API externa.
- Educacion y entornos de aprendizaje: el modelo puede completar ejercicios de programacion en 11 lenguajes, con latencia baja para dar retroalimentacion inmediata al estudiante.
- Generacion de documentacion tecnica a partir de codigo: usando el contexto de repositorio, puede completar bloques de docstrings o comentarios en el punto del cursor.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir MTP frente a decodificacion autorregresiva en hardware Apple.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Exact Match FIM (100% PSM) | 32,86 |
| Exact Match FIM (100% SPM) | 30,56 |
| Latencia p50 en pulsacion caliente (M5 Max, ms) | 27,49 |
| Tokens por paso (MLX) | 2,88x |
| Decodificacion forzada de 24 tokens (MLX) | 358 tok/s |
| Aceleracion MTP real frente a AR propio | 1,41x |
| Aceleracion por token frente a Qwen2.5-Coder-1.5B | 1,92x |
| Aceleracion en pulsacion caliente frente a Qwen2.5-Coder-0.5B | 2,65x |
| Fugas de fence | 0 |

Dataset del benchmark: "Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 langs)". No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 0,9-1,2 GB en 8 bits (peso de descarga 854 MiB mas cache KV y overhead de runtime MLX).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra). El benchmark declarado se ejecuto en un M5 Max.
- No es compatible con GPU NVIDIA ni AMD en su formato MLX; para esas plataformas habria que usar la version BF16 con otro runtime.
- Cabe en cualquier Mac con Apple Silicon y memoria unificada de 8 GB o superior.
- Opciones de despliegue: MLX (libreria nativa), integracion en editores mediante backend MLX; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput declarados: 27,5 ms p50 en pulsacion caliente, 358 tok/s en decodificacion forzada de 24 tokens, 2,88x tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-2-0.8B-MLX-8bit | 0,8B | no disponible | 32,86 EM PSM; 27,5 ms p50; 358 tok/s | Apache-2.0 | Hugging Face (MLX 8-bit) |
| Qwen2.5-Coder-0.5B | 0,5B | no disponible | Referencia de comparacion: Wisp-2 declara 2,65x mas rapido en pulsacion caliente | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B | 1,5B | no disponible | Referencia de comparacion: Wisp-2 declara 1,92x mas rapido por token | Apache-2.0 | Hugging Face |
| Wisp-2.1-1.5B-Pro-MLX | 1,5B | no disponible | 30,4 ms p50; 37,99% EM Tier-1; 90,0% Tier-2A ejecutable; 1,64 GB | no disponible | Hugging Face (MLX) |

La comparativa se limita a los datos declarados por el autor; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y figuran como no verificados; no hay evaluacion independiente publicada.
- El modelo esta especializado en codigo y FIM; su uso como asistente conversacional general es limitado y no se documenta su rendimiento en tareas de razonamiento o matematicas.
- La longitud de contexto no esta disponible, lo que impide planificar el tamano de repositorio que puede manejar el cache de prefijo.
- El formato MLX lo restringe a Apple Silicon; no hay pesos GGUF ni safetensors genericos para otros runtimes en la informacion proporcionada.
- El recuento de parametros (0,8B) proviene del nombre del modelo y figura como no verificado.
- Riesgo de alucinacion en sugerencias de codigo: como todo modelo de autocompletado, puede generar APIs inexistentes o fragmentos sintacticamente validos pero semanticamente incorrectos; se recomienda validacion en CI.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base impone sus propios terminos (tambien Apache-2.0 segun la model card).
- No se declara soporte de tool calling ni de agentes multi-paso, por lo que no es adecuado para flujos agenticos sin capa adicional.
- La model card menciona una edicion mas reciente (Wisp-2.1-1.5B-Pro-MLX) con mejores metricas; este artefacto puede considerarse una version anterior de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Modelo base BF16: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B
- Modelo base original Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Playground (Space): https://huggingface.co/spaces/philipjohnbasile/wisp-2-demo
- Coleccion de la familia Wisp: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Edicion mas reciente (Wisp-2.1-1.5B-Pro-MLX): https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Playground Wisp 2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Sitio del laboratorio: https://wisp.science/
- Pagina de modelos: https://wisp.science/models/
