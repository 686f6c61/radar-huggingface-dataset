# riteshdevbackup/gemma-4-e4b-review-3e08

## Resumen

`riteshdevbackup/gemma-4-e4b-review-3e08` es un checkpoint experimental derivado de Google Gemma 4 E4B IT, publicado por el usuario `riteshdevbackup` en Hugging Face. No es una release oficial de Google: se trata de una modificación independiente de los pesos del modelo base mediante una proyección de subespacio de dos modos aplicada a 56 matrices de salida de atención y MLP en las capas de texto 8 a 35.

El propio autor documenta que el candidato falló sus controles de calidad y fue revertido, y que los archivos se conservan únicamente con fines de reproducibilidad. La divergencia media KL respecto al modelo base fue de 0,789 con el modo de razonamiento desactivado y de 0,708 con él activado, ambos por encima del techo de 0,25 fijado en el experimento. El repositorio ocupa 23,9 GB e incluye cuatro shards `model-*.safetensors` con su índice, archivos de configuración y tokenizador, además de una conversión GGUF cuantizada a Q8_0 solo para texto.

Su relevancia es metodológica más que práctica: sirve como caso documentado de edición de pesos, exportación a safetensors y GGUF, y de cómo un cambio en matrices de salida puede alterar de forma sustancial la distribución de salidas aunque las comprobaciones de norma pasen. No está pensado para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E4B IT; edición de 56 matrices de salida de atención y MLP en capas de texto 8–35 |
| Parámetros totales | no disponible (el recuento de parámetros del Hub está sin verificar y no debe inferirse del tamaño de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 (solo texto, sin proyector multimodal); safetensors en precisión original del checkpoint |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards + índice) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y conserva su arquitectura multimodal de tipo transformer con torre de texto y capacidad de entrada imagen-texto. La modificación consiste en una proyección de subespacio de dos modos aplicada a 56 matrices de salida de atención y MLP en las capas de texto 8 a 35, es decir, en el tramo medio-alto de la profundidad de la torre de texto. Se reexportaron también la configuración y el tokenizador junto con el checkpoint.

No se documenta ningún entrenamiento adicional: no hay datos de tokens de entrenamiento, composición de dataset ni fases de RLHF o DPO. La conversión GGUF se realizó con llama.cpp en la revisión `7ccfbb8c0393097afe9a23c853d21d49446c2fc7` y contiene únicamente los pesos de texto, sin proyector multimodal separado. El autor advierte que la cuantización puede alterar las respuestas y que el GGUF no ha sido evaluado conductualmente. Las pruebas realizadas se limitan a cuatro sondas benignas emparejadas frente al modelo base, con divergencia KL media de 0,789 sin razonamiento y 0,708 con razonamiento, ambas por encima del límite de 0,25 del experimento; las comprobaciones de norma pasaron, pero las distribuciones de salida cambiaron de forma sustancial.

## Capacidades

- Generación de texto y conversación, heredadas del modelo base Gemma 4 E4B IT.
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`), aunque el GGUF incluido no incorpora proyector multimodal.
- Modo de razonamiento con etiquetas think, presente en el modelo base y evaluado en las sondas del autor (con y sin razonamiento activado).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Capacidades especiales adicionales (visión, audio, decodificación especulativa): no disponible.

## Casos de uso

- Reproducibilidad de experimentos de edición de pesos: el checkpoint permite replicar el estado previo al rollback y comparar la divergencia KL frente al modelo base con las mismas sondas benignas.
- Estudio de métodos de proyección de subespacio: sirve para analizar cómo la edición de matrices de salida en capas 8–35 afecta a la distribución de salidas sin modificar las normas de los pesos.
- Validación de pipelines de conversión a GGUF: el archivo Q8_0 generado con una revisión concreta de llama.cpp permite comprobar la fidelidad de la conversión y el efecto de la cuantización en las respuestas.
- Investigación sobre degradación de mecanismos de rechazo: el autor advierte de que el comportamiento de rechazo puede estar deteriorado, lo que convierte al checkpoint en material para estudiar ese fenómeno en entornos controlados y aislados.
- Benchmarking de herramientas de evaluación de divergencia: las cuatro sondas emparejadas y las métricas KL documentadas pueden usarse como caso de prueba para calibrar umbrales de aceptación en pipelines de QA de modelos.
- Docencia y formación en ingeniería de modelos: como ejemplo real de un candidato fallido con trazabilidad completa de la modificación, la configuración exportada y la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las métricas de divergencia del propio experimento:

| Métrica | Valor | Umbral del experimento |
|---|---|---|
| KL media frente al modelo base (razonamiento desactivado) | 0,789 | 0,25 |
| KL media frente al modelo base (razonamiento activado) | 0,708 | 0,25 |
| Comprobaciones de norma de pesos | superadas | — |
| Evaluación conductual del GGUF | no realizada | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 23,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real de los pesos, que no se documenta.
- Opciones de despliegue: `transformers` (librería declarada), llama.cpp para el archivo GGUF Q8_0 (solo texto, sin proyector multimodal) y endpoints compatibles según el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `google/gemma-4-E4B-it` | Modelo base oficial | no disponible | no disponible | no disponible en la información proporcionada | Release oficial de Google |
| `riteshdevbackup/gemma-4-e4b-review-3e08` | Modificación independiente del anterior | no disponible (recuento sin verificar) | no disponible | Apache 2.0 | Candidato fallido, revertido, solo para reproducibilidad |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El candidato falló los controles de calidad del experimento: la divergencia KL media (0,789 sin razonamiento, 0,708 con razonamiento) superó el techo de 0,25 en ambos modos.
- Las comprobaciones de norma pasaron, pero las distribuciones de salida cambiaron de forma sustancial; esto no demuestra capacidad general ni seguridad.
- El comportamiento de rechazo puede estar deteriorado, según el propio autor.
- No debe usarse en producción, en trabajos sensibles a la seguridad ni en ejecución desatendida de contenido generado.
- El GGUF Q8_0 no ha sido evaluado conductualmente y la cuantización puede alterar las respuestas.
- El GGUF no incluye proyector multimodal, por lo que las capacidades imagen-texto no están disponibles en ese formato.
- No es una release oficial de Google; es una modificación independiente y no cuenta con el respaldo del desarrollador del modelo base.
- Idiomas soportados no documentados; el campo de idiomas del repositorio está vacío.
- Licencia Apache 2.0 declarada en el repositorio, con archivo LICENSE incluido; no se documentan restricciones adicionales de uso comercial en la información disponible.
- No se incluyen datasets de prompts, transcripciones de evaluación ni credenciales de usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/riteshdevbackup/gemma-4-e4b-review-3e08
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Revisión de llama.cpp usada para la conversión GGUF: `7ccfbb8c0393097afe9a23c853d21d49446c2fc7` (repositorio de llama.cpp, sin URL directa en la información proporcionada)
- Licencia Apache 2.0: archivo LICENSE incluido en el repositorio
