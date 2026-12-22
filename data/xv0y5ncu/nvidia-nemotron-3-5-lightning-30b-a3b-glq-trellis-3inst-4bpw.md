# xv0y5ncu/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-4bpw

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-4bpw es una cuantización de 4,0 bits por peso del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario xv0y5ncu. El modelo base es un mixture of experts (MoE) de NVIDIA con arquitectura nemotron_h, orientado a generación de texto y razonamiento, con una longitud de contexto declarada de 262.144 tokens. La cuantización emplea GLQ (trellis-coded quantization, variante QTIP TCQ `3inst`, combinada con transformada de Hadamard aleatoria y LDLQ), con un SQNR medio de pesos de 21,15 dB sobre 3.910 capas cuantizadas.

El interés de esta ficha radica en que permite ejecutar un MoE de gran tamaño nominal (30B-A3B) con un peso en memoria muy reducido —el repositorio ocupa 19,6 GB y los metadatos del Hub informan de 9.792.562.432 parámetros en los tensores almacenados—, manteniendo el contexto de 262.144 tokens y el modo de razonamiento del modelo original. La decodificación se realiza al vuelo mediante un kernel CUDA fusionado que expande los pesos comprimidos durante la inferencia.

Es relevante ahora porque el ecosistema de cuantización de precisión extrema (2–4 bits por peso) está madurando con soporte directo en vLLM, y este checkpoint es un ejemplo de integración de una técnica de cuantización con trellis en un MoE de NVIDIA. Requiere, no obstante, una versión mínima del runtime (glq ≥ 0.8.32) y bfloat16 obligatorio, condiciones que conviene verificar antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (mixture of experts, transformer híbrido según el tag de arquitectura) |
| Parametros totales | 30B nominales en el modelo base (30B-A3B); 9.792.562.432 parámetros en los tensores del checkpoint cuantizado |
| Parametros activos | No disponible (el sufijo A3B del nombre base sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 262.144 tokens (techo declarado del checkpoint) |
| Tipos de cuantizacion | GLQ 4,0 bits/peso uniforme (trellis-coded quantization QTIP TCQ variante `3inst` + RHT + LDLQ), decodificación en vuelo con kernel CUDA fusionado |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (etiqueta `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (librería transformers; también servible con vLLM mediante `quantization="glq"`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de NVIDIA de la familia Nemotron 3.5, con arquitectura identificada como `nemotron_h` y nomenclatura 30B-A3B (30.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token, aunque este dato no se detalla en la información disponible). La model card menciona explícitamente capas Mamba en el modelo base: advierte de que en versiones antiguas de glq la proyección de entrada de las capas Mamba se cargaba a ceros en vLLM, lo que confirma un diseño híbrido con componentes de estado recurrente (Mamba/SSM) junto a capas de atención. Los datos de entrenamiento del modelo base provienen de los conjuntos `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, lo que indica una fase de preentrenamiento seguida de postentrenamiento (el detalle de RLHF/DPO no está disponible).

La innovación técnica de este checkpoint concreto es la cuantización GLQ: cuantización con código de trellis (QTIP TCQ, variante `3inst`) combinada con transformada de Hadamard aleatoria (RHT) y LDLQ, a una tasa nativa de 4,0 bits por peso en una sola pasada de decodificación, sin apilamiento de residuos. La calibración se realizó con 128 muestras de 2.048 tokens de WikiText-2, obteniendo un SQNR medio de pesos de 21,15 dB sobre 3.910 capas cuantizadas. Los pesos permanecen comprimidos en memoria y se decodifican al vuelo mediante un kernel CUDA fusionado, lo que reduce la huella de VRAM a costa de cómputo adicional en cada paso de decodificación.

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, italiano y japonés.
- Modo de razonamiento activado por defecto: la plantilla de chat abre un bloque de etiquetas think, y el modelo puede cerrarlo y responder directamente si se le induce (por ejemplo, en fp16, donde según la model card el modelo omite el razonamiento).
- Razonamiento multi-paso y tareas de tipo cadena de pensamiento, con muestreo recomendado por NVIDIA de temperature 1.0 y top_p 0.95.
- Generación de código y tareas técnicas: la model card menciona el wrapper `glq-code`, orientado a uso de programación.
- Conversación multi-turno (tag `conversational`) con ventana de hasta 262.144 tokens.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Despliegue compatible con endpoints (tag `endpoints_compatible`) y con vLLM mediante el plugin de glq.

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo cubre español, inglés, francés, alemán, italiano y japonés, y su ventana de 262.144 tokens permite mantener historiales de conversación muy largos sin truncar, lo que resulta adecuado para soporte técnico con múltiples interacciones previas.
- Asistentes de programación en producción: el wrapper `glq-code` y la configuración de muestreo fijada en servidor (temperature 1.0, top_p 0.95) permiten integrar el modelo como backend de autocompletado o revisión de código en pipelines de desarrollo, con el modo de razonamiento activo para tareas de depuración.
- Análisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede procesar informes, contratos o expedientes completos en una sola pasada, resumiendo o extrayendo información sin necesidad de chunking agresivo.
- Razonamiento matemático y técnico con traza: el bloque de etiquetas think activado por defecto permite obtener cadenas de razonamiento auditables, útil en entornos educativos o de verificación de resultados.
- Despliegue en hardware con VRAM limitada: gracias a la cuantización a 4,0 bits/peso y a la opción de offload de expertos a RAM del host en vLLM (`--cpu-offload-params experts`), el modelo puede servirse en GPUs de gama alta de consumo o en nodos con poca VRAM, manteniendo el contexto completo.
- Servicio de generación de texto en endpoints compatibles: el tag `endpoints_compatible` y el soporte de vLLM permiten exponerlo como API OpenAI-compatible para aplicaciones internas de generación de contenido en varios idiomas.
- Investigación en cuantización de precisión extrema: el checkpoint sirve como referencia reproducible de GLQ sobre un MoE de NVIDIA, con métricas de SQNR y receta de calibración documentadas, útil para comparar técnicas de cuantización a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de calidad proporcionada es el SQNR medio de pesos de 21,15 dB sobre 3.910 capas cuantizadas, que mide fidelidad de reconstrucción de pesos y no rendimiento de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,6 GB, por lo que los pesos en GLQ 4,0 bpw caben en torno a 20 GB de VRAM; a ello hay que sumar la reserva de KV cache, que crece con `--max-model-len` y `--max-num-seqs`.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, GPUs con 24 GB o más (por ejemplo, RTX 4090, A6000, L40S, A100 40/80 GB, H100) son candidatas razonables, pero no hay validación publicada en la model card.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 24 GB si se limita la longitud de contexto o se usa offload de expertos; no hay mediciones publicadas para este checkpoint.
- Opciones de despliegue: vLLM con `--quantization glq` (recomendado, requiere glq ≥ 0.8.32), o la ruta de Transformers con `pip install 'glq[hf]>=0.8.32'` y `device_map="auto"`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Offload a CPU: vLLM ≥ 0.30.0 permite `--offload-backend uva --cpu-offload-gb 24 --cpu-offload-params experts`, manteniendo los expertos en RAM del host y leyéndolos por PCIe solo cuando se enrutan. La model card indica que esta receta no se ha medido en este checkpoint concreto.
- Latencia y throughput: no disponibles. La decodificación en vuelo de pesos GLQ añade cómputo por token, y el offload de expertos reduce la velocidad de decodificación a cambio de liberar VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-4bpw (este) | 30B nominales (9,79B en tensores) | 262.144 | GLQ 4,0 bpw | openmdw-1.1 | Hugging Face, vLLM con glq ≥ 0.8.32 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B nominales | 262.144 (heredado) | BF16 | openmdw-1.1 (según modelo base) | Hugging Face |
| Otros MoE cuantizados a 4 bits (Qwen MoE GLQ, según referencias de la model card) | No disponible | No disponible | GLQ 4 bpw | No disponible | Hugging Face |

La comparativa se limita al modelo base y a las referencias genéricas a builds GLQ de Qwen MoE que menciona la model card; no se dispone de datos de benchmarks ni de especificaciones completas de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Requiere glq ≥ 0.8.32: versiones anteriores cargan el checkpoint en vLLM generando texto fluido pero sin sentido, porque la proyección de entrada de las capas Mamba se carga a ceros; bajo Transformers no pueden cargar los expertos con código de trellis.
- bfloat16 obligatorio: en fp16 el modelo omite el razonamiento (cierra el bloque de etiquetas think de inmediato y responde directamente) sin error ni NaN, lo que degrada su rendimiento como si fuera un modelo más débil.
- El modo de razonamiento está activado por defecto; si no se desea, hay que gestionarlo en la plantilla de chat.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación para este checkpoint cuantizado; la cuantización a 4 bits introduce pérdida de fidelidad (SQNR 21,15 dB) que puede afectar a tareas sensibles.
- Sesgos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo entrenado con datasets de NVIDIA, hereda los sesgos de esos datos.
- Restricciones de licencia: openmdw-1.1; conviene revisar los términos del enlace de licencia antes de uso comercial, ya que la etiqueta del Hub es `license: other`.
- El offload de expertos a RAM del host no se ha medido en este checkpoint concreto; las cifras de rendimiento de esa receta provienen de otros builds GLQ.
- `--max-model-len` y `--max-num-seqs` compiten por el KV cache: a contexto completo la concurrencia es aproximadamente KV pool ÷ max-model-len, por lo que hay que derivar uno del otro según lo que reporte vLLM al arrancar.
- El script de vLLM debe usar guarda `if __name__ == "__main__":` al ejecutarse como script, por el método de arranque `spawn` de multiprocesamiento.
- No se documenta soporte de tool calling, visión ni audio; no asumir estas capacidades sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio GLQ en GitHub: https://github.com/cnygaard/glq
- Script de instalación GLQ: https://raw.githubusercontent.com/cnygaard/glq/main/install.sh
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Datasets de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
