# Xylolabs/gemma-4-E4B-it-CoreML

## Resumen

Gemma-4-E4B-it-CoreML es la conversión a Core ML del modelo de texto google/gemma-4-E4B-it, realizada por Xylolabs para ejecutarse sobre la Apple Neural Engine de los chips Apple Silicon. Se distribuye como paquetes Core ML con pesos cuantizados a 8 bits, con un tamaño de repositorio de 8,4 GB y una ventana combinada de hasta 4.096 tokens para prompt y respuesta. Por su pipeline es text-generation: no incluye, en esta conversión, otros módulos multimodales del modelo original.

El interés de esta variante radica en la eficiencia energética y la velocidad en hardware de consumo de Apple: en un Mac mini con M4 reporta 11,8 tokens/s en generación y 541 tokens/s en lectura de prompt, con 0,50 J por token generado y 0,013 J por token leído, manteniendo esas cifras hasta el límite de 4.096 tokens. La fidelidad frente al modelo original en FP32 se documenta con divergencia KL de 0,0016 en WikiText-2, 0,0015 en coreano de Wikipedia y 0,0011 en conversaciones en inglés y coreano.

La relevancia actual es práctica: permite desplegar localmente un modelo de la familia Gemma 4 en portátiles y sobremesas Mac sin GPU dedicada, con licencia Apache-2.0, y con un flujo de instalación mínimo a través de coremltools y huggingface_hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (conversión Core ML del modelo de texto google/gemma-4-E4B-it orientada a Apple Neural Engine) |
| Parámetros totales | no disponible (la nomenclatura E4B del modelo base sugiere 4B efectivos; no se confirma en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4.096 tokens (prompt y respuesta combinados) |
| Tipos de cuantización | pesos a 8 bits |
| Idiomas soportados | no disponible en los metadatos; los benchmarks propios incluyen inglés y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquetes mlpackage; librería coremltools) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la información disponible, más allá de identificarse como google/gemma-4-E4B-it con relación "quantized" respecto a él. La conversión de Xylolabs se compone de paquetes Core ML optimizados para ejecutarse en la Apple Neural Engine, con pesos a 8 bits y una ventana combinada de 4.096 tokens. El repositorio ocupa 8,4 GB, aunque la instalación requiere aproximadamente 18 GB libres en disco: la mitad corresponde a la copia que macOS prepara para la Neural Engine, con un primer arranque de unos 77 segundos y arranques posteriores de alrededor de 1 segundo.

La model card documenta la fidelidad de la conversión frente al modelo original en FP32 midiendo divergencia KL y coincidencia del token más probable: 0,0016 y 98,3 % en WikiText-2, 0,0015 y 99,4 % en Wikipedia en coreano, y 0,0011 y 98,9 % en conversaciones en inglés y coreano. Existe una tabla equivalente frente al original en BF16 en BENCHMARKS.md del repositorio. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en el material disponible.

## Capacidades

- Generación de texto autoregresiva: la API expuesta (`Model` en `gemma.py`) ofrece `read` y `logits` para construir bucles de muestreo propios.
- Instrucciones: el checkpoint deriva de la variante "-it", orientada a seguir instrucciones, aunque la model card no detalla capacidades específicas.
- Multilingüismo parcial documentado en los benchmarks: inglés y coreano, con buena fidelidad frente al original en ambos casos.
- Procesamiento de prompts de hasta 4.096 tokens combinados con la respuesta.
- Ejecución en la Apple Neural Engine con bajo coste energético (0,50 J por token generado).
- No se documentan en la información disponible: tool calling, soporte de agentes, modo de razonamiento explícito, visión ni audio en esta conversión concreta.

## Casos de uso

- Asistentes de escritorio en Mac: ejecutar un chatbot local con contexto de 4.096 tokens en un Mac mini M4, manteniendo 11,8 tokens/s de generación sin nube y con un consumo de 0,50 J por token.
- Aplicaciones macOS nativas con privacidad por diseño: integrar el paquete Core ML en apps que necesiten generación de texto sin enviar datos a un servidor, aprovechando la Neural Engine.
- Procesado de prompts largos en local: los 541 tokens/s de lectura del prompt permiten clasificar, resumir o extraer información de documentos de hasta 4.096 tokens en menos de 10 segundos en el hardware de referencia.
- Automatización de flujos en equipos de desarrollo: el script `gemma.py` y la API `read`/`logits` permiten integrar el modelo en scripts CLI para tareas como generación de resúmenes de commits o documentación técnica.
- Experimentación académica con modelos cuantizados: las métricas de divergencia KL publicadas (0,0011-0,0016) facilitan reproducir estudios sobre degradación por cuantización en hardware heterogéneo.
- Despliegue en parques de Mac corporativos: el arrastre offline de paquetes Core ML y el arranque en ~1 segundo tras la primera preparación simplifican la distribución de capacidades de texto en red interna.

## Benchmarks y rendimiento

| Texto | Divergencia KL frente al original (FP32) | Mismo token más probable |
|---|---:|---:|
| WikiText-2 | 0,0016 | 98,3 % |
| Wikipedia en coreano | 0,0015 | 99,4 % |
| Conversaciones (inglés y coreano) | 0,0011 | 98,9 % |

Medido en la Neural Engine; valores más bajos de KL son mejores. En un Mac mini con M4:

| Operación | Velocidad | Energía |
|---|---:|---:|
| Generación de respuesta | 11,8 tokens/s | 0,50 J por token |
| Lectura de prompt | 541 tokens/s | 0,013 J por token |

Ambas cifras se mantienen hasta el máximo de 4.096 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Apple Silicon con macOS 15 o posterior; el despliegue documentado usa un Mac mini con M4.
- Espacio en disco: aproximadamente 18 GB libres, de los cuales unos 8,4 GB son el repositorio y la mitad restante corresponde a la copia que prepara macOS para la Neural Engine.
- No se ejecuta en GPUs NVIDIA o AMD ni en CPU no Apple: la librería es Core ML y los paquetes están pensados para la Apple Neural Engine.
- Primer arranque: unos 77 segundos para preparar la copia; arranques posteriores: aproximadamente 1 segundo.
- Despliegue: coremltools, numpy, tokenizers y huggingface_hub; ejemplo de uso con `python gemma.py`.
- Rendimiento en M4: 541 tokens/s de lectura de prompt y 11,8 tokens/s de generación, con el consumo indicado en la sección de benchmarks. No hay datos para otros chips Apple (M1, M2, M3, Pro/Max/Ultra).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Plataforma | Licencia | Rendimiento en Neural Engine |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-CoreML | no disponible (base E4B) | 4.096 tokens | Apple Silicon / Neural Engine | Apache-2.0 | 11,8 tokens/s en M4; KL 0,0011-0,0016 frente al original |
| google/gemma-4-E4B-it (original) | no disponible (E4B) | no disponible | GPU/CPU (BF16/FP32) | Apache-2.0 | no disponible |
| Otras conversiones Core ML de modelos de ~4B | no disponible | no disponible | Apple Silicon | variable | no disponible |

No se dispone de información sobre otros modelos comparables en Core ML con la que contrastar datos concretos.

## Limitaciones y advertencias

- Solo se ejecuta en Apple Silicon con macOS 15 o posterior: no es portable a CUDA, ROCm ni CPU convencional.
- Ventana limitada a 4.096 tokens combinando prompt y respuesta, lo que restringe casos de conversación multi-turno larga o documentos extensos.
- Solo incluye el modelo de texto de gemma-4-E4B-it: cualquier capacidad multimodal del original queda fuera de esta conversión.
- Idiomas oficiales no declarados en los metadatos; las métricas publicadas cubren inglés y coreano, y no hay evidencia sobre otros idiomas.
- La cuantización a 8 bits y el formato Core ML introducen una pequeña deriva respecto al original (KL de hasta 0,0016 y coincidencia no total del token más probable), relevante en tareas sensibles a la precisión exacta.
- Ocupa 18 GB en disco contando la copia de macOS, y el primer arranque tarda alrededor de 77 segundos.
- Como modelo generativo, mantiene el riesgo habitual de alucinación; no hay en la información disponible estudios de mitigación específicos para esta conversión.
- No se documentan en la información disponible políticas de seguridad, sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-CoreML
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-coreml/
- Repositorio con utilidades y assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de fidelidad (BENCHMARKS.md) y licencia (LICENSE, NOTICE): disponibles en el propio repositorio de Hugging Face.
