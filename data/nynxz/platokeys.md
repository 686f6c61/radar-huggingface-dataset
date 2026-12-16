# nynxz/PlatoKeys

## Resumen

PlatoKeys es un repositorio de pesos de alineación de codificadores cruzados (*cross-encoder keys*) en formato `.safetensors`, desarrollado por el usuario nynxz, destinado a los nodos de ComfyUI **ComfyUI-PlatoKeys** y **ComfyUI-PandorasWorkspace**. No es un modelo generativo en sentido estricto: es un conjunto de matrices de proyección calibradas en forma cerrada (regresión ridge) que permiten sustituir o puentear el codificador de texto de modelos de difusión por otro codificador distinto, o conectar modalidades diferentes (audio, imagen, texto) sin reentrenar el modelo base.

El repositorio está inspirado en el trabajo *Plato's Key* de Stanford Hazy Research y en la Hipótesis de Representación Platónica, que postula que las representaciones internas de distintos modelos convergen en un espacio latente compartido. Aprovechando esa convergencia, las claves permiten, por ejemplo, usar un `Qwen3.5-2B` en lugar del `Qwen3.5-9B` que espera MOSS-Image, o alimentar Z-Image-Turbo con audio hablado sin transcripción previa.

El repositorio ocupa 2,5 GB e incluye cinco subdirectorios (`moss_image/`, `krea2/`, `z_image/`, `cross_modal/` y `ablations/`) con claves de distintos tamaños (desde 13,1 MB hasta 241 MB), acompañadas de métricas de calibración (coseno de tokens, coseno de centroides y R²). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; son matrices de proyección ridge calibradas sobre codificadores existentes) |
| Parametros totales | no disponible (tamaño del repo: 2,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada archivo `.safetensors` contiene una clave de alineación calculada en forma cerrada mediante regresión ridge entre las representaciones de un codificador origen y las de un codificador destino. No hay entrenamiento iterativo ni ajuste fino del modelo base: se extraen activaciones de ambos codificadores sobre un conjunto de prompts y se resuelve la proyección lineal óptima. Las claves pueden operar sobre la última capa (`last`), sobre la capa `hidden(-2)` o sobre concatenaciones de varias capas (por ejemplo, `[21,28,35,42]` en Gemma 4 E4B o `[18,24,30,35]` en Gemma 4 E2B).

El repositorio documenta métricas de calidad de la alineación por clave: similitud coseno de tokens (TokCos), similitud coseno de centroides (CtrCos) y coeficiente de determinación R². Los valores más altos corresponden a la clave `qwen3vl_4b_to_zimage_qwen3_4b_ridge.safetensors` (TokCos 0,9565; CtrCos 0,9672; R² 0,9964), que habilita visión sin entrenamiento sobre Z-Image. Las rutas con cambio de tokenizador (Gemma 4 SentencePiece frente a Qwen BPE) presentan métricas inferiores, con R² entre 0,44 y 0,59. El subdirectorio `ablations/` incluye variantes con Procrustes, normalización (`*_norm`) y PCA, junto con los JSON de métricas de calibración.

## Capacidades

- Sustitución de codificadores de texto en modelos de difusión: permite reemplazar el codificador nativo de MOSS-Image (`Qwen3.5-9B`), Krea 2 (`Qwen3-VL-4B`, 12 capas) o Z-Image / Z-Image-Turbo (`Qwen3-4B`) por codificadores más ligeros (`Qwen3.5-2B`, `Gemma 4 E2B`, `Gemma 4 E4B`).
- Alineación cruzada entre tokenizadores distintos (SentencePiece de Gemma 4 frente a BPE de Qwen).
- Visión sin entrenamiento sobre Z-Image mediante la clave `qwen3vl_4b_to_zimage_qwen3_4b_ridge.safetensors`.
- Audio hablado a imagen sin transcripción previa (ruta `Gemma 4 E4B → Z-Image`).
- Puentes cross-modales de audio ambiental a imagen y de imagen a sonido en una sola pasada, sin transcripción, sin captioning y sin llamada a `generate()` de un LLM (subdirectorio `cross_modal/`, con claves como `clap_env_audio_to_zimage_basis.safetensors`).
- Integración con los nodos Patch CLIP (Plato Key) y Plato Key Encode, con soporte de Visual Fusion y de `CLIPTextEncode` estándar.
- Compatibilidad con `CLIPLoader(type="qwen_image")` de ComfyUI mediante la clave específica `qwen35_2b_comfy_to_qwen35_9b_moss_ridge.safetensors`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes: el repositorio no es un modelo de lenguaje.

## Casos de uso

- Reducción de VRAM en pipelines de MOSS-Image: sustituir el codificador `Qwen3.5-9B` por `Qwen3.5-2B` con la clave `qwen35_2b_to_qwen35_9b_moss_image_ridge.safetensors` (16,8 MB, TokCos 0,8978, R² 0,7486), manteniendo el modelo de difusión intacto y liberando memoria para el UNet o el VAE.
- Krea 2 con codificador alternativo: usar `qwen35_9b_to_qwen3vl_4b_krea2_ridge.safetensors` (241 MB, R² 0,7723) para alimentar Krea 2 con un codificador más fuerte, o la variante `Qwen3.5-2B → Krea 2` (121 MB) cuando prima la velocidad.
- Generación de imagen condicionada por imagen en Z-Image-Turbo: aplicar `qwen3vl_4b_to_zimage_qwen3_4b_ridge.safetensors` (13,1 MB, R² 0,9964) para habilitar entrada visual sin reentrenar el modelo, útil en flujos de edición o fusión de tokens virtuales.
- Generación de imagen a partir de voz: con `gemma4_e4b_4layer_to_zimage_qwen3_4b_ridge.safetensors` (52,5 MB, TokCos 0,9448) se puede condicionar Z-Image con audio hablado sin pasar por un ASR, por ejemplo para ilustrar una locución.
- Sonificación de escenas: las claves de `cross_modal/` permiten convertir audio ambiental (no voz) en imagen y viceversa en una sola pasada, aplicable a prototipos de diseño sonoro o visualización de paisajes sonoros.
- Migración de flujos existentes de ComfyUI: la clave `qwen35_2b_comfy_to_qwen35_9b_moss_ridge.safetensors` está calibrada para el `CLIPLoader(type="qwen_image")` estándar, de modo que se puede cambiar el codificador sin modificar el grafo.
- Evaluación de alineación entre codificadores: los JSON de métricas en `ablations/` permiten comparar TokCos, CtrCos y R² entre rutas y decidir qué compromiso entre tamaño y fidelidad conviene en cada pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio sí publica métricas de calidad de alineación por clave:

| Clave | Ruta | Tamano | Capas | TokCos | CtrCos | R² |
|---|---|---:|---|---:|---:|---:|
| `qwen35_2b_to_qwen35_9b_moss_image_ridge` | Qwen3.5-2B → Qwen3.5-9B | 16,8 MB | last | 0,8978 | 0,8402 | 0,7486 |
| `qwen35_2b_comfy_to_qwen35_9b_moss_ridge` | Qwen3.5-2B (ComfyUI) → Qwen3.5-9B | 16,8 MB | last | 0,8859 | 0,8333 | 0,7371 |
| `gemma4_e4b_4layer_to_qwen35_9b_moss_image_ridge` | Gemma 4 E4B → Qwen3.5-9B | 83,9 MB | [21,28,35,42] | 0,8860 | 0,7638 | 0,5936 |
| `gemma4_e2b_4layer_to_qwen35_9b_moss_image_ridge` | Gemma 4 E2B → Qwen3.5-9B | 50,4 MB | [18,24,30,35] | 0,8556 | 0,7008 | 0,4739 |
| `qwen35_9b_to_qwen35_2b_moss_image_ridge` | Qwen3.5-9B → Qwen3.5-2B | 16,8 MB | last | 0,9433 | 0,9008 | 0,8384 |
| `qwen35_9b_to_qwen3vl_4b_krea2_ridge` | Qwen3.5-9B → Krea 2 | 241 MB | 12-layer | 0,9432 | 0,8798 | 0,7723 |
| `qwen35_2b_to_qwen3vl_4b_krea2_ridge` | Qwen3.5-2B → Krea 2 | 121 MB | 12-layer | 0,9352 | 0,8638 | 0,7412 |
| `gemma4_e4b_12layer_to_qwen3vl_4b_krea2_ridge` | Gemma 4 E4B → Krea 2 | 157,5 MB | 12-layer | — | 0,7454 | 0,5400 |
| `gemma4_e2b_12layer_to_qwen3vl_4b_krea2_ridge` | Gemma 4 E2B → Krea 2 | 94,6 MB | 12-layer | — | 0,7007 | 0,4698 |
| `qwen3vl_4b_to_zimage_qwen3_4b_ridge` | Qwen3-VL-4B → Z-Image | 13,1 MB | hidden(-2) | 0,9565 | 0,9672 | 0,9964 |
| `gemma4_e4b_4layer_to_zimage_qwen3_4b_ridge` | Gemma 4 E4B → Z-Image | 52,5 MB | [21,28,35,42] | 0,9448 | 0,7483 | 0,5617 |
| `gemma4_e2b_4layer_to_zimage_qwen3_4b_ridge` | Gemma 4 E2B → Z-Image | 31,5 MB | [18,24,30,35] | 0,9314 | 0,6884 | 0,4422 |

## Requisitos de hardware

- VRAM adicional para las claves: despreciable. Las claves más pequeñas ocupan 13,1 MB y las mayores 241 MB; se cargan en CPU o GPU junto con el codificador y no requieren memoria significativa.
- VRAM dominante: la del codificador origen y el modelo de difusión destino. Sustituir `Qwen3.5-9B` por `Qwen3.5-2B` reduce la huella del codificador; las rutas con `Gemma 4 E2B` o `E4B` son las más ligeras.
- GPU recomendadas: no disponible en la documentación. Al ejecutarse dentro de ComfyUI, las claves funcionan sobre cualquier GPU compatible con los modelos base (MOSS-Image, Krea 2, Z-Image).
- Cabe en GPU de consumo: sí, siempre que el modelo de difusión y el codificador elegidos quepan; las claves en sí no condicionan el requisito.
- Opciones de despliegue: ComfyUI con los nodos **ComfyUI-PlatoKeys** o **ComfyUI-PandorasWorkspace**. Los archivos se colocan en `ComfyUI/models/plato_keys/` o `ComfyUI/models/pandora_keys/` (ambos nodos descubren claves de forma recursiva).
- Latencia y throughput: no disponibles. Al ser una proyección lineal, el coste añadido por la clave es una multiplicación de matrices de dimensión reducida, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. PlatoKeys no es un modelo de lenguaje ni un modelo de difusión, sino un conjunto de claves de alineación entre codificadores; no se han identificado alternativas equivalentes en la información proporcionada. Como referencia de la técnica, el repositorio cita el trabajo *Plato's Key* de Stanford Hazy Research.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere ComfyUI y los nodos ComfyUI-PlatoKeys o ComfyUI-PandorasWorkspace, además del codificador origen y del modelo destino.
- Las métricas de alineación no son uniformes: las rutas con cambio de tokenizador (Gemma 4 frente a Qwen) bajan a R² entre 0,44 y 0,59, lo que implica pérdida de fidelidad en la representación.
- Las claves están calibradas sobre prompts concretos; no se documenta su comportamiento fuera de esa distribución ni con prompts muy largos o en idiomas distintos del inglés.
- La model card no especifica idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 37 likes en el momento de la consulta, y fue creado en noviembre de 2026; se trata de un proyecto muy reciente y poco validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base sobre los que operan las claves (MOSS-Image, Krea 2, Z-Image, Qwen, Gemma) tienen sus propias licencias que deben verificarse por separado.
- La información sobre `cross_modal/` está truncada en la model card; no se dispone de la tabla completa de claves ni de sus métricas.
- No se documentan sesgos, tasas de alucinación ni comportamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nynxz/PlatoKeys
- ComfyUI-PlatoKeys: https://github.com/Nynxz/ComfyUI-PlatoKeys
- ComfyUI-PandorasWorkspace: https://github.com/Nynxz/ComfyUI-PandorasWorkspace
- Blog de Stanford Hazy Research sobre Plato's Key: https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
