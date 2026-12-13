# suryavirkapur/sk-decision-0

## Resumen

sk-decision-0 es un modelo de decisión desarrollado por el usuario suryavirkapur y publicado en Hugging Face. No es un modelo generativo de texto al uso: recibe un estado (texto y, opcionalmente, imágenes) junto con un conjunto de preguntas tipadas y devuelve probabilidades para cada una. Admite tres tipos de pregunta: elección entre hasta 255 etiquetas, sí/no (con la probabilidad de verdadero) y puntuación sobre una escala ordenada de hasta 10 niveles.

El modelo se presenta como un "system-one decision model", es decir, un modelo orientado a producir decisiones rápidas y estructuradas en lugar de razonamiento extendido. Está pensado para árabe e inglés y se distribuye con un codificador de visión, por lo que su pipeline declarado es image-text-to-text. El repositorio ocupa 47,3 GB e incluye pesos en bf16 y una variante cuantizada NF4.

Su relevancia actual radica en el enfoque de salida probabilística estructurada, útil para enrutado, clasificación y triaje en producción, donde se necesita una distribución de probabilidad sobre opciones predefinidas en lugar de texto libre. La información pública disponible es escasa: no se detalla la arquitectura interna ni el proceso de entrenamiento, y no consta licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión con codificador de visión; detalles internos no publicados) |
| Parametros totales | no disponible (pesos bf16 de 18,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 16.384 tokens de estado más pregunta (límite `EL_MAX_TOKENS`, configurable); las peticiones que lo superan se rechazan, no se truncan |
| Tipos de cuantizacion | bf16 y NF4 (4 bits en el modelo de lenguaje, bf16 en el codificador de visión) |
| Idiomas soportados | árabe (ar) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. La model card únicamente indica que se trata de un modelo de decisión con entrada de imagen, que incluye un codificador de visión y que el componente de lenguaje puede cuantizarse a NF4 manteniendo el codificador de visión en bf16. No se especifica si el backbone es un transformer denso, un modelo multimodal o una combinación con cabezas de clasificación específicas para cada tipo de pregunta.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. La única referencia a evaluación interna es una precisión del 91,5% en bf16 y del 90,5% en NF4 sobre 200 ítems de decisión textual reservados, con una coincidencia del 97% entre ambas variantes. La model card advierte que las probabilidades son salidas crudas del modelo, sin calibración.

## Capacidades

- Decisión de elección única entre hasta 255 etiquetas, con distribución de probabilidad y nivel de confianza por respuesta.
- Preguntas de sí/no con probabilidad de verdadero (`noul`).
- Puntuación sobre escalas ordenadas de hasta 10 niveles, con leyenda asociada a cada nivel.
- Entrada multimodal: texto más imágenes referenciadas en el estado mediante marcadores `<image:N>`, enviadas como URL https o como base64.
- Entrada de vídeo mediante fotogramas preextraídos (`frames` con `fps`), aunque la model card indica que no está probada.
- Capacidad multilingüe limitada a árabe e inglés.
- Respuesta estructurada con múltiples preguntas evaluadas en una sola petición y contabilidad de tokens de entrada y salida.
- Servidor HTTP incluido con endpoints `/v1/systemone`, `/v1/models`, `/health` y una página de prueba en `/`.
- Compatibilidad declarada con clientes TypeSafe System One.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica un mensaje entrante en categorías como facturación, corte de suministro u otros mediante preguntas de tipo `choice`, devolviendo la probabilidad de cada categoría para aplicar umbrales o escalado automático. El ejemplo de la model card ilustra exactamente este escenario en árabe.
- Triaje de urgencia: una pregunta `noul` sobre si el caso es urgente, combinada con una escala `score` de severidad, permite priorizar colas de atención con probabilidades en lugar de etiquetas rígidas.
- Clasificación de documentos o capturas de pantalla: con entrada de imagen, se puede preguntar por el estado de un pago o el contenido de una pantalla, útil en verificación de comprobantes y flujos de atención con adjuntos.
- Moderación o etiquetado de contenido con criterios definidos por el usuario: las etiquetas y criterios se declaran en la propia petición, lo que permite reutilizar el modelo para taxonomías distintas sin reentrenar.
- Extracción de decisiones en pipelines de datos: al devolver distribuciones de probabilidad, los resultados pueden alimentar sistemas de revisión humana con umbrales de confianza y auditoría de casos dudosos.
- Atención al cliente en árabe e inglés: el soporte bilingüe y el formato de estado estructurado permiten gestionar conversaciones con contexto e imágenes en ambos idiomas.
- Automatización de decisiones operativas con escala ordinal: por ejemplo, graduar la gravedad de una incidencia o la calidad de una interacción sobre una escala de hasta 10 niveles.

## Benchmarks y rendimiento

Datos publicados en la model card, comparados con Jev 1.13 sobre los mismos ítems a través de la API System One, con sk-decision-0 evaluado en bf16:

| Benchmark | Items | sk-decision-0 | Jev 1.13 | Diferencia (IC 95%) |
|---|---:|---:|---:|---|
| When2Call | 3.423 | 93,7% | 82,3% | +11,4 [+10,3, +12,5] |
| Decisiones de negocio en árabe | 421 | 91,7% | 89,5% | +2,1 [−0,7, +6,6] |
| Decisiones generales | 656 | 81,9% | 86,1% | −4,3 [−7,0, −1,5] |
| Media de los tres | | 89,1 | 86,0 | |

Los tres benchmarks son solo de texto. La precisión en imágenes solo se ha comprobado de forma superficial, según el autor, y no está evaluada con benchmarks.

## Requisitos de hardware

- VRAM estimada: 20 GB para la variante bf16 y 5,5 GB para la variante NF4 (modelo de lenguaje en 4 bits y codificador de visión en bf16).
- Tamaño en disco: 18,8 GB para bf16 y 7,4 GB para NF4; el repositorio completo ocupa 47,3 GB.
- Entorno: Linux con GPU NVIDIA y drivers CUDA 12.8.
- GPU recomendadas: no se especifican modelos concretos; por memoria, la variante NF4 cabe en GPUs de consumo con al menos 6-8 GB de VRAM, mientras que bf16 requiere GPUs de 24 GB o superiores (RTX 4090, A100, H100).
- Despliegue: solo mediante el servidor incluido en el repositorio (`run.sh`, servicio systemd `sk-decision-0.service` o `Dockerfile`). La model card indica explícitamente que runtimes genéricos de generación de texto como vLLM, Ollama o llama.cpp no pueden producir estas decisiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Rendimiento (media de los tres benchmarks) | Licencia |
|---|---|---|---|---|---|
| sk-decision-0 | Modelo de decisión con visión | ar, en | 16.384 tokens | 89,1 | no disponible |
| Jev 1.13 | Modelo de decisión (referencia del autor) | no disponible | no disponible | 86,0 | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparación con Jev 1.13 procede de la propia model card del autor.

## Limitaciones y advertencias

- Las probabilidades son salidas crudas del modelo y no están calibradas; es necesario fijar umbrales con datos etiquetados propios.
- Las peticiones que superan `EL_MAX_TOKENS` (16.384 tokens por defecto, estado más pregunta) se rechazan en lugar de truncarse, lo que puede provocar fallos en flujos con contexto largo.
- La precisión con imágenes solo se ha comprobado de forma superficial y no está evaluada con benchmarks; la entrada de vídeo está soportada por el motor pero no se ha probado.
- Cobertura lingüística limitada a árabe e inglés; no hay datos sobre otros idiomas.
- No consta licencia, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- No se publican detalles de arquitectura, datos de entrenamiento ni sesgos conocidos; la evaluación es limitada (200 ítems internos y tres benchmarks de texto).
- El modelo no es un generador de texto: no puede usarse con runtimes estándar de inferencia y requiere el servidor propietario incluido.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validación independiente por parte de la comunidad.
- Riesgo de alucinación y sesgos: no documentado por el autor; debe evaluarse con datos propios antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryavirkapur/sk-decision-0
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
