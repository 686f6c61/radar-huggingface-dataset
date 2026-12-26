# tysirai/ViT-B-16-CIFAR-100

## Resumen
tysirai/ViT-B-16-CIFAR-100 es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16), publicado por el proyecto TysirAI y derivado de pesos entrenados por Eduardo Dadalto (edadaltocg). Resuelve la tarea de clasificación de imágenes en 100 clases del dataset CIFAR-100, con una precisión declarada de 0,9316 sobre el conjunto de test.

Es relevante porque ejemplifica un patrón de distribución "hosted" de TysirAI: el repositorio no contiene los pesos, sino un grafo que carga externamente el checkpoint de `edadaltocg/vit_base_patch16_224_in21k_ft_cifar100` en un commit fijado (`5cc7bb89`), verificando su SHA-256. La arquitectura es ViT-B/16 de timm, con 86 millones de parámetros, parche de 16x16 y resolución de entrada 224x224 (preprocesado mediante redimensionado bicúbico a 248 y recorte central a 224).

El modelo se publica bajo licencia MIT en pesos (código Apache-2.0), con interfaz Python propia (`tysirai.load`), y su valor práctico reside en la integración de referencia con el runtime TysirAI más que en innovaciones técnicas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch 16x16 |
| Parametros totales | No disponible en la información proporcionada (ViT-B/16 estándar: ~86 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes); texto de etiquetas no especificado |
| Licencia | MIT (pesos), Apache-2.0 (código) |
| Formato de pesos | No almacenados en el repo; carga externa de `pytorch_model.bin` (safetensors en la metadata de HF) |

## Arquitectura y entrenamiento
El modelo es un ViT-B/16 estándar de la librería `timm`, basado en el paper "An Image is Worth 16x16 Words" (Dosovitskiy et al., ICLR 2021, arXiv:2010.11929). Consta de un codificador transformer con atención completa sobre una secuencia de parches de 16x16; la imagen de entrada se preprocesa redimensionando bicúbicamente a 248 píxeles, recortando al centro a 224x224 y normalizando, según el `config.json` del repositorio original.

El entrenamiento tiene tres fases documentadas: preentrenamiento en ImageNet-21k, ajuste en ImageNet-1k y fine-tuning posterior en CIFAR-100 (dataset `tysirai/CIFAR-100@v1`), con validación sobre el mismo split. El autor original es Eduardo Dadalto (repositorio `edadaltocg/detectors`). No se documenta RLHF, DPO ni técnicas de decodificación especulativa; no aplica en un clasificador.

## Capacidades
- Clasificación de imágenes en las 100 clases de CIFAR-100 (clases superconjunto: 20 superclases de 5 clases cada una).
- Salida de logits (`cls:logits`, Tensor(B, C)) y, opcionalmente, probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`, int64).
- Procesamiento por lotes (dimensión B en los tensores de salida).
- Integración directa con el runtime TysirAI mediante `tysirai.load("hf://tysirai/ViT-B-16-CIFAR-100@v1")`.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá de la clasificación de imagen.
- No se documentan capacidades de detección ni segmentación; las salidas son exclusivamente de clasificación a nivel de imagen.

## Casos de uso
- Clasificación de imágenes de bajo nivel en pipelines de investigación: útil para experimentos con CIFAR-100 o datasets de dominio similar, aprovechando la precisión declarada de 0,9316 y la arquitectura ViT-B/16 estándar.
- Prototipado rápido en TysirAI: la API `tysirai.load` permite integrar el modelo en flujos existentes sin descargar manualmente los pesos, ideal para validar pipelines de infraestructura antes de entrenar modelos propios.
- Reproducción de resultados académicos: permite recalcular métricas de ViT-B/16 en CIFAR-100 con el criterio de fidelidad declarado (atol 0,001 en logits) para contrastar implementaciones.
- Verificación de integridad de checkpoints: el chequeo SHA-256 sobre el commit fijado `5cc7bb89` permite validar la procedencia de pesos en auditorías de modelos externos.
- Benchmark de hardware de inferencia en visión: con 224x224 de entrada y 86 M de parámetros, es un punto de referencia reproducible para medir throughput y latencia en GPUs o nodos de cómputo.
- Docencia y formación: ejemplo didáctico de ViT y de un patrón de "modelo hosted" con dependencia externa verificada, apropiado para explicar reproducibilidad y trazabilidad de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks exhaustivos en la información disponible. El único dato numérico reportado es la precisión en CIFAR-100 test:

| Metrica | Valor | Notas |
|---|---|---|
| CIFAR-100 test accuracy | 0,9316 | Protocolo `cls/cifar-100@v1`, 10 000 imágenes; valor heredado de la model card original |
| Fidelidad de logits | atol 0,001, rtol 0 | Sobre 8 imágenes sintéticas de 32x32; coincidencia con la red original de 0,0e+00 |

Advertencia: el checkpoint se seleccionó midiendo la precisión sobre el propio test set (el script `scripts/train.py` de `edadaltocg/detectors` valida en el split de test y conserva los pesos con mejor precisión), por lo que el 0,9316 es optimista.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Como referencia, un ViT-B/16 en fp32 ocupa aproximadamente 350 MB de pesos más activaciones de inferencia; no se proporcionan cifras oficiales.
- GPU recomendadas: no especificadas. Por tamaño, cualquier GPU con ~1-2 GB de VRAM libre en inferencia en fp16 sería suficiente en la práctica, pero no hay datos verificados.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con más de ~2 GB de VRAM, no confirmado por el autor.
- Opciones de despliegue: runtime TysirAI (vía `tysirai.load`, con la nota de que el nodo `cls.HubTimmClassifier@1` requiere la rama principal del repo hasta la próxima versión). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI; son herramientas orientadas a modelos generativos y no aplican a este clasificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Precisión (CIFAR-100 test) | Contexto/entrada | Licencia |
|---|---|---|---|---|---|
| tysirai/ViT-B-16-CIFAR-100 | ~86 M (ViT-B/16 estándar) | Clasificación de imagen (CIFAR-100) | 0,9316 | 224x224 | MIT (pesos), Apache-2.0 (código) |
| edadaltocg/vit_base_patch16_224_in21k_ft_cifar100 | ViT-B/16 | Clasificación de imagen (CIFAR-100) | 0,9316 (origen del valor) | 224x224 | MIT |
| ViT-B/16 en CIFAR-100 sin fine-tuning en ImageNet-21k | ViT-B/16 | Clasificación de imagen (CIFAR-100) | No disponible | 224x224 | No disponible |

El modelo de TysirAI envuelve efectivamente al checkpoint `edadaltocg/vit_base_patch16_224_in21k_ft_cifar100`, por lo que su rendimiento es idéntico al de ese repositorio; la diferencia radica en la interfaz y en el patrón de carga externa.

## Limitaciones y advertencias
- Precisión optimista: el checkpoint se seleccionó sobre el split de test de CIFAR-100, por lo que el 0,9316 sobrevalora el rendimiento esperable en datos nuevos.
- Pesos no incluidos: el repo tiene 0,0 GB y carga `pytorch_model.bin` desde otro repositorio en un commit fijado; requiere conectividad y disponibilidad del repositorio externo (aunque se verifica el SHA-256).
- Sin documentación de datos de entrenamiento: la licencia del dataset de entrenamiento es "none stated".
- Sin soporte de cuantización documentado: no hay GGUF ni formatos ligeros listados.
- Dominio limitado: entrenado para CIFAR-100 (imágenes de 32x32 redimensionadas); no se garantiza buen comportamiento en imágenes fuera de ese dominio.
- Sin capacidades de detección, segmentación, generación ni texto; únicamente clasificación a nivel de imagen.
- Requiere la rama principal del repo TysirAI (posterior a v0.1.6) para el nodo `cls.HubTimmClassifier@1`; hasta la siguiente release puede haber inestabilidad.
- Sesgos conocidos en el modelo base: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de confianza excesiva en etiquetas incorrectas; no se documentan curvas de calibración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-B-16-CIFAR-100
- Repositorio original de pesos: https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar100
- Commit fijado de pesos: https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar100/resolve/5cc7bb891962bc86be8a6a1c4d4235ab6b09e3b7/pytorch_model.bin
- Código original: https://github.com/edadaltocg/detectors
- Paper de ViT: https://arxiv.org/abs/2010.11929
