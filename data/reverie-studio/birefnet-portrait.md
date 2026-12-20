# reverie-studio/BiRefNet-portrait

## Resumen

BiRefNet-portrait (Reverie mirror) es una copia espejo, byte a byte, del modelo ZhengPeng7/BiRefNet-portrait, publicada por el usuario reverie-studio en el Hub de Hugging Face. No se trata de un modelo nuevo ni de un fine-tune adicional: el repositorio conserva los mismos ficheros, pesos y licencia que el original, con el único propósito de que el servicio Mirage de Reverie descargue todos sus modelos desde un único punto. El autor original del modelo es ZhengPeng7 y todo el crédito le corresponde.

BiRefNet (Bilateral Reference Network) es una arquitectura de segmentación de imagen de alta precisión orientada a la extracción de primer plano y matting de alta calidad, con una variante específica para retratos ("portrait"). El checkpoint cuenta con aproximadamente 220,7 millones de parámetros en pesos safetensors y un tamaño de repositorio de 0,9 GB. Al ser una copia sin modificar, sus capacidades, rendimiento y limitaciones son exactamente las del modelo original.

Su relevancia ahora es operativa más que técnica: sirve como espejo fiable para despliegues que necesitan reproducibilidad y una única fuente de descarga, manteniendo la licencia MIT del original y la compatibilidad con endpoints. No incluye información adicional sobre idiomas, pipeline declarado ni resultados de benchmarks en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network), red de segmentacion de imagen; codigo en `birefnet.py` y `BiRefNet_config.py` |
| Parametros totales | 220.700.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con `custom_code` |

## Arquitectura y entrenamiento

BiRefNet es una red neuronal convolucional/transformer híbrida diseñada para segmentación de imagen de alta resolución y matting, que emplea referencias bilaterales para refinar los bordes y la separación entre primer plano y fondo. La variante "portrait" está especializada en retratos humanos, donde la precisión en el contorno de pelo, piel y ropa es crítica. El repositorio incluye el código de inferencia (`birefnet.py`, `handler.py`) y la configuración (`config.json`, `BiRefNet_config.py`), lo que indica que requiere `trust_remote_code` para cargarse.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de segmentación). Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura BiRefNet. Al ser un espejo, el entrenamiento es idéntico al del modelo original ZhengPeng7/BiRefNet-portrait.

## Capacidades

- Segmentación de imagen de alta precisión orientada a retratos (extracción de primer plano y matting).
- Generación de máscaras de alta calidad con bordes refinados, adecuada para recorte de personas.
- Inferencia sobre imágenes individuales mediante el código incluido (`handler.py`, `birefnet.py`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica / no disponible.
- Capacidades especiales: matting de retrato; no se documentan modos de visión general, audio ni thinking.

## Casos de uso

- Recorte automático de retratos para fondos de perfil: el modelo genera una máscara precisa del sujeto que permite sustituir el fondo en flujos de edición de imagen o generación de avatares.
- Eliminación de fondo en productos de e-commerce con personas: útil para catálogos donde se requiere separar al modelo del fondo manteniendo bordes limpios en pelo y ropa.
- Preprocesado para pipelines de visión por computador: la máscara de primer plano puede alimentar etapas posteriores de reidentificación, análisis de pose o segmentación semántica.
- Edición fotográfica y retoque: integración en herramientas que aplican desenfoque de fondo (bokeh sintético) o cambios de color selectivos sobre el sujeto.
- Generación de contenido para vídeo/streaming: extracción de retrato como paso previo a la composición sobre fondos virtuales.
- Investigación en matting y segmentación: el checkpoint sirve como referencia reproducible (con checksums SHA256) para comparar métodos de segmentación de retratos.
- Despliegue en servicios con descarga centralizada: al ser un espejo, encaja en infraestructuras que exigen una única fuente de modelos (servicio Mirage de Reverie).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 220,7 M de parámetros en safetensors y un repo de 0,9 GB, la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, más memoria para la imagen de entrada y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer modernas (por ejemplo, RTX 3060/4070/4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos ~2-4 GB de VRAM libre, aunque no se confirma en la documentación.
- Opciones de despliegue: carga vía `transformers` con `trust_remote_code=True` usando el `handler.py` incluido; compatible con endpoints; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-portrait (Reverie mirror) | 220,7 M | no disponible | Segmentacion/matting de retratos | MIT | Hugging Face (espejo) |
| ZhengPeng7/BiRefNet-portrait (original) | 220,7 M | no disponible | Segmentacion/matting de retratos | MIT | Hugging Face |
| Otros modelos de matting/segmentacion | no disponible | no disponible | Segmentacion de imagen | no disponible | no disponible |

El único comparable documentado en la información es el modelo original ZhengPeng7/BiRefNet-portrait, del que este repositorio es copia exacta (mismos pesos, mismos ficheros, checksums en `SHA256SUMS`). No se dispone de datos de otros modelos de segmentación para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores originales; para citas o soporte debe referenciarse ZhengPeng7/BiRefNet-portrait.
- Especializado en retratos: su rendimiento en otros dominios (paisajes, objetos, escenas) no está garantizado por la información disponible.
- Requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisar `birefnet.py` y `handler.py` antes de desplegar.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling ni capacidades de agente.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí puede producir máscaras incorrectas en imágenes con oclusiones, fondos complejos o iluminación adversa (no documentado explícitamente).
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia; el repositorio incluye los ficheros de licencia originales sin cambios.
- No se documentan sesgos conocidos, limitaciones de idioma ni restricciones adicionales en la información proporcionada.
- La fecha de creación del repositorio (2026-12-20) y el contador de descargas (0) indican un espejo reciente con poca validación comunitaria.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/reverie-studio/BiRefNet-portrait
- Modelo original: https://huggingface.co/ZhengPeng7/BiRefNet-portrait
- Commit original referenciado: `b6561965a70070d9143fd9e558f6ca3c481510db`
- Ficheros de verificación incluidos: `SHA256SUMS`, `ORIGINAL_README.md`
