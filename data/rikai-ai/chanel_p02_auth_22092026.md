# rikai-ai/chanel_p02_auth_22092026

## Resumen

CHANEL P02 (Real / Fake) es un paquete de modelos de visión por computador publicado por rikai-ai en Hugging Face, orientado a la detección automática de productos falsificados de la marca Chanel. No es un modelo de lenguaje ni un transformer generativo: combina un detector de objetos YOLO (Ultralytics) para localizar logotipos y una cabeza de clasificación binaria (real frente a falsificado) construida sobre características extraídas de DINOv2 ViT-B/14 reg4 mediante PCA más regresión logística y SVM, junto con una versión legacy basada en MaxViT.

El paquete pesa aproximadamente 0,9 GB e incluye los pesos en formatos `.pt` (PyTorch), `.npz` (NumPy) y `.pth`. La clasificación final se resuelve con una etiqueta binaria (0 = fake, 1 = real) y un umbral de probabilidad de fake mayor o igual a 0,5. El entrenamiento del clasificador más reciente se realizó el 30 de diciembre de 2026 sobre 363 imágenes recortadas (123 falsificadas de 10 productos y 240 reales de 38 productos).

Es relevante porque muestra un patrón creciente de modelos de inspección visual de marca empaquetados como artefactos ligeros con licencia Apache 2.0, reutilizables en pipelines de verificación antifalsificación. Sin embargo, el modelo card está mayoritariamente en vietnamita y no documenta parámetros, contexto ni idiomas, por lo que la información disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (Ultralytics) + clasificador PCA + regresión logística / SVM sobre DINOv2 ViT-B/14 reg4; versión legacy con MaxViT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no gestiona texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), `.npz` (NumPy), `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El paquete contiene tres artefactos diferenciados. Primero, `chanel_p02_v3yolo_best.pt`, un detector YOLO de Ultralytics para localizar logotipos con umbral de confianza 0,25, compartido por ambas versiones del sistema. Segundo, `chanel_p02_dinov2b_head_20261230.npz`, la versión nueva: extrae características con DINOv2 ViT-B/14 reg4 (`timm/vit_base_patch14_reg4_dinov2.lvd142m`, cuyo backbone no está incluido en el repositorio) y aplica una cabeza de clasificación compuesta por PCA, regresión logística y SVM. Tercero, `chanel_p02_maxvit_20261103_042933.pth`, la versión anterior basada en MaxViT, entrenada el 3 de noviembre de 2026.

El preprocesado de la versión nueva recorta según la detección YOLO con un margen del 6 %, rota imágenes verticales a horizontal, redimensiona a 392×392, procesa tanto imágenes en color como en escala de grises y aplica normalización ImageNet. La versión antigua redimensiona a 512×512, hace padding cuadrado con color (85, 85, 85) y aplica también normalización ImageNet. El conjunto de entrenamiento de la versión nueva tiene 363 imágenes recortadas (123 falsificadas de 10 productos, 240 reales de 38 productos), y el fichero final se entrenó sobre el total. No se informa de número de tokens, composición adicional del dataset ni técnicas de RLHF/DPO, al no tratarse de un modelo generativo.

## Capacidades

- Detección de objetos: localización de logotipos Chanel mediante YOLO con confianza mínima 0,25.
- Clasificación binaria: discriminación real frente a falsificado con etiquetas 0 = fake, 1 = real.
- Umbral de decisión calibrado: p(fake) ≥ 0,5 implica clasificación como Fake.
- Procesamiento de imagen color y escala de grises.
- Manejo de orientación: rotación automática de imágenes verticales a horizontal.
- Recorte guiado por detección con margen del 6 % para la versión DINOv2.
- Clasificación mediante ensemble PCA + LR + SVM sobre características congeladas de DINOv2 ViT-B/14 reg4.
- Soporte alternativo con backbone MaxViT para la versión antigua.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de texto o audio.

## Casos de uso

- Verificación antifalsificación en plataformas de comercio electrónico: el sistema detecta el logotipo con YOLO y clasifica real frente a fake con el clasificador DINOv2; adecuado porque se probó con productos ocultos en entrenamiento, lo que refleja generalización a productos no vistos.
- Moderación de marketplaces de segunda mano: integrable en pipelines de publicación de anuncios para rechazar automáticamente artículos con alta probabilidad de falsificación antes de listarlos.
- Auditoría pericial asistida: ayuda a peritos a priorizar revisiones sobre imágenes de producto, con umbral ajustable a p(fake) ≥ 0,5.
- Clasificación masiva de catálogos: la cabeza PCA + LR + SVM es muy ligera y permite procesar lotes grandes de imágenes a coste computacional bajo una vez extraídas las características.
- Control de aduanas y decomisos: análisis rápido de artículos incautados mediante fotografía, usando el detector YOLO para localizar logotipos aunque aparezcan en recortes y orientaciones variables.
- Sistemas de reventa de lujo certificado: verificación previa de producto antes de publicarlo en plataformas de segunda mano verificadas.
- Investigación sobre detección de fraude visual: base metodológica reproducible (YOLO + características congeladas de DINOv2 + clasificador clásico) para comparar con enfoques end-to-end.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandard en la informacion disponible. El model card reporta dos evaluaciones internas:

| Evaluación | Resultado |
|---|---|
| Versión nueva, productos completamente ocultos en entrenamiento (4 particiones) | 8/10 productos Fake detectados de forma estable; 34/38 productos Real clasificados correctamente |
| Versión antigua (división por imágenes 70/15/15) | Real 247/251; Fake 266/271 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete pesa 0,9 GB en disco, pero la cabeza de clasificación PCA + LR + SVM es muy pequeña.
- Backbone DINOv2 ViT-B/14 reg4 (~86 M de parámetros) debe descargarse por separado desde `timm`; su inferencia típica consume entre 1 y 3 GB de VRAM según tamaño de lote y si se ejecuta en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB en adelante, RTX 4090) es suficiente; A100 o H100 no son necesarias pero aceleran el procesamiento en lote.
- Cabe en GPU consumer y también en inferencia sobre CPU para lotes pequeños (ViT-B/14 a 392×392 es asumible en CPU, con mayor latencia).
- Opciones de despliegue: PyTorch y Ultralytics para el detector; el clasificador `.npz` se carga con NumPy/scikit-learn o reimplementando LR/SVM; MaxViT requiere PyTorch. No se documentan integraciones con vLLM, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible; dependen del backbone y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHANEL P02 (Real/Fake) | Detector YOLO + clasificador DINOv2/MaxViT | no disponible | no aplica | Apache 2.0 | Hugging Face, repo 0,9 GB |
| DINOv2 ViT-B/14 (backbone base) | Vision transformer auto-supervisado | ~86 M | no aplica | Apache 2.0 | torch.hub / timm |
| Ultralytics YOLOv8/v11 | Detector de objetos | variable según variante (n, s, m, l, x) | no aplica | AGPL-3.0 / Enterprise | Ultralytics, PyPI |
| MaxViT (timm) | Vision transformer híbrido | variable según variante | no aplica | Apache 2.0 | timm |

No se han identificado en la información proporcionada modelos directamente comparables especializados en autenticación de productos Chanel; la comparativa se limita a los componentes y backbones que el propio paquete utiliza.

## Limitaciones y advertencias

- El model card está redactado en vietnamita; la documentación en castellano o inglés no está disponible.
- El backbone DINOv2 ViT-B/14 reg4 (`timm/vit_base_patch14_reg4_dinov2.lvd142m`) no está incluido en el repositorio y debe descargarse por separado.
- Los conjuntos de entrenamiento son muy reducidos (363 imágenes recortadas en la versión nueva), lo que limita la generalización a nuevos productos, ángulos e iluminación.
- La evaluación de la versión nueva se hizo con productos ocultos, pero sobre 10 productos Fake y 38 Real; 2 de 10 productos Fake no se detectan de forma estable y 4 de 38 Real fallan.
- Riesgo de falsos positivos en productos reales con logotipos atípicos, dañados o en condiciones de imagen no representativas.
- No hay datos de sesgos por etnia, color de piel ni demográficos, pero al tratarse de un clasificador de productos es poco relevante.
- No hay información sobre idiomas, cuantizaciones ni benchmarks externos.
- La licencia Apache 2.0 permite uso comercial, pero el detector YOLO (Ultralytics) puede tener restricciones adicionales (AGPL-3.0 o licencia enterprise) que el autor no detalla; conviene verificar antes de producción.
- El model card no especifica pipeline, tags de idioma ni compatibilidad con frameworks estándar de inferencia, lo que dificulta su integración automatizada.
- No se especifica ningún aviso sobre decodificación, tokenización ni generación textual porque no aplica al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikai-ai/chanel_p02_auth_22092026
- Backbone DINOv2 ViT-B/14 reg4 en timm: `timm/vit_base_patch14_reg4_dinov2.lvd142m` (no disponible como enlace directo desde la información proporcionada)
- Ultralytics YOLO: no disponible (referenciado en el model card sin enlace)
- Repositorios, papers, blogs o demos adicionales: no disponibles en la información proporcionada
