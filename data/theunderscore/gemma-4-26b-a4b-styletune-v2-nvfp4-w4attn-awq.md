# TheUnderscore/Gemma-4-26B-A4B-StyleTune-V2-NVFP4-W4ATTN-AWQ

## Resumen

Gemma-4-26B-A4B-StyleTune-V2-NVFP4-W4ATTN-AWQ es una cuantización de precisión mixta del modelo Gryphe/Gemma-4-26B-A4B-StyleTune-V2, un ajuste fino orientado a estilo conversacional de la familia Gemma 4 de Google. El autor de esta versión cuantizada es el usuario TheUnderscore, que aplica una combinación de esquemas de cuantización heterogéneos sobre el checkpoint original para reducir el peso de 17 GB del repositorio y permitir su despliegue en hardware con memoria limitada.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.544.133.710 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token (la nomenclatura A4B del nombre lo indica). Mantiene la torre de visión del modelo original, por lo que su pipeline es image-text-to-text, y está etiquetado como conversacional y orientado a inglés. La cuantización emplea W4A16 (int4 con grupo 128) en las proyecciones de atención, NVFP4 (float4 con grupo 16) en las capas MLP y expertos MoE, y mantiene embeddings, normalizaciones y router en BF16.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de cuantización mixta con compressed-tensors y llmcompressor; por otro, advierte de que el artefacto requiere un fork específico de vLLM (1Cat-vLLM, rama feat/gemma4-sm70-native-v3) con kernels de atención SM70 D=512, y que no ha sido probado en vLLM estándar. Es, por tanto, un modelo experimental más que un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), con torre de visión (image-text-to-text) |
| Parametros totales | 26.544.133.710 |
| Parametros activos | Aproximadamente 4.000 millones (denominación A4B) |
| Longitud de contexto | No disponible (el ejemplo de uso fija max_model_len=8192) |
| Tipos de cuantizacion | W4A16 int4 grupo 128 en atención; NVFP4 float4 grupo 16 en MLP y expertos MoE; BF16 en embeddings, norms y router |
| Idiomas soportados | Inglés (etiqueta language: en) |
| Licencia | Apache-2.0 en la model card, con license_name: gemma; la ficha de Hugging Face indica licencia gemma |
| Formato de pesos | Safetensors con compressed-tensors (quant_method: compressed-tensors, dos config_groups) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Gemma 4, con 26.544 millones de parámetros totales y enrutamiento disperso que activa aproximadamente 4.000 millones por token. Incorpora una torre de visión que habilita la modalidad image-text-to-text. El ajuste fino StyleTune-V2 de Gryphe está orientado a estilo conversacional, aunque la model card del repositorio cuantizado no detalla la composición del dataset de ajuste, el número de tokens ni si se emplearon RLHF o DPO.

La contribución técnica de este repositorio es la cuantización mixta por capas. Se aplica W4A16 (int4, grupo de 128) a las proyecciones q/k/v/o de atención y NVFP4 (float4, grupo de 16) a las capas MLP y a los expertos MoE, dejando embeddings, normalizaciones y router en BF16 para preservar la estabilidad del enrutamiento. El proceso se realizó con llmcompressor en modo oneshot y despacho por capas mediante config_groups, generando un checkpoint con quant_method compressed-tensors y dos grupos de configuración. El autor incluye el script quantize-nvfp4-gemma4.py en el repositorio.

## Capacidades

- Generación de texto y conversación multi-turno con estilo ajustado (StyleTune).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y matemáticas heredados del modelo base Gemma 4 (sin datos de benchmark específicos en la información disponible).
- Generación de código, presumiblemente heredada del modelo base; no se documenta explícitamente en la model card.
- Capacidades multilingües limitadas: la etiqueta de idioma declarada es únicamente inglés.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Despliegue de un MoE de 26B con activación de 4B en GPUs con memoria limitada: la cuantización mixta reduce el peso del repositorio a 17.9 GB, lo que permite servir el modelo con tensor_parallel_size=2 en dos aceleradores de gama media-alta en lugar de requerir un nodo multi-GPU de mayor capacidad.
- Experimentación con cuantización NVFP4 en atención y MLP: útil para investigadores que quieran reproducir el pipeline de llmcompressor oneshot con config_groups por capa y evaluar el impacto de mantener el router en BF16 sobre la calidad del enrutamiento MoE.
- Asistentes conversacionales con entrada de imagen: el pipeline image-text-to-text permite construir interfaces de chat que acepten capturas, diagramas o fotografías junto con texto, aprovechando el ajuste de estilo del modelo base.
- Prototipado de aplicaciones de visión-lenguaje en inglés: adecuado para demos internas de descripción de imágenes o respuesta a preguntas visuales, dado el soporte declarado de un solo idioma.
- Validación de kernels de atención SM70 D=512: el repositorio sirve como banco de pruebas para el fork 1Cat-vLLM y su rama feat/gemma4-sm70-native-v3, útil para equipos que trabajen con GPUs de arquitectura Volta o similar.
- Investigación sobre degradación por cuantización mixta: comparar este checkpoint con el BF16 original de Gryphe permite medir la pérdida de calidad atribuible a W4A16 en atención frente a NVFP4 en MLP y expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17.9 GB en disco; se requiere memoria adicional para el contexto KV y los buffers de activación. Con max_model_len=8192 y tensor_parallel_size=2, el autor no especifica un mínimo de VRAM por GPU.
- GPU recomendadas: no especificadas por el autor; los kernels SM70 D=512 del fork apuntan a arquitecturas Volta (V100) o posteriores, pero no se detalla una lista de GPUs validadas.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del checkpoint y la necesidad de tensor_parallel_size=2 sugieren que no está pensado para una única GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: exclusivamente 1Cat-vLLM con la rama feat/gemma4-sm70-native-v3. No probado en vLLM estándar; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-StyleTune-V2-NVFP4-W4ATTN-AWQ | 26.544 M | ~4.000 M | No disponible | W4A16 + NVFP4 mixta | Apache-2.0 / gemma | 61 descargas, requiere fork de vLLM |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 (base) | 26.544 M | ~4.000 M | No disponible | BF16 | No disponible en esta ficha | Modelo de referencia |
| Gemma 4 26B A4B sin ajuste de estilo | 26.544 M | ~4.000 M | No disponible | BF16 | Gemma | Familia oficial de Google |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork no estándar de vLLM (1Cat-vLLM, rama feat/gemma4-sm70-native-v3); no ha sido probado en vLLM estándar, lo que limita su portabilidad y soporte.
- La model card declara Apache-2.0 pero también license_name: gemma, y la ficha de Hugging Face indica licencia gemma; esta discrepancia debe resolverse antes de cualquier uso comercial, ya que la licencia Gemma impone restricciones de uso.
- Idioma declarado únicamente inglés; no hay evidencia de capacidades multilingües en esta versión.
- Riesgo de alucinación inherente al modelo base y potencialmente agravado por la cuantización agresiva (int4 y float4) en atención y expertos.
- La cuantización mixta puede degradar la calidad del enrutamiento MoE si el router en BF16 no compensa la pérdida de precisión de los expertos; no se aportan evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Gemma 4.
- Sin soporte documentado de tool calling, agentes o modo thinking; no asumir estas capacidades en producción.
- Repositorio con 61 descargas y 0 likes, creado en octubre de 2026: madurez y validación comunitaria muy limitadas.
- El ejemplo de uso fija temperature=1.0 y top_p=0.95, valores propios de muestreo creativo; para tareas deterministas habría que ajustarlos.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Gemma-4-26B-A4B-StyleTune-V2-NVFP4-W4ATTN-AWQ
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- Fork de vLLM requerido: https://github.com/1CatAI/1Cat-vLLM
- Rama específica: https://github.com/Th-Underscore/1Cat-vLLM/tree/feat/gemma4-sm70-native-v3
- Script de cuantización: quantize-nvfp4-gemma4.py (incluido en el repositorio)
