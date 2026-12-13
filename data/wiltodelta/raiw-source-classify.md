# wiltodelta/raiw-source-classify

## Resumen

`wiltodelta/raiw-source-classify` es un clasificador de imágenes orientado a la detección de contenido generado por IA y a la atribución del proveedor o pipeline de origen. Lo desarrolla el usuario independiente wiltodelta y se distribuye bajo licencia Apache-2.0. El modelo resuelve dos problemas relacionados: determinar si una imagen es sintética (detección binaria) y, cuando lo es, identificar qué familia de generadores la produjo entre diez proveedores (`openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`) más una clase `unknown`, además de estimar la versión o subfamilia de exportación.

Técnicamente no es un modelo de lenguaje: es un clasificador de visión que combina una rama de forense de píxeles de 512 dimensiones sin remuestreo con un ViT-S/16 a resolución 384 en formato ONNX, con doble rama para la atribución de versión y la detección binaria calibrada. Su relevancia actual radica en que ofrece atribución de proveedor y detección de imágenes sintéticas en un paquete muy ligero (61,4 MB) que corre solo en CPU, sin PyTorch ni dependencias de pickle, lo que facilita integrarlo en pipelines de moderación, verificación de contenido o análisis forense.

El modelo se apoya en `OwensLab/commfor-model-384` como modelo base y se publica con un benchmark abierto reproducible de 578 imágenes (200 trampas no-IA y 378 imágenes IA nativas y transcodificadas), además de una evaluación sellada de 4.421 imágenes. No debe confundirse con un detector de marcas de agua criptográficas: no decodifica SynthID ni ningún otro payload invisible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de visión híbrido: rama de forense de píxeles (512-d, sin remuestreo) + ViT-S/16 a 384 px con doble rama ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos ONNX; ejecución en CPU) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de proveedor en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (paquete sin pickle, `allow_pickle=False`); tamaño del repo 4,1 GB, artefacto principal 61,38 MB |

## Arquitectura y entrenamiento

La arquitectura combina dos ramas complementarias. La primera es una rama de forense de píxeles de 512 dimensiones que opera sobre la imagen sin remuestreo, capturando artefactos de compresión, geometría y postprocesado propios de cada pipeline de generación y exportación. La segunda es un ViT-S/16 a resolución 384 en ONNX con doble rama: una dedicada a la atribución de versión (`version_subfamily`) y otra a la detección binaria calibrada de contenido sintético (`synthetic_detected`, `synthetic_probability`). El modelo base es `OwensLab/commfor-model-384`, sobre el que se ha hecho fine-tuning.

El diseño está pensado para robustez ante transformaciones adversas: resize foráneo, recompresión por redes sociales, inpainting localizado y transcodificación de contenedor. Las etiquetas describen pipelines completos de generación y exportación, de modo que el renderizador, la geometría, la codificación, el postprocesado y el estado de marca de agua pueden confundirse entre sí. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplicable a un clasificador de este tipo). El paquete se distribuye sin pickle y se ejecuta con NumPy y ONNX Runtime en CPU, sin requerir PyTorch.

## Capacidades

- Detección binaria de imágenes generadas por IA con probabilidad calibrada (`synthetic_detected`, `synthetic_probability`).
- Atribución de proveedor en régimen open-set entre diez familias (`openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`) más la clase `unknown`.
- Atribución de versión o subfamilia de exportación (`version_subfamily`), por ejemplo `openai:gpt_image_1_5`.
- Robustez ante resize foráneo, recompresión social, inpainting localizado y transcodificación de contenedor.
- Ejecución solo en CPU mediante ONNX Runtime y NumPy, sin PyTorch.
- CLI con salida JSON, escaneo recursivo de directorios y generación de mapas de calor espaciales de 24x24.
- Integración como pipeline `image-classification` de transformers y paquete Python independiente (`raiw-source-classify`).
- No decodifica ni verifica marcas de agua invisibles ni SynthID (`watermark_truth="unknown"`).

## Casos de uso

- Moderación de contenido en plataformas: clasificar imágenes subidas por usuarios para marcar contenido sintético y priorizar revisión humana, aprovechando la baja tasa de falsos positivos (0,0 % sobre 200 trampas no-IA) para no bloquear fotos reales, capturas de pantalla o diagramas.
- Verificación periodística y fact-checking: comprobar si una imagen viral es sintética y, si lo es, atribuir el proveedor probable para orientar la investigación sobre su origen.
- Forense digital y peritaje: analizar evidencias con el mapa de calor espacial de 24x24 para localizar regiones sospechosas e identificar el pipeline de exportación.
- Detección de deepfakes y fraude documental: filtrar imágenes sintéticas en flujos de verificación de identidad o KYC, donde la robustez ante recompresión y transcodificación es crítica.
- Cumplimiento normativo y trazabilidad: etiquetar contenido generado por IA en repositorios y catálogos para cumplir requisitos de transparencia, con atribución de proveedor cuando sea posible.
- Procesamiento masivo en servidores sin GPU: escanear datasets completos con el CLI recursivo en CPU (unos 336 ms por imagen), lo que permite desplegarlo en infraestructura barata o en el edge.
- Investigación sobre procedencia de contenido: estudiar la distribución de generadores en un corpus de imágenes recopiladas, usando la clase `unknown` para cuantificar la cobertura del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime (200 trampas no-IA + 378 IA) | Tasa de falsos positivos en no-IA (200 trampas) | 0,0 % |
| Open 578-Image Multi-Regime | Precision | 100 % |
| Open 578-Image Multi-Regime | Recall global de IA (378) | 86,2 % |
| Open 578-Image Multi-Regime | Recall de IA nativa (125) | 95,2 % |
| Open 578-Image Multi-Regime | Recall de IA transcodificada de Arena (253) | 81,8 % |
| Sealed Locked Test (4.421 padres) | ROC-AUC (nativa) | 0,9996 |
| Sealed Locked Test (4.421 padres) | Recall de sinteticas nativas | 97,25 % |

Comparativa del benchmark abierto de 20 detectores (datos del autor):

| Modelo | Licencia | Pesos | CPU ms | FPR no-IA (200 trampas) | Recall IA (378) | Proveedor + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,4 MB | 336 ms | 0,0 % | 86,2 % (95,2 % nativa) | 10 familias + version |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

## Requisitos de hardware

- Inferencia solo en CPU: el artefacto principal ocupa 61,38 MB y se ejecuta con ONNX Runtime y NumPy, sin necesidad de GPU ni de PyTorch.
- VRAM estimada: no aplica; el modelo está diseñado para ejecución en CPU.
- GPU recomendadas: no necesarias; puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier equipo de consumo, incluidos portátiles y dispositivos de borde, dado su reducido tamaño.
- Opciones de despliegue: paquete Python `raiw-source-classify`, CLI con salida JSON y mapas de calor, pipeline `image-classification` de transformers, ONNX Runtime.
- Latencia: aproximadamente 336 ms por imagen en CPU según el benchmark del autor; el throughput escala con el número de núcleos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros/tamano | Contexto | Rendimiento | Licencia | Atribucion de proveedor |
|---|---|---|---|---|---|
| `wiltodelta/raiw-source-classify` | 61,4 MB | no aplica | FPR 0,0 %, recall 86,2 % | Apache-2.0 | Si (10 familias + version) |
| `s-gehring/detectra-openfake` | 29 MB | no aplica | FPR 0,0 %, recall 91,5 % | CC-BY-NC-4.0 (no comercial) | No |
| `OwensLab/commfor-model-384` | 83 MB | no aplica | FPR 0,0 %, recall 57,1 % | MIT | No |
| `abacusai/Smaug-AI-Image-Detector` | 837 MB | no aplica | FPR 3,5 %, recall 85,2 % | Apache-2.0 | No |

La ventaja diferencial frente a las alternativas es la atribución de proveedor y versión junto con la licencia Apache-2.0, que permite uso comercial. La alternativa con mayor recall (`detectra-openfake`) tiene licencia no comercial y no atribuye proveedor.

## Limitaciones y advertencias

- No es un detector de SynthID ni verifica marcas de agua invisibles: `watermark_truth="unknown"`; la ausencia de etiqueta de proveedor no prueba ausencia de marca de agua, y una etiqueta de proveedor no prueba su presencia.
- Las etiquetas describen pipelines completos de generación y exportación, por lo que renderizador, geometría, codificación, postprocesado y estado de marca de agua pueden confundirse entre sí.
- El recall sobre imágenes transcodificadas (81,8 %) es notablemente inferior al de imágenes nativas (95,2 %), lo que aumenta los falsos negativos en contenido recomprimido.
- La clase `unknown` agrupa tanto imágenes no sintéticas como imágenes de proveedores no cubiertos, lo que limita la interpretación directa de esa etiqueta.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- Riesgo de sesgo derivado de la composición del dataset de entrenamiento, no detallada en la model card; el rendimiento puede degradarse en generadores o pipelines no representados.
- No hay información sobre sesgos demográficos ni sobre robustez ante ediciones adversariales específicas más allá de las transformaciones declaradas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `OwensLab/commfor-model-384` es MIT; conviene revisar las condiciones de ambos.
- Para producción, la detección binaria debe tratarse como señal probabilística y no como prueba definitiva de autenticidad.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Repositorio espejo del detector: https://huggingface.co/wiltodelta/ai-image-detector
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
- Leaderboard interactivo de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- GitHub (releases de pesos): https://github.com/wiltodelta/raiw-source-classify/releases/latest
- Notebook de demostración en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
