# StudioYebisu-ship-it/OmniSAM

## Resumen

OmniSAM es una cabeza de matting (refinamiento de máscaras) denominada `OmniAlphaFusionHead` (variante `v2_bn_aspp`) con 4.632.044 parámetros, desarrollada por StudioYebisu-ship-it. No es un modelo autónomo: es el componente entrenado de la canalización OmniSAM, un pipeline de segmentación y matting de imagen y vídeo construido sobre BEN3, SAM 3.1 y Molmo3-4B. Su función es convertir máscaras gruesas en un canal alfa de alta calidad y un primer plano RGB "straight" (sin premultiplicar), usando características del decodificador BEN3 y una máscara objetivo aproximada como entradas.

El modelo resuelve el problema del matting de precisión en escenarios con distractores solapados y en secuencias de vídeo, donde los segmentadores de caja abierta (SAM 3.1) o los matteadores guiados (BEN3) producen fugas de fondo o bordes poco definidos. Para ello incorpora un estado temporal (ConvGRU de 128 canales a resolución 1/4) que propaga información entre fotogramas y una pila espacial de 15 canales que combina RGB, logits de máscara objetivo y distractor, banda de trimap, hipótesis de BEN3, matte base guiado, alfa previo, validez del fotograma anterior y diferencia RGB entre fotogramas.

Es relevante porque se publica como un componente ligero y aislado (Apache-2.0) que puede cargarse directamente sobre las features de BEN3, integrarse en ComfyUI mediante los nodos de OmniSAM, y evaluarse con métricas de matting estándar (SAD, MSE, Grad, DistractorLeak, dtSSD) frente a SAM 3.1 y BEN3. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB (los pesos se empaquetan en local con `omnisam pack`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `OmniAlphaFusionHead` (v2_bn_aspp): encoder convolucional con ASPP, ConvGRU temporal, BatchNorm; no es un transformer |
| Parámetros totales | 4.632.044 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa fotogramas individuales con estado temporal) |
| Tipos de cuantización | FP32 en el checkpoint publicado (incluye estadísticas BatchNorm); el pack unificado almacena la cabeza en FP16 con estadísticas BatchNorm en FP32 |
| Idiomas soportados | no disponible (modelo de imagen/vídeo, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`omni_alpha_fusion_v1.safetensors`, 18.578.552 bytes, FP32) |

## Arquitectura y entrenamiento

La cabeza es una red convolucional con encoder de anchuras 24, 64, 128 y 192 canales (de resolución completa hasta 1/8), que recibe una pila espacial de 15 canales y características de BEN3 a resolución 1/2 (64 canales) y 1/4 (256 canales). Los 15 canales de entrada son: RGB (3), logits de máscara objetivo y distractor (2), banda de trimap (1), hipótesis de BEN3 (3), matte base guiado (1), alfa previo (1), validez del fotograma anterior (1) y diferencia RGB entre fotogramas (3). Un ConvGRU de 128 canales a resolución 1/4 mantiene el estado temporal entre fotogramas y produce como salidas el alfa, el primer plano RGB straight y el siguiente estado oculto. La cabeza opera con buckets de 512, 768 y 1024 píxeles.

El entrenamiento consistió en 2.300 pasos en dos etapas: 1.800 pasos a 512 px y 500 pasos a 512 y 768 px. Se usaron 1.755 imágenes de entrenamiento y 200 de validación procedentes de AIM-500, P3M-10K y AM-2K. Las máscaras gruesas de supervisión se generaron con SAM 3.1 real sobre fotos originales, con máscaras simuladas sobre composiciones sintéticas y con algunas máscaras sembradas por BEN3. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Segmentación y matting de imagen: convierte máscaras gruesas en alfa de alta calidad y primer plano RGB straight.
- Matting de vídeo: mantiene coherencia temporal mediante el estado ConvGRU y la diferencia RGB entre fotogramas.
- Manejo de distractores: la pila de entrada incluye logits de distractor y una banda de trimap que reducen la fuga de fondo (métrica DistractorLeak).
- Refinamiento guiado por BEN3: consume características del decodificador BEN3 a dos resoluciones.
- Integración con SAM 3.1 y Molmo3-4B dentro del pipeline OmniSAM (la cabeza por sí sola no ejecuta estos modelos).
- Soporte de buckets de resolución 512, 768 y 1024.
- Integración en ComfyUI mediante los nodos de ComfyUI-OmniSAM y ComfyUI-BEN3.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades lingüísticas: es un componente puramente visual.

## Casos de uso

- Eliminación de fondo en fotografía de producto: la cabeza refina la máscara gruesa de SAM 3.1 sobre la foto original y produce un alfa limpio con borde definido, adecuado para catálogos y fichas de e-commerce donde se requiere primer plano RGB straight sobre fondo transparente.
- Rotoscopia y postproducción de vídeo: con el estado ConvGRU y la diferencia entre fotogramas, mantiene la coherencia del alfa en clips de tres fotogramas o más, reduciendo el parpadeo (dtSSD) frente a un matteador por fotograma independiente.
- Composición con distractores solapados: en escenas con objetos que se cruzan, la entrada de logits de distractor y la métrica DistractorLeak permiten separar el sujeto objetivo de objetos similares en primer plano.
- Automatización de pipelines en ComfyUI: los nodos de OmniSAM permiten encadenar segmentación, matting y exportación dentro de un grafo de ComfyUI, útil para estudios que procesan lotes de imágenes o clips sin escribir código.
- Generación de datasets de matting sintético: las máscaras simuladas sobre composiciones sintéticas empleadas en el entrenamiento sugieren su uso para aumentar datos de entrenamiento de otros matteadores con pares alfa/RGB de alta calidad.
- Investigación en matting guiado por features: al ser una cabeza pequeña y aislada con API Python (`OmniAlphaFusionHead`, `build_fusion_inputs`), sirve como banco de pruebas para comparar estrategias de fusión de features de BEN3, trimap y estado temporal.
- Sustitución de fondo en tiempo casi real en vídeo corto: con buckets de 512 px y un modelo de 4,6 M de parámetros, el coste de la cabeza es bajo frente a los modelos upstream (SAM 3.1, BEN3, Molmo3-4B), lo que permite iterar sobre el refinamiento sin reejecutar la segmentación completa.

## Benchmarks y rendimiento

Los resultados de validación (200 muestras por split, usados durante la iteración v2, por lo que son métricas de selección y no un test imparcial) son los siguientes. Menor es mejor. `single` usa fotos originales con confirmación de primer plano de SAM 3.1; `multi` usa composiciones con distractores solapados; `video` usa clips sintéticos de tres fotogramas con transformación afín seguidos por SAM 3.1. SAD es el error absoluto de alfa sumado dividido por 1000 a 512 x 512; Grad es el error medio absoluto de magnitud de gradiente Sobel.

| Split | Métrica | SAM 3.1 | BEN3 | Baseline guiado | OmniSAM v2 |
|---|---|---:|---:|---:|---:|
| single | SAD | 7,390 | 4,738 | 4,522 | **3,996** |
| single | MSE | 0,00879 | 0,01096 | 0,01008 | **0,00712** |
| single | Grad | 0,00730 | 0,00687 | 0,00612 | **0,00497** |
| multi | SAD | 9,295 | 31,713 | 4,384 | **4,044** |
| multi | MSE | 0,02435 | 0,11407 | 0,01143 | **0,00889** |
| multi | Grad | 0,01042 | 0,00901 | 0,00724 | **0,00591** |
| multi | DistractorLeak | 0,00470 | 0,10628 | 0,00305 | **0,00073** |
| video | SAD | 7,673 | 23,143 | 4,113 | **3,445** |
| video | MSE | 0,02425 | 0,08154 | 0,01022 | **0,00698** |
| video | Grad | 0,01063 | 0,00818 | 0,00666 | **0,00522** |
| video | DistractorLeak | 0,00332 | 0,10832 | 0,00394 | **0,00145** |
| video | dtSSD | 0,0915 | 0,1326 | 0,0663 | **0,0533** |

La model card menciona además una evaluación sobre un split de test no tocado (200 imágenes no vistas: 100 de P3M-500-P y 100 de AM-2K shard 00001, semilla 99999, sin solapamiento con las 1.955 muestras de entrenamiento/validación por SHA-256 del RGB decodificado), ejecutada en una NVIDIA RTX PRO 6000 Blackwell a 512 x 512. Los valores numéricos de esa tabla no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para la cabeza: 4,6 M de parámetros en FP32 ocupan unos 18,6 MB de pesos; el consumo real de memoria lo dominan las activaciones y los modelos upstream (SAM 3.1, BEN3, Molmo3-4B), no la cabeza.
- El pack unificado `weights/omnisam_v1_unified.safetensors` ocupa aproximadamente 5,29 GiB e incluye Molmo3-4B en INT8 ConvRot (bloques desde el índice 28 descartados), el puente Plato's Key en FP16, SAM 3.1 Multiplex en FP8 en el tronco ViTDet y FP16 en el resto, BEN3 en FP16 y la cabeza de fusión en FP16 con estadísticas BatchNorm en FP32.
- GPU recomendadas: la evaluación de la model card se ejecutó en una NVIDIA RTX PRO 6000 Blackwell; por el tamaño del pack (5,29 GiB) es plausible en GPUs de consumo con 8-12 GB o más, aunque la información disponible no detalla requisitos mínimos oficiales.
- Cabe en GPU de consumo: sí, el pack completo de 5,29 GiB es compatible con GPUs de 8 GB o más; la cabeza sola es trivial.
- Opciones de despliegue: ComfyUI (nodos ComfyUI-OmniSAM y ComfyUI-BEN3), CLI (`omnisam pack`, `scripts/download_assets.py`), API Python (`OmniAlphaFusionHead`, `build_fusion_inputs`, `head(x_spatial, ben3_feat_half, ben3_path1, h_prev)`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniSAM (cabeza de fusión) | 4,63 M | buckets 512/768/1024 | Refinamiento de máscaras con features BEN3 y estado temporal | Apache-2.0 | Hugging Face + repo ComfyUI |
| SAM 3.1 | no disponible | no disponible | Segmentación promptable de caja abierta | no disponible | Upstream, referenciado en la model card |
| BEN3 | no disponible | no disponible | Matting guiado por trimap | no disponible | Upstream, referenciado en la model card |
| Molmo3-4B | ~4 B (INT8 ConvRot en el pack) | no disponible | Modelo multimodal usado como puente en el pipeline | no disponible | Upstream, referenciado en la model card |

En las métricas de validación, OmniSAM v2 supera a SAM 3.1, BEN3 y al baseline guiado en SAD, MSE, Grad y DistractorLeak en los splits single, multi y video, y en dtSSD en el split de vídeo. BEN3 muestra fugas de distractor muy superiores (0,10628 en multi y 0,10832 en video) frente a OmniSAM (0,00073 y 0,00145).

## Limitaciones y advertencias

- La cabeza no es un modelo autónomo: requiere las features del decodificador BEN3 y una máscara objetivo gruesa; los pesos de SAM 3.1, BEN3 y Molmo3 no se incluyen en el repositorio.
- Los resultados de validación son métricas de selección usadas durante la iteración v2, no una evaluación imparcial; la tabla del split de test no tocado no incluye valores numéricos en la información disponible.
- El nombre `v1` del archivo `omni_alpha_fusion_v1.safetensors` no corresponde a la arquitectura: los pesos son de la variante `v2_bn_aspp`, lo que puede inducir a error en la gestión de versiones.
- Los datasets de entrenamiento (AIM-500, P3M-10K, AM-2K) tienen sus propios términos de uso; deben revisarse antes de reutilizar sus datos.
- Riesgo de alucinación y sesgos: no aplica en el sentido lingüístico, pero el modelo puede producir alfa incorrecto en escenas fuera de la distribución de entrenamiento (fotos de producto, retratos y composiciones sintéticas) o en resoluciones fuera de los buckets 512/768/1024.
- El estado temporal ConvGRU está diseñado para secuencias cortas (clips de tres fotogramas en la evaluación); su comportamiento en secuencias largas no está documentado.
- El repositorio muestra 0 descargas y 0 likes, sin validación comunitaria independiente; el tamaño de 0.0 GB indica que el pack unificado se genera en local.
- Licencia Apache-2.0 para los pesos de la cabeza; el uso comercial del pipeline completo queda sujeto a las licencias de los modelos upstream (SAM 3.1, BEN3, Molmo3), no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/StudioYebisu-ship-it/OmniSAM
- Repositorio ComfyUI-OmniSAM: https://github.com/yebisu0529-ship-it/ComfyUI-OmniSAM
- README del proyecto: https://github.com/yebisu0529-ship-it/ComfyUI-OmniSAM#readme
- ComfyUI-BEN3: https://github.com/yebisu0529-ship-it/ComfyUI-BEN3
- Dataset AIM-500: https://huggingface.co/datasets/nobg/AIM-500
- Dataset P3M-10K: https://huggingface.co/datasets/nobg/P3M-10K
- Dataset AM-2K: https://huggingface.co/datasets/nobg/am2k-rgba
