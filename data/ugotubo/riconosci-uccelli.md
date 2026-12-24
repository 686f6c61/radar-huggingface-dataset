# UgoTubo/riconosci-uccelli

## Resumen

Riconosci-uccelli es un clasificador de imágenes de aves en formato ONNX (int8) publicado por el usuario UgoTubo. Se trata de una versión derivada del modelo `rope_vit_reg4_b14_capi-intermediate-eu-common` del proyecto Birder, una familia de modelos de visión en transformadores con rotatory position embeddings y tokens de registro, orientada a la identificación de especies de aves europeas.

La modificación principal consiste en la cuantización de los pesos a int8 para reducir el tamaño (el repositorio ocupa unos 0,1 GB) y la ampliación del espacio de etiquetas a 710 clases, añadiendo tres especies exóticas asentadas en Europa (Myiopsitta monachus, Psittacula krameri y Threskiornis aethiopicus). Es relevante ahora porque ofrece una alternativa ligera y desplegable mediante el runtime de ONNX, sin necesidad de librerías de deep learning pesadas, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con RoPE y tokens de registro (RoPE ViT) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |
| Entrada | `foto`: float32 [1, 3, 336, 336], RGB normalizado (media 0.5191, 0.5306, 0.4877; desviación 0.2316, 0.2304, 0.2588) |
| Salida | `punti`: 710 logits (clasificación multiclase) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer con posición rotatoria (RoPE) y tokens de registro (reg4), de la familia `rope_vit_reg4_b14` del proyecto Birder, donde "b14" indica parches de 14x14 píxeles. La variante original corresponde a un clasificador de aves comunes europeas (`eu-common`) entrenado con datos del proyecto Birder. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó ajuste fino con RLHF o similar.

El autor ha convertido el modelo a ONNX, cuantizado los pesos a int8 y añadido tres clases al espacio de etiquetas original (707, 708 y 709) aprendidas a partir de fotografías con licencias CC0 y CC BY de iNaturalist. El resultado acepta una única imagen RGB de 336x336 píxeles y devuelve 710 logits, uno por especie candidata.

## Capacidades

- Clasificación de imágenes de aves en 710 categorías a partir de un tensor de imagen 336x336 RGB.
- Inferencia en runtime ONNX, lo que permite integrarlo en aplicaciones sin frameworks de ML pesados.
- Modelo cuantizado a int8, adecuado para despliegue en entornos con recursos limitados.
- Sin capacidades de generación de texto, razonamiento, código ni matemáticas.
- Sin soporte de tool calling, agentes ni multi-step reasoning.
- Sin capacidades multilingües (es un clasificador de visión).
- Sin modo de razonamiento ni capacidades especiales de audio o vídeo.

## Casos de uso

- Aplicaciones de observación de aves en móvil: el modelo sirve para identificar la especie de una foto capturada por el usuario, devolviendo las probabilidades entre 710 clases; el formato ONNX int8 permite ejecutarlo en dispositivos con pocos recursos.
- Estaciones de monitoreo de biodiversidad: en cámaras trampa o trampas de fototrampeo que capturen imágenes de aves, el clasificador permite etiquetar automáticamente las especies y construir registros de avistamientos sin conexión a servidores externos.
- Procesamiento por lotes de archivos de imagen: integrado en scripts con ONNX Runtime, permite clasificar grandes volúmenes de fotografías de iNaturalist o de conjuntos públicos en CPU de forma eficiente.
- Aplicaciones educativas y guías de campo digitales: se puede incrustar en apps de identificación de fauna europea para mostrar la especie más probable según la foto.
- Alimentación de observatorios ciudadanos: combinado con un frontend de subida de imágenes, permite agregar avistamientos ciudadanos con una etiqueta preliminar de especie.
- Filtrado y curación de datasets: se puede usar para prefiltrar imágenes clasificadas como aves en repositorios de imágenes, reduciendo el trabajo manual de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de clasificación de imágenes cuantizado a int8 con un repositorio de ~0,1 GB, el uso de memoria es muy bajo; no disponible el valor exacto de VRAM.
- GPU recomendadas: no disponible; según el tamaño, cualquier GPU reciente puede ejecutarlo con soltura.
- Cabin en GPU de consumo: sí, cabe en GPU de consumo; no se dispone de una lista específica de GPU validadas.
- Opciones de despliegue: ONNX Runtime; no disponible el detalle de otros runtimes compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UgoTubo/riconosci-uccelli | No disponible | No aplica (clasificación de imagen) | No disponible | Apache 2.0 | ONNX int8 en Hugging Face |
| birder-project/rope_vit_reg4_b14_capi-intermediate-eu-common | No disponible | No aplica | No disponible | Apache 2.0 | Modelo base original |
| Otros modelos de clasificación de aves de la familia Birder | No disponible | No aplica | No disponible | Apache 2.0 | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un dataset europeo y añadir tres especies de iNaturalist, su cobertura fuera de ese ámbito puede ser limitada.
- Riesgo de alucinación: inherente a la clasificación (puede asignar una especie incorrecta con alta confianza), sin información específica de calibración.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imágenes y no tiene capacidades lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, sin datos adicionales sobre restricciones específicas.
- Las tres clases añadidas se aprendieron a partir de fotografías CC0 y CC BY de iNaturalist; la calidad y el balance de esas clases no se detallan.
- El modelo está cuantizado a int8, lo que puede reducir la precisión respecto al modelo base original; no se documenta la pérdida de exactitud.
- No se ha validado en producción ni cuenta con benchmarks públicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/UgoTubo/riconosci-uccelli
- Modelo base: https://huggingface.co/birder-project/rope_vit_reg4_b14_capi-intermediate-eu-common
- iNaturalist (fuente de las imágenes de las clases añadidas): https://www.inaturalist.org/
