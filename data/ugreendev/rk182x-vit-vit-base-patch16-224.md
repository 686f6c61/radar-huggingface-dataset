# UGREENDEV/RK182X-VIT-vit-base-patch16-224

## Resumen

RK182X-VIT-vit-base-patch16-224 es una conversión a formato RKNN de `google/vit-base-patch16-224`, el Vision Transformer base de Google para clasificación de imágenes en 224x224 píxeles. Lo publica la cuenta UGREENDEV y el artefacto está orientado a la NPU de los SoC Rockchip RK1820 y RK1828, con el runtime RKNN v1.1.0. No es un modelo entrenado desde cero: es un derivado cuantizado de los pesos originales de Google, con la misma arquitectura ViT-Base (12 capas, parches de 16x16) pero optimizado para ejecución en hardware embebido.

El modelo está cuantizado en formato w4a16 (pesos de 4 bits, activaciones de 16 bits) y asignado a 8 núcleos NPU del chip RK1820/RK1828, con una entrada fija de 224x224. El repositorio pesa 0,1 GB, lo que refleja la compresión drástica respecto a los ~330 MB del checkpoint ViT-Base original en precisión completa. La licencia es Apache 2.0, heredada del modelo base, aunque con las restricciones adicionales del toolkit y runtime de RKNN.

Su relevancia práctica es acotada: no aporta mejoras de capacidad respecto al ViT original, sino que ofrece un artefacto listo para desplegar clasificación de imágenes en dispositivos Rockchip RK1820/RK1828 sin requerir conversión propia. Es interesante para quienes desarrollan en esos SoC y necesitan un clasificador de propósito general con inferencia en NPU de baja potencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16x16) convertida a RKNN |
| Parámetros totales | No disponible en la ficha (el modelo base ViT-Base tiene ~86 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión con entrada fija 224x224) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con restricciones del RKNN Toolkit/Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el Vision Transformer descrito en el paper original de ViT (Dosovitskiy et al., 2020): la imagen de entrada de 224x224 se divide en parches de 16x16 (196 tokens más el token de clase), se proyectan linealmente, se suma una codificación posicional y se procesan mediante 12 capas de encoder transformer con atención multi-cabeza, seguidas de una cabeza de clasificación lineal sobre el token [CLS]. El modelo de referencia `google/vit-base-patch16-224` fue preentrenado a gran escala sobre dados de imagen y luego ajustado para clasificación ImageNet-1k, con around 86 millones de parámetros.

La innovación de esta conversión no está en la arquitectura sino en la cadena de cuantización y exportación a RKNN: reducción de pesos a 4 bits, fijación de la resolución de entrada a 224x224 y mapeo a los 8 núcleos NPU de los chips RK1820/RK1828. No hay información en la model card sobre el proceso de calibración, la pérdida de precisión introducida por la cuantización ni sobre ajuste adicional tras la conversión.

## Capacidades

- Clasificación de imágenes en resolución 224x224 con 1.000 clases (etiquetas ImageNet-1k del modelo base).
- Inferencia sobre NPU de los SoC Rockchip RK1820 y RK1828.
- Extracción de representaciones a través del token [CLS] o de los tokens de parche (si el runtime lo expone; no confirmado en la ficha).
- Ejecución local en dispositivo sin conexión a red.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- No dispone de capacidades de detección, segmentación ni OCR más allá de la clasificación de imagen completa.

## Casos de uso

- Clasificación automática de imágenes en cámaras IP o dispositivos de borde con SoC RK1820/RK1828: el modelo se ejecuta en NPU con pesos de 4 bits, reduciendo el consumo energético frente a inferencia en CPU o GPU.
- Etiquetado rápido de lotes de imágenes en placas embebidas: para pipelines de gestión de activos fotográficos en dispositivos sin acelerador gráfico dedicado.
- Filtrado inicial de contenido en aplicaciones IoT con cámara: descarte previo de imágenes irrelevantes antes de enviarlas a un modelo mayor en la nube.
- Automatización industrial de inspección cualitativa: clasificación de productos o piezas fotografiadas en cinta transportadora cuando las categorías coinciden con las clases ImageNet-1k o se ha reentrenado la cabeza.
- Prototipado de sistemas de visión en el borde: base para proyectos que requieran un clasificador de referencia antes de entrenar modelos específicos.
- Educación y demostraciones de despliegue de modelos de visión en NPU Rockchip: el paquete incluye sumas SHA-256, config.json y scripts de descarga reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión Top-1/Top-5 tras la cuantización, ni latencias o throughput en RK1820/RK1828.

## Requisitos de hardware

- Chips soportados: RK1820 y RK1828 (Rockchip), con 8 núcleos NPU asignados en la configuración publicada.
- Runtime: RKNN v1.1.0 y driver correspondiente; verificar con `rknn-smi -v` en dispositivo antes de ejecutar.
- VRAM/RAM: no disponible; el modelo pesa ~0,1 GB en disco y el runtime RKNN no se incluye en el paquete.
- GPU de escritorio: no aplica; el modelo está exportado únicamente en formato RKNN y no se distribuyen pesos en safetensors, GGUF ni PyTorch.
- Cabe en dispositivos embebidos RK1820/RK1828, no en GPU consumer con frameworks estándar.
- Despliegue: exclusivamente vía RKNN Toolkit/Runtime; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Entrada | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UGREENDEV/RK182X-VIT-vit-base-patch16-224 | ViT-Base convertida a RKNN | no disponible (~86 M en base) | 224x224 | W4A16 | Apache 2.0 | Hugging Face (RKNN) |
| google/vit-base-patch16-224 | ViT-Base original | ~86 M | 224x224 | FP32/FP16 | Apache 2.0 | Hugging Face (PyTorch/safetensors) |
| Otros clasificadores ViT convertidos a RKNN en el ecosistema Rockchip | ViT-Base/Large | varía | 224x224 | W4A16 u otras | Apache 2.0 u otras | Hugging Face / centros de recursos Rockchip (no comparados en detalle) |

La diferencia clave frente al ViT original es el formato y el objetivo de despliegue: este repositorio no es utilizable en PyTorch estándar, mientras que el modelo de Google sí. Frente a otras conversiones RKNN no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Solo funciona en chips RK1820 y RK1828 y con el runtime RKNN v1.1.0; no es portable a otros aceleradores ni a GPU de escritorio.
- Como derivado cuantizado a 4 bits, es esperable una degradación de precisión frente al ViT-Base original, aunque no se documenta su magnitud.
- La resolución de entrada está fijada a 224x224; no se admite procesamiento de imágenes de mayor resolución sin adaptación.
- La cuantización w4a16 puede introducir sesgos y errores en clases poco representadas o imágenes fuera de dominio; no hay evaluación publicada.
- Hereda los sesgos del modelo base y de su entrenamiento ImageNet; no hay análisis de sesgo específico.
- Restricciones de licencia: además de Apache 2.0, se aplican las licencias del RKNN Toolkit y del RKNN Runtime, que no se incluyen en el paquete.
- Las sumas SHA-256 deben verificarse (`sha256sum -c SHA256SUMS`) antes del despliegue, según indica la model card.
- No dispone de soporte multilingüe, generación de texto ni capacidades de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VIT-vit-base-patch16-224
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Documentación de la configuración incluida en el repo: directorio `vit-base-patch16-224-224x224-w4a16-8/` (README.md, README_CN.md, config.json, SHA256SUMS)
- Paper de referencia del modelo base ViT: no incluido en la información disponible; el modelo base enlazado es la fuente para referencias.
