# trymirai/Inkling-2-Mini-M

## Resumen

Inkling-2-Mini-M es una cuantización de tamano medio del modelo base thinkingmachines/Inkling-2-Mini, publicada por Mirai Labs bajo el identificador trymirai/Inkling-2-Mini-M. El modelo original lo desarrolla Thinking Machines y este artefacto es una versión optimizada para inferencia local, especialmente en Apple silicon, según la metodología descrita por Mirai. El repositorio contiene 14.800.960.094 parámetros en formato safetensors con un tamano total de 15,1 GB, lo que sitúa al modelo en la franja de los 15B.

La relevancia de esta ficha radica en que se trata de una cuantización mixta NVFP4/INT4 con atención en INT8, orientada a reducir el coste de memoria y aumentar el throughput sin degradar en exceso la calidad respecto al checkpoint original. Incluye además un speculator de decodificación especulativa con block-size 8, lo que permite acelerar la generación en hardware con poca memoria. La licencia es Apache 2.0, lo que facilita su uso comercial.

El modelo es solo de texto: el encoder de visión del modelo original no está incluido en este paquete. Se carga mediante la librería uzu (Lalamo 0.20) y está pensado para despliegues locales en equipos de consumo y estaciones de trabajo con GPU de gama alta o Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base thinkingmachines/Inkling-2-Mini; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 14.800.960.094 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta NVFP4 e INT4, con atencion INT8; tags indican 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base thinkingmachines/Inkling-2-Mini, del que esta ficha no reproduce detalles estructurales porque la model card remite a la del original. Lo que sí está documentado es el proceso de cuantizacion: Mirai Medium aplica una mezcla de NVFP4 e INT4 en los pesos y mantiene la atención en INT8, con un speculator de block-size 8 para decodificación especulativa. El objetivo declarado es situarse en la frontera de Pareto tamano-divergencia KL, medida con la herramienta romakl sobre el dataset KL-mixture.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la información proporcionada. Tampoco se detalla si el modelo base emplea técnicas como atención lineal o arquitecturas híbridas; esos datos deben consultarse en la model card de thinkingmachines/Inkling-2-Mini.

## Capacidades

- Generación de texto en modo texto únicamente; el encoder de visión del modelo original no está incluido en este paquete.
- Razonamiento y generación de código heredados del modelo base (no verificables en esta ficha).
- Decodificación especulativa mediante speculator de block-size 8, que acelera la generación.
- Cuantizacion mixta NVFP4/INT4 con atención INT8 para reducir huella de memoria.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple silicon: el modelo está optimizado por Mirai para equipos con memoria unificada, de modo que un Mac con 32-64 GB puede ejecutar el checkpoint cuantizado sin depender de la nube.
- Despliegue en estaciones de trabajo con una sola GPU: con 15,1 GB de pesos en 4-bit, cabe en GPUs de 24 GB como la RTX 4090, lo que permite prototipado rápido y pipelines de generación de texto en local.
- Generación de texto por lotes en entornos con restricciones de privacidad: al ejecutarse en hardware propio, los datos no salen del perímetro, lo que encaja en sectores regulados.
- Evaluación comparativa de cuantizaciones: al publicar curvas de divergencia KL frente a tamano, sirve para estudiar el equilibrio calidad-velocidad en la frontera de Pareto.
- Investigación sobre decodificación especulativa: el speculator incluido permite medir ganancias de throughput en distintos hardwares.
- Base para fine-tuning ligero: la licencia Apache 2.0 y el formato safetensors facilitan adaptaciones posteriores con LoRA o QLoRA, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye una comparación de divergencia KL frente al tamano del checkpoint (gráfico kl-vs-size.svg), sin cifras numéricas en el texto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,1 GB solo para pesos en 4-bit; con overhead de activaciones y KV cache, se recomienda al menos 20-24 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB para despliegues con contexto largo o concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090; en GPUs de 16 GB probablemente no sin cuantizacion adicional u offloading.
- Apple silicon: el modelo está optimizado para esta plataforma según Mirai; se recomienda memoria unificada de 32 GB o más.
- Opciones de despliegue: librería uzu (Lalamo 0.20) según la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el speculator de block-size 8 está pensado para mejorar la velocidad de decodificación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo solo de texto: el encoder de visión del modelo original no está incluido, por lo que no admite entradas de imagen.
- Al ser una cuantización, puede presentar degradación de calidad frente al checkpoint original; la model card solo reporta la posición en la frontera de Pareto, sin cifras absolutas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en esta ficha.
- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card del modelo base.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera de los idiomas del modelo original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de producción.
- Dependencia de la librería uzu/Lalamo 0.20: no hay soporte documentado para otros runners, lo que limita la portabilidad.
- Fecha de creación del repositorio: 2026-12-04, según los metadatos; verificar vigencia y mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trymirai/Inkling-2-Mini-M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card del base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/README.md
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Herramienta romakl: https://github.com/trymirai/romakl
- Dataset KL-mixture: https://huggingface.co/datasets/trymirai/kl-mixture
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
