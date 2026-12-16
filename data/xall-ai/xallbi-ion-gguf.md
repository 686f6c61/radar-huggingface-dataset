# Xall-AI/XaLLbi-IoN-GGUF

## Resumen

XaLLbi IoN es una cuantización GGUF en 4 bits de un modelo MoE (Mixture of Experts) de la familia Qwen4, publicada por Xall-AI bajo el identificador `Xall-AI/XaLLbi-IoN-GGUF`. El modelo base es `Qwen/Qwen4-35B-A3B`, con 56.376.690.560 parámetros totales según los metadatos del Hub y aproximadamente 3B activos por token, lo que lo convierte en una arquitectura MoE de gran tamaño total pero coste de inferencia reducido. La cuantización se distribuye como un único GGUF de 31,95 GB con precisión media de 4,53 bits por peso (bpw).

El modelo destaca por declarar una ventana de contexto nativa de 1.048.576 tokens (1M), con telemetría verificada por el autor en un equipo con RTX 3070 Ti de 8 GB y 32 GB de RAM usando `--cpu-moe`, lo que evita el OOM descargando los expertos enrutados a CPU. La cuantización emplea `IQ4_XS` para los expertos enrutados, `IQ4_NL` para la tabla PLE (Per-Layer Embeddings) de 11,5 GB y mantiene 190 tensores compartidos (atención, SSM y expertos compartidos) en `F16`, sin tensores de 1–2 bits.

Es relevante ahora porque combina contexto muy largo con un formato GGUF directamente ejecutable en llama.cpp y Ollama, orientado a tareas de código, depuración y auditoría de repositorios largos en hardware de consumo. La licencia Apache-2.0 y el soporte de inglés y ruso lo hacen apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con componentes SSM y Per-Layer Embeddings (PLE) |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | IQ4_XS (expertos enrutados), IQ4_NL (tabla PLE), F16 (190 tensores compartidos), Q6_K (capa de salida); 4,53 bpw de media |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único archivo `xallbi-ion-IQ4_XS.gguf`, 31,95 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE derivado de `Qwen/Qwen4-35B-A3B`, con 56,38B parámetros totales y aproximadamente 3B activos por token. La model card menciona explícitamente tensores de atención, SSM y expertos compartidos, lo que apunta a un diseño híbrido que combina mecanismos de atención con capas de espacio de estados (SSM). Además, incorpora una tabla Per-Layer Embeddings (PLE) de 11,52 GB cuantizada en `IQ4_NL`, que forma parte del diseño de embeddings por capa del modelo base.

En cuanto al entrenamiento, la model card no documenta el número de tokens de preentrenamiento ni la composición del dataset del modelo base. Lo que sí se detalla es un ajuste posterior: un LoRA bilingüe (EN/RU) de seguridad con `r=32, alpha=64` aplicado mediante DPO+NLL a nivel de pesos sobre las 190 matrices compartidas (atención, SSM y expertos compartidos), dejando los expertos MoE enrutados y la tabla PLE bit a bit idénticos. La cuantización emplea una matriz de importancia (`imatrix`) para asignar precisión, y el autor indica que no hay tensores de 1–2 bits (0% del total).

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento de arquitectura y depuración de código, con el modelo orientado explícitamente a "deep architectural reasoning, debugging, and long-repository audits".
- Procesamiento de contexto muy largo (hasta 1M tokens nativos), adecuado para repositorios completos o documentos extensos.
- Capacidades de código y resolución de problemas de ingeniería (la model card cita una "48Q Engineering Suite" con 46/48, 95,8%).
- Soporte de inferencia local mediante llama.cpp y Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni visión en la información disponible.

## Casos de uso

- Auditoría de repositorios largos: con 1M tokens de contexto nativo, el modelo puede cargar un repositorio completo o varios módulos y analizar dependencias, patrones de arquitectura y posibles vulnerabilidades en una sola pasada sin trocear el contexto.
- Depuración de código en local: el formato GGUF y la compatibilidad con llama.cpp permiten ejecutar el modelo en un portátil o estación con 8 GB de VRAM y 32 GB de RAM usando `--cpu-moe`, útil para desarrolladores que no pueden enviar código a la nube.
- Asistente de ingeniería en entornos con GPU limitada: la telemetría del autor (14,5–20 t/s en RTX 3070 Ti 8 GB + 32 GB RAM) lo hace viable para sesiones interactivas de programación en hardware de consumo.
- Análisis de documentación técnica extensa en inglés y ruso: el soporte bilingüe EN/RU y el contexto de 1M permiten resumir o consultar manuales, especificaciones y contratos largos.
- Generación y revisión de código en pipelines internos: al ser Apache-2.0 y ejecutable en local, puede integrarse en flujos de CI/CD o herramientas internas sin restricciones de licencia comercial.
- Chat conversacional multi-turno con memoria extensa: la ventana de 1M tokens permite mantener historiales muy largos sin truncar, útil en atención técnica o soporte de ingeniería.
- Evaluación comparativa de cuantizaciones: el archivo GGUF con `IQ4_XS`/`IQ4_NL`/`F16` mixto sirve como referencia para medir el impacto de la cuantización en tareas de razonamiento y código.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo reporta métricas internas y de telemetría local:

| Metrica | Resultado | Entorno |
|---|---|---|
| 48Q Engineering Suite | 46/48 (95,8%) | Suite propia del autor; 23/24 Checked, 18/24 Fast 0-think |
| Velocidad de decodificación | 14,5–20 t/s | RTX 3070 Ti 8 GB + 32 GB RAM (15–16 t/s con 32 GB; hasta 20 t/s con 48–64 GB) |
| Contexto nativo verificado | 1.048.576 tokens | 7.004 MiB de VRAM, 890 MiB libres con `--cpu-moe` |
| Tamano / precisión media | 31,95 GB / 4,53 bpw | GGUF IQ4_XS |

No se han publicado resultados de benchmarks estándar comparables (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor verifica 7.004 MiB de VRAM con `--cpu-moe` para el contexto completo de 1M tokens, dejando 890 MiB libres en una RTX 3070 Ti de 8 GB. Sin `--cpu-moe`, los 31,95 GB del GGUF no caben en GPU de consumo.
- GPU recomendadas: RTX 3070 Ti 8 GB (verificado por el autor); para uso 100% en GPU se necesitarían GPUs con 32 GB o más (A100 40/80 GB, H100, RTX 6000 Ada) o configuraciones multi-GPU.
- RAM del sistema: 32 GB mínimo verificado; 48–64 GB recomendado para alcanzar los 20 t/s.
- Cabe en GPU de consumo: sí, parcialmente, descargando expertos a CPU con `--cpu-moe` en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/Xall-AI/XaLLbi-IoN-GGUF:IQ4_XS`). No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: 14,5–20 t/s de decodificación según la RAM disponible (15–16 t/s con 32 GB, hasta 20 t/s con 48–64 GB).
- Comando de referencia del autor: `llama-server -m xallbi-ion-IQ4_XS.gguf -c 1048576 -ngl 16 --cpu-moe --fit off -fa on -ctk q4_0 -ctv q4_0`.

## Comparativa con modelos similares

La model card incluye una tabla de la propia línea de 5 modelos de Xall AI, que sirve como referencia comparativa dentro del mismo ecosistema:

| Modelo | Tamano | Contexto | Rol |
|---|---|---|---|
| XaLLbi-NaM-73B-GGUF | 24,31 GB | 1M nativo | MoA de 384 expertos; 98,17% / 92,68% HumanEval+; 75,5 t/s @ 1M en GPU de 8 GB |
| XaLLbi-IoN-GGUF (este) | 31,95 GB | 1M nativo | MoE completo 4-bit + PLE |
| XaLLbi-CoM-GGUF | 19,46 GB | 512K / 1M | MoE compacto, ahorra 12,5 GB de RAM |
| XaLLmi-LeM-9B-GGUF | 5,64 GB | 512K (YaRN) | 9B completo; 92,07% HumanEval+ |
| XaLLmi-HoM-9B-GGUF | 4,38 GB | 256K | 9B compacto; 54–60 t/s en GPU de 6–8 GB |

No se dispone de comparativa con modelos externos (por ejemplo, otros MoE GGUF de Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados: solo inglés y ruso; no se documenta soporte de castellano ni de otros idiomas.
- Contexto de 1M declarado y verificado en asignación de KV cache, pero el propio autor advierte que la recuperación tipo needle a 512K–1M requiere benchmarks dedicados de recall; no hay evidencia publicada de calidad en ese rango.
- Riesgo de alucinación estándar de los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo base en F16/BF16; aunque el autor destaca que no hay tensores de 1–2 bits, el impacto en tareas de razonamiento fino no está medido con benchmarks públicos.
- El ajuste de seguridad DPO+NLL se aplica solo a las 190 matrices compartidas; los expertos enrutados y la tabla PLE no se modifican, por lo que el comportamiento de seguridad puede no ser uniforme en todas las rutas de inferencia.
- La licencia Apache-2.0 permite uso comercial, pero la procedencia y modificaciones deben documentarse según `NOTICE.md`; conviene revisar ese archivo antes de redistribuir.
- Los benchmarks reportados (48Q Engineering Suite, HumanEval+ de otros modelos de la línea) son internos del autor y no han sido verificados de forma independiente.
- El despliegue en GPU de consumo exige `--cpu-moe`, lo que implica dependencia de la RAM del sistema y throughput limitado por el ancho de banda de memoria del host.
- No se documenta soporte de tool calling, agentes ni visión, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web oficial: https://xall-ai.vercel.app
- Modelo flagship de la línea: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Paquete npm `xall-desktop`: https://www.npmjs.com/package/xall-desktop
- Paquete npm `xall-code`: https://www.npmjs.com/package/xall-code
- Paquete PyPI `xall-api`: https://pypi.org/project/xall-api/
