# wiltodelta/ai-image-detector

## Resumen

`wiltodelta/ai-image-detector` (identificador interno `multi-provider-source-v11`, publicado también como `wiltodelta/raiw-source-classify`) es un clasificador de imágenes orientado a la detección de contenido generado por IA y a la atribución del pipeline de origen. Lo desarrolla el usuario de Hugging Face wiltodelta y se distribuye con licencia Apache-2.0. Resuelve dos problemas: decidir si una imagen es sintética o real y, cuando es sintética, estimar qué familia de proveedor y versión de exportación la ha producido.

El modelo parte de `OwensLab/commfor-model-384` como base y combina una rama de forensia de píxeles de 512 dimensiones sin remuestreo con una rama ONNX de tipo ViT-S/16 a resolución 384 para la atribución de versión y la detección binaria calibrada. Está pensado para ejecutarse solo en CPU, sin PyTorch, con un peso de 61,38 MB, y declara explícitamente que no es un detector de SynthID ni verifica marcas de agua criptográficas.

La relevancia actual viene de su enfoque de clasificación de conjunto abierto (open-set): no solo distingue real de sintético, sino que intenta atribuir proveedor entre diez familias (OpenAI, Google, ByteDance, Flux, Stable Diffusion, Meta, Midjourney, Ideogram, Firefly y xAI) más la clase `unknown`, manteniendo una tasa de falsos positivos declarada del 0 % sobre imágenes no generadas por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: rama de forensia de píxeles (512-d, sin remuestreo) + rama dual ONNX ViT-S/16 a 384 px; basada en `OwensLab/commfor-model-384` |
| Parametros totales | no disponible (peso del artefacto: 61,38 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; resolución de entrada 384 px) |
| Tipos de cuantizacion | no disponible (artefacto ONNX optimizado para CPU; sin listado de cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX sin pickle (`allow_pickle=False`), paquete Python `raiw-source-classify` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador de imágenes de dos etapas. La primera rama opera sobre píxeles sin remuestreo y produce una representación de 512 dimensiones orientada a trazas forenses de compresión, remuestreo y transcodificación. La segunda rama es un ViT-S/16 de doble salida a 384 px, exportado a ONNX, que resuelve simultáneamente la atribución de subfamilia de versión (`version_subfamily`) y la detección binaria calibrada (`synthetic_detected`, `synthetic_probability`). El conjunto se presenta como un artefacto unificado de 61,38 MB ejecutable solo en CPU.

El modelo se construye sobre `OwensLab/commfor-model-384` mediante ajuste fino. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí describe el régimen de evaluación: robustez frente a redimensionado externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador de imágenes. La innovación destacable es la combinación de forensia de píxeles con un transformer visual para atribución de proveedor en régimen de conjunto abierto, con etiquetas que describen pipelines completos de generación y exportación.

## Capacidades

- Clasificación binaria de imágenes: distingue contenido sintético de contenido real con probabilidad calibrada (`synthetic_probability`).
- Atribución de proveedor entre diez familias: `openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly` y `xai`, más la clase `unknown`.
- Atribución de versión de exportación mediante `version_subfamily` (por ejemplo, `openai:gpt_image_1_5`).
- Clasificación de conjunto abierto: admite etiquetas `unknown` cuando el pipeline no encaja en ninguna familia conocida.
- Robustez declarada frente a redimensionado externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor.
- Ejecución solo en CPU con ONNX Runtime y NumPy, sin necesidad de PyTorch.
- CLI con salida JSON, escaneo recursivo de directorios y generación de mapas de calor espaciales de 24x24.
- No soporta tool calling, agentes ni procesamiento de lenguaje; tampoco decodifica ni verifica marcas de agua SynthID.

## Casos de uso

- Moderación de contenido en plataformas: integrado como paso previo al filtrado, el clasificador etiqueta imágenes subidas por usuarios como sintéticas o reales y aporta el proveedor probable, lo que permite aplicar políticas distintas según el origen.
- Verificación periodística: un redactor puede pasar una imagen recibida por el clasificador y obtener una probabilidad calibrada de síntesis junto con la familia de proveedor, como señal adicional antes de la verificación humana.
- Forensia digital y peritaje: la rama de forensia de píxeles y la salida `version_subfamily` permiten documentar el pipeline de exportación probable de una imagen incautada o aportada como prueba.
- Detección de deepfakes y contenido sintético en redes sociales: la robustez declarada frente a recompresión y transcodificación de contenedor lo hace adecuado para imágenes que han pasado por cadenas de recodificación.
- Escaneo masivo de datasets: la CLI con `scan ./dataset` y salida JSON permite auditar corpus de imágenes para separar muestras sintéticas de reales antes de entrenar otros modelos.
- Análisis de procedencia en marketplaces y seguros: detectar imágenes generadas por IA en anuncios o siniestros declarados, con atribución de proveedor cuando sea posible.
- Investigación sobre procedencia de contenido: el mapa de calor 24x24 ayuda a localizar las regiones que más contribuyen a la decisión, útil en estudios de atribución y en la revisión de casos dudosos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) según el `model-index` de la model card.

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-IA + 378 IA) | Tasa de falsos positivos en no-IA (200 trampas) | 0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Recall global de IA (378) | 86,2 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Recall de IA nativa (125) | 95,2 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Recall de IA transcodificada tipo Arena (253) | 81,8 % |
| Sealed Locked Test (4.421 padres) | ROC-AUC (nativo) | 0,9996 |
| Sealed Locked Test (4.421 padres) | Recall de sintético nativo | 97,25 % |

Comparativa de la model card en el benchmark abierto de 578 imágenes (20 detectores):

| Modelo | Licencia | Pesos | CPU ms | FPR no-IA (200) | Recall IA (378) | Proveedor + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,4 MB | 336 ms | 0,0 % | 86,2 % (95,2 % nativo) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

## Requisitos de hardware

- Inferencia solo en CPU: el artefacto ONNX de 61,38 MB no requiere GPU ni PyTorch; funciona con ONNX Runtime y NumPy.
- VRAM estimada: 0 GB (ejecución en CPU); el consumo de memoria RAM es reducido dado el tamaño del artefacto.
- GPU recomendadas: no aplica; no se documenta una ruta GPU.
- ¿Cabe en GPU de consumo? No aplica, al estar diseñado para CPU.
- Despliegue: paquete Python `raiw-source-classify` (`pip install raiw-source-classify`), CLI `raiw-source-classify` con opciones `--json`, `--heatmap` y `scan`, y ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 336 ms por imagen en CPU según la comparativa del autor; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Licencia | Pesos | CPU ms | FPR no-IA | Recall IA | Atribucion de proveedor |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,4 MB | 336 ms | 0,0 % | 86,2 % | Sí, 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |

Frente a `detectra-openfake`, el modelo de wiltodelta obtiene menor recall global (86,2 % frente a 91,5 %) pero añade atribución de proveedor y versión y una licencia Apache-2.0 que permite uso comercial, a diferencia de la CC-BY-NC-4.0 del competidor. Frente a su modelo base `commfor-model-384`, mejora el recall de 57,1 % a 86,2 % con un peso menor (61,4 MB frente a 83 MB). Frente a `Sumsub-ffs-synthetic-2.0`, es mucho más ligero y rápido (336 ms frente a 2.537 ms) y con una tasa de falsos positivos muy inferior (0 % frente a 31,5 %), aunque con recall ligeramente menor.

## Limitaciones y advertencias

- No es un detector de SynthID: no decodifica ni verifica cargas de marcas de agua criptográficas o invisibles; la model card fija `watermark_truth="unknown"`.
- Las etiquetas describen pipelines completos de generación y exportación, por lo que renderizador, geometría, codificación, posprocesado y estado de marca de agua pueden confundirse entre sí.
- La clase `unknown` no implica ausencia de SynthID, y una etiqueta de proveedor no prueba la presencia de SynthID.
- El recall global es del 86,2 % y baja al 81,8 % en imágenes transcodificadas tipo Arena, por lo que hay falsos negativos en contenido sintético recodificado.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el `model-index`).
- No se documentan sesgos demográficos ni de otro tipo; al ser un clasificador de imágenes, el riesgo principal es el error de clasificación y la atribución errónea de proveedor.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de atribución incorrecta cuando el pipeline de exportación no coincide con las familias conocidas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, no detalladas en la model card.
- No se documenta soporte GPU ni cuantizaciones alternativas; el despliegue está pensado para CPU con ONNX Runtime.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/wiltodelta/ai-image-detector
- Hugging Face (espejo): https://huggingface.co/wiltodelta/raiw-source-classify
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- Repositorio GitHub: https://github.com/wiltodelta/raiw-source-classify
- Release de pesos en GitHub: https://github.com/wiltodelta/raiw-source-classify/releases/latest
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
