# OpenferenceLabs/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo OpenferenceLabs/Qwen4-35B-A3B-Uncensored, un build de "refusal reducido" del Qwen/Qwen4-35B-A3B original de Alibaba. Lo desarrolla OpenferenceLabs, un laboratorio comunitario, y su propósito es ofrecer una variante del modelo Qwen4 con menos rechazos ante peticiones consideradas dañinas, empaquetada en cuantizaciones listas para llama.cpp y con soporte multimodal (image-text-to-text).

El modelo es un MoE (mixture of experts) con 55.518.065.792 parámetros totales según los safetensors del modelo base, aunque la nomenclatura "35B-A3B" indica aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Esta discrepancia entre el nombre y el recuento real de parámetros conviene tenerla presente. El repositorio GGUF ocupa 716,7 GB e incluye 19 cuantizaciones desde BF16 hasta IQ1_S, además de proyector visual y cabezas MTP para decodificación especulativa.

Es relevante ahora porque permite ejecutar un modelo multimodal de gran tamaño en hardware de consumo mediante cuantizaciones agresivas (desde 19,2 GB), y porque explora el ajuste de comportamiento de rechazo con evaluación medida. No obstante, el autor declara explícitamente que el benchmark de las cuantizaciones no se completó y que no se reportan métricas de calidad, velocidad ni memoria para estos ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), base Qwen4 |
| Parámetros totales | 55.518.065.792 (safetensors del modelo base) |
| Parámetros activos | aproximadamente 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q5_1, Q5_0, Q4_K_M, Q4_1, Q4_0, IQ4_NL, IQ4_XS, MXFP4_MOE, Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (más safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal, ya que la pipeline declarada es image-text-to-text e incluye un proyector visual (`mmproj`) en BF16. Incorpora además una cabeza MTP (multi-token prediction) para decodificación especulativa, distribuida como fichero complementario en Q8_0 y BF16. El contexto máximo, la composición del dataset de entrenamiento y el número de tokens no se detallan en la información disponible.

El ajuste de "refusal reducido" se aplicó sobre el modelo base y se midió en BF16 con vLLM, no sobre las cuantizaciones de este repositorio. Con thinking desactivado y tres conjuntos dañinos agrupados (396 prompts), el modelo editado produjo 10 rechazos según la regla publicada y 68 contando declinaciones matizadas, frente a 375 y 385 del base. Con thinking activado, 6 y 15 frente a 241 y 383. En MMLU, el editado obtuvo 142/200 (thinking off) y 175/200 (thinking on), frente a 149/200 y 181/200 del base, diferencias no significativas (p=0,189 y p=0,210). El repositorio GGUF solo cuantiza; no hay fine-tuning ni merging adicional.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector visual incluido.
- Modo thinking (razonamiento extendido) activable y desactivable, con etiquetas think.
- Decodificación especulativa mediante cabeza MTP.
- Comportamiento de rechazo reducido frente al modelo base, con menor tasa de declinaciones en conjuntos dañinos.
- Capacidades multilingües: no disponibles en la información.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2 e IQ3 (19-25 GB) permiten ejecutar un MoE multimodal en GPUs de consumo con llama.cpp, útil para prototipado sin infraestructura cloud.
- Análisis de documentos con imágenes: el proyector visual permite extraer información de capturas, diagramas o formularios combinando texto e imagen en una sola consulta.
- Investigación sobre alineación y rechazo: el modelo sirve para estudiar cómo varía la tasa de declinaciones con el modo thinking y distintas cuantizaciones, comparándolo con el base y con builds como `openuncensored`.
- Generación de código y texto técnico: al derivar de Qwen4, es adecuado para tareas de programación en entornos donde se controla el contenido, aunque no hay benchmarks publicados para estas cuantizaciones.
- Servicio de inferencia con vLLM o llama.cpp: los ficheros Q4_K_M y Q5_K_M (35-40 GB) ofrecen un equilibrio razonable para servidores con una sola GPU de 48 GB.
- Evaluación de cuantizaciones: el repositorio incluye imatrix y múltiples niveles, lo que permite medir el impacto de la cuantización en perplexity y en la tasa de rechazo, aunque el autor no lo haya hecho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el benchmark de las cuantizaciones no se ejecutó por agotamiento del presupuesto de GPU y que solo se verificó la carga y respuesta a una pregunta trivial (columna "Load-and-answer"), con un fallo en IQ1_S. No se reportan perplexity, KL frente a BF16, retención de rechazo, MMLU, velocidad ni memoria para estos ficheros.

## Requisitos de hardware

- VRAM estimada según fichero: BF16 111,1 GB; Q8_0 59,1 GB; Q6_K 50,6 GB; Q5_K_M 40,4 GB; Q4_K_M 35,5 GB; Q3_K_M 28,5 GB; IQ2_M 23,4 GB; IQ1_M 19,9 GB.
- Añadir aproximadamente 0,9 GB para el proyector visual y 2-3,8 GB para la cabeza MTP si se usa decodificación especulativa.
- GPU recomendadas: H100 o A100 80 GB para BF16 y Q8_0; A100 40 GB o RTX 6000 Ada para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) o RTX 3090 para IQ2_M e IQ3_XXS, con posible offload a RAM.
- Cabe en GPU de consumo con cuantizaciones IQ2 e IQ3, a costa de pérdida de calidad no medida.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; el modelo base en safetensors puede servirse con vLLM, aunque las cuantizaciones de este repo no.
- Latencia y throughput: no disponibles; el autor no realizó mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,5B totales, ~3B activos | no disponible | Apache-2.0 | GGUF | Refusal reducido, multimodal, MTP |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | safetensors | Base original, más rechazos (375/396 frente a 10/396) |
| openuncensored (build comunitario) | no disponible | no disponible | no disponible | no disponible | Menos rechazos que este: 0,5% frente a 2,5% (thinking off) |

## Limitaciones y advertencias

- El benchmark de las cuantizaciones no se completó: no hay datos de calidad, velocidad ni memoria para estos ficheros, y el autor no estima ninguno.
- El fichero IQ1_S falló la comprobación de carga y respuesta; no debe usarse.
- El ajuste de refusal reducido implica menor seguridad ante contenido dañino; la tasa de rechazo es de 2,5% (thinking off) y 1,5% (thinking on) según la regla publicada, pero la cuantización puede alterar estos valores sin medir.
- Riesgo de alucinación no cuantificado para estas cuantizaciones.
- Idiomas soportados no documentados.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento reducido de rechazo traslada la responsabilidad de moderación al desplegador.
- Discrepancia entre el nombre "35B" y los 55,5B parámetros reales: conviene verificar el consumo real de memoria.
- El modelo base es un edit comunitario sin paper ni evaluación exhaustiva publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base editado: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Openference: https://openference.com
- Documentación: https://labs.openference.com
- Discord: https://discord.gg/tcPyZuwB9Y
