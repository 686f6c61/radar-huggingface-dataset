# yonlyyone/Inkling-2-Mini-g13-q4-affine-bf16

## Resumen

Inkling-2-Mini-g13-q4-affine-bf16 es una compilación cuantizada en formato MLX del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario yonlyyone. Se trata de una conversión a 4 bits con cuantización afín y pesos nativos en BF16, generada mediante la herramienta `g13 convert` del proyecto g13-engine, y optimizada específicamente para GPUs de Apple Silicon de las generaciones M4 y M5. El modelo conserva el codificador de visión completo del modelo original, lo que lo convierte en una opción multimodal dentro del ecosistema MLX.

El modelo cuenta con 26.388.641.280 parámetros totales según los pesos reales en safetensors, y el repositorio ocupa 16,1 GB. Está pensado para ejecutarse en Macs con 16-24 GB de memoria unificada, donde la herramienta g13 desactiva la visión por defecto para ahorrar aproximadamente 620 MiB de VRAM. Su relevancia radica en ofrecer una vía práctica de ejecutar un modelo de gran tamaño con capacidades de visión en hardware de consumo de Apple, algo poco habitual en el ecosistema de cuantizaciones.

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la información pública disponible sobre el modelo base y sus capacidades es limitada. No se han publicado datos de benchmarks ni especificaciones detalladas de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; tag interno `inkling2_loop`) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (q4-affine) con pesos BF16 nativos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base thinkingmachines/Inkling-2-Mini en la documentación proporcionada. La etiqueta interna `inkling2_loop` sugiere algún tipo de mecanismo recurrente o iterativo, pero no se confirma su naturaleza. Lo que sí se conoce es que el modelo incorpora un codificador de visión completo (tensores `vision_tower.*`, 422 tensores en total) y un proyector multimodal, lo que confirma que el modelo base es multimodal.

Esta compilación concreta no ha sido reentrenada: es una conversión de pesos del modelo original a formato MLX con cuantización afín de 4 bits y pesos BF16 nativos, realizada con `g13 convert`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base.
- Procesamiento de imágenes mediante el codificador de visión incluido (422 tensores `vision_tower.*`).
- Capacidades multimodales imagen-texto a través del proyector incluido.
- Ejecución nativa en Apple Silicon (M4/M5) mediante la librería MLX.
- Soporte de tool calling y function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Inferencia local en Mac con visión: en equipos con 16-24 GB de memoria unificada, el modelo puede procesar imágenes y texto de forma local activando `g13 serve --vision on`, útil para prototipado de aplicaciones multimodales sin depender de la nube.
- Asistentes de escritorio privados: al ejecutarse íntegramente en hardware Apple, permite construir asistentes que no envían datos a servidores externos, adecuado para entornos con requisitos de privacidad.
- Análisis de documentos con imágenes: la combinación de codificador visual y generación de texto permite extraer información de capturas, diagramas o documentos escaneados en flujos locales.
- Desarrollo y evaluación de modelos en MLX: sirve como referencia para investigadores que quieran comparar el rendimiento de un modelo de 26B cuantizado a 4 bits frente a otras configuraciones en Apple Silicon.
- Pruebas de pipelines multimodales en CI local: con 16,1 GB de repo y despliegue vía `g13 serve`, se puede integrar en scripts de validación que verifiquen salidas de visión y texto en máquinas de desarrollo Mac.
- Experimentación con cuantización afín: útil para estudiar la degradación de calidad de un modelo de este tamaño al pasar a 4 bits en comparación con los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 16,1 GB en safetensors; en Macs de 16-24 GB de memoria unificada el modelo cabe, aunque la herramienta g13 desactiva la visión por defecto para ahorrar unos 620 MiB.
- GPU recomendadas: Apple Silicon M4 y M5 (objetivo explícito de la compilación). No está pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o superior; no aplica a GPUs discretas convencionales.
- Opciones de despliegue: `g13 serve --model yonlyyone/Inkling-2-Mini-g13-q4-affine-bf16` (con `--vision on` para habilitar visión). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-g13-q4-affine-bf16 | 26,4B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | safetensors (original) | no disponible | Hugging Face |
| Otras cuantizaciones MLX de Inkling-2-Mini | no disponible | no disponible | MLX | Apache 2.0 (presumible) | no disponible |

No se dispone de información suficiente para comparar con alternativas de otros ecosistemas (GGUF, GPTQ, AWQ) del mismo modelo ni con modelos de tamaño similar.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad respecto a los pesos originales en BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- La visión está desactivada por defecto en Macs de 16-24 GB; hay que habilitarla explícitamente con `g13 serve --vision on`, lo que incrementa el uso de memoria.
- Dependencia exclusiva del ecosistema MLX y de la herramienta g13; no es portable a otras plataformas sin reconversión.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- El modelo base es de un tercero (thinkingmachines); la licencia Apache 2.0 se aplica a esta compilación, pero conviene verificar las condiciones del modelo original para uso comercial.
- No hay benchmarks publicados que permitan validar el rendimiento real de esta cuantización.
- El repositorio tiene 203 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yonlyyone/Inkling-2-Mini-g13-q4-affine-bf16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta g13-engine: https://gitlab.com/karulab/g13-engine
