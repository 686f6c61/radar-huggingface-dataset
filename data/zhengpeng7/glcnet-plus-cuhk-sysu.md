# ZhengPeng7/GLCNet-Plus-CUHK-SYSU

## Resumen
GLCNet-Plus-CUHK-SYSU es un modelo de visión por computador para la tarea de *person search* (búsqueda de personas): dado un recorte de una persona en una imagen de consulta y una galería de imágenes de escena, detecta a todas las personas de la galería y ordena las imágenes según su mejor coincidencia visual con la consulta. Lo desarrolla ZhengPeng7 y corresponde a los pesos del método GLCNet+ descrito en el paper «Contextual Person Search with Extended Identity» (arXiv:2612.44197).

El modelo integra un backbone DINOv3-L y se ha entrenado sobre el split de entrenamiento del dataset CUHK-SYSU (11.206 imágenes, 5.532 identidades) durante 12 épocas. Su relevancia radica en que alcanza resultados muy altos en CUHK-SYSU sin re-ranking en tiempo de test, con 98,7 mAP y 99,0 top-1 sobre galerías de 100 imágenes, y 98,2 mAP y 98,4 top-1 sobre galerías de 500 imágenes.

Se publica como pesos safetensors autocontenidos (backbone DINOv3 incluido) bajo licencia MIT y carga mediante `AutoModel.from_pretrained` con `trust_remote_code=True`, por lo que puede ejecutarse en local sin descargas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv3-L y cabecera GLCNet+ (código personalizado) |
| Parametros totales | 260.240.637 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible; el autor documenta inferencia con pesos en bf16 y float32 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo combina un backbone DINOv3-L (de Facebook Research) con la cabecera del método GLCNet+, orientada a la tarea de person search: detección de todas las personas de la galería, extracción de características de identidad y coincidencia contra la persona de consulta. El pipeline declarado en el Hub es `object-detection` y los tags incluyen `feature-extraction`, `person-search` y `person-re-identification`.

Se entrenó sobre el split de entrenamiento de CUHK-SYSU durante 12 épocas siguiendo el plan de entrenamiento del código de GLCNet+ para ese dataset; los pesos publicados son los guardados en la época 12. No se documenta en la información disponible el número de tokens (no aplica en visión), la composición detallada del conjunto de datos ni el uso de RLHF o DPO. La evaluación oficial se realizó con pesos en bf16 y el ajuste de inferencia por defecto, sin re-ranking en tiempo de test (por ejemplo, sin CBGM); el log de evaluación guardado durante el entrenamiento se generó con pesos float32 bajo autocast bf16 y difiere de la tabla hasta en 0,5 puntos.

## Capacidades
- Búsqueda de personas: dada una consulta (caja sobre una imagen), localiza y ordena candidatos en una galería.
- Detección de personas en imágenes de escena (pipeline de object-detection).
- Extracción de características (feature-extraction) para re-identificación de personas.
- Ranking de imágenes de galería por similitud con la persona de consulta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (modelo de visión).
- Capacidades especiales: pesos autocontenidos con backbone incluido, ejecución offline tras la primera descarga y soporte de bf16 en GPU.

## Casos de uso
- Búsqueda de personas en archivos de videovigilancia: se usa un recorte de la persona de interés como consulta y el modelo detecta y ordena las imágenes de la galería por su mejor coincidencia, lo que permite priorizar candidatos en investigaciones o auditorías de seguridad.
- Re-identificación en múltiples cámaras: extracción de características de identidad para enlazar apariciones de la misma persona entre cámaras y metros, aprovechando que el modelo resuelve galerías de 100 y 500 imágenes con top-1 superior al 98 %.
- Análisis de material de archivo para investigación académica: dado que CUHK-SYSU tiene licencia de uso no comercial, el modelo encaja en estudios de re-identificación y benchmarks sobre person search dentro de entornos de investigación.
- Búsqueda en catálogos de redes de transporte o recintos: recuperación visual de una persona concreta sobre galerías controladas, con rangos de rendimiento medidos en galerías de 100 a 500 imágenes.
- Evaluación comparativa de métodos de person search: uso de los pesos como referencia reproducible en CUHK-SYSU (mAP y top-1) en condiciones declaradas (bf16, sin re-ranking).
- Sistemas de anonimización y control de acceso: verificación de coincidencia visual en flujos internos sobre imágenes propias, con despliegue local gracias a los pesos safetensors autocontenidos.
- Integración en prototipos de visión con Transformers: carga con `AutoModel.from_pretrained` y `trust_remote_code=True`, ejecutable en CPU o GPU con los paquetes `torch`, `torchvision`, `timm` y `transformers`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de CUHK-SYSU (en %, sin re-ranking en tiempo de test, pesos bf16):

| Conjunto de test | mAP | top-1 |
|---|---:|---:|
| CUHK-SYSU (galería de 100 imágenes) | 98,7 | 99,0 |
| CUHK-SYSU (galería de 500 imágenes) | 98,2 | 98,4 |

El log de evaluación guardado durante el entrenamiento (pesos float32 con autocast bf16) difiere de estos valores hasta en 0,5 puntos. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 260.240.637 parámetros, en bf16 los pesos ocupan aproximadamente 0,5 GB, a lo que hay que sumar la memoria de activaciones y lotes de imágenes.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo documenta ejecución en GPU mediante `model.to('cuda')` y inferencia con bf16.
- ¿Cabe en GPU de consumo?: previsiblemente sí por volumen de pesos (del orden de 0,5 GB en bf16), aunque el autor no publica requisitos de VRAM ni latencias medidas.
- Opciones de despliegue: carga nativa con `transformers` (`AutoModel.from_pretrained(..., trust_remote_code=True)`), Hugging Face Inference Endpoints (instala automáticamente `requirements.txt`), y ejecución offline con los pesos del repositorio; no hay vLLM, llama.cpp, Ollama ni TGI documentados por ser un modelo de visión con código personalizado.
- Latencia y throughput estimados: no disponibles.
- Dependencias verificadas: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Resultados en CUHK-SYSU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLCNet-Plus-CUHK-SYSU | Person search con backbone DINOv3-L | 260.240.637 | no disponible | 98,7 mAP / 99,0 top-1 (galería 100); 98,2 mAP / 98,4 top-1 (galería 500) | MIT | Hugging Face, código y demo online |
| Otras variantes GLCNet+ del autor | Person search | no disponible | no disponible | no disponible en la información suministrada | no disponible | listado de modelos en Hugging Face enlazado por el autor |
| Otros métodos de person search (por ejemplo con CBGM) | Person search | no disponible | no disponible | no disponible en la información suministrada | no disponible | no disponible |

No se dispone de resultados comparativos de terceros en la información proporcionada; la model card indica únicamente que los valores tabulados se obtuvieron sin re-ranking como CBGM.

## Limitaciones y advertencias
- Licencia del modelo MIT, pero la del conjunto de datos CUHK-SYSU es de uso no comercial para investigación o educación y sin redistribución; cualquier uso comercial de los pesos debe revisarse frente a las condiciones de los datos de entrenamiento.
- Los resultados publicados no tienen verificación externa (`verified: false` en el model-index).
- El modelo se ha entrenado solo con CUHK-SYSU train (11.206 imágenes, 5.532 identidades), por lo que su generalización fuera de ese dominio no está documentada.
- Riesgo de falsos positivos en re-identificación y sesgos visuales propios de datasets de cámaras de vigilancia; no hay análisis de sesgos publicado.
- Uso de `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa al no ser un modelo generativo de texto, pero sí puede producir emparejamientos erróneos.
- Limitaciones de idioma y longitud de contexto: no disponibles (modelo de visión).
- La evaluación en el log de entrenamiento difiere hasta en 0,5 puntos de los valores finales, por lo que conviene reproducir la evaluación antes de fijar cifras en producción.

## Enlaces
- Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-CUHK-SYSU
- Paper: https://arxiv.org/pdf/2612.44197
- Material suplementario: https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Código: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset CUHK-SYSU: https://github.com/ShuangLI59/person_search
- Paper del dataset CUHK-SYSU (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Xiao_Joint_Detection_and_CVPR_2017_paper.html
