# Shourabhji500/LTX-2.5-Multiple-Subject-Reference

## Resumen

Licon MSR V2 (publicado en el repositorio `Shourabhji500/LTX-2.5-Multiple-Subject-Reference`) es un LoRA de referencia múltiple entrenado sobre el modelo de generación de vídeo Lightricks/LTX-2.5. Su función es permitir que el modelo base genere vídeos condicionados por varias imágenes de referencia simultáneas (hasta cinco), de modo que personajes, ropa, objetos y fondos concretos se mantengan consistentes a lo largo del clip. Además, la versión V2 incorpora referencias de audio para hasta dos hablantes, emparejadas con sus referencias visuales correspondientes.

La técnica subyacente, Multiple Subject Reference (MSR), codifica cada imagen de referencia como tokens visuales en el mismo espacio latente que el vídeo objetivo, asignando a cada referencia un slot embedding aprendido y una posición temporal negativa distinta. Los tokens del vídeo recuperan la información de cada referencia mediante las capas de self-attention nativas del modelo, sin necesidad de módulos de atención adicionales.

Es relevante ahora porque resuelve uno de los problemas clásicos de la generación de vídeo con múltiples sujetos: la deriva de identidad, la duplicación no deseada de objetos y la pérdida de coherencia entre planos. El repositorio ocupa 3,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre LTX-2.5 (modelo de difusión para generación de vídeo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre el modelo base Lightricks/LTX-2.5, un generador de vídeo por difusión. La innovación principal es el mecanismo MSR: cada imagen de referencia se codifica como tokens visuales dentro del mismo espacio latente que el vídeo objetivo, y se le asigna un slot embedding aprendido junto con una posición temporal negativa distinta. De este modo, los tokens del vídeo pueden recuperar detalles de cada referencia a través de las capas de self-attention nativas del transformer de difusión, sin añadir módulos de atención cruzada específicos.

La versión V2 del LoRA se entrenó para mejorar la consistencia visual, el movimiento de los personajes y el comportamiento de cámara respecto a V1. Según la model card, reduce el clipping y la interpenetración entre objetos, aumenta la variedad de movimientos y encuadres de cámara, produce movimiento de personajes más natural y menos rígido, mejora la coherencia de las transiciones entre planos con menos cortes erráticos y reduce la duplicación no intencionada de objetos de referencia. También añade soporte de referencias de audio para hasta dos hablantes. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por hasta cinco imágenes de referencia simultáneas.
- Preservación de múltiples personajes, ropa, objetos y fondos a lo largo del clip.
- Slot embeddings aprendidos para distinguir cada referencia dentro del espacio latente.
- Recuperación nativa de detalles de referencia mediante self-attention.
- Composición multi-sujeto y sujeto-objeto.
- Referencias de audio para hasta dos hablantes, emparejadas con sus referencias visuales (pic1 y pic2).
- Control de movimiento de personajes, encuadre y transiciones de plano.
- Integración con ComfyUI mediante el plugin ComfyUI-LTX2.5-MSR.
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni multilingüismo, al tratarse de un modelo de generación de vídeo.

## Casos de uso

- Publicidad con personajes recurrentes: el LoRA permite mantener la identidad de hasta cinco personajes u objetos de marca a lo largo de un anuncio, usando cada imagen de referencia como slot independiente y describiéndolos en el prompt con etiquetas consistentes ("Image 1", "Image 2").
- Creación de contenido con avatares: combinando una referencia visual de personaje con una referencia de audio de hasta dos hablantes, se pueden generar vídeos donde el personaje habla con la voz de referencia, útil para vídeos formativos o presentaciones.
- Prototipado de escenas multi-sujeto: estudios de animación pueden previsualizar interacciones entre varios personajes y objetos antes de la producción final, aprovechando la reducción de interpenetración y duplicación de V2.
- E-commerce y moda: generar vídeos de producto donde la prenda y el modelo se toman de imágenes de referencia separadas, manteniendo la fidelidad de ambos a lo largo del clip.
- Storyboarding y previsualización cinematográfica: el control mejorado de cámara y transiciones permite generar planos coherentes con continuidad visual entre tomas.
- Contenido educativo con múltiples protagonistas: explicaciones donde varios personajes u objetos deben aparecer simultáneamente con apariencia estable, usando referencias visuales y de audio emparejadas.
- Integración en pipelines de ComfyUI: el plugin ComfyUI-LTX2.5-MSR incluye un workflow de ejemplo que permite encadenar la generación con nodos nativos como LTXV Audio VAE Encode para las referencias de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3,7 GB (pesos del LoRA y artefactos asociados).
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base LTX-2.5 sobre el que se aplica el LoRA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-LTX2.5-MSR (requerido para la inferencia); la librería declarada es diffusers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia explícito es el modelo base Lightricks/LTX-2.5, sobre el que este LoRA añade la capacidad de referencia múltiple (visual y de audio).

| Modelo | Tipo | Referencias | Licencia | Disponibilidad |
|---|---|---|---|---|
| Licon MSR V2 (este) | LoRA sobre LTX-2.5 | Hasta 5 imágenes + 2 audios | Apache 2.0 | Hugging Face + ComfyUI |
| Lightricks/LTX-2.5 | Modelo base de vídeo | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La generación de sonido ambiental requiere actualmente música de fondo en el audio de referencia de voz; sin ella, los sonidos ambientales pueden no generarse correctamente.
- El modelo está diseñado específicamente para la arquitectura LTX-2.5, por lo que no es portable a otros modelos base.
- La inferencia en ComfyUI exige el plugin ComfyUI-LTX2.5-MSR; no se documenta un flujo alternativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de validación por parte de la comunidad.
- No se dispone de información sobre sesgos, tasas de alucinación visual ni limitaciones de idioma.
- El autor del repositorio (Shourabhji500) difiere de la organización referenciada en la model card (LiconStudio); conviene verificar la procedencia de los pesos antes de usarlos en producción.
- Aunque la licencia declarada es Apache 2.0, el uso comercial está sujeto también a los términos del modelo base Lightricks/LTX-2.5, que no se detallan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shourabhji500/LTX-2.5-Multiple-Subject-Reference
- Repositorio de la model card original: https://huggingface.co/LiconStudio/LTX-2.5-Multiple-Subject-Reference
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Plugin de ComfyUI: https://github.com/liconstudio/ComfyUI-LTX2.5-MSR
- Paper (arXiv): https://arxiv.org/abs/2609.18393
