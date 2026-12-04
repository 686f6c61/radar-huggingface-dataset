# Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix` es una redistribución cuantizada del modelo multimodal `ibm-granite/granite-vision-5.0-4b` de IBM, publicada por Xylolabs y optimizada específicamente para el hardware Tensix de Tenstorrent (aceleradores como Wormhole o Blackhole) mediante el stack `tt-metal` y la API `ttnn`. No se trata de un modelo nuevo, sino de un conjunto de pesos reempaquetados para que sus matrices lineales cuantizadas caigan de forma bit-exacta en la rejilla de formatos block-floating-point nativos del hardware (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`), eliminando la pérdida adicional que introduciría una cuantización genérica al desplegar sobre Tensix.

El paquete incluye dos variantes: `bfp4/`, que cuantiza las capas MLP y de expertos a `bfloat4_b` y la atención a `bfloat8_b` (3,789 GB empaquetados), y `bfp8/`, que mantiene todas las capas lineales del decodificador en `bfloat8_b` (5,047 GB empaquetados). Ambas conservan normas y embeddings en `bf16`. La calibración se ha realizado con el método Hessian OBS combinado con descenso por coordenadas, según indica la model card.

Su relevancia es doble: por un lado, demuestra un flujo de cuantización orientado a hardware alternativo a GPU (Tenstorrent), un nicho en crecimiento para inferencia de bajo consumo; por otro, ofrece métricas de fidelidad respecto al modelo BF16 (KL medio y top-1) que permiten decidir entre la variante agresiva y la conservadora en función del presupuesto de memoria y la tolerancia a degradación. El modelo base es un transformer multimodal de 4B parámetros con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: ibm-granite/granite-vision-5.0-4b); pesos reempaquetados para Tensix |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP/expertos) + `bfloat8_b` (atencion) en `bfp4/`; `bfloat8_b` en todas las capas lineales del decodificador en `bfp8/`; normas y embeddings en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas bit-exactas a la rejilla `bfloat4_b`/`bfloat8_b`) |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-vision-5.0-4b`, un transformer multimodal de 4B parámetros de IBM. La model card de esta redistribución no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención, codificador visual), ni los datos de entrenamiento, ni si hubo fases de RLHF/DPO. Tampoco especifica la longitud de contexto nativa ni el número de tokens de entrenamiento. Toda esa información debe consultarse en la model card del modelo original de IBM.

La innovación técnica de esta publicación reside en el proceso de cuantización: Xylolabs aplica GPTQ con estimador Hessian OBS (Optimal Brain Surgeon) y calibración por descenso por coordenadas para alinear las matrices cuantizadas con la rejilla block-floating-point de Tensix. El resultado son pesos que TT-NN empaqueta sin pérdida adicional de cuantización. La model card reporta métricas de fidelidad frente al modelo BF16: para `bfp4/`, un KL medio de 0,054906 y un top-1 del 88,72 %; para `bfp8/`, un KL medio de 0,002104 y un top-1 del 97,59 %. La release inicial data del 2026-12-03.

## Capacidades

- Generación de texto y modelado de lenguaje, heredadas del modelo base (pipeline declarado: `text-generation`).
- Capacidades multimodales (visión) por herencia del modelo base `granite-vision-5.0-4b`; el paquete cuantizado no documenta cambios en las capacidades, solo en la precisión numérica.
- Razonamiento y respuesta a instrucciones: no disponible en la información proporcionada (no se detalla el post-entrenamiento del base).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en esta ficha).
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` directamente con TT-NN sobre Wormhole o Blackhole para servir inferencia de un modelo multimodal de 4B sin GPU, aprovechando que las matrices ya están alineadas a la rejilla `bfloat8_b`.
- Prototipado de bajo consumo en edge: usar `bfp4/` (3,789 GB empaquetados) en entornos con memoria limitada donde la degradación de top-1 al 88,72 % sea aceptable, por ejemplo en clasificación y descripción de imágenes en dispositivos.
- Evaluación comparativa de cuantización: medir el impacto real de `bfloat4_b` frente a `bfloat8_b` con las métricas KL y top-1 ya publicadas, sirviendo como referencia para calibrar otros modelos sobre Tensix.
- Investigación en hardware alternativo: reproducir el flujo de `tensix-bfp-gptq` y `tensix-runner` para validar pipelines de cuantización consciente del hardware en arquitecturas no NVIDIA.
- Servicio de generación de texto multimodal en entornos con licencia permisiva: al ser Apache 2.0, integrar el modelo en productos comerciales que requieran inspección de imágenes y generación de texto asociada.
- Docencia y experimentación: disponer de un checkpoint de 4B cuantizado y de código abierto para prácticas de despliegue en aceleradores Tensix sin depender de GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización respecto al BF16:

| Variante | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 |
|---|---:|---:|---:|
| `bfp4/` | 3,789 | 0,054906 | 88,72 % |
| `bfp8/` | 5,047 | 0,002104 | 97,59 % |

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el destino es memoria de aceleradores Tensix (Wormhole/Blackhole). El tamaño empaquetado es de 3,789 GB (`bfp4/`) y 5,047 GB (`bfp8/`), aunque el repo completo ocupa 16,0 GB por incluir ambas variantes y pesos en BF16.
- GPU: no es el objetivo; el paquete está pensado para TT-NN. Para ejecución en GPU habría que usar el modelo base `ibm-granite/granite-vision-5.0-4b` o una cuantización GGUF/AWQ equivalente, no documentada aquí.
- Consumer GPU: no disponible para esta variante; no se ofrecen pesos GGUF ni formatos para llama.cpp/Ollama.
- Opciones de despliegue: `transformers` (carga directa de safetensors) y TT-NN con `ttnn.bfloat4_b`/`ttnn.bfloat8_b` mediante `tensix-bfp-gptq` y `tensix-runner`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Destino |
|---|---|---|---|---|---|
| Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix | 4B | no disponible | bfloat4_b / bfloat8_b (Tensix) | Apache 2.0 | Tenstorrent Tensix |
| ibm-granite/granite-vision-5.0-4b (base) | 4B | no disponible | BF16 | Apache 2.0 | GPU/CPU genérica |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 4B | no disponible | 4/8 bits estándar | Apache 2.0 | GPU/CPU |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de fidelidad internas del paquete.

## Limitaciones y advertencias

- Es una redistribución cuantizada, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base de IBM, que no se documentan en esta ficha.
- La variante `bfp4/` degrada el top-1 al 88,72 % y presenta un KL medio de 0,054906 frente a BF16; no es adecuada para tareas sensibles a la precisión numérica.
- El paquete está atado al hardware Tensix y al stack `tt-metal`/`ttnn`; no es portable directamente a GPU sin recurrir al modelo base.
- No se declaran idiomas soportados ni longitud de contexto en esta model card; hay que verificar en la del modelo original.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de IBM por si añaden condiciones adicionales.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que indica poca validación comunitaria; tratar como release reciente y poco probada en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner para Tensix: https://github.com/XylolabsInc/tensix-runner
