# reaperdoesntknow/Qemma-sft

## Resumen
Qemma-sft es un modelo experimental de generación de texto creado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division). Se trata de un modelo híbrido construido a nivel de pesos que fusiona el cuerpo MLP de Google Gemma-3 (1B) con la atención y la cabeza de Qwen3-0.6B, proyectando y alineando las dimensiones ocultas al tamaño de Gemma. Tras la fusión, el modelo se ha sometido a un ajuste supervisado (SFT) orientado a instrucciones y razonamiento paso a paso.

La arquitectura parte del backbone de Gemma-3 con 26 capas, dimensión oculta de 1152 y MLP de 6912, pero sustituye el mecanismo de atención por uno de estilo Qwen reagrupado en 4 cabezas de 256 dimensiones, y emplea el tokenizador y la plantilla de chat de Gemma-3. El entrenamiento se apoya en tres datasets públicos (Alpaca-cleaned, OpenO1-SFT y gpt-oss-120b-reasoning-STEM-5K) en fases cortas de warm-start, preentrenamiento adicional y SFT.

Es relevante como ejemplo de investigación sobre fusión de modelos heterogéneos sin adaptadores y de las nociones de «Discrepancy Calculus» propuestas por el autor. Sin embargo, no publica benchmarks ni datos de parámetros totales, y el tamaño del repositorio (28,1 GB) indica artefactos de entrenamiento (probablemente checkpoints intermedios) más que los pesos de un modelo de ~1B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Gemma-3 (transformer decoder) con atención de estilo Qwen; 26 capas, hidden 1152, MLP 6912, 4 cabezas × 256 |
| Parametros totales | no disponible (modelo base Gemma-3 1B + Qwen3-0.6B; no se indica el total tras la fusión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se ofrecen GGUF ni otras cuantizaciones en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | osl-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors / PyTorch (librería transformers; `torch_dtype=torch.bfloat16` en el ejemplo) |

## Arquitectura y entrenamiento
La arquitectura es una fusión a nivel de pesos, sin adaptadores, de dos modelos de distinto tamaño y linaje: el cuerpo MLP y la estructura general de Gemma-3 1B junto con el mecanismo de atención y la cabeza de Qwen3-0.6B. Las proyecciones se realinean a la dimensión oculta de Gemma (1152) y la atención se reagrupa en 4 cabezas de 256. Se conserva el tokenizador de Gemma-3 y su plantilla de chat (`chat_template.jinja`). La inspiración metodológica se encuadra en el marco «Discrepancy Calculus» del autor, centrado en analizar discontinuidades y singularidades del entrenamiento.

El entrenamiento consta de fases cortas: aproximadamente 512 pasos de warm-start con datos al estilo Alpaca, 256 pasos de preentrenamiento adicional sobre O1-OPEN/OpenO1-SFT, 128 pasos de SFT con Jackrong/gpt-oss-120b-reasoning-STEM-5K y 256 pasos de SFT con O1-OPEN/OpenO1-SFT. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. No se menciona uso de RLHF ni DPO.

## Capacidades
- Generación de texto conversacional en inglés con plantilla de chat de Gemma-3.
- Seguimiento de instrucciones y razonamiento paso a paso (SFT sobre datos de razonamiento STEM y OpenO1-SFT).
- Apoyo a tareas de código y asistencia técnica básica (declarado en «intended use»: code/help, analysis).
- Capacidad de punto de partida para SFT o RLHF posteriores.
- Sin soporte declarado de tool calling, function calling, agentes o visión; no se menciona modo thinking ni audio.
- Capacidades multilingües no declaradas (solo inglés).

## Casos de uso
- Investigación en fusión de modelos: evaluar cómo se comporta un híbrido Gemma-3/Qwen3 frente a los modelos originales con el mismo conjunto de prompts, por ejemplo comparando respuestas en inglés sobre razonamiento paso a paso.
- Generación de explicaciones STEM breves: usar la plantilla de chat para pedir explicaciones o resolución de problemas matemáticos sencillos, aprovechando el SFT con datos de razonamiento STEM.
- Asistencia de código en prototipos: integrar el modelo mediante `transformers` en un script local para autocompletado o explicación de fragmentos de código, dentro de un entorno experimental sin garantías de producción.
- Base para SFT propio: servir como checkpoint inicial para ajustar instrucciones específicas, dado que el autor lo plantea explícitamente para «further SFT/RLHF».
- Evaluación de estabilidad de tokenizador y chat template: comprobar la compatibilidad con el tokenizador de Gemma-3 en pipelines de evaluación reproducibles.
- Docencia y comparación de arquitecturas: analizar diferencias entre atención de Gemma y de Qwen en un mismo cuerpo, con fines didácticos o de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; con pesos en bfloat16 de un modelo del orden de 1B el requisito típico ronda 2-4 GB, pero no se confirma el tamaño final.
- GPU recomendadas: no disponibles; el entrenamiento indica PyTorch 2.8.0+cpu, lo que sugiere entrenamiento en CPU y ejecución pensada para entornos modestos.
- Cabe en GPU de consumo: probablemente sí en GPUs de gama media/alta (p. ej., RTX 3060 en adelante) si el modelo pesa ~1B en bf16, aunque no es un dato confirmado.
- Opciones de despliegue: `transformers` (ejemplo en la model card); compatible con text-generation-inference y endpoints_compatible según tags. No hay GGUF ni integración documentada con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-sft | no disponible (base 1B+0.6B) | no disponible | sin benchmarks | OSL-3.0 | Hugging Face (2285 descargas) |
| google/gemma-3-1b-it | ~1B | no disponible en la ficha | no disponible | Gemma Terms | Hugging Face |
| Qwen/Qwen3-0.6B | ~0.6B | no disponible en la ficha | no disponible | no disponible | Hugging Face |

No hay tablas comparativas publicadas; la comparación solo puede hacerse por linaje de los modelos base.

## Limitaciones y advertencias
- Riesgo de alucinación reconocido explícitamente en la model card.
- No apto para decisiones críticas (sanidad, legal, financiero) según el propio autor.
- Solo inglés; sin capacidades multilingües declaradas.
- No se documentan sesgos; al ser un modelo experimental, pueden heredar sesgos de los modelos base y de los datasets de SFT.
- La licencia OSL-3.0 puede imponer restricciones de distribución y uso comercial; revisar sus cláusulas antes de uso en producción.
- La fusión entre arquitecturas distintas sin benchmarks publicados implica riesgos de calidad y estabilidad desconocidos.
- El repositorio pesa 28,1 GB, mucho más de lo esperable para un modelo de ~1B, lo que sugiere checkpoints o artefactos adicionales que deben filtrarse al descargar.
- Es un proyecto de nicho (1 like, 2285 descargas) sin soporte ni mantenimiento garantizados.
- No hay cuantizaciones ni formato GGUF publicados para despliegue en entornos ligeros.

## Enlaces
- [Modelo en Hugging Face: reaperdoesntknow/Qemma-sft](https://huggingface.co/reaperdoesntknow/Qemma-sft)
- [Perfil del autor](https://huggingface.co/reaperdoesntknow)
- [Discrepancy Calculus: Foundations and Core Theory (DOI: 10.57967/hf/8194)](https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus)
- [Structure Over Scale (DOI: 10.57967/hf/8165)](https://huggingface.co/reaperdoesntknow/Structure-Over-Scale)
- [Three Teachers to Dual Cognition (DOI: 10.57967/hf/8184)](https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy)
- [Colección DistilQwen](https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c)
- [Repositorio TRL](https://github.com/huggingface/trl)
- Dataset O1-OPEN/OpenO1-SFT (referenciado en la model card, sin URL directa)
- Dataset yahma/alpaca-cleaned (referenciado en la model card, sin URL directa)
- Dataset Jackrong/gpt-oss-120b-reasoning-STEM-5K (referenciado en la model card, sin URL directa)
