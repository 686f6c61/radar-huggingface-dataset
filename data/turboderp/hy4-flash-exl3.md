# turboderp/Hy4-flash-exl3

## Resumen

Hy4-flash-exl3 es una colección de cuantizaciones EXL3 del modelo Hy4-flash de Tencent, publicadas por turboderp (el desarrollador de ExLlamaV2/V3). No se trata de un modelo entrenado desde cero, sino de una redistribución en formato EXL3 que reduce el peso original para hacerlo desplegable en GPUs consumer y en configuraciones de memoria limitada. El modelo base, Hy4-flash, es un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto.

El repositorio ofrece cinco niveles de cuantización SC (single-column, presumiblemente) con ratios de 2,00, 2,50, 3,00, 3,50 y 4,00 bits por peso (bpw), lo que permite elegir el compromiso entre calidad y huella de memoria. El tamaño total del repositorio es de 384,4 GB, lo que refleja el peso agregado de todas las variantes incluidas, no el tamaño de una sola. La licencia es la tencent-hy-license, heredada del modelo base, y debe revisarse antes de cualquier uso comercial.

La relevancia de esta ficha radica en que permite evaluar rápidamente si el modelo es desplegable en el hardware disponible, ya que la cuantización EXL3 requiere ExLlamaV3 v1.6.8 o la rama `dev`, y el soporte de Hy4 en llama.cpp no estaba integrado en el momento de la publicación (diciembre de 2026). No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 SC en 2,00, 2,50, 3,00, 3,50 y 4,00 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.6.8 o rama `dev`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Hy4-flash en los datos proporcionados. Se sabe que el pipeline es image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje, pero no se detalla si se trata de un transformer denso, un MoE o una arquitectura híbrida. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación no está en el entrenamiento, sino en la cuantización: el formato EXL3 de ExLlamaV3 permite comprimir los pesos a ratios muy bajos (desde 2,00 bpw) manteniendo, según las gráficas incluidas en la model card, una perplejidad y una divergencia KL razonables frente al modelo sin cuantizar. La model card incluye gráficas de `qb_kld` y `qb_ppl` que comparan la calidad de cada nivel de cuantización, aunque no se aportan los valores numéricos en el texto.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline image-text-to-text.
- Procesamiento de imágenes junto con instrucciones en lenguaje natural (capacidad inferida del pipeline, no detallada en la model card).
- Generación de texto general y conversación multi-turno (capacidad esperada de un modelo de lenguaje, no confirmada explícitamente en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Modo thinking, visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en GPUs consumer: la cuantización a 2,00-4,00 bpw permite cargar el modelo en tarjetas con VRAM limitada, algo inviable con los pesos originales. Se usaría con ExLlamaV3 para inferencia local de un modelo multimodal.
- Evaluación comparativa de cuantizaciones: las gráficas de perplejidad y KL permiten a un investigador elegir el nivel de bpw que mejor equilibra calidad y memoria para su caso concreto.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, podría emplearse para extraer información de capturas, formularios o figuras, siempre que se valide la calidad del modelo base.
- Prototipado de asistentes multimodales: útil para experimentar con entrada de imagen y texto en entornos de desarrollo antes de pasar a producción con el modelo completo.
- Investigación sobre compresión de modelos: el repositorio sirve como referencia para estudiar el impacto de la cuantización EXL3 en un modelo multimodal de gran tamaño.
- Pruebas de integración con ExLlamaV3: permite validar pipelines de inferencia y comparar el rendimiento de EXL3 frente a GGUF (la model card menciona una comparación con AtomicChat/Hy4-flash-GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente gráficas de perplejidad (`qb_ppl`) y divergencia KL (`qb_kld`) por nivel de cuantización, sin valores numéricos en el texto. El autor advierte que la comparación con GGUF debe tomarse con cautela porque el soporte de Hy4 en llama.cpp no estaba integrado en el momento de la publicación (requería el PR #32517).

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta, ya que no se conoce el número de parámetros. El repositorio completo ocupa 384,4 GB, pero cada variante individual es menor; a 2,00 bpw la huella sería aproximadamente la mitad que a 4,00 bpw para el mismo número de parámetros.
- GPU recomendadas: no disponibles. Dependen del tamaño real del modelo base.
- ¿Cabe en GPU consumer?: probablemente en configuraciones de 24 GB o más para los niveles bajos de bpw, pero no se puede confirmar sin conocer los parámetros totales.
- Opciones de despliegue: ExLlamaV3 v1.6.8 o rama `dev` (obligatorio para EXL3). Para GGUF se menciona llama.cpp con el PR #32517, aunque el soporte no está mainlined.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| turboderp/Hy4-flash-exl3 | EXL3 | 2,00-4,00 bpw | tencent-hy-license | Hugging Face |
| AtomicChat/Hy4-flash-GGUF | GGUF | no disponible | tencent-hy-license | Hugging Face |
| tencent/Hy4-flash (base) | safetensors (presumiblemente) | sin cuantizar | tencent-hy-license | Hugging Face |

No se dispone de datos de rendimiento para comparar objetivamente estas variantes. La comparación se limita al formato, la licencia y la disponibilidad.

## Limitaciones y advertencias

- La licencia tencent-hy-license es de tipo "other" y debe revisarse antes de cualquier uso comercial; no se detallan sus restricciones en la información proporcionada.
- El soporte de Hy4 en llama.cpp no estaba integrado en el momento de la publicación, por lo que la implementación GGUF puede estar incompleta y los resultados comparativos deben tomarse con cautela.
- Requiere ExLlamaV3 v1.6.8 o la rama `dev`; versiones anteriores no cargarán los pesos EXL3.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto del modelo base.
- Al ser una cuantización, existe una pérdida de calidad respecto al modelo original; el nivel de degradación depende del bpw elegido y debe validarse en la tarea concreta.
- No se han publicado benchmarks que permitan verificar el rendimiento real en tareas downstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/Hy4-flash-exl3
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante GGUF comparada: https://huggingface.co/AtomicChat/Hy4-flash-GGUF
- Rama de cuantización 2,00 bpw: https://huggingface.co/turboderp/Hy4-flash-exl3/tree/sc_2.00bpw
- Rama de cuantización 4,00 bpw: https://huggingface.co/turboderp/Hy4-flash-exl3/tree/sc_4.00bpw
