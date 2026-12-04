# PrinceAlhassanNasamu/folium-leaf22

## Resumen

Folium-leaf22 es un modelo de clasificación de imágenes basado en ConvNeXt-Tiny, publicado por PrinceAlhassanNasamu bajo el identificador `PrinceAlhassanNasamu/folium-leaf22`. Se trata de un clasificador de 22 clases orientado a la detección de condiciones en hojas de tomate, maíz y pimiento, más una clase `other` para entradas fuera de dominio. El modelo se distribuye a través de la librería `timm` y su peso es un state dict en fp16 de aproximadamente 0,1 GB.

El modelo se presenta explícitamente como un componente interno del motor de diagnóstico de Folium, no como un diagnóstico autónomo. Su función es alimentar un sistema de compuertas (calidad, encuadre, familiaridad, estabilidad de color y confianza) que decide si emitir una predicción o abstenerse. La model card lo marca como **EXPERIMENTAL** y documenta que una de sus compuertas de adopción no se superó.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de clasificación agrícola de dominio muy específico; por otro, sirve como caso de estudio de un modelo que publica resultados de campo negativos de forma transparente, algo poco habitual. Los datos de validación de campo en tomate de Bangladés muestran una precisión selectiva de 0,26, por debajo de la referencia interna TL2 (0,56).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (`convnext_tiny.dinov3_lvd1689m`) |
| Parametros totales | 27.837.046 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | other |
| Formato de pesos | `checkpoint/model.pt` (state dict fp16); artefactos auxiliares `profile/profile.json` y `profile/reference_features.npy` |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt-Tiny, inicializada desde el checkpoint `convnext_tiny.dinov3_lvd1689m`, que a su vez deriva de un preentrenamiento tipo DINOv3. La cabeza de clasificación produce 22 salidas que cubren condiciones de tomate, maíz y pimiento, más la clase `other`. El modelo se describe como destilado a partir de varios profesores: DINOv2, SigLIP 2, BioCLIP 2 y modelos ConvNeXt.

El repositorio incluye un perfil de referencia (`profile/profile.json` y `profile/reference_features.npy`) que el servidor utiliza junto con el checkpoint. Según la model card, el servidor fija el commit del repositorio y el SHA-256 de `profile/profile.json`, lo que indica un mecanismo de integridad y reproducibilidad del perfil de inferencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables directamente a un clasificador de imagen).

## Capacidades

- Clasificación de imágenes de hojas en 22 clases que cubren condiciones de tomate, maíz y pimiento, más una clase `other`.
- Detección de entradas fuera de dominio mediante la clase `other` y las compuertas de familiaridad.
- Abstención explícita: el sistema puede emitir `ABSTAIN_UNFAMILIAR_INPUT` o `ABSTAIN_UNSTABLE_UNDER_COLOUR_SHIFT` en lugar de una predicción.
- Evaluación de calidad y encuadre de la imagen como parte del pipeline de compuertas.
- Estabilidad frente a cambios de color (colour-stability gate) antes de predecir.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un clasificador de imagen puro.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- **Triaje de imágenes en una aplicación agrícola móvil**: el modelo actúa como primer filtro para decidir si una foto de hoja es apta para análisis; las compuertas de calidad y encuadre descartan capturas borrosas o mal centradas antes de llegar a un diagnóstico posterior.
- **Detección de entradas fuera de dominio**: gracias a la clase `other` y a la compuerta de familiaridad, el modelo puede rechazar imágenes que no correspondan a tomate, maíz o pimiento, evitando predicciones espurias en producción.
- **Preclasificación en pipelines de anotación**: un equipo de etiquetado puede usar el modelo para preasignar una de las 22 clases y revisar solo los casos de baja confianza, reduciendo el coste de anotación manual.
- **Investigación en visión agrícola**: el checkpoint y el perfil de referencia permiten reproducir el pipeline de compuertas y comparar contra la referencia TL2 (EfficientNet-B0) documentada en la model card.
- **Evaluación de robustez frente a color**: la compuerta `ABSTAIN_UNSTABLE_UNDER_COLOUR_SHIFT` permite estudiar cómo varía la predicción bajo cambios de iluminación, útil para calibrar cámaras en campo.
- **Sistema de alerta con abstención**: en lugar de forzar una predicción, el modelo puede integrarse en un flujo que derive a un experto humano cuando la confianza o la estabilidad de color no alcanzan el umbral, tal como reflejan las 1.476 abstenciones por entrada no familiar en la prueba de campo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la prueba de campo independiente en tomate de Bangladés, que se presentan a continuación.

| Metrica | Folium-leaf22 | Referencia TL2 (EfficientNet-B0) |
|---|---|---|
| Fotos probadas | 2.616 | 2.616 (mismas fotos) |
| Descartadas por ser copias de entrenamiento | 11 | no disponible |
| Fotos en alcance | 2.126 | no disponible |
| Respuestas emitidas | 998 | 441 |
| Respuestas correctas | 260 | 245 |
| Precision selectiva | 0,2605 | 0,5556 |
| Cobertura | 0,3815 | no disponible |
| Precision bruta en alcance (sin compuertas) | 0,2150 | no disponible |
| Decisiones: abstención por entrada no familiar | 1.476 | no disponible |
| Decisiones: abstención por inestabilidad de color | 142 | no disponible |
| Decisiones: predicción | 998 | no disponible |

Estado de las compuertas de adopción declaradas en la model card:

| Compuerta | Resultado |
|---|---|
| `field_selective_accuracy_at_least_TL2` | false |
| `field_supported_classes_at_least_2` | true |
| `ghana_test_macro_f1_at_least_0.60` | true |
| `validation_selective_accuracy_at_least_0.85` | true |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imagen.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un ConvNeXt-Tiny de 27,8 M de parámetros en fp16, el checkpoint ocupa aproximadamente 0,06 GB; la inferencia completa con activaciones requiere del orden de 1-2 GB de VRAM, aunque este dato no se especifica en la información disponible.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en CPU para inferencia por lotes pequeños.
- **Opciones de despliegue**: al estar registrado en `timm`, se puede cargar con esa librería; también es compatible con TorchScript/ONNX si se exporta, y con servidores de inferencia basados en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision selectiva (campo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folium-leaf22 (ConvNeXt-Tiny) | 27,8 M | no aplica | 0,2605 | other | Hugging Face |
| TL2 (EfficientNet-B0) | no disponible | no aplica | 0,5556 | no disponible | referencia interna de Folium, no pública |
| ConvNeXt-Tiny estándar (ImageNet) | ~28 M | no aplica | no disponible | no disponible | timm |

La comparación directa solo es posible con la referencia TL2 documentada en la propia model card, sobre el mismo conjunto de fotos. No se dispone de datos de otros clasificadores de enfermedades de plantas comparables en la información proporcionada.

## Limitaciones y advertencias

- **No es un diagnóstico**: la model card lo declara explícitamente; el modelo es un componente interno de un motor con compuertas y no debe usarse como herramienta diagnóstica autónoma.
- **Rendimiento de campo insuficiente**: la compuerta `field_selective_accuracy_at_least_TL2` no se superó; la precisión selectiva en campo (0,26) es menos de la mitad de la referencia TL2 (0,56).
- **Cobertura baja**: solo el 38,1 % de las fotos en alcance recibieron una respuesta; el resto se abstuvo por entrada no familiar o inestabilidad de color.
- **Riesgo de alucinación**: en un clasificador, el equivalente es la predicción segura pero incorrecta; la precisión bruta sin compuertas (0,215) indica que un porcentaje alto de predicciones forzadas sería erróneo.
- **Dominio limitado**: solo cubre tomate, maíz y pimiento; cualquier otra especie debe caer en `other` o en abstención.
- **Restricciones de licencia**: la licencia es `other`, sin texto de licencia disponible en la información proporcionada; es necesario contactar con el autor antes de cualquier uso comercial.
- **Estado experimental**: la model card marca el modelo como EXPERIMENTAL y no recomienda su adopción fuera del motor de Folium.
- **Dependencia del perfil**: el servidor fija el commit y el SHA-256 de `profile/profile.json`; modificar el perfil invalida la reproducibilidad de los resultados documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrinceAlhassanNasamu/folium-leaf22
