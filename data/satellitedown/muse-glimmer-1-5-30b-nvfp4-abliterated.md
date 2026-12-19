# satellitedown/Muse-Glimmer-1.5-30B-NVFP4-Abliterated

## Resumen

Muse Glimmer 1.5 30B NVFP4 es una cuantización en formato NVFP4 del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. El modelo original es un transformer causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros), orientado a flujos de trabajo agénticos, generación de código y despliegue local eficiente. Esta variante concreta, subida por el usuario `satellitedown` con el sufijo "Abliterated", distribuye los pesos en NVFP4 generados mediante cuantización consciente del entrenamiento (QAT) con ModelOpt, pensados para GPUs NVIDIA Blackwell con Tensor Cores NVFP4 nativos.

La relevancia de esta ficha radica en que combina una ventana de contexto superior a 1 millón de tokens, soporte nativo de imagen y vídeo como entrada, y un esquema de cuantización de 4 bits que reduce el peso del repositorio a 17,4 GB frente a los aproximadamente 59 GB que ocuparía en BF16. El modelo base incluye además un drafter de decodificación especulativa (DFlash-2, ~2,8B parámetros) y una arquitectura de atención híbrida con ventana deslizante de 2048 tokens en capas locales.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza "Abliterated" de esta variante concreta (modificación de pesos para eliminar mecanismos de rechazo) introduce consideraciones adicionales que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (QAT con ModelOpt); el modelo base ofrece también INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint ModelOpt NVFP4) |

Especificaciones adicionales del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 tokens |
| Cabezas de atencion (Q/KV) | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (θ = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + vídeo; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Tamano del repo | 17,4 GB |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con un patrón de atención híbrido que alterna tres capas locales con ventana deslizante de 2048 tokens por cada capa global, lo que reduce el coste computacional en contextos largos manteniendo acceso global periódico. La atención usa GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave/valor), atención con compuertas (gated attention) y RoPE con θ = 500.000 aplicado únicamente en las capas locales. El FFN es SwiGLU con dimensión intermedia de 19.968. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536, con patch size 14, que aporta unos 1,8B de parámetros y admite hasta 4096 tokens visuales por imagen.

El entrenamiento del modelo base combina contenido multimodal de fuentes públicas, datos de terceros e información de productos de Meta, curado por proveedores externos y personal de Meta. La cuantización NVFP4 de esta variante se obtuvo mediante destilación consciente de la cuantización (QAD) desde el modelo BF16, con pesos NVFP4 en bloques 1x16 con escalas de bloque FP8 y escala tensorial FP32. Las activaciones permanecen en BF16 en las proyecciones de atención y en el `lm_head`, y solo se cuantizan a NVFP4 en las capas FFN. La caché KV global usa NVFP4 sin escala global; la local permanece en BF16. El modelo se acompaña de un drafter DFlash-2 de ~2,8B parámetros y 5 capas (QAT W4A16) para decodificación especulativa, y de un codificador visual con cuantización mixta (W4A16 NVFP4 en MLP up-proj y MXFP8 en atención y MLP down-proj).

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de razonamiento más concisas que la versión 1.0.
- Generación y edición de código, con énfasis declarado en tareas de programación complejas.
- Soporte de tool calling y function calling con secuencias de llamadas más eficientes.
- Flujos agénticos de múltiples pasos, incluidos los de larga duración gracias al contexto de 1M+ tokens.
- Comprensión multimodal nativa: entrada de imagen y vídeo, salida de texto.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.
- Decodificación especulativa mediante el drafter DFlash-2 para acelerar la inferencia local.
- Motor de inferencia propio, `muse-inference`, basado en PyTorch, ExecuTorch y Helion, que expone un servidor HTTP local.

## Casos de uso

- **Asistente de programación en IDE local**: el modelo puede mantener sesiones de refactorización sobre repositorios completos gracias a la ventana de 1M+ tokens y al soporte de tool calling para leer y escribir ficheros, ejecutar tests y consultar documentación. La cuantización NVFP4 reduce el requisito de memoria a unos 17,4 GB de pesos, lo que permite ejecutarlo en una estación de trabajo con GPU Blackwell de gama alta.
- **Agentes autónomos de larga duración**: tareas como monitorización de pipelines, corrección iterativa de errores o investigación sobre múltiples documentos se benefician del contexto extendido y de las trazas de razonamiento más cortas, que reducen el coste por paso en bucles agénticos.
- **Análisis de documentos con imágenes**: informes financieros, facturas, diagramas técnicos o capturas de pantalla pueden procesarse combinando texto e imagen en una sola llamada, con hasta 4096 tokens visuales por imagen para preservar detalle en tablas y gráficos.
- **Comprensión de vídeo para aplicaciones de vigilancia o accesibilidad**: el modelo acepta vídeo como entrada y puede resumir eventos, describir escenas o responder preguntas temporales, integrándose en servidores locales mediante `muse-inference`.
- **Automatización de atención al cliente con contexto largo**: conversaciones multi-turno con historial extenso e imágenes adjuntas (capturas de error, productos) caben en la ventana de 1M+ tokens sin truncado agresivo.
- **Generación de código en pipelines de CI/CD**: con tool calling y un servidor HTTP local, puede integrarse como paso de revisión de código o generación de parches en flujos automatizados, siempre que el entorno disponga de GPU Blackwell o de un runtime que sirva los pesos en W4A16.
- **Prototipado de agentes multimodales en investigación**: la disponibilidad de pesos cuantizados y de un motor de inferencia abierto facilita experimentar con arquitecturas agénticas sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que NVFP4 presenta una pérdida media de precisión del 1,3 % frente al modelo en precisión completa, mientras que la variante INT4 presenta un 2,0 %. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de otros conjuntos de evaluación.

## Requisitos de hardware

- **VRAM estimada para inferencia**: los pesos NVFP4 ocupan aproximadamente 17,4 GB (tamaño del repositorio). Con la caché KV global cuantizada a NVFP4 y la local en BF16, el consumo adicional depende de la longitud de contexto; para contextos muy largos (cientos de miles de tokens) la caché dominará el presupuesto de memoria.
- **GPU recomendadas**: NVIDIA Blackwell (B200, GB200, RTX 50 series) con Tensor Cores NVFP4 nativos para aprovechar la aceleración completa. En GPUs sin soporte NVFP4 nativo (pre-Blackwell, AMD, Intel) o en CPU, los pesos pueden servirse en modo W4A16 con activaciones BF16/FP16, con menor rendimiento.
- **¿Cabe en GPU de consumo?**: sí, en GPUs Blackwell de consumo con al menos 24 GB de VRAM (por ejemplo, RTX 5090) para contextos moderados; en GPUs anteriores, el modo W4A16 permite cargar los pesos pero sin aceleración NVFP4.
- **Opciones de despliegue**: `muse-inference` (motor propio con servidor HTTP local, basado en PyTorch, ExecuTorch y Helion). La model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream (vLLM, llama.cpp, TGI) aún no estaba disponible en el momento de la publicación, y remite a una guía temporal de inicio.
- **Latencia y throughput**: no disponibles. La decodificación especulativa con el drafter DFlash-2 está pensada para acelerar la inferencia local, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a los datos estructurales disponibles del propio modelo y de sus variantes de cuantización:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (BF16) | ~29,6B | 1M+ | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Muse Glimmer 1.5 30B NVFP4 | ~29,6B | 1M+ | NVFP4 (QAT) | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B INT4 | ~29,6B | 1M+ | INT4w/INT8a (QAT) | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B NVFP4 Abliterated | ~29,6B | 1M+ | NVFP4 (QAT, pesos modificados) | Apache 2.0 | Hugging Face (satellitedown) |

No se identifican en la información disponible alternativas de otros desarrolladores con las que comparar parámetros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- **Variante "Abliterated"**: el sufijo indica que los pesos han sido modificados para eliminar mecanismos de rechazo del modelo base. Esto puede degradar la calidad en tareas que requieren matices de seguridad, aumentar la probabilidad de respuestas inapropiadas y anular las salvaguardas originales. No se documenta el método exacto de ablación ni su impacto medido en benchmarks.
- **Riesgo de alucinación**: como todo modelo de lenguaje de 30B, puede generar contenido plausible pero incorrecto, especialmente en contextos muy largos donde la atención local de 2048 tokens limita la recuperación exacta de información lejana.
- **Idiomas**: no se especifican los idiomas soportados; no hay garantía de rendimiento fuera del inglés.
- **Dependencia de hardware**: el esquema NVFP4 solo se acelera en GPUs NVIDIA Blackwell. En otros hardware se sirve en W4A16 con menor rendimiento y posible pérdida adicional de calidad.
- **Soporte de motores**: la model card advierte de que el soporte nativo en motores upstream (vLLM, llama.cpp, TGI) no estaba disponible en la fecha de publicación, lo que limita las opciones de despliegue estándar.
- **Licencia**: Apache 2.0 permite uso comercial, pero la modificación de pesos de esta variante concreta es responsabilidad del usuario que la despliega; conviene revisar las políticas de uso del modelo base de Meta.
- **Repositorio sin verificar**: el recuento de parámetros no está verificado y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en la reproducibilidad de la cuantización.
- **Contexto de 1M+ tokens**: aunque soportado, el coste de memoria de la caché KV y la degradación de la calidad en posiciones muy lejanas son riesgos conocidos en modelos con atención local dominante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/satellitedown/Muse-Glimmer-1.5-30B-NVFP4-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del codificador de percepción (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre escalas NVFP4 (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
