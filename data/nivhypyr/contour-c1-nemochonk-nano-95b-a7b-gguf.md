# nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C1-95B-A7B es una recuantización GGUF de precisión mixta, no oficial, del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, desarrollada por Nived Rajendran (@nivhypyr). El modelo base es un transformer MoE de 98,49 mil millones de parámetros almacenados con 6,76 mil millones activos por token, y esta versión lo comprime a 3,05 bits por peso (2,74 bits en los expertos enrutados) para reducir el tamaño del archivo a 37,5 GB.

La propuesta técnica es una cuantización guiada por sensibilidad: se mide la importancia de cada componente sobre las activaciones reales del modelo y se reparte la precisión de forma desigual, comprimiendo agresivamente los expertos enrutados (formato Q2_K) mientras se preserva en Q8_0/F32 todo lo demás (atención, atención lineal, expertos compartidos, routers, embeddings y cabeza de salida). El resultado cabe íntegramente en un Mac Apple Silicon de 64 GB de memoria unificada, sin streaming desde SSD ni swap.

Es relevante ahora porque permite ejecutar localmente un modelo de razonamiento de casi 100B parámetros en hardware de consumo de gama alta, con la capa de predicción multi-token (MTP) incluida en el mismo archivo y soporte en llama.cpp. Se trata de un research preview v0.1 con evaluación preliminar en una sola máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal y capa MTP de predicción multi-token; modelo base NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 98.492.739.295 (98,49B) almacenados |
| Parametros activos | 6,76B por token |
| Longitud de contexto | 32.768 tokens (configuración `-c 32768` usada en las pruebas; no se indica el máximo del modelo base) |
| Tipos de cuantizacion | Precisión mixta: Q2_K en expertos enrutados (28 capas MoE + capa MTP), MXFP4 en down-projections de expertos de las capas 10, 12, 13 y 14 (numeración llama.cpp; 12, 14, 15, 16 en ds4), Q8_0/F32 en atención, atención lineal, expertos compartidos, FFN densas, routers, embeddings y cabeza de salida. Media: 3,05 bits/peso (2,74 en expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF en dos variantes: `Contour-C1-95B-A7B-llamacpp.gguf` (37,5 GB, 37.516.114.496 bytes) y `Contour-C1-95B-A7B-ds4.gguf` (37,5 GB, 37.502.508.224 bytes). SHA-256: `2f5cbdd3...ad93` y `9dc57713...e6b5` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI, preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition. Incluye atención lineal además de atención estándar, expertos enrutados y compartidos, FFN densas y una capa de predicción multi-token (MTP) que permite decodificación especulativa. Los expertos enrutados del modelo original usan formato MXFP4 de forma nativa.

Contour no reentrena el modelo: aplica una recuantización de precisión mixta guiada por sensibilidad, con información de importancia medida sobre las activaciones del propio modelo. Los expertos enrutados se comprimen a Q2_K, salvo las down-projections de cuatro capas concretas (10, 12, 13 y 14 en numeración llama.cpp) que conservan MXFP4 tal cual venían del origen. El resto de componentes queda en Q8_0/F32 sin cambios respecto a la cuantización fuente. La metodología detallada y el informe técnico están "en preparación y aún no publicados", por lo que el autor no reclama reproducibilidad completa. Los dos archivos (llamacpp y ds4) contienen bloques de pesos cuantizados byte a byte idénticos; solo difieren nombres, numeración de capas y algunos parámetros float32 pequeños. Medido sobre 1.024 posiciones retenidas, la divergencia KL entre ambos es de 0,0075 en wiki y 0,0026 en código, con coincidencia de top-1 del 98,7 % y el 99,7 %.

## Capacidades

- Generación de texto y razonamiento: es un modelo de razonamiento que piensa antes de responder; el esfuerzo se controla con `reasoning_effort` de la plantilla (`"high"` por defecto).
- Codificación y evaluación de código: el autor reporta mediciones de divergencia KL sobre datos de código y evalúa el modelo en benchmarks de código.
- Matemáticas y problemas de razonamiento complejo: el autor recomienda reservar 8k o más tokens nuevos para problemas difíciles (las respuestas medidas usaron entre 0,8k y 3,5k tokens).
- Decodificación especulativa mediante la capa MTP integrada en el mismo archivo GGUF (`--spec-type draft-mtp --spec-draft-n-max 1`).
- Plantilla de chat oficial embebida en el archivo, aplicada por defecto por llama-server.
- Capacidades multilingües: no disponible (los idiomas del modelo no están documentados en la información proporcionada).
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Inferencia local de razonamiento en un Mac de 64 GB: el archivo de 37,5 GB se carga íntegro en memoria unificada sin streaming desde SSD ni crecimiento de swap, lo que permite ejecutar un modelo de ~98B parámetros en un Apple M5 Max a 66,3 tokens/s de generación con llama.cpp.
- Asistente de programación en local con contexto de 32k: la ventana de 32.768 tokens configurada permite incluir varios archivos de un repositorio junto con la conversación, manteniendo privacidad total al no enviar código a servicios externos.
- Resolución de problemas matemáticos y lógicos con modo de razonamiento: configurando `reasoning_effort` en `"high"` y reservando 8k tokens nuevos, el modelo puede desplegar cadenas de razonamiento largas antes de dar la respuesta final.
- Servidor de generación de texto compatible con la API de llama-server: exponer el modelo en el puerto 8080 con `llama-server` para que aplicaciones internas consuman inferencias mediante una interfaz HTTP local.
- Aceleración de la generación con decodificación especulativa MTP: al estar la capa MTP dentro del mismo GGUF, se activa con `--spec-type draft-mtp --spec-draft-n-max 1` sin descargar un archivo borrador adicional, lo que reduce la latencia en cargas interactivas.
- Evaluación e investigación en compresión de modelos: los archivos permiten reproducir las mediciones de divergencia KL y top-1 frente al modelo base, útil para estudiar cuantización guiada por sensibilidad en arquitecturas MoE.
- Prototipado con el motor ds4 (DwarfStar): disponible un segundo archivo con el layout de tensores de ds4, para equipos que ya usan ese motor en Apple Silicon con Metal, a costa de un rendimiento menor (aproximadamente 2× más lento en generación y 5× en procesamiento de prompt que llama.cpp).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la evaluación es preliminar, procede de una sola máquina y de conjuntos pequeños o ejecuciones únicas, y remite a la sección "Evaluation status" de la model card antes de fiarse de cualquier cifra. Los únicos datos numéricos publicados son de rendimiento y equivalencia entre archivos:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generación | 66,3 tokens/s | Apple M5 Max (GPU de 40 núcleos), 64 GB de memoria unificada, llama.cpp |
| Divergencia KL entre archivos llamacpp y ds4 (wiki) | 0,0075 | 1.024 posiciones retenidas |
| Divergencia KL entre archivos llamacpp y ds4 (código) | 0,0026 | 1.024 posiciones retenidas |
| Coincidencia top-1 entre archivos | 98,7 % (wiki) / 99,7 % (código) | 1.024 posiciones retenidas |
| Rendimiento de ds4 frente a llama.cpp | ~2× más lento en generación, ~5× más lento en prompt processing | Misma máquina |

## Requisitos de hardware

- VRAM/memoria estimada: 37,5 GB de pesos; con 64 GB de memoria unificada el modelo cabe íntegramente sin streaming ni swap. El autor no publica cifras de memoria para contextos mayores ni para otras cuantizaciones.
- GPU recomendadas: Apple M5 Max (GPU de 40 núcleos) con 64 GB de memoria unificada es la única configuración medida. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; requiere al menos 64 GB de memoria unificada en Apple Silicon según las pruebas del autor. No se documentan opciones para RTX 4090.
- Opciones de despliegue: llama.cpp (recomendado; requiere build con soporte NemoChonk, PR #35028 fusionado el 2026-12-17, probado en el commit `3ea58b1`) y ds4/DwarfStar (commit `0454c45`, con soporte Mistral 5/NemoChonk). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 66,3 tokens/s de generación en llama.cpp sobre M5 Max; ds4 aproximadamente 2× más lento en generación y 5× más lento en procesamiento de prompt.
- Parámetros de ejecución recomendados: `-c 32768 -ngl 999`, muestreo `--temp 1.0 --top-p 1.0 --min-p 0.005`, y opcionalmente `--spec-type draft-mtp --spec-draft-n-max 1` para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contour C1-95B-A7B (esta ficha) | 98,49B totales / 6,76B activos | 32.768 tokens configurados | 37,5 GB (GGUF, 3,05 bits/peso) | mistral-5-ecosystem-open-weight-license | Hugging Face, llama.cpp y ds4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 98,49B totales / 6,76B activos | no disponible | no disponible (formato nativo con expertos MXFP4) | mistral-5-ecosystem-open-weight-license | Hugging Face (revisión `9cd610c3`) |
| Otras cuantizaciones GGUF del mismo modelo base | 98,49B totales / 6,76B activos | no disponible | no disponible | dependiente del publicador | no disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a cuantizaciones alternativas del mismo.

## Limitaciones y advertencias

- Research preview v0.1: los resultados son preliminares, proceden de una sola máquina y de conjuntos de evaluación pequeños o ejecuciones únicas; el autor pide leer la sección "Evaluation status" antes de confiar en las cifras.
- Metodología no publicada: el informe técnico está en preparación, por lo que la cuantización no se reclama como totalmente reproducible.
- Proyecto no oficial: no está afiliado ni respaldado por Mistral AI ni por NVIDIA; es una recuantización de terceros del modelo base.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`); deben revisarse las restricciones de uso comercial en el archivo LICENSE.md antes de desplegar en producción.
- Precisión reducida en expertos enrutados: los expertos se comprimen a ~2,7 bits por peso (Q2_K), lo que puede degradar la calidad frente al modelo base; no se publican benchmarks que cuantifiquen esa pérdida.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Contexto: la configuración probada es de 32.768 tokens; no se indica si el modelo base soporta ventanas mayores ni cómo escala la memoria.
- Rendimiento dependiente del motor: ds4 es aproximadamente 2× más lento en generación y 5× más lento en procesamiento de prompt que llama.cpp en esta máquina.
- Requisito de versión de llama.cpp: necesita un build con soporte NemoChonk (PR #35028 o posterior); versiones anteriores no cargarán el archivo.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de razonamiento, puede consumir entre 0,8k y 3,5k tokens de pensamiento antes de responder, lo que afecta a la latencia y al coste en problemas sencillos.

## Enlaces

- Hugging Face: https://huggingface.co/nivhypyr/Contour-C1-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/nivhypyr
- Motor ds4 (DwarfStar): https://github.com/devteapot/ds4
- llama.cpp, PR #35028 (soporte NemoChonk): no se proporciona URL directa en la información disponible
- Informe técnico de Contour: en preparación, no publicado
