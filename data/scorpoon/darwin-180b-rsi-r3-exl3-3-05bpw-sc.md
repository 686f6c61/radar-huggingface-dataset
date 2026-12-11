# scorpoon/Darwin-180B-RSI-R3-exl3-3.05bpw-SC

## Resumen

Darwin-180B-RSI-R3-exl3-3.05bpw-SC es una cuantización EXL3 realizada por el usuario independiente scorpoon sobre el modelo Darwin-180B-RSI-R3, publicado por FINAL-Bench. Se trata de un modelo de lenguaje y visión de tipo Mixture of Experts (MoE) con 512 expertos, 262.144 tokens de contexto y una torre de visión cuantizada a 5 bits, orientado a razonamiento, código y tareas multimodales imagen-texto. La cuantización reduce el peso del repositorio a 53,4 GB en formato EXL3 a 3,05 bits por peso, lo que permite ejecutarlo en hardware de gama alta de consumo o en GPUs profesionales con menos VRAM que el modelo original en BF16.

El modelo base incorpora las etiquetas darwin-rsi y recursive-self-improvement, lo que sugiere un entrenamiento orientado a auto-mejora recursiva, junto con mecanismos de atención híbrida, modo de razonamiento eficiente en tokens y decodificación especulativa mediante un cabezal MTP (multi-token prediction) cuantizado a 5 bits. La licencia es qwen-community-1.0, lo que vincula la arquitectura a la familia Qwen 3.8.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones EXL3 publicadas para un modelo de 180B con capacidades de visión y contexto largo, lo que la convierte en una opción práctica para despliegue en vLLM/ExLlamaV3 con GPUs de 48-80 GB. El número de descargas (6) y likes (2) indica que es un artefacto reciente y poco adoptado, por lo que conviene tratarlo con cautela en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (hybrid-attention), 512 expertos, torre de visión y cabezal MTP |
| Parámetros totales | 180B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | EXL3 a 3,05 bpw (capas), torre de visión a 5 bits, cabezal MTP a 5 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia "other" con nombre qwen-community-1.0) |
| Formato de pesos | EXL3 (librería exllamav3) |
| Tamaño del repositorio | 53,4 GB |
| Rama de descarga | `3.05bpw_h8_ng6` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 512 expertos por capa, lo que permite un cómputo activado reducido en relación con los 180B parámetros totales, aunque el número de parámetros activos no se especifica en la información disponible. Incorpora atención híbrida, probablemente combinando atención completa con mecanismos lineales o de ventana deslizante para sostener contextos de 262K tokens con coste cuadrático controlado. La torre de visión permite el procesamiento de entradas imagen-texto, y el cabezal MTP (multi-token prediction) habilita decodificación especulativa para acelerar la generación.

El entrenamiento se asocia a las etiquetas recursive-self-improvement y darwin-rsi, lo que apunta a un proceso de auto-mejora iterativa con datos generados por el propio modelo o por versiones previas, aunque no se detalla el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO. La cuantización EXL3 fue realizada por scorpoon con el conversor de ExLlamaV3 a partir de los pesos BF16 del modelo base, aplicando 3,05 bits por peso en las capas, 5 bits en la torre de visión y 5 bits en el cabezal MTP, con configuración de cabeza h8 y grupo ng6.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento eficiente en tokens (efficient-thinking) y etiquetas think para separar el razonamiento de la respuesta final.
- Generación y comprensión de código, con soporte para tareas de programación y depuración.
- Razonamiento matemático y resolución de problemas cuantitativos.
- Procesamiento de imagen-texto (image-text-to-text) mediante torre de visión, incluyendo descripción de imágenes y preguntas sobre contenido visual.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos, repositorios de código y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante cabezal MTP, que acelera la inferencia en ExLlamaV3.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y multi-step reasoning: el modo de razonamiento y el contexto largo lo permiten, aunque no se documenta explícitamente.

## Casos de uso

- Análisis de documentos extensos: el contexto de 262K tokens permite cargar informes, contratos o expedientes completos y formular preguntas sobre ellos sin fragmentación, lo que resulta adecuado para auditoría documental y revisión legal asistida.
- Asistencia en programación sobre repositorios: con contexto largo y capacidades de código, el modelo puede recibir varios ficheros de un proyecto y generar parches o explicaciones, integrándose en flujos de revisión de código.
- Procesamiento de imágenes en atención al cliente: la torre de visión permite interpretar capturas de pantalla o fotos de productos enviadas por usuarios y responder con instrucciones o diagnósticos.
- Razonamiento matemático y financiero: el modo de razonamiento eficiente en tokens permite resolver problemas de cálculo, modelado y verificación de resultados con menos tokens de salida, reduciendo coste por consulta.
- Investigación académica asistida: lectura de artículos con figuras, extracción de resultados y comparación de metodologías, combinando visión y contexto largo.
- Despliegue en GPUs de 48-80 GB: la cuantización a 3,05 bpw y 53,4 GB de pesos permite servir el modelo en una sola A100 80GB o en configuraciones multi-GPU con RTX 4090, usando ExLlamaV3 como backend.
- Generación aumentada por recuperación (RAG) sobre corpus grandes: el contexto de 262K tokens reduce la necesidad de recortar fragmentos recuperados, mejorando la coherencia de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 53,4 GB de pesos en EXL3 a 3,05 bpw, más overhead de caché KV y activaciones; con contexto de 262K tokens la caché KV puede añadir decenas de GB, por lo que se recomienda contextos efectivos menores o cuantización de caché.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con 2×RTX 4090 (48 GB) o 2×RTX 3090 (48 GB) para pesos, aunque el contexto largo requerirá más memoria.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en configuraciones multi-GPU; en una sola RTX 4090 de 24 GB no cabe el modelo completo a 3,05 bpw.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato EXL3); no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no soportan EXL3 de forma nativa.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa con cabezal MTP debería mejorar el throughput respecto a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-exl3-3.05bpw-SC | 180B (MoE, 512 expertos) | 262K | qwen-community-1.0 | EXL3 | Hugging Face (scorpoon) |
| Darwin-180B-RSI-R3 (base) | 180B (MoE, 512 expertos) | 262K | qwen-community-1.0 | BF16 | Hugging Face (FINAL-Bench) |
| Qwen3.8-Flash-Next-exl3 (referencia de layout) | no disponible | no disponible | no disponible | EXL3 | Hugging Face (turboderp) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,05 bpw puede degradar la calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento matemático y código; conviene validar con evaluaciones propias antes de producción.
- El número de descargas (6) y likes (2) es muy bajo, por lo que no hay evidencia comunitaria suficiente sobre su robustez.
- La licencia qwen-community-1.0 impone restricciones que deben revisarse antes de uso comercial; el enlace a la licencia está en el repositorio del modelo base.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el modo de razonamiento auto-generado y el entrenamiento de auto-mejora recursiva, que puede amplificar errores.
- El contexto de 262K tokens requiere una gestión cuidadosa de la memoria KV; en GPUs de consumo puede ser inviable mantener la ventana completa.
- La compatibilidad se limita a ExLlamaV3; otros backends populares no soportan EXL3 de forma nativa.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scorpoon/Darwin-180B-RSI-R3-exl3-3.05bpw-SC
- Rama de descarga: https://huggingface.co/scorpoon/Darwin-180B-RSI-R3-exl3-3.05bpw-SC/tree/3.05bpw_h8_ng6
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Licencia: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3/blob/main/LICENSE
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Referencia de layout: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Paper citado (arXiv 2605.14386): https://arxiv.org/abs/2605.14386
- Paper citado (arXiv 2609.20269): https://arxiv.org/abs/2609.20269
