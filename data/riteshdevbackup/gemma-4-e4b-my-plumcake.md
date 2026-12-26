# riteshdevbackup/gemma-4-e4b-my-plumcake

## Resumen
My Plumcake es una modificación experimental del checkpoint Gemma 4 E4B IT de Google, publicada por el usuario riteshdevbackup el 25 de diciembre de 2026. El modelo base es multimodal (image-text-to-text) y el autor redistribuye una versión BF16 modificada junto con una conversión GGUF Q8_0 para uso local en LM Studio o llama.cpp.

La modificación consiste en la alteración de 44 matrices de pesos del decodificador de texto del modelo original. Según la propia model card, estos cambios pueden hacer que el modelo responda a peticiones inseguras que el original rechazaría, por lo que la ficha debe tratarse como material de investigación y no como un modelo listo para producción.

Su relevancia es limitada: se trata de un experimento aislado sin descargas ni valoraciones, sin benchmarks propios y con advertencias explícitas sobre calidad, seguridad y fiabilidad. Se describe aquí por completitud del catálogo de modelos open source, no como alternativa recomendable al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 E4B IT; detalle interno no disponible |
| Parametros totales | no disponible (el recuento del Hub figura como no verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal) y Q8_0 GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuatro shards con índice) y GGUF (Q8_0) |

Datos adicionales del repositorio: tamaño de 23,9 GB, pipeline `image-text-to-text`, biblioteca `transformers`, model card con SHA256SUMS para verificación de integridad.

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-E4B-it` y aplica una modificación puntual sobre 44 matrices de pesos del decodificador de texto. El índice, la configuración y el tokenizador fueron exportados junto con el checkpoint BF16. La conversión a Q8_0 se realizó con llama.cpp (commit 7ccfbb8c).

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otro ajuste. Tampoco se describe el método concreto con el que se alteraron las 44 matrices ni el objetivo declarado de dicha alteración. La model card indica explícitamente que las comprobaciones realizadas no establecen calidad general en tareas, precisión factual ni seguridad.

## Capacidades
- Generación de texto conversacional, heredada del modelo base.
- Capacidad multimodal de entrada imagen-texto según el pipeline declarado en el Hub; la versión GGUF Q8_0 no incluye proyector multimodal y es solo de texto.
- Soporte de tool calling y agentes: no documentado en la información disponible.
- Multilingüismo: no documentado (idiomas no disponibles).
- Modo de razonamiento o pensamiento: no documentado.
- Compatibilidad con endpoints del Hub (etiqueta `endpoints_compatible`).

## Casos de uso
- Investigación sobre edición de pesos: el modelo permite estudiar el efecto de modificar un subconjunto reducido de matrices (44 en el decodificador de texto) y comparar el comportamiento frente al checkpoint original.
- Análisis de seguridad y alineamiento: por su propia advertencia de que puede responder a peticiones que el original rechaza, sirve como caso de estudio en evaluaciones de robustez de salvaguardas, siempre en entornos aislados.
- Pruebas de cuantización: la disponibilidad de BF16 y Q8_0 permite medir la degradación introducida por la cuantización de 8 bits frente al original.
- Evaluación de experiencia de usuario en LM Studio: el Q8_0 se carga directamente para pruebas locales cualitativas de conversación en texto, sin herramientas desatendidas.
- Validación de integridad de artefactos: el repositorio incluye SHA256SUMS, útil como ejercicio de verificación de cadenas de suministro en modelos publicados por terceros.
- Docencia sobre riesgos de checkpoints comunitarios: ilustra por qué no deben desplegarse modificaciones sin benchmarks ni revisión antes de integrarlas en productos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card señala que la conversión Q8_0 no tiene benchmark de comportamiento independiente.

## Requisitos de hardware
- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 23,9 GB (cola HTTP del Hub sin verificar), lo que sugiere un checkpoint BF16 de varios miles de millones de parámetros, pero la cifra exacta de parámetros no está confirmada y no debe inferirse.
- GPU recomendadas: no disponible. Para el Q8_0, cualquier GPU con memoria suficiente para un modelo GGUF de 8 bits de este tamaño; no hay datos oficiales.
- GPU de consumo: no confirmado; dependerá del tamaño real de pesos del checkpoint.
- Despliegue: llama.cpp y LM Studio para el GGUF Q8_0; `transformers` para los shards Safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| riteshdevbackup/gemma-4-e4b-my-plumcake | no disponible | no disponible | Apache 2.0 | Modificación experimental de 44 matrices, sin benchmarks |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible en esta ficha | Modelo base oficial, con proyector multimodal |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias
- Seguridad: el propio autor advierte de que el modelo puede responder a peticiones inseguras que el original rechazaría. No debe usarse con herramientas desatendidas ni en decisiones críticas.
- Calidad: no existen benchmarks que acrediten calidad en tareas, precisión factual ni seguridad; la modificación de pesos podría degradar el rendimiento del modelo base de forma no medida.
- Cuantización: el Q8_0 puede alterar las salidas respecto al BF16.
- Multimodalidad: el GGUF no incluye proyector multimodal; solo el checkpoint Safetensors conserva la configuración completa.
- Idiomas y contexto: no documentados, por lo que no pueden asumirse capacidades multilingües ni ventanas largas.
- Licencia: Apache 2.0 en este repositorio; conviene verificar los términos del modelo base de Google antes de cualquier uso comercial.
- Madurez: 0 descargas y 0 valoraciones; el repo se publicó y actualizó en menos de diez minutos, lo que indica ausencia de validación comunitaria.
- No es un modelo oficial de Google y Google no lo respalda.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/riteshdevbackup/gemma-4-e4b-my-plumcake
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- llama.cpp (conversión Q8_0): https://github.com/ggml-org/llama.cpp/tree/7ccfbb8c0393097afe9a23c853d21d49446c2fc7
- Licencia Apache 2.0: https://huggingface.co/riteshdevbackup/gemma-4-e4b-my-plumcake/blob/main/LICENSE
- Sumas de verificación SHA256: https://huggingface.co/riteshdevbackup/gemma-4-e4b-my-plumcake/blob/main/SHA256SUMS
