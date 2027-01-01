# razvicosma/OCT-Volume-Reconstruction

## Resumen

OCT-Volume-Reconstruction es un modelo de reconstrucción de volúmenes de tomografía de coherencia óptica (OCT) retiniana desarrollado por Răzvan-Claudiu Cosma, orientado a completar las slices ausentes de un escaneo OCT disperso. Convierte hasta 25 cortes de un mismo ojo en un volumen de 512 slices, lo que reduce drásticamente la densidad de adquisición necesaria sin sacrificar la continuidad volumétrica.

El modelo emplea una arquitectura ResUNet para una tarea de image-to-image, y está pensado como pieza de un pipeline de investigación para reconstrucción 3D de OCT y segmentación de capas retinianas, aplicado al seguimiento de la evolución de drusas. Según la model card, mejora de forma clara a la interpolación lineal en el dataset DUKE en todas las métricas reportadas (SSIM de 0,493 a 0,653; PSNR de 20,59 dB a 25,86 dB).

Es relevante para investigación en imagen médica porque demuestra que una reconstrucción basada en aprendizaje puede sustituir a la interpolación clásica en escenarios de adquisición dispersa, con pesos publicados bajo CC BY 4.0 y código de referencia asociado. Se trata de código de investigación, no de un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet (image-to-image) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (pesos); Apache-2.0 (codigo) |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo es una ResUNet, una red neuronal convolucional de tipo encoder-decoder con conexiones residuales, aplicada a una tarea de image-to-image. Su entrada es un escaneo OCT retiniano disperso (hasta 25 cortes por ojo) y su salida es un volumen denso de 512 slices. Los detalles concretos de profundidad, canales, función de pérdida, composición del dataset de entrenamiento y número de tokens o muestras no están disponibles en la información proporcionada.

La model card referencia resultados sobre el dataset DUKE y un artículo titulado "Sparse Is All You Need: A Deep Learning Pipeline for 3D OCT Volume Reconstruction and Retinal Layer Segmentation" (IEEE ICASC 2026), que describe el pipeline completo de reconstrucción y segmentación. No se detalla en la información disponible si hubo entrenamiento adversarial, perceptual o con funciones de pérdida específicas; la model card sí menciona que la textura más fina solo se recupera parcialmente.

## Capacidades

- Reconstrucción de volúmenes OCT retinianos a partir de escaneos dispersos (hasta 25 cortes de entrada, hasta 512 slices de salida).
- Relleno de slices ausentes mediante image-to-image con ResUNet.
- Mejora de métricas de fidelidad estructural y de percepción frente a interpolación lineal en el dataset DUKE.
- Integración en un pipeline de investigación junto a un modelo de segmentación de capas retinianas (OCT-Layer-Segmentation).
- Soporte en PyTorch con pesos en archivo `.pth`.
- Este modelo no es de texto: no dispone de generación de lenguaje, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Aceleración de adquisición OCT: reducir el número de cortes adquiridos por ojo y reconstruir el volumen completo, disminuyendo el tiempo de escaneo y la carga sobre el paciente.
- Investigación en evolución de drusas: alimentar pipelines de seguimiento 3D donde el volumen completo es necesario para cuantificar cambios entre visitas.
- Preprocesado para segmentación de capas: generar volúmenes densos antes de aplicar modelos de segmentación retiniana que esperan volúmenes continuos.
- Reproducción de experimentos académicos: al estar publicados los pesos y el código de referencia, permite replicar los resultados del artículo sobre el dataset DUKE.
- Evaluación de métodos de reconstrucción: servir como baseline aprendido frente a interpolación lineal u otros métodos para comparar SSIM, PSNR, FLIP y L1.
- Prototipos de herramientas de análisis retiniano: construir demos o pruebas de concepto (como el Space OCT-3D asociado) para visualizar volúmenes reconstruidos a partir de escaneos dispersos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el dataset DUKE, comparados con interpolación lineal:

| Metrica | Interpolacion lineal | OCT-Volume-Reconstruction |
|---|---|---|
| SSIM | 0,493 | 0,653 |
| PSNR | 20,59 dB | 25,86 dB |
| FLIP (menor es mejor) | 0,154 | 0,106 |
| L1 (menor es mejor) | 0,0509 | 0,0312 |

La model card indica además que la textura más fina solo se recupera parcialmente. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de la ResUNet y de la resolución de los slices, que no se detallan.
- GPU recomendadas: no disponibles; al ser una ResUNet de imagen médica, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: PyTorch (carga de `oct_volume_reconstruction.pth` en la carpeta `weights/` del repositorio de código); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La única referencia de comparación incluida es la interpolación lineal, recogida en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la textura más fina solo se recupera parcialmente; el modelo no reconstruye detalle de alta frecuencia con fidelidad completa.
- Los resultados reportados se limitan al dataset DUKE; no hay evaluación en otros datasets en la información disponible.
- Es código de investigación, no un dispositivo médico: no debe usarse en diagnóstico ni en decisiones clínicas.
- No se dispone de información sobre sesgos, comportamiento fuera de distribución o robustez ante artefactos de adquisición.
- Los pesos están bajo CC BY 4.0 (permite uso comercial con atribución), pero el código está bajo Apache-2.0; conviene verificar las condiciones de atribución en publicaciones derivadas.
- El repositorio tiene tamaño 0.0 GB según la ficha de Hugging Face, por lo que no consta el peso real del archivo `.pth` ni su tamaño en disco.
- No hay información sobre cuantización ni formatos alternativos; solo se ofrece PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/razvicosma/OCT-Volume-Reconstruction
- Código: https://github.com/razvicosma/OCT-3D-Drusen-Evolution-Tracking
- Demo: https://huggingface.co/spaces/razvicosma/OCT-3D
- Modelo de segmentación relacionado: https://huggingface.co/razvicosma/OCT-Layer-Segmentation
- Website del autor: https://razvicosma.github.io/
- Todos los proyectos del autor: https://huggingface.co/spaces/razvicosma/about
- Artículo: https://doi.org/10.1109/ICASC71360.2026.11815716
- Resumen del artículo: https://razvicosma.github.io/research/sparse-is-all-you-need/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
