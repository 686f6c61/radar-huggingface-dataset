# rieger-fr/neuronflow

## Resumen

NeuronFlow es un conjunto de modelos entrenados para generación y segmentación volumétrica de imágenes de microscopía electrónica orientados a conectómica. Lo desarrolla el autor rieger-fr junto con el grupo StructuralNeurobiologyLab, asociado al artículo "NeuronFlow: Volumetric image generation and segmentation for connectomics" (Rieger, Urbanová, Lăcătușu, Mancu y Kornfeld, 2026). El repositorio reúne pesos de segmentación (modelos multi-affinity), autoencoders, modelos de orgánulos y ablaciones, además de modelos de generación y restauración en espacio de vóxeles basados en difusión y flow matching.

El problema que resuelve es la reconstrucción neuronal a escala de volumen: dado un apilamiento de microscopía electrónica, predecir afinidades entre vóxeles para separar membranas y reconstruir neuritas, y complementariamente generar o restaurar vóxeles mediante modelos generativos. Es relevante ahora porque la conectómica requiere tanto precisión de segmentación como datos sintéticos y restauración de artefactos, y este repositorio empaqueta ambas familias de modelos en un único conjunto reproducible.

Los pesos ocupan 82,2 GB en total, aunque la segmentación operativa se descarga en unos 5,9 GB (`runs/multi_aff/*` y `runs/vae_multi_gan/*`). El repositorio está dividido por carpetas con licencias diferentes, lo que condiciona el uso comercial de cada subconjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de segmentación con salida multi-affinity y modelos generativos de difusión / flow matching en espacio de vóxeles; detalles por carpeta en MODELS.md) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de lenguaje descritas) |
| Licencia | other / per-folder: CC BY 4.0 en `runs/`, `banis/`, `banis_scaling/`, `nisb/`, `cremi/`, `fig2c/`, `voxel_diffusion/`, `voxel_flow/`, `gan/` y `organelle_labels/`; CC BY-SA 4.0 cuando se entrenó con datos de NISB; CC BY-NC 4.0 en `fib25/` |
| Formato de pesos | no disponible en la información proporcionada (pesos descargables mediante `hf download`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de cada red. Se documenta que hay tres familias: modelos de segmentación con predicciones de afinidad entre vóxeles (`runs/multi_aff`, con autoencoders asociados en `runs/vae_multi_gan`), modelos de orgánulos y ablaciones dentro de `runs/`, y modelos generativos y de restauración en espacio de vóxeles en `voxel_diffusion/`, `voxel_flow/` y `gan/`. Esta última familia emplea difusión y flow matching, según las etiquetas del repositorio.

El entrenamiento se apoya en conjuntos de datos de conectómica identificables por nombre de carpeta: j0126 y j0251, BANIS, NISB, CREMI y FIB-25. No se han publicado en esta ficha el número de tokens, la composición exacta de los datasets, el número de pasos de entrenamiento ni si se aplicó RLHF o DPO (no aplicable en un modelo de imagen). El detalle por archivo, junto con los datos de entrenamiento y referencias, está en el archivo MODELS.md del propio repositorio.

## Capacidades

- Segmentación de imágenes de microscopía electrónica mediante mapas de afinidad entre vóxeles (pipeline `image-segmentation`).
- Segmentación y etiquetado de orgánulos en los volúmenes j0126 y j0251 (`organelle_labels/`).
- Generación de volúmenes de microscopía electrónica en espacio de vóxeles con difusión (`voxel_diffusion/`).
- Generación de volúmenes con flow matching (`voxel_flow/`).
- Generación y restauración con modelos GAN (`gan/`).
- Restauración de imagen en espacio de vóxeles, orientada a artefactos propios de microscopía electrónica.
- Autoencoders para codificación y reconstrucción de vóxeles (`runs/vae_multi_gan/`).
- Ablaciones y modelos comparativos sobre BANIS, NISB, CREMI, j0126 y FIB-25.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingües.

## Casos de uso

- Reconstrucción de conectomas a gran escala: usar `runs/multi_aff` sobre apilamientos de microscopía electrónica para obtener mapas de afinidad y, a partir de ellos, particiones de neuritas; el flujo de trabajo está documentado en el repositorio de código en GitHub.
- Segmentación con el modelo más ligero: descargar solo `runs/multi_aff/*` y `runs/vae_multi_gan/*` (5,9 GB) en lugar de los 82 GB completos permite desplegar la segmentación en máquinas con menos almacenamiento.
- Generación de datos sintéticos de entrenamiento: emplear `voxel_diffusion/` o `voxel_flow/` para sintetizar volúmenes de microscopía electrónica con etiquetas controladas y ampliar datasets escasos.
- Restauración de adquisiciones de baja calidad: aplicar los modelos de `gan/` o de difusión para recuperar vóxeles degradados por ruido o artefactos de corte antes de pasarlos al segmentador.
- Análisis de orgánulos: usar `organelle_labels/` para localizar y clasificar orgánulos en j0126 y j0251 en estudios de composición subcelular.
- Comparación reproducible de métodos: los modelos de `banis/`, `banis_scaling/`, `nisb/`, `cremi/` y `fig2c/` replican las comparativas del artículo sobre los mismos datos, útiles como referencia en estudios propios.
- Reentrenamiento y escalado: las ablaciones de `banis_scaling/` sirven de base para estudiar el efecto del tamaño de datos o modelo antes de invertir en un ciclo completo de entrenamiento.
- Investigación en neurociencia estructural sin ánimo comercial: `fib25/` permite trabajar sobre FIB-25 con licencia CC BY-NC 4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo (Rieger, Urbanová, Lăcătușu, Mancu y Kornfeld, 2026) y a MODELS.md para las métricas por carpeta.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo concreto elegido y del tamaño de los volúmenes de entrada.
- Almacenamiento: 82,2 GB para el repositorio completo; unos 5,9 GB para el subconjunto mínimo de segmentación (`runs/multi_aff/*` y `runs/vae_multi_gan/*`).
- GPU recomendadas: no disponibles. Al tratarse de segmentación y generación volumétrica en microscopía electrónica, se espera que los modelos con salida 3D requieran GPU con memoria amplia, pero la información no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: descarga de pesos con `hf download` y uso mediante el código de `github.com/StructuralNeurobiologyLab/neuronflow`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la información proporcionada. El propio repositorio incluye comparativas internas frente a los métodos entrenados sobre BANIS, NISB y CREMI (`banis/`, `banis_scaling/`, `nisb/`, `cremi/`, `fig2c/`), pero sin métricas disponibles en esta ficha.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuronFlow (`runs/`) | no disponible | volúmenes de microscopía electrónica | CC BY 4.0 | Hugging Face |
| NeuronFlow (`fib25/`) | no disponible | volúmenes FIB-25 | CC BY-NC 4.0 | Hugging Face |
| Alternativas de segmentación en conectómica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencias heterogéneas por carpeta: `fib25/` es CC BY-NC 4.0 y no permite uso comercial; las carpetas entrenadas con datos de NISB son CC BY-SA 4.0 y obligan a compartir derivados con la misma licencia. El uso comercial del resto (CC BY 4.0) exige atribución.
- La licencia global declarada es "other / per-folder": hay que revisar MODELS.md antes de integrar los pesos en un producto.
- Los modelos de j0126, j0251, FIB-25, BANIS, NISB y CREMI están entrenados sobre dominios concretos de microscopía electrónica; su transferencia a otras modalidades o resoluciones no está documentada.
- Riesgo de alucinación o artefactos de generación: los modelos de difusión, flow matching y GAN pueden producir estructuras morfológicamente plausibles pero inexistentes en el tejido real; no se deben usar como dato sin validación.
- No hay documentación sobre sesgos, idiomas ni contexto porque el modelo no es de texto.
- Tamaño del repositorio: 82,2 GB; descargar sin filtros con `--include` puede consumir mucho espacio y ancho de banda.
- No se han publicado, en esta ficha, cifras de precisión, VRAM mínima ni latencia, por lo que cualquier planificación de producción requiere consultar el artículo y MODELS.md.
- Número de descargas y likes en Hugging Face es 0, lo que indica un repositorio recién publicado (28-29 de diciembre de 2026) sin validación comunitaria aún.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rieger-fr/neuronflow
- Documentación de modelos, datos y referencias (MODELS.md): https://huggingface.co/rieger-fr/neuronflow/blob/main/MODELS.md
- Código de uso: https://github.com/StructuralNeurobiologyLab/neuronflow
