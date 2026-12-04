# petery622/jenny

## Resumen

Jenny es un adaptador LoRA de tipo text-to-image publicado por el usuario petery622 en Hugging Face, diseñado para ajustar el modelo base OpenMOSS-Team/MOSS-Image-SFT. Se trata de un LoRA de estilo con el token de activación "moss_xvstyle", empaquetado en formato diffusers y orientado explícitamente a la generación de contenido para adultos (etiquetas nsfw y adult-content). El repositorio ocupa 27,6 GB, un tamaño inusualmente grande para un adaptador, lo que sugiere que incluye pesos completos o múltiples variantes más que un único fichero LoRA ligero.

El modelo no aporta una arquitectura propia: hereda la del modelo base MOSS-Image-SFT del equipo OpenMOSS, sobre el que se aplica como adaptador. Su relevancia es limitada y muy específica: cubre un nicho de generación de imágenes fotorrealistas de contenido adulto, un caso de uso que los modelos base suelen restringir mediante filtros de seguridad. No hay información pública sobre el conjunto de datos de entrenamiento, el número de pasos ni la metodología de ajuste.

La licencia declarada es Apache 2.0, aunque la naturaleza del contenido y la ausencia de documentación técnica detallada obligan a extremar las precauciones antes de cualquier uso en producción. El modelo se publicó el 4 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión (base: OpenMOSS-Team/MOSS-Image-SFT) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Jenny es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre un modelo de difusión text-to-image, en concreto OpenMOSS-Team/MOSS-Image-SFT. La relación declarada con el modelo base es "adapter", de modo que la generación se realiza cargando el modelo base y aplicando los pesos LoRA encima. El token de activación es "moss_xvstyle" y debe incluirse al inicio del prompt para activar el estilo aprendido.

No se ha publicado información sobre el dataset de entrenamiento, el número de imágenes, los pasos de entrenamiento, la tasa de aprendizaje ni si se emplearon técnicas como regularización o captions automáticos. Tampoco hay datos sobre la escala (rank) del LoRA ni sobre qué módulos del modelo base se adaptaron. El tamaño del repositorio (27,6 GB) es anómalo para un LoRA convencional y podría deberse a la inclusión de múltiples checkpoints, pesos en precisión completa o artefactos adicionales; esta circunstancia no está documentada.

## Capacidades

- Generación de imágenes fotorrealistas de contenido para adultos a partir de descripciones textuales en inglés.
- Aplicación de un estilo visual concreto mediante el token de activación "moss_xvstyle".
- Control de composición, pose, iluminación y encuadre a través de prompts detallados, según los ejemplos de la model card.
- Compatibilidad con el ecosistema diffusers para carga e inferencia.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.
- Capacidades multilingües: no documentadas; los ejemplos usan inglés.

## Casos de uso

- Generación de imágenes para ilustración de ficción para adultos: el LoRA permite producir escenas fotorrealistas coherentes con descripciones textuales detalladas, útil en proyectos editoriales o narrativos dirigidos a público adulto verificado.
- Prototipado de estilos visuales en estudios de contenido para adultos: permite iterar rápidamente sobre composiciones, iluminación y encuadres antes de una producción fotográfica real.
- Investigación sobre sesgos y seguridad en modelos generativos: sirve como caso de estudio de cómo un adaptador puede eludir o especializar los filtros de un modelo base, útil para equipos que diseñan políticas de moderación.
- Evaluación de pipelines de difusión con LoRA: permite probar la carga de adaptadores sobre MOSS-Image-SFT en entornos diffusers y medir el impacto del adaptador en la fidelidad al prompt.
- Creación de datasets sintéticos controlados para investigación en visión por computador, siempre que se cumplan los requisitos legales y éticos de contenido adulto consentido.
- Pruebas de estrés de sistemas de moderación de contenido: útil para validar clasificadores y filtros de seguridad frente a prompts explícitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al requerir el modelo base MOSS-Image-SFT más el adaptador, y dado el tamaño del repositorio (27,6 GB), se recomienda un mínimo de 24 GB de VRAM, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponible; por el tamaño del repositorio, se sugiere A100 (40/80 GB) o H100 para ejecución cómoda en precisión completa.
- ¿Cabe en GPU de consumo? No confirmado; probablemente solo en modelos con 24 GB o más (RTX 3090, RTX 4090) y con cuantización u offloading, extremo no verificado.
- Opciones de despliegue: diffusers (librería declarada); compatibilidad con otros runners (ComfyUI, A1111) no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Contexto/uso | Disponibilidad |
|---|---|---|---|---|---|
| petery622/jenny | LoRA text-to-image (adulto) | MOSS-Image-SFT | Apache 2.0 | Generación de imágenes NSFW | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base text-to-image | — | no disponible | Generación de imágenes general | Hugging Face |
| Adaptadores LoRA NSFW sobre SDXL | LoRA text-to-image (adulto) | Stable Diffusion XL | varía (a menudo CreativeML OpenRAIL) | Generación de imágenes NSFW | Civitai, Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Contenido explícito para adultos: el modelo está diseñado para generar material NSFW; su uso requiere verificación de edad y cumplimiento estricto de la legislación aplicable en cada jurisdicción.
- Ausencia total de documentación técnica: no hay información sobre dataset, metodología, rank del LoRA ni evaluación de calidad, lo que impide valorar su robustez.
- Riesgo de sesgos: al no documentarse el dataset, no puede evaluarse la representación de cuerpos, etnias o géneros; los ejemplos muestran una diversidad limitada.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, artefactos o composiciones incoherentes, especialmente en poses complejas.
- Licencia Apache 2.0 declarada, pero la naturaleza del contenido puede entrar en conflicto con las políticas de las plataformas de despliegue y con las condiciones de uso del modelo base.
- Sin descargas ni validación comunitaria: no hay evidencia de que el adaptador funcione correctamente ni de su calidad real.
- El tamaño del repositorio (27,6 GB) dificulta su descarga y despliegue en entornos con recursos limitados.
- Posible conflicto con los filtros de seguridad del modelo base o de la librería diffusers, que podrían bloquear la generación.

## Enlaces

- Hugging Face: https://huggingface.co/petery622/jenny
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
