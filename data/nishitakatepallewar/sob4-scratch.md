# nishitaKatepallewar/sob4-scratch

## Resumen

sob4-scratch es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, publicado por el usuario nishitaKatepallewar en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar entradas que combinan imagenes y texto, construido sobre la arquitectura Qwen3.5 y empaquetado con la libreria transformers y pesos en formato safetensors. El repositorio tiene un tamano de 9,3 GB y cuenta con 4.659.865.088 parametros totales segun los datos de safetensors.

El modelo se presenta como un fine-tuning realizado con Unsloth y la libreria TRL de Hugging Face, una combinacion habitual para reducir el coste y el tiempo de entrenamiento. La model card es extremadamente escueta: no documenta el dataset de ajuste, el objetivo concreto del fine-tuning ni los resultados obtenidos. Por tanto, la mayor parte de las especificaciones tecnicas heredadas (contexto, cuantizacion, capacidades) deben atribuirse al modelo base Qwen3.5-4B, no a este ajuste concreto.

Su relevancia actual es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion adicional. Resulta util como ejemplo de fine-tuning ligero sobre Qwen3.5, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; no se detalla la variante exacta |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer multimodal que acepta entradas de imagen y texto y genera texto. El pipeline declarado es image-text-to-text, lo que confirma el caracter multimodal del modelo base. El ajuste fino se realizo con Unsloth y TRL, segun indica la model card, lo que sugiere un entrenamiento eficiente en memoria, probablemente con LoRA o QLoRA, aunque el autor no especifica la tecnica exacta ni si los pesos resultantes son fusionados o adaptadores.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas propias de este ajuste. Toda la informacion arquitectonica relevante (atencion, tokenizador, ventana de contexto) corresponde al modelo base Qwen3.5-4B y no ha sido documentada por el autor de este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-4B.
- Procesamiento de entradas multimodal image-text-to-text (imagenes acompanadas de texto), segun el pipeline declarado.
- Generacion de codigo y razonamiento: presumiblemente heredada del modelo base, aunque no verificada en este ajuste.
- Soporte de tool calling / function calling: no documentado en este repositorio; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card solo declara ingles (en); no se garantiza soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): vision si, por el pipeline image-text-to-text; modo thinking y audio no documentados.

## Casos de uso

- Prototipado de asistentes multimodales en ingles: el modelo puede recibir una imagen y una pregunta en texto y generar una respuesta descriptiva, util para experimentar con pipelines image-text-to-text antes de invertir en modelos mayores.
- Descripcion de imagenes en ingles: integrable en flujos de generacion de alt-text o catalogacion de imagenes, siempre que se valide la calidad del ajuste concreto.
- Base para experimentos de fine-tuning: al ser un ajuste de Qwen3.5-4B con licencia Apache 2.0, sirve como punto de partida para investigadores que quieran reproducir o extender el proceso con Unsloth y TRL.
- Educacion y demostraciones: util en entornos docentes para ilustrar el flujo completo de fine-tuning de un modelo multimodal de 4,6 mil millones de parametros.
- Investigacion sobre eficiencia de entrenamiento: permite estudiar el impacto de Unsloth y TRL en el coste de ajuste de modelos de este tamano.
- Evaluacion comparativa de ajustes: sirve como caso de control para medir cuanto aporta un fine-tuning concreto frente al modelo base Qwen3.5-4B en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 18,6 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se requiere cuantizacion.
- VRAM estimada en bf16/fp16: unos 9,3 GB para pesos, mas overhead; cabe en GPUs de 16 GB o superiores.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5 GB para pesos; viable en GPUs de 8-12 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 3 GB para pesos; viable en GPUs consumer de 6-8 GB.
- GPUs recomendadas: A100, H100 o L40S para produccion en precision alta; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16; RTX 3060/4060 Ti de 12-16 GB para cuantizacion.
- Cabe en GPU consumer: si, especialmente con cuantizacion GGUF o AWQ/GPTQ.
- Opciones de despliegue: transformers (referencia), vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), ademas de Unsloth para entrenamiento.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sob4-scratch (este modelo) | 4,66 mil millones | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | ~4 mil millones | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face, modelo oficial |
| Alternativas de ~4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables de otros modelos comparables en la informacion proporcionada. No se han publicado benchmarks que permitan establecer diferencias de rendimiento entre este ajuste y el modelo base.

## Limitaciones y advertencias

- La model card no documenta el dataset de fine-tuning, el objetivo del ajuste ni los hiperparametros; no es posible evaluar que mejora aporta respecto al modelo base.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se han publicado benchmarks; el rendimiento real es desconocido y podria degradarse respecto al modelo base si el ajuste fue agresivo o con datos de baja calidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la falta de evaluacion.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen3.5-4B, no auditados en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento, no documentados.
- Para produccion se recomienda evaluar exhaustivamente contra el modelo base antes de adoptar este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishitaKatepallewar/sob4-scratch
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible enlace directo en la informacion proporcionada
- Paper, blog o demo del ajuste: no disponible
