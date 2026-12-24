# Xylolabs/clef-2-Sushi-STQ-4bpw

## Resumen

clef-2-Sushi-STQ-4bpw es una cuantización de los pesos del modelo Cloudflare/clef-2, publicada por Xylolabs. Se trata de una versión comprimida mediante el esquema Sushi STQ (trellis quantization) a 4 bits por peso, pensada para reducir el espacio de almacenamiento y los requisitos de memoria del modelo original sin reentrenarlo.

La relevancia de esta ficha reside en que permite ejecutar un modelo del ecosistema clef-2 (pipeline image-text-to-text y arquitectura qwen4_moe según las etiquetas del repositorio) con un coste de almacenamiento mucho menor: el repo ocupa 22,8 GB, de los cuales 16,26 GB corresponden a las capas expertas cuantizadas y 61,01 GB al total de pesos de referencia. El autor reporta una fidelidad alta frente al modelo base en BF16, con un acuerdo de decisión del 100 % en 49 preguntas de evaluación.

La arquitectura del modelo base no está detallada en la información disponible; las etiquetas indican arquitectura qwen4_moe y un modelo de decisión (decision-model) con cabeza conjunta, torre de visión y shards n-gram en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (según etiquetas del repo; tipo MoE, no detallado) |
| Parámetros totales | no disponible (el recuento no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | STQ 4 bits por peso (trellis quantization); torch.json con cuantización de 8-bit según etiqueta; torre de visión, joint_head y shards n-gram en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO. La model card solo identifica el modelo base Cloudflare/clef-2 (revisión 0fe0dd34811c) y describe el proceso de cuantización aplicado.

El modelo original es de tipo MoE según las etiquetas (qwen4_moe), con una cabeza conjunta (`joint_head.safetensors`, 218,4 MB en BF16), una torre de visión y shards n-gram (ngram-00000 a ngram-00010) que permanecen en BF16. La cuantización Sushi STQ aplica trellis quantization a 4 bpw sobre las capas expertas (16,26 GB), mientras que el resto de componentes se mantiene en precisión BF16 de origen. El paquete incluye además `joint_head_config.json`, `joint_schema_model.py` y `mtp-0.safetensors`. La evaluación de precisión se realizó en una NVIDIA H200 con decodificación exacta trellis STQ en PyTorch, comparando contra el modelo BF16 de origen en WikiText-2, chat, texto reservado y 20 registros deterministas de decisión Clef-2 (49 preguntas de tipo `choice`, `noul` y `score`) usando la cabeza `JointSchemaHead` sin modificar.

## Capacidades

- Generación de texto y procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Modelo de decisión: la evaluación reportada se centra en tareas de decisión estructurada (preguntas de tipo `choice`, `noul` y `score`) mediante una cabeza conjunta.
- Capacidad multimodal orientada a la toma de decisiones a partir de imagen y texto, según el pipeline declarado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Clasificación y decisión estructurada sobre entradas multimodales: el paquete incluye `joint_head.safetensors` y `joint_schema_model.py` para emitir decisiones `choice`, `noul` o `score` a partir de imagen y texto, con alta fidelidad frente al modelo BF16 (100 % de acuerdo en las 49 preguntas evaluadas).
- Despliegue con restricciones de memoria: al comprimir las capas expertas a 16,26 GB en lugar de decenas de GB, resulta adecuado para entornos donde el modelo BF16 no cabe en la GPU disponible.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de divergencia KL y Top-1 por variante de cuantización, por lo que el modelo sirve como referencia para medir el impacto de STQ 4 bpw frente a BF16 en tareas de decisión.
- Investigación sobre cuantización trellis en MoE: el repositorio expone el formato STQ y los scripts de verificación de shards, útil para replicar experimentos de compresión en modelos qwen4_moe.
- Pipelines de decisión con visión: para escenarios como verificación documental, moderación o enrutado multimodal donde se requiere una salida estructurada y no texto libre.
- Experimentación local: el tamaño reducido del paquete permite cargar el modelo en hardware de gama alta de consumo, aunque parte de los shards n-gram deben descargarse y renombrarse del repositorio base.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de fidelidad frente al modelo BF16 de origen, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Variante | Capas expertas | Pesos totales | Mean KL | Mean Top-1 | Acuerdo de decisión (49 preguntas) | Decision KL |
|---|---:|---:|---:|---:|---:|---:|
| Sushi-STQ-4bpw | 16,26 GB | 61,01 GB | 0,068203 | 89,22 % | 49/49 (100,00 %) | 0,000704 |

Las métricas se midieron en NVIDIA H200 (PyTorch, decodificación exacta STQ trellis) frente al BF16 de origen en WikiText-2, chat y texto reservado, y sobre 20 registros deterministas de decisión Clef-2 (49 preguntas `choice`, `noul` y `score`). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; las capas expertas cuantizadas ocupan 16,26 GB y el total de pesos de referencia es de 61,01 GB. Por tanto, la carga requiere al menos espacio para 16,26 GB más los componentes BF16 (torre de visión, joint_head, shards n-gram y `mtp-0.safetensors`), cuyo tamaño completo no se detalla.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200, lo que indica un modelo orientado a GPU de centro de datos.
- ¿Cabe en GPU de consumo?: no disponible; el repositorio pesa 22,8 GB y faltan los shards n-gram, que deben descargarse del modelo base.
- Opciones de despliegue: no se documentan integraciones específicas (vLLM, llama.cpp, Ollama, TGI no aparecen en la información); la decodificación exacta STQ mencionada se realizó en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Cuantización | Tamaño repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloudflare/clef-2 | Base no cuantizado | BF16 | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/clef-2-Sushi-STQ-4bpw | Cuantizado 4 bpw | STQ 4 bpw | 22,8 GB | Apache-2.0 | Hugging Face |
| Otras variantes Sushi | No disponibles en la información | — | — | — | — |

No se dispone de información sobre otros modelos comparables de la misma categoría en la búsqueda realizada.

## Limitaciones y advertencias

- La cuantización introduce degradación: la guía de 89,22 % de Mean Top-1 y 0,068203 de Mean KL indica que cerca del 10,8 % de las predicciones Top-1 difieren del modelo BF16, aunque el acuerdo en decisiones estructuradas fue del 100 %.
- El paquete NO es autocontenido: faltan los shards n-gram `ngram-00000..00009`, que deben descargarse del repositorio Cloudflare/clef-2 (revisión 0fe0dd34811ce7402715d7f37ea48ae3147394df), renombrarse desde `model-XXXXX-of-00033.safetensors` y verificarse con `ngram-upstream.sha256`. Sin este paso el modelo no funciona.
- Licencia Apache-2.0 heredada del modelo base; se incluye LICENSE sin cambios y un NOTICE con las modificaciones. No se indican restricciones comerciales adicionales.
- No se documentan sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación.
- El atributo "8-bit" aparece en las etiquetas pese a que la cuantización es de 4 bpw; conviene revisar la configuración de carga antes de desplegar.
- El recuento de parámetros no está verificado y no debe usarse para estimar el tamaño de los pesos.
- Los benchmarks estándar no están publicados; las métricas disponibles son de fidelidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw
- Modelo base Cloudflare/clef-2: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-sushi-stq-4bpw/
- Repositorio beamivalice/sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq (activos de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (dentro del repositorio): https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw/blob/main/BENCHMARKS.md
