# NoxNotreve/Qwen3.5-4B

## Resumen

Qwen3.5-4B en formato LiteRT-LM es una conversión del modelo Qwen3.5-4B de Alibaba al formato `.litertlm`, el runtime de inferencia on-device de Google (antes TensorFlow Lite). El autor de la conversión es NoxNotreve, que publica el paquete en Hugging Face bajo licencia Apache 2.0. El objetivo es claro: llevar un modelo de 4.000 millones de parámetros a dispositivos móviles y edge con un consumo de memoria contenido y sin necesidad de infraestructura de servidor.

La relevancia técnica del paquete está en la arquitectura híbrida del modelo original. Qwen3.5 combina bloques de atención lineal GatedDeltaNet (regla delta con compuerta) intercalados con un número reducido de bloques de atención completa con compuerta. En esta variante de 4B, la proporción es de 24 capas de atención lineal frente a 8 de atención completa. Los bloques lineales mantienen un estado recurrente y convolucional de tamaño constante por capa en lugar de una caché KV que crece con el contexto, de modo que el consumo de memoria permanece prácticamente plano a medida que aumenta la longitud de la secuencia.

El paquete contiene únicamente el decodificador de texto: la torre de visión y las cabezas MTP del checkpoint original se han eliminado, siguiendo el contrato de carga text-only de `Qwen3_5ForCausalLM`. Se distribuyen varias recetas de cuantización (int8 dinámica, int4 mixta, composites para GPU) con tamaños entre 2,70 GB y 4,42 GB, lo que permite elegir el equilibrio entre calidad y huella de memoria según el backend disponible en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: GatedDeltaNet (atención lineal con regla delta compuertada) + atención completa con compuerta; 24 capas lineales + 8 capas de atención |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (presupuesto de KV de las 8 capas de atención; las capas lineales usan estado de tamaño constante) |
| Tipos de cuantizacion | int8 dinámica (lineales + embedding); int4 blockwise-32 mixta (lineales int4, embedding y lm_head int8); composites GPU con int4/int8 y proyecciones de compuerta/decaimiento en float |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); requiere litert-lm ≥ 0.15 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B de Alibaba, un transformer híbrido que intercala bloques GatedDeltaNet con bloques de atención completa. La innovación central es la atención lineal con regla delta compuertada: cada capa lineal mantiene un estado recurrente de tamaño fijo más una convolución corta, en lugar de almacenar claves y valores de todos los tokens previos. Solo las 8 capas de atención completa conservan caché KV, con un presupuesto de 4096 tokens en esta conversión. El resultado es un crecimiento de memoria casi nulo con la longitud de contexto, algo especialmente relevante en dispositivos con RAM limitada.

La conversión se realizó con `litert-torch` (antes `ai-edge-torch`) mediante `litert_torch.convert`, e incluye dos correcciones específicas para el modelo de 4B documentadas por el autor, además del kernel gated-delta de rango ≤4 delegable a GPU. Los ficheros de noviembre de 2026 son exportaciones del propio grafo Qwen3.5 de litert-torch. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo original en la información proporcionada; esos datos corresponden a la model card de Qwen/Qwen3.5-4B, no incluida aquí.

## Capacidades

- Generación de texto en el decodificador; el paquete es text-only (sin torre de visión ni cabezas MTP).
- Modo de razonamiento con etiquetas think: la plantilla de chat actualizada el 2026-10-09 incluye un interruptor de thinking, canal de razonamiento y metadatos `supports_thinking`.
- Conversación multi-turno mediante plantilla de chat compatible con la forma de content-parts de la versión 0.18 de litert-lm.
- Inferencia on-device en CPU y GPU según el fichero elegido (int8 para CPU, composites para GPU).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no figuran en los metadatos).
- Capacidades de audio o visión: no disponibles en este paquete.

## Casos de uso

- Asistentes conversacionales en aplicaciones Android: el modelo se ejecuta localmente mediante el runtime LiteRT (artefacto `com.google.ai.edge.litert:litert`) y el fichero int8 de 4,42 GB o el mixto int4 de 2,75 GB, sin enviar datos del usuario a un servidor.
- Procesamiento de documentos largos en el dispositivo: aunque el presupuesto de KV es de 4096 tokens, las 24 capas lineales mantienen estado constante, por lo que el coste de memoria no escala con la longitud; útil para resumir correos, notas o artículos en un móvil.
- Generación de texto offline en entornos sin conectividad: aplicaciones de campo, dispositivos industriales o vehículos donde no hay red disponible y se requiere un modelo de 4B con licencia Apache 2.0.
- Prototipado de funciones de IA generativa en apps móviles: el paquete ofrece varias recetas (int8, int4 mixta, composites GPU para litert-lm 0.19.x y 0.20.0) para ajustar calidad y memoria según el hardware objetivo.
- Razonamiento con modo thinking en local: la plantilla de chat con interruptor de thinking permite activar el canal de razonamiento para tareas de matemáticas o lógica sin depender de la nube.
- Evaluación comparativa de runtimes on-device: el autor documenta mediciones de fidelidad de conversión (desviación de 4e-7 frente al original en un Galaxy S26 con LiteRT 2.2.0) y problemas conocidos por dispositivo, lo que lo convierte en un banco de pruebas útil para ingenieros que comparan LiteRT con otras alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una medición de fidelidad de la conversión: un modelo PyTorch convertido sin modificar con `litert_torch.convert` coincidió con el original con un error de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05). También se menciona un problema de corrección: la respuesta a 36 × 25 repite dos líneas tras la respuesta cuando supera los 400 tokens en el fichero int8 ejecutado en GPU.

## Requisitos de hardware

- VRAM/RAM estimada: entre 2,70 GB (composite mixto int4 para GPU en litert-lm 0.20.0) y 4,42 GB (int8 para CPU) solo para los pesos; hay que añadir el estado recurrente de las capas lineales y la caché KV de las 8 capas de atención (presupuesto de 4096 tokens).
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el destino son GPU móviles integradas en SoC de smartphones (se cita un Galaxy S26 y un Pixel 11 Pro).
- Cabe en GPU de consumo: no disponible; el paquete está orientado a edge, no a tarjetas de escritorio.
- Opciones de despliegue: LiteRT-LM (runtime de Google), con backend CPU o GPU según el fichero; requiere litert-lm ≥ 0.15 (probado en 0.15.0, 0.16.0, 0.18.0, 0.19.x y 0.20.0).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: en un Pixel 11 Pro, la creación del motor GPU con el fichero `Qwen3.5-4B_mixed_int4.litertlm` abortó con la CLI de Android de LiteRT-LM v0.19.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (LiteRT-LM, este paquete) | 4B | 4096 tokens (KV de atención) | `.litertlm` | Apache 2.0 | Hugging Face, 11 descargas |
| Qwen3.5-0.8B (LiteRT-LM, litert-community) | 0,8B | no disponible | `.litertlm` | no disponible en la información | Hugging Face |
| Qwen/Qwen3.5-4B (original) | 4B | no disponible | safetensors (presumiblemente) | no disponible en la información | Hugging Face |

La comparativa con alternativas de otros fabricantes (Gemma, Llama, Phi en formato on-device) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El paquete es solo el decodificador de texto: no incluye visión ni cabezas MTP, por lo que no puede usarse para tareas multimodales.
- Presupuesto de contexto limitado a 4096 tokens en las capas de atención; secuencias más largas no están soportadas por esta conversión.
- Problema de corrección documentado: en GPU, el fichero int8 repite dos líneas tras la respuesta cuando esta supera los 400 tokens (observado con la pregunta 36 × 25).
- Incompatibilidad conocida: el motor GPU con `Qwen3.5-4B_mixed_int4.litertlm` aborta en un Pixel 11 Pro con la CLI de LiteRT-LM v0.19.0; hay que usar los ficheros composite correspondientes a la versión del runtime.
- Dependencia estricta de la versión del runtime: cada fichero está atado a un rango de versiones de litert-lm; usar la combinación incorrecta puede provocar fallos.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos de 4B; no se documentan evaluaciones de fidelidad factual.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B de Alibaba, cuyos términos no se detallan aquí.
- Repositorio con solo 11 descargas y 0 likes: ecosistema de validación muy reducido; tratar como conversión experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoxNotreve/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conversión de referencia Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Medición de fidelidad de conversión en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
