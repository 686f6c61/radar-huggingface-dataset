# TerminatorJ/SpatialFormer

## Resumen

SpatialFormer es un modelo fundacional de célula única para transcriptómica espacial, desarrollado por Wang, Huang y Winther y publicado en *Nature Computational Science* (2026). Su objetivo es aprender representaciones universales del paisaje molecular, desde el nivel subcelular hasta el multicelular, a partir de datos de expresión génica resuelta espacialmente. El modelo resuelve el problema de obtener embeddings de células y de pares de células que transfieran de forma zero-shot entre plataformas y tejidos, sin necesidad de reentrenamiento.

Arquitectura de codificador convolución-transformer con 10 bloques, dimensión de 512 y 61 millones de parámetros. Lee cada célula como una secuencia de tokens de genes ordenados por expresión, junto con tokens de metadatos de tejido, condición y ensayo. Se preentrenó con 700 millones de pares de células procedentes de 17 millones de células con resolución espacial de 71 portaobjetos 10x Xenium (13 tejidos humanos), mediante tres objetivos: predicción enmascarada de tokens de genes, coocurrencia intracelular gen-gen y colocalización célula-célula.

Es relevante porque ofrece una alternativa de código abierto (licencia MIT) a modelos propietarios de transcriptómica espacial, con checkpoints para embeddings de célula única, colocalización y perturbación in silico, además de adaptadores LoRA para transferencia a MERFISH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolución-transformer (10 bloques, dimensión 512) |
| Parametros totales | 61 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia de tokens de genes por célula; vocabulario de 6.036 genes) |
| Tipos de cuantizacion | No disponible (checkpoints en precisión de entrenamiento PyTorch) |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch Lightning (`.ckpt`, `state_dict` + hiperparámetros) |

## Arquitectura y entrenamiento

SpatialFormer emplea un codificador híbrido de convolución y transformer con 10 bloques y dimensión de 512 (61M parámetros). Cada célula se representa como una secuencia de tokens de genes ordenados por su nivel de expresión, acompañados de tokens de metadatos para tejido, condición y ensayo. El vocabulario de genes (`tokenizer/tokenv5.json`) contiene 6.036 genes identificados por símbolo HGNC, con los ids 0-26 reservados para tokens especiales y de metadatos. El repositorio incluye versiones legacy con vocabulario de 1.922 genes que el paquete `spatialformer` extiende al vocabulario actual al cargarlas.

El preentrenamiento se realizó sobre 700 millones de pares de células derivados de 17 millones de células de 71 portaobjetos 10x Xenium de 13 tejidos humanos (conjunto SpatialCC-17M, publicado como `TerminatorJ/xenium_5k_pandavid_dataset_v2`). Los tres objetivos de preentrenamiento son predicción enmascarada de tokens de genes, coocurrencia intracelular gen-gen y colocalización célula-célula. El modelo de pares se ajustó con LoRA (rango 64, α 128) para colocalización célula-célula en portaobjetos Vizgen MERFISH de pulmón, mama y colon (10k y 100k células por tejido). FlashAttention-2 es opcional: la ruta de atención estándar reproduce los checkpoints entrenados con FlashAttention con coseno superior a 0,9999.

## Capacidades

- Generación de embeddings de célula única de 512 dimensiones a partir de recuentos brutos y símbolos HGNC en objetos AnnData.
- Integración de lotes (batch integration) zero-shot entre portaobjetos y tejidos.
- Anotación de tipos celulares y nichos espaciales mediante transferencia de embeddings.
- Detección de colocalización célula-célula: el modelo de pares devuelve probabilidades por par (no vecino / vecino).
- Análisis de atención para interpretar qué genes contribuyen a cada representación.
- Perturbación in silico de pares de genes que median la comunicación célula-célula.
- Transferencia a nuevas plataformas mediante fine-tuning con LoRA (MERFISH como caso demostrado).
- Soporte de metadatos de tejido, condición y ensayo como tokens de entrada.
- Extracción de características como tarea principal (`pipeline_tag: feature-extraction`).

## Casos de uso

- Integración de lotes en estudios multi-portaobjeto: los embeddings de 512 dimensiones permiten corregir efectos de lote entre portaobjetos Xenium sin reentrenar, usando `sp.tl.embed_data` con el checkpoint `single_input_checkpoint_5k`.
- Anotación automática de tipos celulares: transferir etiquetas desde un atlas anotado a un portaobjeto nuevo comparando embeddings en el espacio de 512 dimensiones, útil para reducir la anotación manual en estudios de 13 tejidos.
- Detección de nichos y colocalización espacial: el checkpoint de pares (`pair_input_checkpoint_5k`) devuelve probabilidades de vecindad para pares de células, aplicable a la caracterización de microambientes tumorales o nichos inmunes.
- Análisis de comunicación célula-célula: la perturbación in silico permite priorizar pares de genes candidatos que median interacciones entre tipos celulares antes de validación experimental.
- Transferencia entre plataformas: los adaptadores LoRA para MERFISH (pulmón, mama, colon) permiten aplicar el modelo a datos Vizgen sin entrenar desde cero, con 10k o 100k células de ajuste.
- Análisis de atención para descubrimiento de genes marcadores: inspeccionar los pesos de atención del transformer sobre tokens de genes para identificar qué genes sostienen la identidad de un tipo celular.
- Procesamiento de datos de atlas públicos: el modelo acepta AnnData con recuentos brutos y símbolos HGNC, lo que facilita su integración en pipelines de Scanpy existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 61M parámetros en precisión de 32 bits el modelo ocupa aproximadamente 244 MB de pesos, más el estado de activaciones y lotes de hasta 64 células (valor de `batch_size` en el ejemplo de uso).
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeño para ejecutarse en GPU de consumo, aunque la model card no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (61M), aunque no se detallan requisitos mínimos.
- Opciones de despliegue: paquete `spatialformer` sobre PyTorch Lightning; los checkpoints se cargan por nombre y se descargan automáticamente desde Hugging Face (`hf://TerminatorJ/SpatialFormer/<path>`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos fundacionales de transcriptómica espacial en la información proporcionada. La model card no incluye comparaciones con alternativas como scGPT, Geneformer o CellPLM.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SpatialFormer | 61M | No disponible | MIT | Hugging Face + PyPI |
| Alternativas de transcriptómica espacial | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento se limita a 71 portaobjetos 10x Xenium de 13 tejidos humanos; el rendimiento en tejidos o especies no representados no está documentado.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones de colocalización y perturbación son inferencias estadísticas que requieren validación experimental.
- Limitaciones de contexto o idioma: no aplica idioma; el vocabulario cubre 6.036 genes (panel 5k) y los checkpoints legacy solo 1.922 genes, lo que restringe el análisis a genes incluidos en el panel.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; los checkpoints originales con estados completos de entrenamiento están en figshare para reanudar preentrenamiento.
- Caveats para producción: los checkpoints del repositorio están despojados de estados de optimizador y scheduler (aproximadamente 3 veces más pequeños), por lo que no sirven para reanudar el entrenamiento; para ello hay que usar los ficheros de figshare. Los adaptadores LoRA deben fusionarse al cargar mediante `spatialformer.finetune.FineTune`. El repositorio ocupa 3,1 GB, lo que implica descargas considerables.
- FlashAttention-2 es opcional; sin él, la ruta estándar reproduce los resultados con coseno superior a 0,9999, pero puede haber diferencias numéricas mínimas.

## Enlaces

- Hugging Face: https://huggingface.co/TerminatorJ/SpatialFormer
- Paper: https://doi.org/10.1038/s43588-026-01016-7
- Código: https://github.com/TerminatorJ/Spatialformer
- PyPI: https://pypi.org/project/spatialformer/
- Dataset de preentrenamiento: https://huggingface.co/datasets/TerminatorJ/xenium_5k_pandavid_dataset_v2
- Dataset de pares: https://huggingface.co/datasets/TerminatorJ/pairs_dataset
- Checkpoints originales con estados completos: enlaces en https://github.com/TerminatorJ/Spatialformer#pretrained-checkpoints
