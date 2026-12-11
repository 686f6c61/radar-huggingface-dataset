# Stableyogi/MTVEdit-H3-ComfyUI

## Resumen

MTVEdit-H3-ComfyUI es una adaptación del adaptador LoRA MTVEdit-H3, desarrollado originalmente por Lovart Research, para su uso directo en ComfyUI sobre el modelo base MiniMax-H3 de MiniMaxAI. El adaptador está diseñado para edición de vídeo multi-ronda: cuando se aplican varias ediciones sucesivas sobre el mismo vídeo, el LoRA ayuda a mantener la calidad de imagen más estable, reduciendo la degradación acumulativa típica de los pipelines de edición iterativa.

Este repositorio concreto, publicado por Stableyogi, no entrena nada nuevo: es una conversión del LoRA original al formato y disposición de archivos que ComfyUI espera, de modo que pueda cargarse directamente como un nodo LoRA en un flujo de trabajo de referencia-a-vídeo (reference-to-video) de MiniMax H3. El peso incluido, `mtvedit_h3_ref2va_v1.0_comfyui_bf16.safetensors`, ocupa aproximadamente 360 MB y el repositorio completo unos 0,4 GB.

Es relevante para quienes trabajan con generación y edición de vídeo en local mediante ComfyUI, ya que elimina el paso manual de conversión del adaptador y permite integrarlo en el grafo de nodos sin fricción. La información técnica disponible es escasa: no se detallan parámetros del LoRA, datos de entrenamiento ni métricas, por lo que esta ficha se limita a lo que la model card y los metadatos del repositorio permiten afirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (único peso publicado) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre MiniMax-H3, el modelo base de MiniMaxAI, y su función declarada es estabilizar la calidad de imagen en edición de vídeo multi-ronda. La model card indica explícitamente que la conversión a formato ComfyUI no implicó reentrenamiento alguno: el contenido del adaptador es el del MTVEdit-H3 original de Lovart Research, únicamente reempaquetado.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, las capas objetivo ni si hubo técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá del propósito del adaptador. Cualquier detalle de arquitectura interna del modelo base debe consultarse en el repositorio de MiniMax-H3, no en este.

## Capacidades

- Edición de vídeo multi-ronda sobre MiniMax-H3: mantiene la calidad de imagen más estable cuando se aplican ediciones sucesivas al mismo vídeo.
- Integración nativa en ComfyUI como nodo LoRA en flujos de referencia-a-vídeo (reference-to-video).
- Carga directa del archivo safetensors en `ComfyUI/models/loras` con fuerza 1.0 según la guía del autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento; el adaptador está orientado exclusivamente a la tarea de edición de vídeo descrita.

## Casos de uso

- Edición iterativa de vídeo en producción: aplicar varias rondas de cambios sobre un mismo clip sin que la calidad se degrade de forma acumulativa, gracias al efecto estabilizador del LoRA.
- Postproducción de vídeo generado: refinar tomas generadas con MiniMax-H3 en ComfyUI, encadenando ediciones de color, composición o detalles sin perder fidelidad.
- Prototipado rápido de flujos de edición: al estar ya convertido para ComfyUI, permite montar y probar grafos de referencia-a-vídeo sin pasos manuales de conversión.
- Iteración creativa con clientes: permite presentar varias versiones editadas de un mismo vídeo manteniendo una base visual coherente entre rondas.
- Investigación en edición de vídeo: sirve como componente reproducible para estudiar la degradación en pipelines multi-ronda y comparar con el adaptador original de Lovart Research.
- Automatización de pipelines de vídeo en local: al ser un LoRA ligero (unos 360 MB), puede incorporarse a flujos de ComfyUI ejecutados en estaciones de trabajo sin infraestructura adicional pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por sí solo; depende enteramente del modelo base MiniMax-H3 y de su cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el peso es bf16 y el adaptador es ligero (unos 360 MB), pero el requisito real lo marca MiniMax-H3.
- Opciones de despliegue: ComfyUI (soporte nativo mediante el nodo LoRA loader); otros entornos no documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTVEdit-H3-ComfyUI (este repo) | LoRA para edición de vídeo | MiniMax-H3 | safetensors (ComfyUI) | minimax-h3-community-license-agreement | Hugging Face |
| MTVEdit-H3 (Lovart Research) | LoRA para edición de vídeo | MiniMax-H3 | no disponible | no disponible | Hugging Face |
| MiniMax-H3 (MiniMaxAI) | Modelo base de vídeo | — | no disponible | minimax-h3-community-license-agreement | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no entrena nada nuevo: es una conversión de formato del adaptador de Lovart Research; los méritos técnicos corresponden a sus autores originales.
- No se documentan sesgos conocidos, pero al ser un adaptador sobre un modelo de vídeo, puede heredar los del modelo base.
- Riesgo de alucinación visual o artefactos no cuantificado; no hay métricas publicadas.
- La licencia es la MiniMax-H3 Community License Agreement, no una licencia open source estándar: es imprescindible revisar sus términos antes de cualquier uso comercial.
- El uso está condicionado a la licencia y a las restricciones del modelo base MiniMax-H3.
- No hay información sobre idiomas soportados ni sobre limitaciones de contexto.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; no hay evidencia de uso en producción.
- La guía de uso apunta a un enlace externo (forgebun.com) cuya estabilidad y contenido no están verificados en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Stableyogi/MTVEdit-H3-ComfyUI
- Adaptador original (Lovart Research): https://huggingface.co/lovartai/MTVEdit-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Flujo de trabajo y guía: https://forgebun.com/go/yt_h3edit
