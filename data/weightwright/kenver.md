# WEIGHTWRIGHT/kenver

## Resumen

Kenver es un adaptador LoRA de investigación desarrollado por WEIGHTWRIGHT Research que se monta sobre el modelo multimodal Qwen/Qwen3.8-27B (congelado) para convertir imágenes de diapositivas en una representación JSON estructurada y editable. Dado un fotograma de 1920 × 1080 píxeles junto con el texto que aparece en él, el modelo intenta escribir una escena `ww8-scene-v2`: cada caja de texto, forma y conector, con su posición, tamaño, colores, fuente y ajustes de párrafo. El adaptador no genera ficheros PowerPoint; un escritor determinista separado (no incluido en el repositorio) transforma una escena válida en objetos nativos de PowerPoint seleccionables y editables.

El modelo es un adaptador de rango 16 y alpha 32, con dropout 0 y pesos en FP32, aplicado únicamente a las capas del modelo de lenguaje, sin adaptar el codificador visual. El adaptador pesa 435 MB y el repositorio completo ocupa 0,4 GB. Se entrenó con 400 diapositivas sintéticas procedentes de una única línea de generación de datos, y se publica como vista previa de investigación, no apta para producción.

Su relevancia es acotada pero concreta: ataca un subproblema del pipeline de reconstrucción de diapositivas (la descripción estructurada de la escena) y demuestra mejoras claras en formato, geometría y tamaño de fuente frente al modelo base, aunque la validez estructural del JSON empeora. La evaluación es interna sobre 32 diapositivas de desarrollo, no un conjunto de test reservado, y la evaluación reservada sigue pendiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.8-27B |
| Parámetros totales | no disponible (adaptador de 435 MB; el modelo base no se incluye) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Adaptador: no especificada. Base: Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango / alpha del adaptador | 16 / 32, dropout 0, pesos FP32 |
| Capas adaptadas | Solo capas del modelo de lenguaje; codificador visual no adaptado |
| Revisión del modelo base | `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0` |
| Entrada | Una imagen de diapositiva 1920 × 1080 y el texto de la diapositiva en el formato de prompt de entrenamiento (no incluido) |
| Salida prevista | Escena JSON `ww8-scene-v2` sujeta a validación estricta |
| Tamaño del adaptador | 435.280.528 bytes |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Kenver no es un modelo completo, sino un adaptador LoRA de rango 16 y alpha 32 con dropout 0 y pesos en FP32, inyectado en las capas del modelo de lenguaje del multimodal Qwen/Qwen3.8-27B, que permanece congelado en la revisión indicada. El codificador visual no se adapta, de modo que toda la capacidad visual proviene del modelo base y el adaptador aprende a mapear esa representación hacia el esquema de escena `ww8-scene-v2`. El esquema define un lienzo fijo de 1920 × 1080 con hasta 64 objetos, de tipos limitados a cajas de texto, rectángulos, rectángulos redondeados, elipses y conectores rectos, con tipografías Calibri o Cambria de 8 a 96 pt, y sin imágenes, gráficos, tablas ni trazados libres.

El entrenamiento se realizó mediante SFT (checkpoint EVA SFT v1) sobre 400 diapositivas sintéticas generadas por una única línea de generación de datos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni el uso de RLHF o DPO. La innovación técnica destacable no está en la arquitectura, sino en el formato de salida: una representación intermedia validable que separa la descripción de la escena (tarea del modelo) de la generación del fichero PowerPoint (tarea de un escritor determinista externo). El prompt de entrenamiento no se distribuye con el adaptador.

## Capacidades

- Reconstrucción de escenas de diapositivas: a partir de una imagen 1920 × 1080 y su texto, produce un JSON `ww8-scene-v2` con cajas de texto, formas y conectores.
- Descripción geométrica: posición y tamaño de cada objeto dentro de un lienzo fijo, con hasta 64 objetos por escena.
- Atributos de estilo: colores, tipografía (Calibri o Cambria), tamaño de fuente de 8 a 96 pt y ajustes de párrafo.
- Salida estructurada en JSON sujeta a validación estricta; la validez no está garantizada.
- Procesamiento multimodal imagen-texto heredado del modelo base Qwen/Qwen3.8-27B.
- No genera ficheros PowerPoint: la edición nativa depende de un escritor determinista separado no incluido.
- No soporta pictures, gráficos, tablas ni trazados libres en el esquema de salida.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, thinking mode, audio o capacidades multilingües específicas: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de diapositivas para edición posterior: el adaptador convierte la imagen de una diapositiva en una escena JSON validable que un escritor determinista puede transformar en objetos nativos de PowerPoint; es adecuado porque el formato intermedio separa la descripción visual de la generación del fichero.
- Migración de presentaciones heredadas: a partir de capturas de diapositivas antiguas se puede obtener una descripción estructurada de cajas de texto y formas para recrearlas como objetos editables, siempre que la escena pase la validación estricta.
- Investigación en reconstrucción de layout: sirve como punto de partida reproducible para estudiar la conversión de imágenes de diapositivas en representaciones estructuradas, dado que el adaptador y la revisión del modelo base están fijados.
- Generación de datos sintéticos de layout: la salida `ww8-scene-v2` puede alimentar pipelines que necesiten descripciones geométricas de diapositivas, con la advertencia de que la validez estructural no está garantizada.
- Prototipado de herramientas de autoría de presentaciones: integrado en un flujo con validación y escritor propios, permite experimentar con la edición de diapositivas a partir de imágenes, aunque no está pensado para producción.
- Evaluación comparativa de adaptadores sobre modelos multimodales: al ser un LoRA pequeño sobre un base congelado, facilita experimentos controlados sobre el mismo modelo base y el mismo prompt.

## Benchmarks y rendimiento

Resultados internos de desarrollo sobre 32 diapositivas sintéticas (las 32 de prompt más corto del conjunto de 64), comparando el modelo base sin cambios y Kenver con el mismo prompt, evaluador y decodificación greedy a batch 1. No es un test reservado.

| Medida | Base | Kenver |
|---|---|---|
| Listo para presentación, estricto, sin reparación | 0 / 32 | 19 / 32 |
| Listo para presentación, base con eliminación de fences permitida | 3 / 32 | 19 / 32 |
| Estructura de escena válida (base tras eliminar fences) | 26 / 32 | 20 / 32 |
| Solapamiento mediano de layout, IoU (mayor es mejor) | 0,33 | 0,86 |
| Error mediano de tamaño de fuente, \|log ratio\| (menor es mejor) | 0,25 | 0,03 |
| Tokens medios de salida | 1.681 | 965 |
| Tiempo medio de generación, una H200, batch 1 | 105 s | 95 s |

Las filas de solapamiento y tamaño de fuente usan solo las 14 diapositivas válidas en ambos brazos; el modelo base se mide tras eliminar fences. El criterio automático de "listo para presentación" exige escena válida, ida y vuelta nativa a PPTX, texto y asociaciones exactos, y un render sin desbordamiento, colisiones ni recorte; no detecta texto oculto tras formas ni sustituye la revisión visual. Las mejoras se concentran en formato, geometría y tamaño de fuente; la validez estructural no mejora, sino que baja (de 26/32 a 20/32), porque Kenver a veces repite identificadores de objeto o escribe valores inválidos.

## Requisitos de hardware

- El adaptador requiere cargar el modelo base Qwen/Qwen3.8-27B completo, cuyos pesos no se incluyen en el repositorio.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: la evaluación se realizó en una NVIDIA H200, batch 1.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el modelo base de 27B.
- Opciones de despliegue: no disponibles en la información proporcionada (el adaptador es PEFT y requiere cargarse junto al base).
- Latencia medida: 95 s de media por diapositiva en una H200 a batch 1, frente a 105 s del base.
- Throughput: no disponible; solo se documenta batch 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kenver | LoRA sobre Qwen3.8-27B | Adaptador 435 MB (base 27B no incluida) | no disponible | 19/32 listo para presentación; IoU 0,86 | Adaptador sin especificar; base Apache-2.0 | Hugging Face, vista previa de investigación |
| Qwen/Qwen3.8-27B (base, sin adaptar) | Multimodal completo | 27B | no disponible | 3/32 listo para presentación; IoU 0,33 | Apache-2.0 | Hugging Face |
| Otros adaptadores de reconstrucción de diapositivas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores de reconstrucción de layout de diapositivas) en la documentación proporcionada.

## Limitaciones y advertencias

- Vista previa de investigación: el autor indica explícitamente que no está destinado a uso en producción.
- Validez de salida no garantizada: en 32 diapositivas de desarrollo, 20 salidas brutas fueron estructuralmente válidas; la validez estructural empeoró respecto al base.
- Repetición de identificadores de objeto y valores inválidos en la salida JSON.
- Evaluación no reservada: las 32 diapositivas guiaron decisiones de desarrollo; la evaluación reservada sigue pendiente.
- Dataset de entrenamiento limitado a 400 diapositivas sintéticas de una única línea de generación, lo que puede reducir la generalización a diapositivas reales.
- Esquema de salida restringido: sin imágenes, gráficos, tablas ni trazados libres; solo Calibri o Cambria de 8 a 96 pt y hasta 64 objetos.
- El modelo no produce PowerPoint; requiere un escritor determinista externo no incluido y una validación estricta previa.
- Una escena válida puede colocar elementos en posiciones incorrectas u ocultar texto; el criterio automático no detecta texto oculto tras formas.
- El prompt de entrenamiento no se distribuye, lo que complica la reproducción exacta de las condiciones de uso.
- Licencia del adaptador no especificada: riesgo para uso comercial; el modelo base es Apache-2.0.
- Sesgos conocidos, idiomas soportados y comportamiento multilingüe: no disponible.
- Riesgo de alucinación: no documentado explícitamente, pero la naturaleza generativa de la salida estructurada y la falta de garantía de validez lo hacen relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WEIGHTWRIGHT/kenver
- Modelo base Qwen/Qwen3.8-27B (revisión fijada): https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Publicación de investigación: https://weightwright.com/blog/introducing-kenver
- WEIGHTWRIGHT Research: https://weightwright.com/research
- WEIGHTWRIGHT: https://weightwright.com
