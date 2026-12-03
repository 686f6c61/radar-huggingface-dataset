# RecursiveSI/flint-v1.1-nvfp4

## Resumen

Flint 1.1 NVFP4 es una distribucion cuantizada en formato NVFP4 del modelo Recursive Flint 1.1, desarrollado por RecursiveSI. Se trata de un modelo de generacion de texto orientado a conversacion, con aproximadamente 39.785 millones de parametros totales (segun los pesos en safetensors) y publicado bajo licencia Apache 2.0. Su proposito es ofrecer los pesos de Flint 1.1 en un formato de baja precision (4 bits) pensado especificamente para GPUs NVIDIA, reduciendo el espacio en disco y los requisitos de memoria frente a los pesos en BF16.

La innovacion principal de esta variante es que los pesos se entrenaron directamente en el formato NVFP4 mediante destilacion con cuantizacion (quantization-aware distillation) a partir de Flint 1.1, seguida de destilacion on-policy. Esto la diferencia de una cuantizacion post-entrenamiento convencional: el modelo se adapta al formato de baja precision durante el propio proceso de entrenamiento.

El paquete ocupa aproximadamente 22,9 GB e incluye pesos empaquetados, escalas de cuantizacion, tokenizer y configuracion. Requiere un cargador NVFP4 compatible con Flint, por lo que su uso esta orientado a entornos de inferencia con soporte especifico para este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla la arquitectura; menciona proyecciones, expertos y routers de expertos, lo que sugiere una arquitectura con componentes MoE) |
| Parametros totales | 39.785.287.456 (aprox. 39,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala FP8 E4M3 por cada 16 pesos y escala FP32 por matriz); embeddings y routers de expertos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado) |

## Arquitectura y entrenamiento

La model card no describe explicitamente la arquitectura base de Flint 1.1, aunque las referencias a proyecciones, expertos y routers de expertos apuntan a un transformer con mezcla de expertos (MoE). En esta variante NVFP4, las proyecciones, los expertos y la cabeza de salida emplean pesos en NVFP4 de solo peso (weight-only), con valores E2M1, una escala FP8 E4M3 por cada 16 pesos y una escala FP32 por matriz. Los embeddings y los routers de expertos se mantienen en BF16. La evaluacion se realizo con una cache KV en BF16.

El entrenamiento de esta version se llevo a cabo directamente en el formato NVFP4: primero mediante destilacion con cuantizacion desde Flint 1.1 y despues con destilacion on-policy. Los datos de entrenamiento de Flint incluyeron documentos web publicos y rastreados, texto y codigo, datos con licencia comercial y datos sinteticos generados por IA. El post-entrenamiento incluyo ajuste por instrucciones, aprendizaje por refuerzo y datos de preferencias humanas.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Ajuste por instrucciones y alineacion mediante aprendizaje por refuerzo y preferencias humanas, segun la model card.
- Capacidad de codigo y texto derivada de la composicion del dataset de entrenamiento (texto y codigo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de chat conversacional en GPUs NVIDIA: el formato NVFP4 reduce el espacio de pesos a unos 22,9 GB, lo que permite servir el modelo en una sola GPU con memoria suficiente y un cargador NVFP4 compatible, abaratando el coste por instancia frente a BF16.
- Asistentes de codigo en entornos de desarrollo: dado que el entrenamiento incluyo texto y codigo, el modelo puede integrarse en herramientas de autocompletado o revision de codigo desplegadas en infraestructura NVIDIA con soporte para NVFP4.
- Generacion de texto a gran escala con requisitos de memoria ajustados: la cuantizacion a 4 bits permite aumentar el numero de instancias por GPU o reducir el hardware necesario para un mismo throughput.
- Prototipado e investigacion en cuantizacion: al haber sido entrenado con destilacion consciente de la cuantizacion, sirve como referencia para estudiar el impacto del formato NVFP4 en la calidad frente a los pesos BF16 de Flint 1.1.
- Fine-tuning o adaptacion sobre pesos cuantizados: util para experimentar con tecnicas de adaptacion sobre modelos en baja precision en pipelines de investigacion.
- Evaluacion comparativa de tecnicas de cuantizacion: permite contrastar directamente la variante NVFP4 con la version BF16 de Flint 1.1 usando la misma cache KV en BF16 y las mismas convenciones de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 22,9 GB, por lo que se necesita al menos esa cantidad de memoria de GPU mas el overhead de cache KV (BF16), activaciones y buffers del runtime.
- GPU recomendadas: GPUs NVIDIA con soporte para NVFP4; la model card indica que el formato esta pensado principalmente para GPUs NVIDIA. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del soporte de NVFP4 en la GPU y en el runtime utilizado.
- Opciones de despliegue: requiere un cargador NVFP4 compatible con Flint. No se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Flint 1.1 NVFP4 (este modelo) | 39,8 mil millones | no disponible | safetensors NVFP4 | Apache 2.0 | Entrenado en NVFP4 con destilacion; requiere cargador especifico |
| Recursive Flint 1.1 | no disponible | no disponible | no disponible | Apache 2.0 | Version base en BF16 de la que deriva esta variante |
| Flint NVFP4 | no disponible | no disponible | safetensors NVFP4 | no disponible en la informacion | Variante NVFP4 anterior con el mismo layout de cuantizacion |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara los idiomas soportados, por lo que no se puede garantizar el comportamiento multilingue.
- No se detalla la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; no se aportan tasas de error ni evaluaciones especificas.
- Sesgos: los datos de entrenamiento incluyen web rastreada y datos sinteticos, lo que puede introducir sesgos no documentados en la model card.
- Dependencia de un cargador NVFP4 especifico: no es un safetensors estandar y no funcionara con runtimes genericos sin soporte para este formato.
- Requiere GPU NVIDIA: el formato esta orientado a hardware NVIDIA, lo que limita el despliegue en otras plataformas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card de Flint 1.1 para cualquier condicion adicional de reporte de incidencias.
- La cuantizacion a 4 bits puede degradar la calidad frente a la version BF16; la model card no publica comparativas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Modelo base Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante Flint NVFP4: https://huggingface.co/RecursiveSI/flint-nvfp4
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
