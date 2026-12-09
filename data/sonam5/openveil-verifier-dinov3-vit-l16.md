# Sonam5/OpenVeil-Verifier-DINOv3-ViT-L16

## Resumen

OpenVeil-Verifier-DINOv3-ViT-L16 es un clasificador binario de recortes (crop) que distingue entre "persona" y "no persona", desarrollado por Haiyu Yang y Miel Hostens (Department of Animal Science, Cornell University) como componente del proyecto OpenVeil, una herramienta que detecta, verifica y mosaiciza personas en videos de datasets antes de su publicación. No es un modelo generativo ni un LLM: es un verificador visual de un solo paso que refina las propuestas de un detector de objetos (Grounding DINO) para reducir falsos positivos y falsos negativos en la anonimización de personas.

Técnicamente se compone de un adaptador LoRA (PEFT) de rango 32 y alpha 64 aplicado sobre todas las capas lineales del backbone DINOv3 ViT-L/16 (LVD-1689M) de Meta, más una cabeza MLP propia (1024 → 1024 → 512 → 2) que emite una probabilidad softmax de que el recorte contenga una persona. El repositorio solo distribuye el adaptador y la cabeza: el backbone DINOv3 no se incluye y debe obtenerse por separado desde el repositorio con acceso restringido de Meta.

Su relevancia es práctica: el proyecto OpenVeil se usa para publicar datasets de vídeo con privacidad preservada (en este caso, grabaciones de comportamiento de terneros en dos granjas), y este verificador es la pieza que decide qué cajas se mosaicizan. La política de umbral bajo (p ≥ 0,10) prioriza mosaicos falsos sobre personas no anonimizadas. El modelo es muy pequeño (unos 63 MB de pesos distribuidos) y está pensado para ejecutarse en GPU junto con el resto del pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 (backbone congelado) + adaptador LoRA + cabeza MLP (1024→1024→512→2) |
| Parámetros totales | no disponible (solo se distribuyen el adaptador LoRA y la cabeza; el backbone no se incluye) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 224×224 px) |
| Tipos de cuantización | no disponible (pesos float32 en el repositorio) |
| Idiomas soportados | no disponible (sin capacidades lingüísticas) |
| Licencia | DINOv3 License (derivado de DINOv3; no es Apache-2.0) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `head.safetensors`); sin ficheros pickle |

## Arquitectura y entrenamiento

El modelo es un clasificador de recortes de imagen. El pipeline de inferencia preprocesa cada fotograma redimensionándolo a 1280 px de ancho con interpolación por área y aplicando un round-trip JPEG a calidad 90 para replicar las condiciones de entrenamiento. Después recorta la caja candidata con un 10 % de contexto a cada lado (recortado al fotograma), aplica letterbox a 224×224 sobre gris (114), escala a [0,1] y normaliza con media (0,485, 0,456, 0,406) y desviación típica (0,229, 0,224, 0,225) de ImageNet. El backbone DINOv3 ViT-L/16 con el LoRA produce un embedding de 1024 dimensiones (`pooler_output`) que alimenta la cabeza MLP (Linear 1024→1024, ReLU, Dropout 0,5; Linear 1024→512, ReLU, Dropout 0,25; Linear 512→2) y una softmax cuyo índice 1 es p(persona).

El adaptador LoRA se aplica a todas las capas lineales del backbone (q/k/v/o y proyecciones up/down), con rango 32, alpha 64 y dropout 0,05. El entrenamiento usó aproximadamente 3.700 fotogramas de 1.158 vídeos de las dos granjas (Farm A y Farm B) del dataset de comportamiento de terneros, con recortes extraídos de las grabaciones originales sin mosaicizar (los recortes y fotogramas de entrenamiento no se distribuyen). Los candidatos se generaron con Grounding DINO (prompt `worker. person. cow. calf.`, score ≥ 0,05) y NMS greedy con IoU 0,6, la misma regla que en inferencia; la tabla de candidatos contiene 50.756 recortes. La model card menciona una receta de entrenamiento y un historial de pérdida en `meta.json`, pero no detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica a un clasificador de visión).

## Capacidades

- Clasificación binaria de recortes de imagen: persona frente a no persona, con salida de probabilidad calibrada vía softmax.
- Verificación de cajas propuestas por un detector (Grounding DINO en el pipeline OpenVeil) para filtrar falsos positivos y recuperar personas no detectadas.
- Detección de personas en escenas con animales (terneros, vacas) y personal de granja, entrenado específicamente para ese dominio.
- Integración como etapa intermedia en un pipeline de anonimización por mosaicado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo thinking.
- No tiene capacidades multilingües: es un modelo puramente visual sin entrada de texto.
- API Python vía `openveil.detect.verifier.CropVerifier` con método `score_frames` que devuelve p(persona) por caja.

## Casos de uso

- Anonimización de datasets de vídeo antes de su publicación: el verificador decide qué cajas se mosaicizan, con umbral bajo (p ≥ 0,10) para priorizar la privacidad sobre la conservación de la imagen original. Es el caso de uso principal y el que motivó el modelo.
- Publicación de datasets de comportamiento animal con personal visible: en grabaciones de granjas donde aparecen trabajadores junto a animales, el verificador distingue personas de terneros y vacas, evitando mosaicar animales por error.
- Cumplimiento de privacidad en datasets de investigación: permite liberar material audiovisual bajo requisitos de anonimización (RGPD u otros) sin perder información sobre el comportamiento animal.
- Refinado de detecciones en pipelines de visión: como segunda etapa tras un detector genérico, reduce falsos positivos de "persona" en escenas con ganado y objetos similares.
- Procesado por lotes de archivos de vídeo: al ser un modelo pequeño (adaptador de ~57 MB y cabeza de ~6 MB), puede ejecutarse en GPU de consumo junto con el detector para procesar horas de grabación.
- Auditoría de datasets ya publicados: permite revisar si un conjunto de vídeos contiene personas no anonimizadas antes de redistribuirlo.
- Investigación en privacidad visual: sirve como componente reproducible (checksums SHA256 incluidos) para estudiar el equilibrio entre anonimización y utilidad del dato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye un historial de pérdida de entrenamiento en `meta.json`, pero no reporta métricas como precisión, recall, F1 o AUC frente a alternativas, ni comparaciones con otros verificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa ~57 MB y la cabeza ~6 MB en float32, pero hay que sumar el backbone DINOv3 ViT-L/16 (no incluido) y el detector Grounding DINO del pipeline.
- GPU recomendadas: no especificadas por el autor; por el tamaño del backbone ViT-L/16 se espera que funcione en GPU de consumo modernas, aunque no hay datos publicados de latencia ni throughput.
- Cabe en GPU de consumo: probablemente sí (el adaptador y la cabeza son diminutos), pero el requisito real lo marca el backbone DINOv3 ViT-L/16 y el detector, no este repositorio.
- Opciones de despliegue: uso previsto con la librería OpenVeil (`pip install` con extra `detect`), `transformers` ≥ 4.56 y < 5 (probado con 4.57.1) y `peft` 0.13.2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: `transformers` 5 renombra los módulos de DINOv3, con lo que las claves del adaptador dejan de coincidir y PEFT solo avisa, ejecutando el modelo sin adaptador; OpenVeil rechaza ese adaptador. En Windows, si la descarga falla, el autor sugiere `HF_HUB_DISABLE_XET=1`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVeil-Verifier-DINOv3-ViT-L16 | Clasificador binario de recortes (LoRA + MLP sobre DINOv3 ViT-L/16) | Adaptador + cabeza; backbone no incluido | 224×224 px | DINOv3 License | Hugging Face (38 descargas), backbone con acceso restringido |
| DINOv3 ViT-L/16 (base) | Backbone de visión autosupervisado | no disponible en la información | 224×224 px (típico) | DINOv3 License | Hugging Face, acceso restringido |
| Grounding DINO | Detector abierto por texto | no disponible en la información | imagen + prompt de texto | no disponible en la información | Uso en el pipeline OpenVeil como etapa previa |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia DINOv3 License, no Apache-2.0: los pesos son obra derivada de DINOv3 y heredan sus restricciones de uso; la licencia Apache-2.0 del código de OpenVeil no se aplica a estos pesos. Revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El backbone DINOv3 no se incluye y no hay modelo fusionado: hay que obtenerlo por separado desde el repositorio con acceso restringido de Meta y aceptar su licencia.
- Entrenado con datos de un dominio muy concreto (granjas de terneros, dos explotaciones, cámaras fijas): el rendimiento puede degradarse en otros entornos, cámaras en movimiento, iluminación distinta o escenas urbanas.
- Umbral de decisión bajo (p ≥ 0,10) por diseño: genera mosaicos falsos con frecuencia; no es adecuado si se prioriza conservar la imagen original sobre la privacidad.
- Riesgo de falsos negativos y de alucinación de persona en recortes ambiguos; no se han publicado métricas de precisión o recall que permitan cuantificarlo.
- Sin capacidades de texto, tool calling, agentes ni multilingües; no debe evaluarse como un LLM.
- Incompatibilidad con `transformers` 5: el adaptador deja de aplicarse silenciosamente (solo un aviso de PEFT) y el modelo se ejecuta sin LoRA; usar `transformers` ≥ 4.56 y < 5.
- Los datos de entrenamiento (recortes y fotogramas) no se distribuyen, lo que limita la reproducibilidad completa del entrenamiento.
- Sin resultados de benchmarks publicados: la evaluación en producción debe hacerse con un conjunto propio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sonam5/OpenVeil-Verifier-DINOv3-ViT-L16
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Repositorio de código OpenVeil: https://github.com/Sonam525/OpenVeil
- Dataset de comportamiento de terneros: https://huggingface.co/datasets/Sonam5/Calf-Play-Behavior-Dataset
- DOI del dataset: https://doi.org/10.57967/hf/11689
- Data descriptor (arXiv): https://arxiv.org/abs/2611.21706
- Referencia adicional citada en los tags (arXiv): https://arxiv.org/abs/2508.10104
