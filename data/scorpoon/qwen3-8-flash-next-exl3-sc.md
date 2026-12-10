# scorpoon/Qwen3.8-Flash-Next-exl3-SC

## Resumen

Qwen3.8-Flash-Next-exl3-SC es una cuantización comunitaria del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario scorpoon bajo la librería ExLlamaV3. No se trata de un modelo entrenado desde cero, sino de una conversión a formato EXL3 de los pesos BF16 originales de Qwen, con tres anchos de bits distintos distribuidos en ramas separadas del mismo repositorio. El modelo base es un transformer de tipo Mixture of Experts con atención híbrida, ventana de contexto de 262.144 tokens y capacidad visión-lenguaje, orientado a razonamiento y generación de texto e imagen-texto.

La relevancia de esta ficha reside en que permite ejecutar un modelo de gran tamaño con requisitos de VRAM reducidos mediante cuantización EXL3, manteniendo la torre de visión a 5 o 4 bits y añadiendo un borrador MTP (multi-token prediction) a 5, 3 o 2 bits para decodificación especulativa. El repositorio ocupa 144,6 GB e incluye gráficas de divergencia KL y perplejidad frente a BF16 para cada ancho de bits.

La licencia del modelo base es qwen-community-1.0, lo que condiciona el uso comercial y la redistribución. El pipeline declarado es image-text-to-text y la librería de inferencia es exllamav3. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts con atención híbrida (hybrid attention) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | EXL3 a tres anchos de bits (ramas separadas); torre de visión a 5 y 4 bits; borrador MTP a 5, 3 y 2 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos (MoE) con atención híbrida, según las etiquetas de la model card. La atención híbrida combina mecanismos de atención completa con variantes de atención lineal o eficiente, lo que permite sostener una ventana de contexto de 262.144 tokens con un coste computacional más contenido que un transformer denso equivalente. El modelo incluye además una torre de visión, lo que lo habilita para tareas image-text-to-text.

Esta publicación concreta no aporta datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del cuantizador se limita a describir el proceso de conversión: pesos BF16 convertidos con el conversor de ExLlamaV3, con calibración propia (self-calibrated) y una configuración de cabecera "head 8 · mul1". Se incluyen gráficas de divergencia KL media y perplejidad frente a BF16 evaluadas con qbench de 64 muestras, pero los valores numéricos no están disponibles en el texto proporcionado.

## Capacidades

- Generación de texto y razonamiento: el modelo base está etiquetado como "reasoning", lo que indica soporte de modos de razonamiento extendido.
- Procesamiento de imagen y texto: pipeline image-text-to-text con torre de visión incluida en la cuantización.
- Contexto largo: ventana de 262.144 tokens, adecuada para documentos extensos, repositorios de código o conversaciones multi-turno prolongadas.
- Mezcla de expertos: activación selectiva de parámetros para reducir el coste de inferencia frente a un modelo denso del mismo tamaño total.
- Decodificación especulativa: incorpora un borrador MTP (multi-token prediction) cuantizado a 5, 3 o 2 bits para acelerar la generación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos extensos: con 262K tokens de contexto, el modelo puede ingerir informes completos, expedientes o libros técnicos en una sola pasada sin fragmentación, lo que reduce la pérdida de contexto entre secciones.
- Procesamiento de documentación técnica con imágenes: al combinar torre de visión y contexto largo, resulta adecuado para extraer información de manuales con diagramas, capturas de pantalla o tablas escaneadas.
- Asistentes de investigación sobre repositorios de código: la ventana de contexto permite cargar varios ficheros de un proyecto y razonar sobre dependencias y cambios, apoyándose en el modo de razonamiento del modelo base.
- Despliegue en hardware con VRAM limitada: las tres ramas EXL3 permiten elegir el ancho de bits según la GPU disponible, desde configuraciones más ajustadas hasta otras de mayor fidelidad respecto a BF16.
- Generación acelerada en producción: el borrador MTP a 2 o 3 bits habilita decodificación especulativa, útil en servicios de chat donde la latencia por token es crítica.
- Evaluación comparativa de cuantizaciones: las gráficas de divergencia KL y perplejidad incluidas permiten a un equipo decidir qué rama ofrece el mejor compromiso entre calidad y memoria para su carga de trabajo.
- Prototipado de aplicaciones multimodal: al estar empaquetado para ExLlamaV3, se puede integrar en entornos de inferencia local para pruebas de concepto de visión-lenguaje sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye gráficas de divergencia KL media y perplejidad frente a BF16 (qbench de 64 muestras) para cada ancho de bits, pero los valores numéricos no se detallan en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 144,6 GB, pero cada rama EXL3 ocupa una fracción según su ancho de bits. La rama de menor bits es la única candidata realista para GPUs de consumo.
- GPUs recomendadas: no disponible. Para las ramas de mayor bits se requiere hardware de clase profesional (A100, H100 o similares); las ramas de menor bits podrían caber en GPUs de consumo de gran capacidad, pero no se confirma en la información proporcionada.
- Cabe en GPU de consumo: no confirmado. Depende del ancho de bits de la rama y del espacio adicional para el contexto KV, que con 262K tokens es considerable.
- Opciones de despliegue: ExLlamaV3 es la librería nativa del formato EXL3. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El borrador MTP está pensado para mejorar la velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-exl3-SC (este) | no disponible | 262K | qwen-community-1.0 | EXL3 | Cuantización comunitaria con visión y MTP |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | 262K | qwen-community-1.0 | BF16 (safetensors) | Modelo original sin cuantizar |
| Otras cuantizaciones comunitarias de Qwen3.8-Flash-Next | no disponible | 262K | qwen-community-1.0 | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- Alucinación: como todo modelo generativo, puede producir contenido plausible pero incorrecto; no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; se recomienda auditoría propia antes de uso en producción.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano sin pruebas previas.
- Licencia: qwen-community-1.0 impone condiciones específicas para uso comercial y redistribución; es obligatorio revisar el texto completo de la licencia antes de desplegar.
- Cuantización: las ramas de menor bits introducen degradación respecto a BF16; las gráficas de divergencia KL y perplejidad permiten cuantificarla, pero no se ofrecen los valores numéricos.
- Formato propietario: EXL3 solo es compatible con ExLlamaV3, lo que limita la portabilidad a otros motores de inferencia.
- Contexto largo: una ventana de 262K tokens exige una gestión cuidadosa de la memoria KV, que puede superar la VRAM disponible incluso con pesos cuantizados.
- Repositorio comunitario: no es una publicación oficial de Qwen; la calidad de la conversión depende del autor y no cuenta con el respaldo del fabricante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scorpoon/Qwen3.8-Flash-Next-exl3-SC
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Conversor ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Gráfica de divergencia KL: https://huggingface.co/scorpoon/Qwen3.8-Flash-Next-exl3-SC/resolve/main/eval/qbench_64_kld_bpw.png
- Gráfica de perplejidad: https://huggingface.co/scorpoon/Qwen3.8-Flash-Next-exl3-SC/resolve/main/eval/qbench_64_ppl_bpw.png
