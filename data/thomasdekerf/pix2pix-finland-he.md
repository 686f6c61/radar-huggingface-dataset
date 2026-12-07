# thomasdekerf/pix2pix-finland-he

## Resumen

pix2pix-finland-he es una release de inferencia del modelo pix2pix original (Isola et al., 2016) adaptada y entrenada por el autor thomasdekerf para una tarea de tinción virtual (virtual staining) en histopatología. Concretamente, transforma imágenes de campo claro sin teñir (brightfield, 3 canales RGB) en imágenes equivalentes de hematoxilina-eosina (H&E), un paso que en el flujo clínico real requiere tinción física y preparación de la muestra. El modelo forma parte de un benchmark reproducible de tinción virtual publicado por el mismo autor.

Se trata de una adaptación de la arquitectura pix2pix, una red generativa condicional de tipo image-to-image basada en un generador U-Net con discriminador PatchGAN. El checkpoint liberado contiene 54.423.811 parámetros (unos 54,4 millones), ocupa 0,2 GB en el repositorio y trabaja sobre recortes centrales de 256×256 píxeles. La salida es una imagen RGB de tres canales en el orden R/G/B que conserva la activación nativa del modelo.

Es relevante ahora porque ofrece un paquete de inferencia autocontenido, con pesos en safetensors, código de inferencia incluido, contrato de entrada/salida documentado y evidencia de validación separada del conjunto de test. No es un modelo clínico validado, sino una release orientada a reproducibilidad de software e investigación. La licencia BSD-3-Clause permite uso amplio con atribución, aunque los pesos no están validados para diagnóstico ni para escáneres, tinciones o poblaciones distintas de las del dataset finlandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pix2pix (generador U-Net con discriminador PatchGAN, red generativa condicional image-to-image) |
| Parametros totales | 54.423.811 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, entrada fija de 256×256 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pix2pix descrita en el paper arXiv:1611.07004: un generador U-Net que recibe una imagen condicionante y produce una imagen de destino, entrenado de forma adversaria contra un discriminador PatchGAN que evalúa parches locales de la imagen generada. La implementación de referencia es la de junyanz/pytorch-CycleGAN-and-pix2pix. El autor indica que la arquitectura publicada fue adaptada y entrenada específicamente para este dataset, y que no se trata de un modelo clínico proporcionado por los autores originales.

El entrenamiento se realizó sobre el dataset finlandés de histopatología alojado en Etsin Fairdata (CC BY 4.0), con un protocolo de benchmark documentado en la web del proyecto. La model card no detalla el número de tokens ni la composición exacta del dataset, pero sí indica que el checkpoint se seleccionó sobre la validación completa (5979 teselas) y que los resultados de test se reportan por separado sin intervenir en la selección. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo generativo de imagen. Como innovación destacable, la release conserva el estado completo de inferencia, incluidas estadísticas de BatchNorm y buffers de atención, en safetensors, y verifica que los forwards nativos y del paquete compacto coinciden bit a bit en CPU sobre entradas aleatorias, estructuradas y reales.

## Capacidades

- Traducción imagen a imagen: convierte campo claro sin teñir (RGB, 3 canales) en imagen H&E (RGB, 3 canales) sobre recortes centrales de 256×256 píxeles.
- Inferencia determinista en FP32: `predict_tensor` devuelve el resultado forward sin modificar; la CLI guarda un `.npy` HWC float32 recortado a [0,1] y un `.raw.npy` sin recortar.
- Ejecución en CPU por defecto, con opción `--device cuda` para GPU compatible con PyTorch.
- Sin normalización por imagen ajustada: el contrato de entrada exige convertir los valores almacenados a float32 dividiendo por 255.
- Conservación de metadatos de geometría y generación opcional de PNG RGB a escala fija.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la tinción virtual.

## Casos de uso

- Investigación en tinción virtual: reproducir el benchmark del autor con el mismo dataset, manifiesto y protocolo para comparar métricas LPIPS, SSIM y PSNR de forma consistente.
- Prototipado de pipelines de histopatología computacional: integrar el modelo como paso de preprocesado que genera una aproximación H&E a partir de imágenes sin teñir antes de alimentar un clasificador o segmentador aguas abajo.
- Docencia y formación: ilustrar el funcionamiento de redes pix2pix y de la traducción imagen a imagen en un dominio biomédico con un paquete pequeño (0,2 GB) y ejecutable en CPU.
- Validación de infraestructura de inferencia: usar el contrato de entrada/salida documentado y la comprobación bit a bit para verificar que un despliegue propio reproduce exactamente los resultados del autor.
- Experimentos de aumento de datos: generar pares sintéticos sin teñir/H&E para estudiar su efecto en el entrenamiento de modelos de visión, siempre con validación biológica independiente.
- Reproducibilidad de software científico: servir como artefacto de referencia en publicaciones que necesiten un checkpoint con evidencia de release, procedencia y licencias separadas por componente.
- Pruebas de integración en pipelines de CI: al ser ligero y determinista en CPU, permite tests de regresión de inferencia sin GPU ni descarga de pesos externos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre validación completa (5979 teselas), según la model card:

| Metrica | Valor |
|---|---|
| LPIPS (↓) | 0,202015 |
| SSIM (↑) | 0,689669 |
| PSNR dB (↑) | 24,0667 |

No se han publicado en la información disponible resultados de test ni comparaciones con otros modelos en forma de tabla. Tampoco se proporcionan métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 54,4 millones de parámetros en FP32 el modelo ocupa aproximadamente 218 MB en memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera compatible con PyTorch; el autor solo documenta CPU por defecto y `--device cuda` como opción. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, con margen amplio, incluidas tarjetas de gama baja con suficiente memoria para el lote de inferencia.
- Opciones de despliegue: el paquete incluye `predict.py` e `inference.py` con `load_model`, `prepare_array` y `predict_tensor`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, pix2pix-finland-he se sitúa frente a otras propuestas de tinción virtual basadas en GAN condicionales o en difusión, pero la model card no incluye comparaciones con ellos. La comparación interna del benchmark del autor usa el mismo dataset, marcador, manifiesto y protocolo, y no mezcla protocolos distintos.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| pix2pix-finland-he | 54.423.811 | 256×256 píxeles | BSD-3-Clause | Hugging Face |
| Alternativas de tinción virtual | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No validado para diagnóstico, toma de decisiones clínicas ni uso en escáneres, tinciones o poblaciones de pacientes distintas de las del dataset finlandés.
- Los pesos específicos de un marcador no deben sustituirse por los de otro marcador.
- Las entradas de la galería son fixtures de software comprimidas; la comprobación de forwards no valida precisión biológica ni gradación del marcador.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir estructuras plausibles pero inexistentes en la imagen de entrada.
- Sin sesgos documentados explícitamente, pero el entrenamiento sobre un único dataset finlandés limita la generalización a otras cohortes y equipos de adquisición.
- La licencia BSD-3-Clause aplica a los tensores entrenados; el loader/CLI tiene su propia licencia en `LOADER_LICENSE.txt` y cada archivo de `model_code/` conserva su licencia upstream. Es necesario mantener los avisos y la atribución de datos.
- El dataset subyacente es CC BY 4.0, lo que impone condiciones adicionales de atribución.
- No se incluyen optimizador, scheduler, identificadores de pacientes, manifiestos ni imágenes de tejido en el repositorio.
- La cualificación posterior de adecuación del calendario nativo no se afirma para esta ejecución histórica.
- No hay soporte de texto, tool calling ni agentes; no debe emplearse fuera del contrato de entrada/salida documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasdekerf/pix2pix-finland-he
- Paper de arquitectura: https://arxiv.org/abs/1611.07004
- Implementación original: https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix
- Dataset: https://etsin.fairdata.fi/dataset/4be10dd9-b0f8-401a-a74b-7dfe154d0b38
- Benchmark de tinción virtual: https://thomasdekerf.github.io/virtual-staining-benchmark/
