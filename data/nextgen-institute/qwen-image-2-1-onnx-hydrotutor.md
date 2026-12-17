# NextGen-Institute/qwen-image-2.1-onnx-hydrotutor

## Resumen

HydroTutor image model es una conversión a ONNX de Qwen-Image 2.1, el modelo texto-a-imagen de Qwen, preparada por NextGen-Institute para ejecutarse íntegramente en el navegador mediante onnxruntime-web sobre WebGPU. El objetivo es generar diagramas de lecciones para la aplicación HydroTutor sin depender de servidores externos: todo el pipeline de inferencia (encoder de texto, transformer de difusión y decodificador VAE) se ejecuta en el cliente.

Sobre el modelo base se han aplicado dos modificaciones principales. Primero, se ha fusionado el LoRA de destilación de 8 pasos de PrunaAI (`p_qwen_image_2.1_8step_v0.1`) en el transformer, reduciendo la generación a 8 pasos de denoising sin CFG. Segundo, los pesos se han cuantizado a int4 simétrico en bloques de 32 (`MatMulNBits`) con activaciones en fp16, y se han dividido en múltiplos grafos ONNX con ficheros de datos de ~500 MB para que un navegador pueda asignarlos en memoria.

El repositorio ocupa 19,7 GB y no es una release oficial de Qwen. La licencia es `qwen-research` (uso exclusivamente no comercial en investigación), lo que condiciona por completo su aplicabilidad en producción. A fecha de la información disponible no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (texto-a-imagen) con encoder de texto Qwen3-VL y decodificador VAE; grafos ONNX con `com.microsoft.MultiHeadAttention` y `MatMulNBits` |
| Parametros totales | Transformer de 7B; tamaño total del repo 19,7 GB (incluye encoder de texto, transformer y VAE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica como ventana de contexto; el encoder de texto procesa el prompt) |
| Tipos de cuantizacion | Pesos int4 simétrico en bloques de 32 (`MatMulNBits`), activaciones fp16, VAE decoder fp16 |
| Idiomas soportados | no disponible |
| Licencia | `qwen-research` (etiqueta `license: other`), uso no comercial en investigación |
| Formato de pesos | ONNX (`model.onnx` + ficheros `model.onnx.data.N` de ~500 MB y `files.json`) |
| Pipeline | text-to-image |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Destilación | LoRA de 8 pasos de PrunaAI fusionado, sin CFG |

## Arquitectura y entrenamiento

El pipeline reproduce la arquitectura de Qwen-Image 2.1 en tres etapas. El encoder de texto es el modelo de lenguaje de Qwen3-VL en modo solo texto, dividido en tres partes (`text_a`, `text_b`, `text_c`) que devuelven las características del último decodificador antes de la normalización final, junto con `cos`, `sin` y máscara. El transformer (7B) se reparte en cinco grafos: `embed_text`, `embed_image`, `head` y dos grafos de bloques (`blocks_a`, `blocks_b`) que contienen 32 bloques en total y se comparten entre la pasada de prefijo de texto y cada paso de denoising, cacheando las claves y valores del texto. El decodificador VAE (fp16) convierte latentes `[1, 64, H/16, W/16]` en una imagen RGBA en rango `[-1, 1]`.

El LoRA de PrunaAI reduce el muestreo a 8 pasos sin classifier-free guidance, lo que abarata la inferencia en GPU de navegador. La cuantización int4 con bloques de 32 reduce el peso del transformer a ~1,9 GB por grafo de bloques, y la división en ficheros de datos de ~500 MB responde a la limitación de los navegadores para asignar búferes de varios gigabytes. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con un prompt en lenguaje natural.
- Generación en 8 pasos de denoising sin CFG gracias al LoRA destilado fusionado.
- Ejecución íntegra en navegador con onnxruntime-web y WebGPU, sin backend remoto.
- Salida en RGBA (canal alfa incluido) a partir del decodificador VAE.
- Encoder de texto basado en Qwen3-VL en modo solo texto; no se documentan capacidades de visión de entrada.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Diagramas de lecciones en HydroTutor: el modelo está pensado para generar ilustraciones y esquemas didácticos dentro de la propia aplicación, ejecutándose en el navegador del usuario sin enviar prompts a un servidor.
- Aplicaciones educativas offline o con privacidad reforzada: al no requerir backend, se puede desplegar en entornos con conectividad limitada o donde no se quieran transmitir datos del alumno.
- Prototipado de interfaces texto-a-imagen en WebGPU: sirve como referencia de cómo trocear un transformer de difusión de 7B en grafos ONNX y ficheros de datos para que un navegador los cargue.
- Generación de recursos visuales en demos de investigación: útil para experimentos sobre inferencia local en cliente con cuantización int4 y destilación de pasos.
- Evaluación de cuantización int4 en difusión: el repo expone una configuración concreta (`MatMulNBits`, bloque 32, activaciones fp16) que puede compararse con alternativas fp16 o int8.
- Integración en pipelines de documentación técnica: para ilustrar manuales o tutoriales generados automáticamente, siempre que el uso encaje en la licencia de investigación no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 19,7 GB; los grafos de bloques del transformer ocupan ~1,9 GB cada uno en int4 y el VAE 0,5 GB, por lo que el pico de memoria depende de cuántos grafos se carguen simultáneamente y del tamaño de la imagen generada.
- GPU recomendadas: no disponible. Al ejecutarse sobre WebGPU, requiere un navegador con soporte WebGPU y una GPU compatible (no se especifican modelos concretos).
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras tarjetas de consumo; el diseño está orientado a GPU de navegador, no a servidores con A100/H100.
- Opciones de despliegue: onnxruntime-web con WebGPU en navegador; los grafos ONNX también podrían ejecutarse con ONNX Runtime en servidor, aunque no se documenta.
- Latencia y throughput: no disponibles. El uso de 8 pasos sin CFG y la cuantización int4 están orientados a reducir el coste, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextGen-Institute/qwen-image-2.1-onnx-hydrotutor | Transformer 7B (repo 19,7 GB) | no disponible | ONNX int4/fp16 | qwen-research (no comercial) | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-2.1 (base) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otras conversiones ONNX de modelos de difusión | no disponible | no disponible | ONNX | variable | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Licencia `qwen-research`: uso exclusivamente no comercial en investigación; no apta para producción comercial sin autorización.
- No es una release oficial de Qwen: es una conversión de terceros (NextGen-Institute) y no cuenta con el respaldo del equipo de Qwen.
- Repositorio sin descargas ni likes: no hay evidencia pública de uso ni de validación por la comunidad.
- La cuantización int4 con bloques de 32 puede degradar la calidad de la imagen frente al modelo base en fp16; no se aportan métricas de calidad.
- La destilación a 8 pasos sin CFG reduce el coste pero puede afectar al detalle y a la fidelidad al prompt; no se documenta evaluación.
- El encoder de texto es solo texto: no se documentan capacidades de visión de entrada.
- No se documentan idiomas soportados ni sesgos conocidos.
- El tamaño del repo (19,7 GB) y la necesidad de WebGPU limitan el despliegue a navegadores y dispositivos compatibles.
- Riesgo de alucinación visual y de prompts mal interpretados: no hay datos de evaluación disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/NextGen-Institute/qwen-image-2.1-onnx-hydrotutor
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- LoRA de PrunaAI citado en la model card: `p_qwen_image_2.1_8step_v0.1` (no se proporciona URL en la información disponible)
- onnxruntime-web: no se proporciona URL en la información disponible
