# Shawerma/vpysano

## Resumen

Vpysano (Вписано) es un conjunto de dos adaptadores LoRA para edición de texto en escena (scene-text editing) sobre fotografías reales, desarrollado por Shawerma y el equipo de investigación encabezado por Laith Nayal. El proyecto reescribe el texto visible en una imagen para que respete la superficie, la iluminación y la perspectiva del soporte original, en lugar de limitarse a pegar glifos planos. Se publica un checkpoint para ruso y otro para inglés, ambos construidos sobre el modelo base black-forest-labs/FLUX.2-klein-base-9B.

El repositorio no contiene el modelo completo, sino los pesos LoRA (unos 2,0 GB en total) junto con el código de inferencia, la configuración de cada idioma y un benchmark en ruso. La relevancia práctica está en la calidad reportada: en su benchmark ruso de 861 imágenes y 1.073 regiones de texto, Vpysano alcanza un Sen.ACC de 0,849 frente a 0,744 de FLUX.2 sin LoRA, y supera con holgura a alternativas específicas de edición de texto como FLUX-Text o Qwen-Image-Edit.

La licencia declarada es MIT tanto para el repositorio como para la implementación, si bien el modelo base FLUX.2 Klein 9B mantiene sus propios términos de uso que deben revisarse antes de emplearlo en producción o redistribuirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelo base de difusión FLUX.2-klein-base-9B (pipeline image-to-image) |
| Parametros totales | No disponible para los adaptadores; el modelo base es de 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; no disponible el detalle de resolución nativa) |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Ruso e inglés (dos checkpoints independientes) |
| Licencia | MIT (repositorio e implementación); el modelo base FLUX.2 Klein 9B tiene licencia propia |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |
| Tamano del repo | 2,0 GB |
| Tipo de tarea | Image-to-image / edición de texto en escena |

## Arquitectura y entrenamiento

Vpysano no es una arquitectura nueva, sino un par de adaptadores LoRA entrenados sobre FLUX.2-klein-base-9B. El pipeline de inferencia construye automáticamente máscaras, glifos y prompts a partir de las anotaciones de texto objetivo (cadenas y polígonos) suministradas en un JSON, y aplica el adaptador a la escena enmascarada con referencias de glifos. Los dos checkpoints son independientes: el inglés se entrenó con 20.000 actualizaciones del optimizador y el ruso con 10.000, ambos con un tamaño de lote efectivo de 256.

El entrenamiento del checkpoint inglés utilizó 50.000 muestras de AnyWord-3M; el conjunto de datos ruso no se distribuye en esta release. La función objetivo combina MSE de flow-matching y MSE de región enmascarada, con supervisión perceptual regional ODM opcional adaptada de FLUX-Text. Este diseño busca que el texto reescrito herede textura, sombreado y deformación perspectiva de la superficie, en lugar de superponerse como una capa uniforme.

## Capacidades

- Reescritura de texto en escena sobre fotografías reales, adaptando los glifos a perspectiva, iluminación y textura del soporte.
- Edición image-to-image guiada por anotaciones geoespaciales (polígonos) y cadenas de texto objetivo.
- Generación de glifos de referencia en ruso y en inglés según el checkpoint cargado.
- Conservación de la escena original fuera de la máscara editable.
- Compatible con evaluación reproducible mediante máscaras de entrada y salida guardadas con `--save-inputs`.
- Soporte de inferencia determinista (`--deterministic`) para resultados repetibles.
- No dispone de control explícito sobre tipografía, estilo visual o sombras.
- No dispone de tool calling, agentes ni modo de razonamiento extendido, al ser un modelo de imagen.

## Casos de uso

- Localización de señalética y cartelería: reescribir el texto de un cartel fotografiado al ruso o al inglés manteniendo curva del soporte y perspectiva; el Sen.ACC de 0,849 en ruso lo hace viable para revisión humana posterior.
- Traducción de productos en catálogo: sustituir etiquetas y envases en fotografías de producto para mercados rusófonos o anglófonos, con la ventaja de conservar el sombreado original (LPIPS de 0,018 en ruso).
- Enriquecimiento de anuncios o maquetas: cambiar el texto de un mural, valla o escaparate en una imagen publicitaria sin regenerar toda la escena.
- Corrección de erratas en material fotográfico: corregir nombres de marcas o palabras mal escritas en tomas existentes usando el polígono del texto como máscara.
- Generación de datasets sintéticos con texto controlado: producir imágenes de escena con el texto anotado exacto para entrenar modelos OCR o de edición, a partir de las anotaciones JSON.
- Evaluación comparativa de modelos de scene-text editing: usar el benchmark ruso de 861 imágenes y el flujo de evaluación del repositorio para contrastar modelos propios sobre la misma métrica.
- Automatización de pruebas de integración visual: ejecutar la inferencia determinista en pipelines CI para detectar regresiones en calidad de edición (Sen.ACC, NED, LPIPS, FID).

## Benchmarks y rendimiento

Resultados reportados en la model card y en la documentación del repositorio.

Ruso, benchmark Vpysano Russian bench (861 imágenes, 1.073 regiones de texto):

| Modelo | Sen.ACC ↑ | NED ↑ | LPIPS ↓ | FID ↓ |
|---|---:|---:|---:|---:|
| **Vpysano** | **0,849** | **0,958** | **0,018** | 6,420 |
| FLUX.2 sin LoRA | 0,744 | 0,890 | 0,062 | 15,070 |
| FLUX.3 sin LoRA | 0,527 | 0,652 | 0,053 | 11,650 |
| Kandinsky 5.0 I2I Lite SFT | 0,416 | 0,670 | 0,098 | 17,370 |
| FLUX-Text, model_512 | 0,271 | 0,714 | 0,022 | **6,340** |
| Qwen-Image-Edit | 0,035 | 0,136 | 0,073 | 22,360 |

Inglés, AnyText LAION-word (1.000 imágenes, 4.181 regiones de texto):

| Modelo | Sen.ACC ↑ | NED ↑ | LPIPS ↓ | FID ↓ |
|---|---:|---:|---:|---:|
| **Vpysano** | **0,864** | **0,946** | 0,069 | **12,224** |
| FLUX-Text, model_512 (reproducido) | 0,845 | 0,940 | 0,072 | 13,920 |
| FLUX-Text (paper) | 0,841 | 0,940 | 0,072 | 13,850 |
| FLUX-Text, entrenamiento completo (paper) | 0,817 | 0,919 | **0,067** | 12,350 |
| AnyText2 (paper) | 0,791 | 0,910 | 0,173 | 29,760 |
| AnyText (paper) | 0,684 | 0,858 | 0,110 | 21,590 |
| FLUX.2 sin LoRA | 0,542 | 0,642 | 0,197 | 33,090 |
| FLUX.1-Fill (paper) | 0,309 | 0,469 | 0,158 | 33,870 |
| FLUX.3 sin LoRA | 0,251 | 0,343 | 0,159 | 23,350 |
| Qwen-Image-Edit | 0,012 | 0,027 | 0,251 | 79,170 |

Las referencias de paper proceden de FLUX-Text, Tabla 1 (arXiv 2505.03329).

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación del proyecto. Al ser adaptadores LoRA sobre un modelo base de 9B, los requisitos vienen determinados por FLUX.2-klein-base-9B; con precisión completa, un modelo de 9B de difusión suele requerir del orden de 18-24 GB de VRAM, y el LoRA añade una sobrecarga mínima. Cifra orientativa, no confirmada por el autor.
- GPU recomendadas: no disponible de forma explícita. Para un modelo de difusión de 9B en fp16 suelen emplearse A100 40/80 GB o H100; tarjetas consumidoras de 24 GB (RTX 4090, RTX 3090) pueden bastar con técnicas de offload o cuantización del modelo base.
- Cabida en GPU de consumo: plausible con cuantización u offload, pero no documentado por los autores.
- Opciones de despliegue: la model card remite al código propio de GitHub (scripts.infer) y descarga con `hf download`. No se documenta soporte para vLLM, Turnkey, llama.cpp, Ollama ni TGI; son modelos de difusión y el flujo oficial es el script del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / tamaño | Contexto (imagen) | Sen.ACC ruso | Sen.ACC inglés | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Vpysano | FLUX.2-klein-base-9B + LoRA | No disponible | 0,849 | 0,864 | MIT (adaptador) / FLUX.2 Klein 9B | Hugging Face y GitHub |
| FLUX-Text | FLUX.1 + adaptador | No disponible | 0,271 | 0,841 (paper) | No disponible en esta ficha | Paper y código |
| AnyText / AnyText2 | Difusión propia | No disponible | No reportado en ruso | 0,684 / 0,791 (paper) | No disponible en esta ficha | Paper |
| FLUX.2 sin LoRA | FLUX.2-klein-base-9B | No disponible | 0,744 | 0,542 | No disponible en esta ficha | Hugging Face |
| Qwen-Image-Edit | Modelo de edición generalista | No disponible | 0,035 | 0,012 | No disponible en esta ficha | Hugging Face |

La búsqueda web no ha aportado tasas de descarga ni documentación externa adicional sobre Vpysano; las cifras comparativas provienen de los propios benchmarks del autor y de las tablas del paper de FLUX-Text.

## Limitaciones y advertencias

- No existe control explícito de tipografía, estilo visual ni sombras: el resultado hereda el estilo del modelo base y del LoRA.
- Puede producir trazos incompletos, caracteres omitidos o ligeros desalineamientos, especialmente en texto vertical.
- Los adaptadores ruso e inglés están entrenados por separado; no hay un LoRA bilingüe conjunto en esta versión (en desarrollo según los autores).
- El conjunto de datos de entrenamiento en ruso no se publica, por lo que no puede auditarse su composición ni sus sesgos.
- La licencia MIT del repositorio no exime de revisar los términos de FLUX.2 Klein base 9B antes de uso comercial o redistribución.
- El repositorio no contiene el modelo base: sin descargar FLUX.2-klein-base-9B y usar el código de inferencia propio, los pesos no son utilizables.
- El proyecto se publica como release temprana (repositorio creado en diciembre de 2026, cero descargas y cero likes en el momento de la consulta), sin evidencia de validación externa.
- Al operar sobre texto en escena, un fallo de reconocimiento o de anotación (polígonos mal ajustados) puede degradar toda la región editada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Shawerma/vpysano
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Licencia del modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B/blob/main/LICENSE.md
- Página del proyecto: https://nayalaith.github.io/vpysano/
- Código: https://github.com/Nayalaith/vpysano
- Benchmark ruso: https://huggingface.co/datasets/Shawerma/vpysano-russian-bench
- Configuración inglés: https://github.com/Nayalaith/vpysano/blob/main/configs/infer_english.yaml
- Configuración ruso: https://github.com/Nayalaith/vpysano/blob/main/configs/infer_russian.yaml
- Paper FLUX-Text: https://arxiv.org/html/2505.03329v1#S3.T1
- Repositorio FLUX-Text: https://github.com/AMAP-ML/FluxText
- Dataset AnyWord-3M: https://modelscope.cn/datasets/iic/AnyWord-3M/summary
