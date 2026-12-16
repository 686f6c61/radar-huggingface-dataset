# Xall-AI/XaLLbi-CoM-GGUF

## Resumen

XaLLbi CoM es una edición compacta en formato GGUF de un modelo de mezcla de expertos (MoE) derivado de Qwen/Qwen4-35B-A3B, publicada por Xall-AI. El modelo conserva 56,38B parámetros totales (incluyendo PLE) con aproximadamente 3B parámetros activos por token, y reduce el tamaño en disco unos 12,5 GB respecto a la variante completa (XaLLbi IoN) mediante una cuantización mixta denominada R40-mixed.

La propuesta principal es ejecutar contexto nativo de 512K a 1M tokens en equipos con GPU de 8 GB de VRAM y 24-32 GB de RAM, manteniendo los 788 tensores críticos (atención, SSM, router y salida) en alta precisión mientras los expertos enrutados y el PLE se cuantizan a Q2_K y Q2_0 respectivamente. El archivo GGUF ocupa 19,46 GB con una precisión media de 2,76 bpw.

Es relevante ahora porque demuestra que un MoE de 56B puede desplegarse localmente con contexto extremadamente largo en hardware de consumo, algo habitualmente reservado a clústeres con GPUs de 80 GB o superiores. El modelo está orientado a generación de texto y código, con soporte bilingüe inglés/ruso y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención, capas SSM y PLE (según la model card) |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 512K por defecto; 1M nativo verificado |
| Tipos de cuantizacion | GGUF mixta R40-mixed: Q2_K (expertos enrutados), Q2_0 (PLE), F16/Q6_K/Q5_K/IQ4_XS/F32 en tensores críticos; media 2,76 bpw |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `xallbi-com.gguf`, 19,46 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del checkpoint base Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros nominales que, con el módulo PLE incluido, alcanza 56,38B totales. La model card describe una arquitectura híbrida que combina capas de atención, capas SSM (State Space Model) y un componente PLE, con enrutamiento MoE que activa aproximadamente 3B parámetros por token. No se detallan en la información disponible el número exacto de capas, dimensión oculta, número de expertos ni la composición del dataset de entrenamiento original.

La innovación principal de esta edición es la estrategia de cuantización R40-mixed: los expertos enrutados se comprimen a Q2_K (10,83 GB) y el PLE a Q2_0 (5,76 GB), mientras que 788 tensores críticos (atención, SSM, router y salida) permanecen en precisión alta (F16 con LoRA fusionado, Q6_K, Q5_K, IQ4_XS y F32). La versión pública incorpora un LoRA de seguridad DPO+NLL bilingüe (r=32, alpha=64) fusionado a nivel de pesos en 190 matrices compartidas de atención, SSM y expertos compartidos, sin recuantizar los expertos enrutados ni el PLE. No se especifica el número de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Generación y asistencia de código (el modelo está etiquetado con `coding` y la suite de evaluación interna mide tareas de ingeniería).
- Razonamiento multi-paso con contexto extremadamente largo (hasta 1M tokens nativos).
- Modo conversacional con etiquetas think (la model card menciona paridad de razonamiento 46/48 en la suite de evaluación, pero no describe explícitamente el formato de razonamiento).
- No se documenta soporte de tool calling, function calling ni uso de agentes en la información disponible.
- No se documenta soporte de visión, audio ni modalidades distintas de texto.
- Compatibilidad con endpoints y despliegue local mediante llama.cpp y Ollama.

## Casos de uso

- **Análisis de repositorios completos en local**: el contexto de 512K-1M tokens permite cargar bases de código extensas y hacer preguntas sobre arquitectura, dependencias o refactorizaciones sin trocear el contexto, algo útil para desarrolladores con GPU de 8 GB que no pueden usar APIs en la nube por confidencialidad.
- **Asistencia de código en portátiles**: con 19,46 GB en disco y decodificación de 18-20 t/s en una RTX 3070 Ti de 8 GB más 32 GB de RAM, el modelo es viable para autocompletado y revisión de código en un portátil de gama alta, usando `--cpu-moe` para descargar los expertos a RAM.
- **Procesamiento de documentos legales o técnicos extensos**: la ventana de 1M tokens permite resumir, extraer cláusulas o comparar contratos completos sin técnicas de recuperación, siempre que se acepte la advertencia de la model card sobre la necesidad de benchmarks de recuperación a larga distancia.
- **Atención al cliente bilingüe inglés/ruso**: el modelo está entrenado y alineado para ambos idiomas, con un LoRA de seguridad DPO+NLL fusionado, lo que lo hace adecuado para sistemas conversacionales multi-turno en mercados de habla inglesa y rusa.
- **Generación de código en pipelines locales de CI/CD**: al ejecutarse con llama-server o Ollama, puede integrarse en flujos de revisión automática de pull requests o generación de tests sin depender de servicios externos, reduciendo costes y evitando fuga de código propietario.
- **Investigación en cuantización y despliegue MoE**: la estrategia R40-mixed (expertos en Q2_K, tensores críticos en alta precisión) sirve como referencia reproducible para estudiar el compromiso entre tamaño, velocidad y calidad en modelos MoE de 56B.
- **Prototipado de agentes de razonamiento largo**: la combinación de contexto de 1M y un MoE de ~3B activos permite experimentar con cadenas de razonamiento extensas en hardware de consumo, aunque sin soporte documentado de tool calling nativo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la telemetría interna del autor, no de benchmarks públicos estándar:

| Metrica | Resultado medido (RTX 3070 Ti 8 GB + 32 GB RAM) |
|---|---|
| Tamano de archivo / precision media | 19,46 GB (2,76 bpw) |
| Contexto nativo en GPU de 8 GB | 512K (4.040 MiB VRAM) · 1M (7.176 MiB VRAM) |
| Velocidad de decodificacion | 18,2-20,6 t/s (`--cpu-moe`, KV q4_0) |
| Suite interna 48Q Engineering | 46/48 (95,8%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La cifra 46/48 corresponde a una suite propietaria del autor sin metodología pública detallada.

## Requisitos de hardware

- **VRAM mínima**: 4,0 GB para contexto de 512K y 7,2 GB para 1M, según la telemetría del autor en una RTX 3070 Ti de 8 GB.
- **RAM del sistema**: 24-32 GB recomendados para descargar expertos con `--cpu-moe`.
- **GPU recomendadas**: el autor valida RTX 3070 Ti (8 GB); por tamaño de archivo (19,46 GB) también encaja en RTX 4090 (24 GB) con carga completa en GPU, y funciona en A100/H100 si se busca mayor throughput.
- **Consumer GPU**: sí, cabe en GPUs de 8 GB con descarga parcial de expertos a RAM; en GPUs de 24 GB o más puede cargarse casi completa.
- **Opciones de despliegue**: Ollama (`ollama run hf.co/Xall-AI/XaLLbi-CoM-GGUF`), llama.cpp (`llama-server -m xallbi-com.gguf -c 524288 -ngl 16 --cpu-moe --fit off -fa on -ctk q4_0 -ctv q4_0`). No se documenta compatibilidad con vLLM ni TGI.
- **Latencia y throughput**: 18,2-20,6 tokens por segundo en decodificación con el hardware citado; no se reportan métricas de prefill ni latencia de primer token.

## Comparativa con modelos similares

La model card incluye una comparativa interna de la línea XaLL AI:

| Modelo | Tamano | Contexto | Notas |
|---|---|---|---|
| XaLLbi NaM 73B-GGUF | 24,31 GB | 1M nativo | Flagship MoA de 384 expertos; 98,17%/92,68% HumanEval+; 75,5 t/s a 1M en GPU de 8 GB (datos del autor) |
| XaLLbi IoN-GGUF | 31,95 GB | 1M nativo | MoE completo con PLE en 4 bits |
| XaLLbi CoM-GGUF | 19,46 GB | 512K/1M | Edición compacta; ahorra 12,5 GB frente a IoN |
| XaLLmi LeM 9B-GGUF | 5,64 GB | 512K (YaRN) | 9B completo; 92,07% HumanEval+ (dato del autor) |
| XaLLmi HoM 9B-GGUF | 4,38 GB | 256K | 9B compacto; 54-60 t/s en GPU de 6-8 GB |

No se dispone de comparativas verificadas frente a modelos externos (por ejemplo, otros MoE de ~35B activos como los de la familia Qwen o Mixtral) en la información proporcionada.

## Limitaciones y advertencias

- **Idiomas**: solo inglés y ruso; no hay garantía de calidad en castellano ni en otros idiomas.
- **Riesgo de alucinación**: no se documentan evaluaciones de factualidad; como cualquier LLM, puede generar contenido incorrecto, especialmente en tareas de recuperación a muy largo contexto.
- **Contexto largo sin validación pública**: la model card advierte explícitamente de que la recuperación precisa a 512K-1M requiere benchmarks dedicados que no se han publicado; el contexto verificado se refiere a asignación de KV cache y generación sin OOM, no a calidad de recuperación.
- **Cuantización agresiva de expertos**: los expertos enrutados están en Q2_K y el PLE en Q2_0, lo que puede degradar calidad frente a cuantizaciones de 4 bits o superiores; no hay benchmarks públicos que cuantifiquen esa pérdida.
- **Soporte de tool calling no documentado**: si se necesita function calling o agentes, debe validarse empíricamente antes de usar en producción.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar `NOTICE.md` del repositorio para detalles de procedencia y modificaciones respecto al modelo base Qwen.
- **Dependencia del modelo base**: al ser una cuantización de Qwen/Qwen4-35B-A3B, hereda las limitaciones y sesgos del modelo original, no documentados en la información disponible.
- **Métricas del autor no verificadas**: los datos de rendimiento (46/48 en la suite interna, 18-20 t/s) provienen del propio autor y no de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web oficial: https://xall-ai.vercel.app
- Flagship XaLLbi NaM 73B: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Paquete npm xall-desktop: https://www.npmjs.com/package/xall-desktop
- Paquete npm xall-code: https://www.npmjs.com/package/xall-code
- Paquete PyPI xall-api: https://pypi.org/project/xall-api/
- Licencia: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF/blob/main/LICENSE
- NOTICE.md: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF/blob/main/NOTICE.md
