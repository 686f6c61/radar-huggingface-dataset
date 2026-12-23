# thomas2modyu/LVRAE-B-C

## Resumen

LVRAE-B-C es un checkpoint de autoencoder de representación latente (LV-RAE) desarrollado por thomas2modyu (Siyu Liu y colaboradores) y publicado junto al artículo "Improving Reconstruction of Representation Autoencoder" (arXiv:2602.08620). No es un modelo generativo de lenguaje, sino un codificador-decodificador de imágenes que transforma una imagen de 256×256 píxeles en un latente de 16×16×768 y lo reconstruye.

El modelo se construye sobre un backbone DINOv3 ViT-B/16 congelado al que se añade un encoder residual de seis capas. La variante "C" (Base decoder trained without noise augmentation, Stage I) comparte encoder y espacio latente con LVRAE-B y LVRAE-XL, pero su decoder de 12 capas y dimensión 768 no se ha ajustado sobre latentes perturbados. Esto lo hace especialmente fiel al reconstruir imágenes codificadas, aunque más sensible a errores en el latente.

Su relevancia radica en que sirve como referencia de reconstrucción para la familia LV-RAE y como base para pipelines que necesiten un autoencoder de alta fidelidad en el espacio de representaciones DINOv3, por ejemplo en investigación sobre autoencoders de representación o en la evaluación de modelos de difusión latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder LV-RAE: encoder residual de 6 capas sobre DINOv3 ViT-B/16 congelado + decoder de 12 capas (768-d) |
| Parametros totales | 280.259.795 (checkpoint completo de entrenamiento); 172M corresponden al autoencoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (procesa imágenes) |
| Licencia | No disponible en el repo; el backbone DINOv3 ViT-B/16 se distribuye bajo DINOv3 License |
| Formato de pesos | safetensors (`model.safetensors`, ~0.6 GB) |

## Arquitectura y entrenamiento

LVRAE-B-C es un autoencoder de representación (RAE) que combina un ViT-B/16 de DINOv3 congelado (`facebook/dinov3-vitb16-pretrain-lvd1689m`) con un encoder residual adicional de seis capas. El encoder mapea una imagen RGB de 256×256 a un latente de 16×16×768 (256 tokens de dimensión 768). El decoder, de 12 capas y ancho 768, reconstruye la imagen a partir de ese latente.

El entrenamiento se realizó en dos etapas según el artículo. Este checkpoint corresponde a la Stage I del decoder Base, entrenado sin aumentación de ruido en los latentes. El fichero `model.safetensors` contiene el estado completo del entrenamiento: el autoencoder (172M parámetros), el DINOv3 ViT-B/16 congelado (`teacher_model.*`), la red LPIPS (`lpips.*`) y un discriminador (`discriminator.*`). El código de inferencia carga únicamente los pesos del autoencoder. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un autoencoder).

## Capacidades

- Codificación de imágenes de 256×256 a latentes de 16×16×768 en el espacio de representaciones de DINOv3 ViT-B/16.
- Reconstrucción de imágenes a partir de latentes con alta fidelidad cuando los latentes provienen del propio encoder.
- Compartición de espacio latente con LVRAE-B y LVRAE-XL, lo que permite intercambiar decoders sobre los mismos latentes.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento (thinking) ni procesamiento de audio.
- Uso típico como componente de pipelines de investigación en autoencoders de representación y modelos de difusión latente.

## Casos de uso

- Evaluación de autoencoders de representación: LVRAE-B-C sirve como referencia de reconstrucción fiel (Stage I sin ruido) para medir cuánto degrada un decoder ajustado con ruido la calidad de reconstrucción sobre latentes reales.
- Investigación en modelos de difusión latente: al compartir espacio latente con LVRAE-B y LVRAE-XL, permite comparar el impacto del decoder (Base vs XL, con y sin augmentación de ruido) manteniendo constante el encoder.
- Compresión de imágenes en el espacio de DINOv3: codificar un conjunto de imágenes a latentes de 16×16×768 para análisis, clustering o búsqueda sobre representaciones visuales.
- Reconstrucción de datasets de imágenes: el script `infer_vae.py` permite reconstruir carpetas completas de imágenes y guardar los resultados, útil para auditar pérdidas de información en el pipeline de codificación.
- Base para ajuste fino del decoder: al ser el checkpoint de Stage I, es el punto de partida natural para entrenar variantes con augmentación de ruido (como LVRAE-B) o decoders más grandes (como LVRAE-XL).
- Análisis de sensibilidad a errores en el latente: su mayor sensibilidad a latentes perturbados lo hace útil para estudiar cómo afecta el ruido en el espacio latente a la reconstrucción final.
- Integración en pipelines de visión por computador: como módulo de encode/decode dentro de sistemas que necesiten representaciones latentes compatibles con DINOv3 ViT-B/16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo asociado (arXiv:2602.08620) probablemente incluye métricas de reconstrucción (PSNR, LPIPS, etc.), pero no se proporcionan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autoencoder tiene 172M parámetros; en fp32 ocupa aproximadamente 0,7 GB y en fp16/bf16 unos 0,35 GB. El checkpoint completo de entrenamiento (280M parámetros, ~0,6 GB en disco) incluye módulos adicionales que no se cargan en inferencia.
- Para codificar imágenes se necesita además cargar el DINOv3 ViT-B/16 congelado (aproximadamente 86M parámetros), lo que añade menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; no requiere A100/H100. Funciona en GPUs consumer como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Cabe en GPU consumer sin problema.
- Opciones de despliegue: el repositorio oficial (github.com/modyu-liu/LVRAE) proporciona `infer_vae.py` para reconstrucción por lotes. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un autoencoder de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros (autoencoder) | Latente | Decoder | Entrenamiento del decoder | Licencia |
|---|---|---|---|---|---|
| LVRAE-B-C | 172M | 16×16×768 | 12 capas, 768-d | Sin augmentación de ruido (Stage I) | No disponible |
| LVRAE-B | No disponible | 16×16×768 | No disponible | Con augmentación de ruido | No disponible |
| LVRAE-XL | No disponible | 16×16×768 | No disponible (mayor) | Con augmentación de ruido | No disponible |

Los tres checkpoints comparten encoder y espacio latente; la diferencia principal es el decoder y su régimen de entrenamiento. LVRAE-B-C prioriza fidelidad de reconstrucción sobre robustez a latentes ruidosos, mientras que LVRAE-B y LVRAE-XL están pensados para decodificar muestras de modelos de difusión. No se dispone de datos de benchmarks ni de parámetros completos de las otras variantes en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad a errores en el latente: al no haberse entrenado con augmentación de ruido, el decoder reconstruye mal latentes perturbados. El propio autor recomienda usar LVRAE-B o LVRAE-XL para decodificar muestras de modelos de difusión.
- Licencia no especificada para el checkpoint LVRAE-B-C en el repositorio; el backbone DINOv3 ViT-B/16 está sujeto a la DINOv3 License de Meta, cuyos términos deben revisarse antes de uso comercial.
- El checkpoint `model.safetensors` incluye módulos de entrenamiento (teacher, LPIPS, discriminador) que no son necesarios en inferencia; cargar el fichero completo sin filtrar consume más memoria de la necesaria.
- La codificación requiere descargar los pesos de DINOv3 ViT-B/16, lo que añade una dependencia externa y una licencia adicional.
- No es un modelo generativo ni de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- Al ser un modelo de investigación con 0 descargas y 0 likes en el Hub, no hay evidencia comunitaria de robustez en producción.
- No se especifican el dataset de entrenamiento ni el número de tokens/imágenes vistas, lo que limita la evaluación de sesgos y cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/thomas2modyu/LVRAE-B-C
- Colección de checkpoints LVRAE: https://huggingface.co/collections/thomas2modyu/lvrae
- Checkpoint LVRAE-B: https://huggingface.co/thomas2modyu/LVRAE-B
- Checkpoint LVRAE-XL: https://huggingface.co/thomas2modyu/LVRAE-XL
- Paper: https://arxiv.org/abs/2602.08620
- Código e guía de inferencia: https://github.com/modyu-liu/LVRAE
- Backbone DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
