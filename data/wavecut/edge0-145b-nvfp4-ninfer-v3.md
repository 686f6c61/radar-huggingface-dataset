# WaveCut/Edge0-145B-NVFP4-NInfer-v3

## Resumen

Edge0-145B-NVFP4-NInfer-v3 es un artefacto de inferencia del modelo Edge0-145B-NVFP4, publicado por el usuario WaveCut para el motor NInfer (rama NInfer-all). No se trata de un modelo entrenado desde cero, sino de una conversión empaquetada del release de Edge0 orientada a un runtime específico: mantiene los bloques del release byte a byte y añade la torre de visión de Qwen3.8-Flash-Next y el bloque MTP. El modelo base conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding n-gram, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos de anchura latente 1792.

La relevancia de este artefacto es fundamentalmente de infraestructura: introduce soporte de expertos latentes y formatos `gguf_*` (NVFP4, Q2_0, Q8_0) que las builds estándar de NInfer rechazan. Está pensado para despliegues en los que el ahorro de VRAM y la integración con el motor NInfer-all son prioritarios, con un peso total de 115,9 GB en el repositorio y un fichero principal de 54,41 GiB.

La información pública disponible es escasa en cuanto a capacidades, idiomas y benchmarks: la model card se centra en el proceso de conversión, los componentes empaquetados y las instrucciones de ejecución. No se documentan resultados de evaluación ni la composición del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con esqueleto Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hyper-connections, embedding n-gram, router, experto compartido y bloque MTP; MoE con expertos latentes (8 grupos) |
| Parametros totales | 145B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (MoE con 512 expertos enrutados por capa en 48 capas, pero sin cifra de activos publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (codificadores/decodificadores de grupo y matrices), Q2_0 (expertos del bloque MTP), BF16 (torre de visión), FP8 (tabla n-gram recomendada), IQ4_NL (tabla n-gram alternativa) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` (formato propio del motor NInfer v3); bloques internos ggml NVFP4, Q8_0, Q2_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base Edge0-145B-NVFP4 parte del esqueleto de Qwen3.8-Flash-Next y lo modifica en las capas de texto: cada una de las 48 capas sustituye sus 512 expertos enrutados por expertos latentes. Cada experto pertenece a uno de 8 grupos y computa en la anchura latente de su grupo (1792), que un codificador y un decodificador de grupo proyectan desde y hacia la anchura del modelo (2560). Se conservan el Gated DeltaNet, la atención dispersa, las hyper-connections, el embedding n-gram, el router, el experto compartido y el bloque MTP.

Este artefacto concreto no entrena nada: empaqueta los bloques del release `Edge0/Edge0-145B-NVFP4` (revisión `6aab5f43`) junto con la configuración, tokenizer y preprocesadores de `Qwen/Qwen3.8-Flash-Next` (revisión `812d96e1`) y la torre de visión BF16 de `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF` (revisión `ed59f920`). La conversión se realiza con `tools.convert` y la receta `edge0_pack`, con componentes `text,vision,mtp`. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica destacable es la representación de los expertos enrutados como bloques ggml NVFP4 (64 valores en 36 bytes, con cuatro escalas UE4M3) para gate, up y down, con los multiplicadores FP32 de cada experto tomados de las colas de registro del release. La tabla n-gram no se incluye en el fichero: el modelo referencia su tabla por el SHA-256 de sus filas y el motor la resuelve contra un fichero externo.

## Capacidades

- Generación de texto y razonamiento: el modelo es de tipo image-text-to-text y conserva el esqueleto de texto de Qwen3.8-Flash-Next.
- Visión: incluye la torre de visión de Qwen3.8-Flash-Next en BF16 (27 bloques de anchura 1152, fusión de parches 2×2 sobre las 2560 del modelo de texto), con preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next.
- Procesamiento de vídeo: los preprocesadores de vídeo de Qwen3.8-Flash-Next están incluidos en el artefacto.
- Multi-step reasoning: el bloque MTP está empaquetado y disponible para el motor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en infraestructura propia: el artefacto está diseñado para servirse con NInfer-all y permite ejecutar un modelo de 145B con expertos en NVFP4, reduciendo el peso de los expertos enrutados a 47,6 GB. Es adecuado cuando se quiere servir imagen-texto con un runtime que soporte expertos latentes.
- Procesamiento de documentos con imagen: gracias a la torre de visión y a los preprocesadores de imagen de Qwen3.8-Flash-Next, puede emplearse para tareas de image-text-to-text sobre capturas, escaneos o diagramas, siempre que el pipeline de ingestión esté adaptado al formato del motor.
- Análisis de vídeo: los preprocesadores de vídeo incluidos permiten alimentar secuencias de vídeo al modelo en flujos de descripción o extracción de información, sujeto a la validación empírica del rendimiento real.
- Investigación en arquitecturas MoE con expertos latentes: el artefacto es útil para estudiar el comportamiento de expertos agrupados con anchura latente 1792 y proyectores de grupo, comparando contra el release original.
- Evaluación de cuantización NVFP4: sirve para medir el impacto de la representación NVFP4 en los expertos enrutados frente a otras cuantizaciones, usando la tabla n-gram FP8 como referencia de perplejidad.
- Pruebas de decodificación con MTP: el bloque MTP empaquetado permite experimentar con decodificación multi-token en el motor NInfer-all.
- Entornos con restricciones de disco: la tabla n-gram IQ4_NL (26,92 GiB) permite reducir el espacio en disco frente a la FP8 (48,38 GiB), a costa de un aumento de perplejidad del 0,87%.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es de perplejidad sobre los primeros 40 KB de WikiText con KV en INT8: 3,094717 con la tabla n-gram IQ4_NL frente a 3,067910 con la tabla FP8 (+0,87%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El fichero principal ocupa 54,41 GiB y los expertos enrutados en NVFP4 suman 47,6 GB; los codificadores/decodificadores de grupo en Q8_0 suman 3,74 GB y la torre de visión en BF16, 0,9 GB.
- La tabla n-gram se lee desde disco (16 filas por token), por lo que su tamaño (48,38 GiB en FP8 o 26,92 GiB en IQ4_NL) consume espacio de disco, no de GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? no disponible; el tamaño del modelo y del artefacto hace improbable su ajuste en GPUs de consumo de VRAM habitual, pero no se confirma en la documentación.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde el commit `72d1d8e04`. Las builds estándar de NInfer rechazan este fichero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-NVFP4-NInfer-v3 | 145B (MoE con expertos latentes) | no disponible | edge0-community-model-license-1.0 | `.ninfer`, solo NInfer-all | Hugging Face (WaveCut) |
| Edge0-145B-NVFP4 (base) | 145B | no disponible | edge0-community-model-license-1.0 | Release original de Edge0 | Hugging Face (Edge0) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | GGUF y otros | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: las builds estándar de NInfer rechazan este fichero; solo funciona con NInfer-all desde el commit `72d1d8e04`, lo que limita su portabilidad a otros motores (vLLM, llama.cpp, TGI, Ollama no están soportados según la documentación).
- Dependencia de un fichero externo: la tabla n-gram no está incluida y debe descargarse por separado; sin ella el modelo no puede ejecutarse correctamente.
- Licencia comunitaria: `edge0-community-model-license-1.0` etiquetada como `other`; deben revisarse los términos del fichero `LICENSE` antes de cualquier uso comercial.
- Idiomas soportados: no documentados, lo que impide garantizar cobertura multilingüe.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo de 145B sin evaluación publicada, el riesgo debe validarse empíricamente.
- Longitud de contexto: no disponible, lo que dificulta planificar casos de uso con contexto largo.
- Naturaleza del artefacto: es una conversión de un release ajeno; los cambios en el modelo base o en Qwen3.8-Flash-Next pueden invalidar la reproducibilidad de la conversión.
- Coste de almacenamiento: el repositorio ocupa 115,9 GB y la tabla FP8 recomendada añade 48,38 GiB adicionales.
- La model card incluye una solicitud de patrocinio del autor; no afecta al uso técnico pero conviene tenerla en cuenta como contexto del proyecto.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Tabla n-gram FP8 recomendada: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla n-gram IQ4_NL alternativa: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Repositorio del motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo del motor: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Guía de Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Contacto del autor: https://selit.ski/#contact
