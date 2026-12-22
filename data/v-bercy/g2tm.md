# v-bercy/g2tm

## Resumen

G2TM (Graph-Guided Token Merging) es un módulo de fusión de tokens de una sola pasada, diseñado para eliminar tokens redundantes al principio de la arquitectura ViT. Lo desarrollan Victor Bercy, Martyna Poreba, Michal Szczepanski y Samia Bouchafa, y se publica bajo el repositorio de Hugging Face `v-bercy/g2tm`, que almacena checkpoints, configuraciones y logs para todas las variantes presentadas en los artículos original y extendido.

El módulo realiza un único paso de merging tras un bloque de atención superficial, de modo que todas las capas posteriores operan sobre un conjunto de tokens reducido. La selección de grupos de parches semánticamente redundantes se apoya en teoría de grafos. El repositorio cubre tres arquitecturas de segmentación (Segmenter, SETR y EoMT), tres conjuntos de datos (ADE20K y Cityscapes para segmentación semántica, ImageNet-1k para clasificación) y cuatro tamaños de backbone ViT: Tiny, Small, Base y Large.

Su relevancia actual radica en que reduce el coste computacional de los ViT de segmentación sin reentrenar el backbone completo, y en que puede ejecutarse con PyTorch 2.11.0 y exportarse a ONNX. El tamaño del repositorio es de 95,6 GB, lo que refleja la acumulación de múltiples checkpoints por configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (backbone) con cabezas Segmenter, SETR o EoMT; módulo G2TM de token merging guiado por grafo |
| Parametros totales | no disponible (depende del backbone: T, S, B, L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene checkpoints, configuraciones y logs; no se detalla el formato) |

## Arquitectura y entrenamiento

G2TM es un módulo one-shot que se inserta tras un bloque de atención superficial del ViT. En lugar de aplicar merging en múltiples capas, ejecuta un único paso que agrupa parches semánticamente redundantes mediante un grafo, reduciendo el número de tokens que procesan las capas restantes. El repositorio incluye configuraciones con distintos parámetros de merging, identificadas en los nombres de checkpoint como `L1_T0.95` y `L2_T0.88` (y variantes `L2_T0.95_CS` para Cityscapes), lo que sugiere dos niveles de agresividad de fusión.

Las arquitecturas evaluadas son Segmenter (con cabezas linear y mask_transformer), SETR (con cabezas mla, naive y pup) y EoMT. Los backbones ViT van de Tiny a Large, y los datasets de entrenamiento son ADE20K, Cityscapes e ImageNet-1k. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO (no aplica a un modelo de visión). Como innovación técnica destacable, el repositorio indica soporte para PyTorch 2.11.0 y exportación a ONNX.

## Capacidades

- Segmentación semántica de imágenes (ADE20K, Cityscapes).
- Clasificación de imágenes (ImageNet-1k).
- Reducción de tokens mediante merging guiado por grafo en el backbone ViT.
- Compatibilidad con múltiples cabezas de segmentación: Segmenter (linear, mask_transformer), SETR (mla, naive, pup) y EoMT.
- Exportación a ONNX.
- Soporte de cuatro tamaños de backbone ViT: Tiny, Small, Base y Large.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Segmentación semántica en producción con presupuesto computacional ajustado: usar las variantes G2TM con backbone Tiny o Small para reducir el número de tokens procesados por las capas profundas del ViT, manteniendo la calidad de segmentación en escenas de ADE20K o Cityscapes.
- Despliegue en dispositivos periféricos: la exportación a ONNX permite integrar el modelo en runtimes de inferencia ligeros para segmentación en cámaras o sistemas embebidos.
- Segmentación de escenas urbanas para conducción autónoma: los checkpoints entrenados en Cityscapes (`_CS`, `_CSL`) están orientados a este dominio y pueden usarse para etiquetado pixel a pixel de carretera, vehículos y peatones.
- Clasificación de imágenes con backbone ViT eficiente: los checkpoints de ImageNet-1k permiten usar G2TM como módulo de reducción de tokens en tareas de clasificación.
- Investigación en eficiencia de ViT: el repositorio ofrece configuraciones comparables (con y sin G2TM, distintos `L` y `T`) para estudiar el compromiso entre coste computacional y precisión.
- Integración en pipelines de etiquetado automático: usar los checkpoints de Segmenter o SETR con cabeza mask_transformer para generar máscaras de segmentación en conjuntos de datos propios antes de un entrenamiento supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara las métricas `mean_iou` y `accuracy` en sus metadatos, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamaño del backbone (T, S, B, L) y de la cabeza de segmentación; el repositorio no detalla cifras.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: exportación a ONNX (soportada explícitamente); no se indican vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G2TM (v-bercy/g2tm) | no disponible (T/S/B/L) | no aplica (visión) | no disponible | apache-2.0 | Hugging Face |
| Segmenter | no disponible | no aplica | no disponible | no disponible | referencia en el repo |
| SETR | no disponible | no aplica | no disponible | no disponible | referencia en el repo |
| EoMT | no disponible | no aplica | no disponible | no disponible | referencia en el repo |

Los modelos comparables directos son las propias arquitecturas base (Segmenter, SETR, EoMT) sobre las que se aplica G2TM; el repositorio incluye checkpoints con y sin el módulo para comparación. No se dispone de datos numéricos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en segmentación, el riesgo es de etiquetado erróneo en clases poco representadas, aunque no se documenta.
- Limitaciones de contexto o idioma: modelo de visión; el único idioma declarado es inglés, sin que se detalle su implicación.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveats para producción: el repositorio ocupa 95,6 GB y contiene múltiples checkpoints; es necesario seleccionar la configuración adecuada (arquitectura, dataset, backbone, parámetros `L` y `T`). No se documenta el formato de pesos ni los requisitos de hardware. El modelo se ha creado en diciembre de 2026 y tiene 0 descargas y 1 like, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/v-bercy/g2tm
- Artículo original: https://cea.hal.science/cea-05578363
- Artículo extendido (arXiv): https://arxiv.org/abs/2609.18279
- Repositorio GitHub: https://github.com/vbercy/g2tm
- ORCID de los autores: https://orcid.org/0009-0006-0682-8927, https://orcid.org/0000-0002-5102-7735, https://orcid.org/0009-0000-9061-4396, https://orcid.org/0000-0002-2860-8128
