# Xinfer/GLM-5.3-Flash-abliterated-Xinfer

## Resumen

GLM-5.3-Flash-abliterated-Xinfer es un artefacto de inferencia empaquetado en formato nativo `.xinfer` v1, derivado de la cuantización NVFP4 de GLM-5.3-Flash publicada por NVIDIA y posteriormente sometida a un proceso de abliteration (eliminación de rechazos) por el usuario mrfakename. Lo distribuye Xinfer, un proyecto de runtime de inferencia para Windows que combina el motor propio con DirectStorage 1.4.0 para carga en streaming desde NVMe. No se trata de un modelo entrenado desde cero, sino de una conversión empaquetada con una edición de pesos aplicada sobre las 90 matrices objetivo.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con capacidades multimodales (texto e imagen) y capas MTP (multi-token prediction), según las etiquetas `moe`, `mtp` e `image-text-to-text`. La edición de abliteration aplica una eliminación de subespacio ortogonal de rango 2 sobre las matrices de atención y proyecciones, manteniendo intactos los expertos MoE enrutados en NVFP4, los embeddings, la torre de visión y las capas MTP. El resultado es un modelo "uncensored" orientado a evitar rechazos en la generación.

Su relevancia es acotada y muy específica: es un artefacto de 190,94 GB (177,82 GiB) repartido en 48 shards de menos de 4 GB, pensado exclusivamente para GPUs NVIDIA Blackwell o Ada con al menos 24 GB de VRAM y para el runtime Xinfer en Windows. No es un modelo para despliegue estándar en vLLM, TGI o llama.cpp, y su licencia MIT se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión) con capas MTP (multi-token prediction) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; número de expertos enrutados no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados); artefacto `.xinfer` v1 con preset "16GB + 32GB MoE Offload" |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.xinfer` v1 (48 shards, 190,94 GB / 177,82 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con enrutamiento disperso, componentes de visión (torre de imagen) y capas MTP para predicción multi-token. El artefacto parte de `nvidia/GLM-5.3-Flash-NVFP4`, una cuantización en FP4 de NVIDIA, y conserva los expertos MoE enrutados en NVFP4, los embeddings, la torre de visión y las capas MTP sin modificar. La única alteración respecto al modelo base es la edición de abliteration, que aplica una eliminación de subespacio ortogonal de rango 2 sobre 90 matrices objetivo mediante el fichero `abliteration-edit.npz` de mrfakename.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detallan innovaciones de decodificación más allá de la presencia de capas MTP, que permiten predecir varios tokens por paso. El empaquetado `.xinfer` v1 incluye metadatos embebidos con la receta de conversión `glm5next` y un preset recomendado de offload de expertos MoE a RAM del sistema.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo GLM-5.3-Flash subyacente.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con torre de visión intacta.
- Predicción multi-token mediante capas MTP, orientada a acelerar la decodificación.
- Comportamiento "uncensored": la abliteration elimina los rechazos en las 90 matrices objetivo, de modo que el modelo tiende a no declinar peticiones que el modelo original rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y refusal: el artefacto permite estudiar el efecto de la eliminación de subespacio ortogonal de rango 2 sobre el comportamiento de rechazo, comparando directamente contra el modelo base sin editar.
- Evaluación de cuantización NVFP4 en hardware Blackwell: sirve para medir la degradación de calidad de los expertos MoE en FP4 frente a precisión completa en tareas de razonamiento y visión.
- Pruebas de inferencia con offload de expertos en Windows: el preset "16GB + 32GB MoE Offload" permite validar el rendimiento del runtime Xinfer con streaming desde NVMe mediante DirectStorage 1.4.0.
- Generación de descripciones de imagen en entornos controlados: la torre de visión intacta permite tareas image-text-to-text, útil para prototipos de etiquetado o accesibilidad en un equipo local con GPU Ada o Blackwell.
- Benchmarking de decodificación especulativa vía MTP: las capas MTP permiten medir la ganancia de throughput de la predicción multi-token en el runtime Xinfer frente a decodificación autoregresiva estándar.
- Estudio de seguridad de modelos abliterated: analizar qué tipos de contenido se generan tras la eliminación de rechazos y documentar los riesgos antes de cualquier uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: mínimo 24 GB en GPU NVIDIA Blackwell o Ada; la caché de expertos MoE offloaded de GLM5Next supera los 16 GB de VRAM en una sola tarjeta incluso con `--embedding-host --kv-dtype fp8`.
- RAM del sistema: 32 GB o más recomendados.
- Almacenamiento: aproximadamente 182 GiB libres en SSD NVMe; se admite `--expert-stripe` para repartir los shards entre varias unidades NVMe.
- GPUs recomendadas: tarjetas NVIDIA Blackwell (por ejemplo, RTX 50xx, B200) o Ada (RTX 40xx, L40S) con 24 GB o más. No es compatible con GPUs de otras marcas ni con generaciones anteriores sin soporte NVFP4.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 5090, siempre con offload de expertos a RAM y almacenamiento NVMe rápido.
- Despliegue: exclusivamente mediante el runtime Xinfer para Windows con DirectStorage 1.4.0. No es compatible con vLLM, TGI, llama.cpp u Ollama en el formato `.xinfer` distribuido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-abliterated-Xinfer | no disponible (MoE) | no disponible | `.xinfer` v1 (NVFP4) | MIT | Runtime Xinfer en Windows |
| mrfakename/GLM-5.3-Flash-abliterated | no disponible (MoE) | no disponible | safetensors / GGUF | MIT | Hugging Face |
| nvidia/GLM-5.3-Flash-NVFP4 | no disponible (MoE) | no disponible | NVFP4 | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de parámetros para contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sexualmente explícito. No es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, agravado por la cuantización NVFP4 de los expertos.
- El formato `.xinfer` v1 solo se ejecuta con el runtime Xinfer en Windows; no hay portabilidad a ecosistemas estándar como transformers, vLLM o llama.cpp.
- Requiere hardware NVIDIA Blackwell o Ada con NVFP4; no funciona en GPUs AMD, Intel ni en generaciones anteriores.
- El tamaño de 190,94 GB y la necesidad de offload de expertos a RAM y NVMe implican requisitos de almacenamiento y memoria considerables.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni longitud de contexto, lo que limita la evaluación previa a producción.
- La licencia MIT permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado por un modelo sin rechazos.
- El repositorio no registra descargas ni likes, y su fecha de creación es de diciembre de 2026, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- [Hugging Face: Xinfer/GLM-5.3-Flash-abliterated-Xinfer](https://huggingface.co/Xinfer/GLM-5.3-Flash-abliterated-Xinfer)
- [Modelo base: mrfakename/GLM-5.3-Flash-abliterated](https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated)
- [Cuantización GGUF y edición de abliteration: mrfakename/GLM-5.3-Flash-abliterated-GGUF](https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF)
- [Modelo NVFP4 original: nvidia/GLM-5.3-Flash-NVFP4](https://huggingface.co/nvidia/GLM-5.3-Flash-NVFP4)
- [Runtime Xinfer (GitHub)](https://github.com/Judge-M/Xinfer)
