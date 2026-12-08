# wew571/Qwen3.5-4B-Eagle3-MangaLens

## Resumen

Qwen3.5-4B-Eagle3-MangaLens es un modelo borrador (draft model) para decodificación especulativa basado en la técnica EAGLE-3, diseñado para acelerar la inferencia del modelo objetivo Qwen/Qwen3.5-4B. Lo desarrolla el usuario wew571 y está especializado en un dominio concreto: la traducción de japonés e inglés a vietnamita en el contexto de MangaLens, una herramienta de traducción de manga. No es un modelo generativo autónomo, sino un componente auxiliar que predice tokens candidatos que el modelo objetivo verifica después.

El modelo no replica la arquitectura completa del modelo base: con 189 millones de parámetros totales frente a los aproximadamente 4.000 millones del objetivo, actúa como una cabeza predictiva ligera que consume estados ocultos del modelo grande (concretamente los de las capas 1, 15 y 28) y propone secuencias de tokens que el verificador acepta o rechaza en paralelo. La innovación de EAGLE-3 respecto a versiones anteriores es el entrenamiento multi-capa con "test-time training" (ttt_length de 4) y el uso de estados ocultos de varias capas intermedias, lo que mejora la tasa de aceptación.

La relevancia práctica es doble: por un lado, permite reducir la latencia de generación de Qwen3.5-4B en el pipeline de MangaLens sin cambiar el modelo de referencia; por otro, el repo incluye pesos en safetensors y GGUF, lo que facilita su despliegue tanto en stacks de servidor como en entornos de inferencia locales. Está publicado bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft model (decodificación especulativa) sobre Qwen3.5-4B |
| Parámetros totales | 189.035.008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | safetensors (precisión original) y GGUF |
| Idiomas soportados | japonés e inglés como origen; vietnamita como destino (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue el esquema EAGLE-3: un borrador ligero que se entrena para predecir el siguiente token a partir de los estados ocultos del modelo objetivo, en lugar de hacerlo solo a partir de los tokens emitidos. La model card especifica que consume los estados ocultos de las capas `[1, 15, 28]` de Qwen3.5-4B, con un vocabulario de borrador reducido (`draft_vocab_size`) de 32.768 entradas y un `ttt_length` de 4, parámetro asociado al entrenamiento en tiempo de test que caracteriza a EAGLE-3. El mejor checkpoint corresponde a la época 5 de 5.

El entrenamiento está especializado en el dominio de MangaLens, es decir, traducción de japonés e inglés a vietnamita. La model card reporta una precisión top-1 de validación de 70,03 % en el primer paso de predicción (t0), que decae a 67,98 % (t1), 66,11 % (t2) y 64,69 % (t3) en los pasos sucesivos. Con `n_max=3`, la estimación de tokens aceptados por paso es de 2,491, un dato clave para calcular la aceleración efectiva. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la indicación de dominio JA/EN → VI.

## Capacidades

- Predicción especulativa de tokens para acelerar la generación de Qwen3.5-4B mediante verificación paralela.
- Especialización en traducción japonés → vietnamita e inglés → vietnamita en el dominio del manga.
- Integración con el pipeline de MangaLens para traducción asistida de diálogos y texto en imágenes.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama (tag `llama`).
- Soporte de pesos en GGUF para despliegue en motores de inferencia locales.
- No es un modelo conversacional autónomo: no genera respuestas por sí mismo, requiere el modelo objetivo.
- Capacidad multilingüe limitada a los pares JA/EN → VI declarados; no hay evidencia de otras lenguas.

## Casos de uso

- Aceleración de traducción de manga en MangaLens: el borrador predice tokens de la traducción al vietnamita y el modelo objetivo los verifica, reduciendo la latencia por página procesada gracias a los 2,491 tokens aceptados por paso estimados.
- Servicio de traducción JA/EN → VI de bajo coste: al combinar el borrador con Qwen3.5-4B se reduce el número de pasos de decodificación, lo que abarata el coste por token generado en un servicio de traducción por lotes.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` permite integrarlo en infraestructuras de inferencia que ya sirvan Qwen3.5-4B, añadiendo el borrador como componente auxiliar.
- Inferencia local con GGUF: los pesos en formato GGUF permiten usar el borrador en entornos con llama.cpp u Ollama junto al modelo objetivo cuantizado, útil para prototipos de traducción en máquinas sin GPU de datacenter.
- Investigación en decodificación especulativa: sirve como caso de estudio de EAGLE-3 con estados ocultos multi-capa (`[1, 15, 28]`) y `ttt_length=4` para experimentos de tasa de aceptación en dominios especializados.
- Evaluación de pipelines de traducción de cómics: permite medir el impacto de la aceleración especulativa en la calidad final de la traducción al vietnamita sin modificar el modelo de referencia.
- Fine-tuning de borradores por dominio: el esquema es replicable para otros pares de idiomas o dominios siguiendo la misma receta de estados ocultos y vocabulario de borrador reducido.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión top-1 validación t0 (JA/EN → VI) | 70,03 % |
| Precisión top-1 validación t1 | 67,98 % |
| Precisión top-1 validación t2 | 66,11 % |
| Precisión top-1 validación t3 | 64,69 % |
| Tokens aceptados por paso estimados (n_max=3) | 2,491 |
| Mejor época | 5/5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo borrador y no de un modelo generativo evaluable con esas pruebas.

## Requisitos de hardware

- VRAM estimada para el borrador: con 189 millones de parámetros, en FP16 ocupa aproximadamente 0,4 GB; en cuantización de 8 bits, unos 0,2 GB. El coste real lo domina el modelo objetivo Qwen3.5-4B.
- GPU recomendadas: cualquier GPU que pueda servir Qwen3.5-4B, como A100, H100, L40S o RTX 4090; el borrador añade una sobrecarga mínima.
- Cabe en GPU de consumo: sí, el borrador por sí solo cabe en cualquier GPU con más de 1 GB de VRAM; el conjunto con el objetivo requiere al menos 8-10 GB en cuantización de 4 bits.
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF; vLLM y TGI si el stack soporta decodificación especulativa con EAGLE-3; endpoints compatibles según el tag del repo.
- Latencia y throughput: no disponibles de forma absoluta; la model card solo reporta la tasa de aceptación (2,491 tokens por paso con n_max=3), que implica una aceleración potencial de hasta 2,5x en el número de tokens generados por paso de verificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Eagle3-MangaLens | 189 M (borrador) | no disponible | Draft EAGLE-3 para Qwen3.5-4B, JA/EN → VI | Apache 2.0 | Hugging Face |
| EAGLE-3 draft genérico para Qwen | no disponible | no disponible | Draft EAGLE-3 sin especialización de dominio | según repo | Hugging Face |
| Medusa heads para modelos Qwen | no disponible | no disponible | Cabezas de decodificación especulativa alternativas | según repo | Hugging Face |
| Qwen3.5-4B (objetivo) | ~4.000 M | no disponible | Modelo generativo completo | según Qwen | Hugging Face |

La comparación directa con otros borradores EAGLE-3 para la familia Qwen no está disponible en la información proporcionada. La ventaja diferencial de este modelo es su especialización en el dominio MangaLens y su tasa de aceptación medida, mientras que los borradores genéricos no reportan métricas específicas para JA/EN → VI.

## Limitaciones y advertencias

- No es un modelo autónomo: sin Qwen3.5-4B no produce salidas útiles; su calidad depende enteramente del modelo objetivo.
- Especialización estrecha: entrenado para JA/EN → VI en dominio manga; su rendimiento fuera de ese par de idiomas o dominio no está validado.
- Precisión top-1 decreciente por paso: cae del 70,03 % al 64,69 % entre t0 y t3, lo que limita la ganancia en secuencias largas.
- Riesgo de alucinación heredado: cualquier error del borrador que el verificador acepte se propaga a la traducción final, aunque la verificación del objetivo mitiga este riesgo.
- Sesgos: no se documentan sesgos específicos; al entrenarse sobre un corpus de manga, puede reproducir sesgos de género, culturales o de representación presentes en ese material.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Contexto máximo no documentado: se desconoce la longitud de contexto soportada por el borrador.
- Repo con muy pocas descargas (2) y sin likes: no hay evidencia de validación por la comunidad ni de mantenimiento a largo plazo.
- Fecha de creación futura (2026-12-06) en los metadatos: conviene verificar la integridad y procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wew571/Qwen3.5-4B-Eagle3-MangaLens
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
