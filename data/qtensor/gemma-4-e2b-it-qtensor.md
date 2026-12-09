# Qtensor/gemma-4-e2b-it-qtensor

## Resumen

Qtensor/gemma-4-e2b-it-qtensor es una versión comprimida del modelo Gemma 4 E2B IT de Google, publicada por el usuario Qtensor en Hugging Face. Se trata de un checkpoint de generación de texto derivado del modelo base `google/gemma-4-E2B-it` mediante una técnica de compresión denominada ASVD (Activation-aware Singular Value Decomposition), orientada a reducir el coste computacional y de memoria para despliegue en entornos edge. El resultado se distribuye en formato de 8 bits y se etiqueta como `qtensor_gemma4`, una arquitectura personalizada que requiere `trust_remote_code` en transformers.

El modelo hereda la arquitectura y el ajuste conversacional (IT) del Gemma 4 E2B original, pero incorpora pesos comprimidos que buscan mantener el comportamiento del modelo de referencia con una huella menor. La ficha pública no aporta detalles sobre el número exacto de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento, por lo que buena parte de las especificaciones deben considerarse no disponibles.

Su relevancia radica en el interés creciente por ejecutar modelos de razonamiento y conversación en hardware limitado (dispositivos edge, GPUs de consumo), donde las técnicas de compresión post-entrenamiento como ASVD permiten reducir VRAM a costa de una posible degradación de calidad que aún no ha sido cuantificada públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), pesos comprimidos mediante ASVD; tipo `qtensor_gemma4` con código personalizado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (etiqueta `8-bit`); no se detallan otros formatos |
| Idiomas soportados | ingles (etiqueta `en`); no se confirman otros idiomas |
| Licencia | no disponible (etiqueta `license:other`, sin texto de licencia publicado) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 en su variante E2B con ajuste por instrucciones. Sobre ese checkpoint, Qtensor aplica ASVD (Activation-aware Singular Value Decomposition), una técnica de compresión post-entrenamiento que descompone matrices de pesos ponderando su importancia según las activaciones observadas, de modo que se preservan las direcciones más relevantes para el comportamiento del modelo. El resultado se serializa en 8 bits y se empaqueta con código de arquitectura propio (`qtensor_gemma4`), lo que obliga a cargarlo con `trust_remote_code=True`.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales sobre el modelo comprimido. Tampoco se documenta el ratio de compresión aplicado ni la pérdida de calidad asociada.

## Capacidades

- Generación de texto conversacional, heredada del ajuste IT del Gemma 4 E2B.
- Razonamiento de múltiples pasos (etiqueta `reasoning` en el repositorio).
- Compresión orientada a edge AI, pensada para despliegue con recursos limitados.
- Capacidades multilingües: solo se declara inglés; el resto no está confirmado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo, al estar comprimido en 8 bits, puede desplegarse en equipos con VRAM reducida para mantener diálogos multi-turno sin depender de la nube, siempre que se valide la degradación introducida por ASVD.
- Prototipado de razonamiento en edge: útil para experimentar con cadenas de razonamiento en hardware de consumo, evaluando si la compresión preserva la calidad del modelo base.
- Generación de texto en aplicaciones embebidas: integrable en aplicaciones de escritorio o móviles mediante transformers con código personalizado, para tareas de redacción y resumen en inglés.
- Investigación sobre compresión de modelos: sirve como referencia para estudiar el impacto de ASVD frente al checkpoint original de Google en tareas de razonamiento y conversación.
- Evaluación comparativa de cuantizaciones: permite contrastar el rendimiento de una compresión ASVD en 8 bits frente a cuantizaciones estándar (GPTQ, AWQ, GGUF) del mismo modelo base.
- Filtrado y clasificación de texto en local: para pipelines de moderación o etiquetado en inglés que requieran baja latencia y no puedan enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al desconocerse el número de parámetros; al tratarse de pesos en 8 bits, la VRAM sería aproximadamente la mitad que la del checkpoint original en fp16 del mismo tamaño.
- GPU recomendadas: no disponibles; por la orientación edge, se espera que quepa en GPUs de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: probable por la compresión en 8 bits, sin datos verificados.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qtensor/gemma-4-e2b-it-qtensor | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| google/gemma-4-E2B-it | no disponible | no disponible | Gemma (uso sujeto a términos de Google) | Hugging Face |
| Otras compresiones ASVD de Gemma 4 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La compresión ASVD puede degradar la calidad respecto al modelo base; no se ha publicado ninguna evaluación que lo cuantifique.
- Licencia marcada como `other` sin texto publicado: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Solo se declara soporte de inglés; el comportamiento en castellano u otros idiomas no está verificado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; conviene auditar el código antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos, sin mitigaciones documentadas.
- Repositorio sin descargas ni likes y sin model card detallada: fiabilidad y mantenimiento no verificados.
- Posibles sesgos heredados del modelo base de Google, no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
