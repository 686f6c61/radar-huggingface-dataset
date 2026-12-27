# OmarHelmy/fair-rooftop

## Resumen
`OmarHelmy/fair-rooftop` (denominado fAIr RoofTop en la model card) es un modelo de clasificación de imágenes que asigna el material del tejado a una huella de edificio ya conocida, a partir de ortofotografía RGB de dron o aérea en zoom 19 o 20. Lo publica el usuario OmarHelmy de Hugging Face en el contexto del proyecto HOTOSM-fAIr-RoofTop de Omdena, orientado a cartografía humanitaria en zonas de rápido crecimiento urbano. El modelo no detecta edificios: recibe la huella como entrada y la clasifica en una de seis clases: metal, hormigón, teja, paja (thatch), chapa (sheeting) u "other".

Se trata de un modelo base de ~22 millones de parámetros construido sobre el backbone DINOv2 ViT-S/14 con registros (`timm/vit_small_patch14_reg4_dinov2.lvd142m`) y entrenado con 16.818 tejados extraídos de cuatro conjuntos de datos abiertos (Nacala-Roof-Material, KakumaAerial y Open Cities AI Challenge de Kampala, Monrovia y Dar es Salaam). Su relevancia práctica está en la arquitectura de despliegue: se distribuye como checkpoint de PyTorch y como ONNX (opset 18) con dos salidas que combinan logits de imagen y de tokens mediante una máscara de la huella, y está pensado para ser reentrenado con unas pocas centenas de etiquetas locales antes de usarse en una ciudad nueva.

La model card es explícita sobre su régimen de uso: en las ciudades de entrenamiento alcanza 0,930 de accuracy (macro-F1 0,890) sobre 3.201 tejados, pero cae a 0,744 en Stellenbosch y Nairobi y a 0,857 en Accra, ambas no presentes en el entrenamiento. El ajuste fino con ~250 tejados de un barrio sube el accuracy local de 0,773 a 0,832–0,849 en Nairobi (zoom 20).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (Vision Transformer, patch 14 uniforme) con 4 tokens de registro, backbone DINOv2 (timm) |
| Parámetros totales | no disponible (backbone ViT-S/14: ~22 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana espacial fija de entrada 224×224 px |
| Tipos de cuantización | versión ONNX cuantizada (tag `base_model:quantized`) y cuantizado en `best.onnx`; valores concretos de bits no disponibles |
| Idiomas soportados | no aplica (modelo de visión); etiquetas en inglés |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | `best.pt` (checkpoint PyTorch con state dict `model`, `config`, `epoch`, `score`) y `best.onnx` (opset 18; entrada `image` N×3×224×224; salidas `cls_logits`, `token_logits`) |

## Arquitectura y entrenamiento
El backbone es DINOv2 ViT-S/14 con 4 tokens de registro, inicializado con pesos de Meta bajo licencia Apache-2.0 y gestionado a través de `timm`. La entrada es un recorte cuadrado centrado en un único tejado a 224×224, y el modelo produce dos salidas: `cls_logits` (logits de clase por imagen) y `token_logits` (logits por token espacial). Ambas se combinan mediante una máscara de la huella del edificio para obtener la predicción final; por ello, una llamada estándar de clasificador de imagen no reproduce los resultados publicados y hay que usar el código de recorte y *pooling* del repositorio `OmdenaAI/HOTOSM-fAIr-RoofTop` (`src/fair_rooftop`).

El entrenamiento usa 16.818 tejados procedentes de Nacala-Roof-Material (Mozambique), KakumaAerial (Kakuma, Kenia) y Open Cities AI Challenge (Kampala, Monrovia y Dar es Salaam), con etiquetas de ODbL-1.0 y re-imágenes CC-BY-4.0 o CC-BY-SA-4.0. La model card indica un único entrenamiento con una sola semilla (*one seed*), lo que reduce la fiabilidad estadística de las cifras. No se documentan en la información disponible el número de tokens de imagen vistos, la composición exacta del conjunto por clase, ni si se aplicaron RLHF o DPO, por lo que no son determinables.

## Capacidades

- Clasificación de material de tejado en seis clases: metal, hormigón, teja, paja (thatch), chapa (sheeting) y "other" (incluye amianto).
- Clasificación a nivel de tejado condicionada a una huella de edificio dada, mediante logits por token y máscara de huella.
- Operación sobre imagen RGB de ortofotografía aérea o de dron en niveles de zoom 19 y 20 (validado a zoom 20 para ajuste fino).
- Distribución en dos formatos: checkpoint PyTorch para ajuste fino y ONNX opset 18 para inferencia.
- Uso práctico como modelo base, reentrenable con unas ~250 etiquetas locales de un barrio; en pruebas subió el accuracy en seis de seis áreas al aplicar el ajuste fino en zoom 20.
- No soporta tool calling, agentes, razonamiento multi-paso, visión más allá de la clasificación, audio ni capacidades multilingües.

## Casos de uso

- Mapeo de material de cubiertas en zonas urbanas informales: dado un conjunto de huellas de edificios (OpenStreetMap o fotogrametría), el modelo asigna a cada una una de las seis clases de material para generar capas temáticas de riesgo estructural y sanitario.
- Evaluación rápida de riesgo de incendio y de contaminación de fibras de amianto: la clase "other" agrupa el amianto, y la detección previa a inspección permite priorizar visitas de campo en barrios con predominio de metal y chapa.
- Estimación de población y de expansión urbana por tipo de construcción: la clasificación del material complementa censos y footprints para inferir tipología constructiva y calidad habitacional a escala de barrio.
- Pipelines de respuesta humanitaria sobre ortofotografía de dron: el formato ONNX opset 18 permite ejecutar en borde o en servidor sin dependencia de PyTorch, procesando mosaicos de zoom 19–20 en lotes y filtrando predicciones con confianza inferior a 0,50.
- Control de cambios y seguimiento temporal: ejecutando el mismo modelo sobre imágenes de la misma zona en fechas distintas se detectan cambios de cubierta (por ejemplo, sustitución de teja por chapa tras un episodio climatológico).
- Base para ajuste fino local en proyectos de cartografía comunitaria: un grupo con 250 etiquetas de su propio barrio puede adaptar el modelo y obtener mejoras documentadas de +0,05 a +0,10 en accuracy sobre el ajuste base.
- Validación de etiquetas existentes en OpenStreetMap: la capa de confianza y la matriz de confusión permiten marcar tejados etiquetados con baja probabilidad para revisión humana antes de incorporarlos al mapa.

## Benchmarks y rendimiento

| Conjunto de prueba (zoom 19) | Tejados | Accuracy | macro-F1 |
|---|---:|---:|---:|
| Áreas reservadas de las ciudades de entrenamiento, todos los tejados | 3.201 | 0.930 | 0.890 |
| Las mismas áreas, solo etiquetas revisadas | 2.646 | 0.952 | 0.910 |
| Stellenbosch y Nairobi (no en entrenamiento) | 551 | 0.744 | 0.358 |
| Accra (no en entrenamiento) | 3.470 | 0.857 | 0.271 |
| Dar es Salaam (5 escenas en entrenamiento), etiquetas revisadas | 3.618 | 0.714 | 0.407 |

El macro-F1 se calcula sobre las clases con al menos 20 tejados. Resultados de ajuste fino documentados con ~250 tejados de un barrio (zoom 20, una semilla): Nairobi sube de 0,773 a 0,832–0,849; Stellenbosch de 0,743 a 0,799–0,847, en seis de seis áreas evaluadas. No se han publicado resultados de benchmarks en la información disponible para comparación cruzada con otros modelos de la categoría.

## Requisitos de hardware

- VRAM estimada: el backbone ViT-S/14 ronda los 22 M de parámetros; en FP32 el peso ocupa en torno a 90 MB, en FP16 ~45 MB y en cuantización de 8 bits ~22 MB. El coste dominante en inferencia son las activaciones del lote de parches de 224×224, no los pesos.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM sirve para inferencia en lotes pequeños; para procesar miles de tejados en un pipeline de mosaicos, una RTX 3060 12 GB o superior es suficiente; A100/H100 solo aportan ventaja por lotes muy grandes.
- Cabe en GPU de consumo (RTX 3050/4060, incluso iGPU con ONNX Runtime) al tratarse de un ViT-S con entrada 224×224.
- Opciones de despliegue: ONNX Runtime (formato `best.onnx` opset 18, entrada `N×3×224×224`), PyTorch mediante `timm` y el código de recorte/pooling del repositorio `src/fair_rooftop`. No se menciona soporte de vLLM, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de clasificación de material de tejado (por ejemplo, variantes del propio proyecto HOTOSM-fAIr-RoofTop o de Nacala-Roof-Material) con los que comparar parámetros, contexto, rendimiento, licencia y disponibilidad. Datos comparativos: no disponibles.

## Limitaciones y advertencias

- Rendimiento débil en una ciudad nueva antes de ajuste fino: el macro-F1 cae a 0,358 en Stellenbosch y Nairobi y a 0,271 en Accra.
- Confusión sistemática entre hormigón y metal: 66 de 130 tejados de hormigón en Stellenbosch y Nairobi se leen como metal.
- El amianto (clase "other") se confunde con frecuencia con metal.
- Ajuste fino con olvido catastrófico: tras entrenar con 3.209 tejados sin clase thatch, el F1 de thatch cayó de 0,978 a 0,011; hay que mezclar datos base si se añaden etiquetas nuevas.
- La clase de material refleja lo que se ve desde arriba: un tejado de paja cubierto con plástico se etiqueta como chapa.
- Entrenado una sola vez con una única semilla; no se reporta varianza entre semillas.
- La model card indica que los edificios con confianza inferior a 0,50 deben dejarse sin responder, por lo que un uso sin umbral introduce falsos positivos.
- Licencia CC-BY-SA-4.0: la parte de imágenes con licencia ShareAlike impone compartir bajo la misma licencia las obras derivadas (incluidos pesos ajustados) que se publiquen, con atribución obligatoria.
- Un clasificador de imagen estándar no reproduce los resultados: hace falta el recorte centrado en la huella y el pooling enmascarado del repositorio.
- No hay datos de sesgo, robustez frente a nubosidad, sombras o resoluciones distintas a zoom 19–20 en la información disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/OmarHelmy/fair-rooftop
- Repositorio de código (recorte y pooling): https://github.com/OmdenaAI/HOTOSM-fAIr-RoofTop
- Backbone DINOv2 ViT-S/14 con registros en timm: `timm/vit_small_patch14_reg4_dinov2.lvd142m` (referencia citada en la model card)
- Datasets de entrenamiento citados: Nacala-Roof-Material, KakumaAerial, Open Cities AI Challenge (Kampala, Monrovia, Dar es Salaam); enlaces directos no disponibles en la información proporcionada.
