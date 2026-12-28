# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo híbrido experimental publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos arquitecturas distintas: el cuerpo MLP de Gemma-3-1B-it y la atención de Qwen3-14B, proyectadas y alineadas al tamaño oculto de Gemma. El resultado se afinó con SFT sobre UltraChat 200k y MathInstruct para instrucciones y razonamiento paso a paso. El repositorio ocupa 24,3 GB y los metadatos del Hub informan de 1.009.478.016 parámetros de pesos completos, una cifra que no concuerda con el tamaño declarado de ninguna de las dos arquitecturas de origen ni con el peso en disco.

La relevancia del modelo es metodológica más que de rendimiento: propone una técnica de fusión capa por capa con realineación de embeddings posterior, y la acompaña de un marco matemático propio ("Discrepancy Calculus" y "Gap Envelope Integral") para cuantificar las discontinuidades que aparecen en las fronteras de fusión. La variante Redux añade escalado RoPE de tipo YaRN con `max_position_embeddings` de 524288. Todo el entrenamiento documentado es muy corto: unas 512 iteraciones de warm-start más 256 pasos de SFT.

El modelo está etiquetado solo para inglés, con licencia OSL-3.0, y se distribuye en formato safetensors para transformers. Por su naturaleza de experimento de investigación con datos incompletos y cifras internas contradictorias, debe tratarse como objeto de estudio, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida por fusión de pesos: cuerpo MLP de Gemma-3-1B + atención estilo Qwen proyectada al tamaño oculto de Gemma |
| Parametros totales | 1.009.478.016 segun metadatos del Hub; la model card cita componentes de Qwen3-14B, dato no coherente con la cifra anterior |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_position_embeddings` = 524288 con RoPE scaling YaRN |
| Tipos de cuantizacion | No disponible (solo safetensors en bf16 en el repo) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card declara un esqueleto Gemma-3 de 26 capas, dimensión oculta 1152 y MLP de 6912, combinado con una atención de estilo Qwen reagrupada a 4 cabezas de 256 y `head_dim` de 128. Las cifras de la propia card se contradicen: también se listan hidden 5120, `intermediate_size` 17408, 40 cabezas de atención, 8 KV heads y 40 capas, que corresponden a la arquitectura de Qwen3-14B y no a la descripción híbrida. La tokenización emplea el tokenizer y la plantilla de chat de Gemma-3 (`chat_template.jinja`). La variante Redux incorpora escalado RoPE de tipo YaRN con una configuración de ratio 1:* sobre un máximo de 524288 posiciones, y actualiza la lógica de fusión para trabajar capa por capa con alineación posterior de embeddings.

El entrenamiento documentado consta de aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, una ronda posterior de 8 pasos orientada a realinear embeddings y cerca de 256 pasos de SFT con TIGER-Lab/MathInstruct y UltraChat 200k. El framework citado es TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. La card incluye un apartado teórico sobre "Discrepancy Calculus" y el operador de discrepancia, con referencias a una monografía interna de Convergent Intelligence (2026); esta parte no aporta evidencia empírica de mejora de rendimiento. No se documenta RLHF, DPO ni validación con benchmarks.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Gemma-3.
- Seguimiento de instrucciones tras SFT sobre datos conversacionales y matemáticos.
- Razonamiento paso a paso: la plantilla de ejemplo abre con etiquetas think y un paso de razonamiento explícito.
- Ayuda con código y análisis, según la sección de usos previstos de la card (sin evaluaciones que lo respalden).
- Base para experimentos adicionales de SFT o RLHF, tal como declara el autor.
- Ventana de contexto nominal muy grande (524288 posiciones con YaRN), sin evidencia publicada de calidad en rangos largos.
- No se documenta tool calling, uso de agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación sobre fusión de arquitecturas: el modelo sirve como artefacto reproducible para experimentar con la proyección de pesos entre Gemma-3 y Qwen3, y para replicar o criticar el marco de "Discrepancy Calculus" propuesto por el autor.
- SFT experimental de bajo coste: el proceso documentado (warm-start breve más SFT ligero sobre UltraChat y MathInstruct) es una plantilla útil para estudiar cómo se comporta un modelo fusionado tras pocos pasos de ajuste supervisado.
- Estudio de escalado RoPE y YaRN: la configuración de `max_position_embeddings` y el ratio declarado permiten analizar cómo responde un modelo fusionado a extensiones de contexto, midiendo degradación por posición en lugar de asumir calidad.
- Demostraciones de razonamiento estructurado en inglés: la plantilla con etiquetas think puede usarse en entornos de laboratorio para probar formatos de cadena de razonamiento, siempre con validación humana.
- Generación de texto en prototipos de chat en inglés: utilizable en pruebas internas con transformers y, potencialmente, en servidores TGI o endpoints compatibles, dado el etiquetado del Hub.
- Aula o taller de divulgación: la ficha de modelo y la discusión matemática asociada lo convierten en un caso práctico para explicar fusiones de modelos y sus riesgos (cifras contradictorias, ausencia de benchmarks).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra medición comparativa, y no hay documentación de evaluación en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 2 GB para 1.000 millones de parámetros efectivos según los metadatos del Hub; sin embargo, el repositorio pesa 24,3 GB, lo que sugiere pesos adicionales (probablemente componentes de Qwen3-14B) y exigiría del orden de 28-30 GB en bf16. No disponible con certeza por la contradicción de cifras.
- GPU recomendadas: no disponible (no hay guía del autor). Con 1B efectivo cabría en RTX 3060 de 12 GB, RTX 4070 o RTX 4090; con el posible componente de 14B haría falta A100 40 GB, H100 80 GB o desplegar en CUDA con offload en CPU.
- Opciones de despliegue: transformers (único formato publicado, safetensors); el Hub lo marca como compatible con text-generation-inference y endpoints. No hay GGUF ni cuantizaciones publicadas del repositorio, por lo que llama.cpp, Ollama o LM Studio no están soportados sin cuantizar previamente.
- Latencia y throughput: no disponibles; el ejemplo de la card se ejecuta en CPU (PyTorch 2.8.0+cpu) y no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-Q14B | 1.000 M segun metadatos; arquitectura híbrida no verificada | 524288 nominal con YaRN | No disponible | OSL-3.0 | Hugging Face, safetensors |
| Qwen3-14B (base) | 14.000 M | No evaluado en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Gemma-3-1B-it (base) | 1.000 M aprox. | No evaluado en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No hay modelos comparables de fusión cruzada Gemma-Qwen publicados por el autor ni por terceros en la información disponible. La comparación relevante es con sus dos modelos base, y en ambos casos los datos de benchmarks no se han recogido en esta ficha.

## Limitaciones y advertencias

- Cifras contradictorias: el Hub informa de 1.009.478.016 parámetros y 24,3 GB de repo, mientras la card describe componentes de Qwen3-14B; imposible deducir la arquitectura real sin inspeccionar el checkpoint.
- La descripción de capas, cabezas y dimensiones de la card mezcla valores incompatibles entre Gemma-3-1B y Qwen3-14B; no es fiable como especificación técnica.
- Entrenamiento extremadamente corto (unos 512 pasos de warm-start y 256 de SFT): alto riesgo de degradación, repetició­n y respuestas incoherentes.
- Riesgo elevado de alucinación, admitido por el autor ("may hallucinate"); no apto para decisiones médicas, legales, financieras o críticas para la seguridad.
- Solo inglés etiquetado; sin garantías multilingües.
- La licencia OSL-3.0 impone obligaciones específicas de código abierto; conviene revisar sus cláusulas antes de cualquier uso comercial o redistribución.
- Ausencia total de benchmarks, evaluación de contexto largo o pruebas de seguridad.
- La formulación matemática asociada ("Discrepancy Calculus", "Gap Envelope Integral") es una propuesta teórica del autor sin revisión por pares documentada en la información disponible, y no compensa las carencias empíricas.
- No hay cuantizaciones (GGUF) publicadas; en consumo se depende de safetensors y bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Autor y portafolio: https://huggingface.co/reaperdoesntknow
- Colección de modelos: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
