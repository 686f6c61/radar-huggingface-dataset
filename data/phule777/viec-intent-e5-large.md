# phule777/viec-intent-e5-large

## Resumen

`viec-intent-e5-large` es un clasificador de intenciones para mensajes de clientes de comercio electronico en vietnamita, con deteccion explicita de mensajes fuera de alcance (out-of-scope). Lo desarrolla el usuario de Hugging Face `phule777` y parte de `intfloat/multilingual-e5-large`, sobre el que se ha hecho un fine-tuning con una cabeza lineal de 12 clases: 10 intenciones soportadas y 2 clases de fuera de alcance (`ID-OOS`, relacionado con la tienda pero no soportado, y `OOD-OOS`, ajeno a la tienda).

El modelo resuelve un problema clasico en atencion al cliente automatizada: distinguir entre intenciones conocidas y mensajes que deben derivarse o aclararse. Para ello incorpora una capa de calibracion (temperatura y umbral sobre la probabilidad agregada de las dos clases OOS) y un mecanismo de `ask_back` que, cuando la probabilidad de la mejor intencion es baja, sugiere ofrecer las tres mejores opciones en lugar de adivinar.

Es relevante porque combina un encoder multilingue consolidado con un protocolo de evaluacion que agrupa por clusters de `ID-OOS` y temas de `OOD-OOS` en validacion cruzada, de modo que las metricas reflejan el comportamiento ante temas no vistos. El repositorio ocupa 2.3 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `intfloat/multilingual-e5-large`) con cabeza lineal 1024 -> 12 |
| Parametros totales | No disponible (el repo ocupa 2.3 GB; el encoder base no declara conteo en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (entrenamiento en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (encoder), `head.pt` (cabeza lineal), `meta.json`, `parity.json`, script `intent_classifier.py` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multilingue (`intfloat/multilingual-e5-large`) afinado como clasificador de secuencias. Sobre la representacion del encoder se aplica mean pooling y una cabeza lineal de 1024 a 12 clases. El texto se normaliza (NFC y espacios simples) y se le antepone el prefijo `query: `, coherente con el uso previsto del modelo base.

El entrenamiento usa entropia cruzada sobre las 12 clases, 8 epocas, precision fp32 y longitud maxima de 128 tokens. La temperatura (2.276) y los umbrales (0.1222 para OOS y 0.9137 para `ask_back`) se ajustan sobre predicciones out-of-fold y se guardan en `meta.json` junto con los resultados de validacion cruzada. La inferencia divide los logits por la temperatura, aplica softmax y decide: si la suma de probabilidades de `ID-OOS` y `OOD-OOS` es mayor o igual que 0.1222, la etiqueta es la mayor de esas dos clases; en caso contrario se elige la mejor de las 10 intenciones, y se activa `ask_back` si su probabilidad renormalizada baja de 0.9137.

## Capacidades

- Clasificacion de mensajes de clientes en 10 intenciones de comercio electronico: `cancel_order`, `checking`, `contact_support`, `modify_order`, `payment`, `product_issue`, `promotion`, `purchase`, `return_refund` y `shipping`.
- Deteccion de mensajes fuera de alcance en dos categorias: `ID-OOS` (relacionado con la tienda pero no soportado) y `OOD-OOS` (ajeno a la tienda).
- Salida con probabilidades calibradas mediante temperatura, no solo la etiqueta.
- Mecanismo `ask_back`: cuando la confianza en la mejor intencion es baja, la aplicacion puede ofrecer las tres mejores intenciones en lugar de asignar una.
- Procesamiento de una sola frase en vietnamita, sin contexto conversacional previo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un clasificador puro de texto.

## Casos de uso

- Enrutamiento de tickets de atencion al cliente: el modelo asigna cada mensaje entrante a una de las 10 intenciones para dirigirlo al flujo o al equipo correcto, y marca como OOS los mensajes que no encajan en ningun flujo soportado.
- Derivacion a agentes humanos: los mensajes clasificados como `ID-OOS` o `OOD-OOS` se envian a un operador o a un formulario generico, evitando que el bot responda fuera de su ambito.
- Desambiguacion con `ask_back`: cuando la probabilidad de la intencion ganadora es inferior a 0.9137, la interfaz muestra las tres mejores opciones al usuario; segun la evaluacion, esto ocurre en el 19.7 % de los mensajes.
- Analitica de motivos de contacto: agregar las etiquetas por periodo para medir volumen de `return_refund`, `shipping` o `payment` y priorizar mejoras operativas.
- Filtrado previo en un pipeline de chatbot: antes de invocar un modelo generativo o un flujo de acciones, el clasificador decide si el mensaje pertenece a un intent soportado o debe descartarse.
- Control de calidad de conversaciones: etiquetar historicos de mensajes para auditar la cobertura de intenciones y detectar temas recurrentes no soportados (`ID-OOS`).
- Moderacion de mensajes ajenos a la tienda: `OOD-OOS` permite separar spam, consultas personales o temas no comerciales del flujo de soporte.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto propio de vietnamita con 4.435 mensajes etiquetados (no publicado). Valores en porcentaje.

**Validacion cruzada agrupada en 5 folds** (cada fold retiene clusters completos de `ID-OOS` y temas de `OOD-OOS`; umbrales ajustados en los otros folds):

| Metrica | Media de 5 folds |
|---|---|
| Macro-F1 de 3 clases (IS / `ID-OOS` / `OOD-OOS`) | 87.8 |
| Mensajes IS aceptados como dentro de alcance | 97.3 |
| Precision de intencion en mensajes IS aceptados | 90.0 |
| `ID-OOS` detectados como fuera de alcance | 89.5 (peor fold 77.4) |
| `OOD-OOS` detectados como fuera de alcance | 90.8 (peor fold 81.5) |
| Mensajes que activan `ask_back` | 19.7 |

**Split de test separado** (5 modelos con la misma receta y semillas distintas, con clusters `ID-OOS` retenidos): macro-F1 de 3 clases 91.28 ± 4.28 e intencion top-1 91.32 ± 1.14. El autor advierte que este protocolo es distinto y no debe compararse con la tabla anterior.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2.3 GB en `safetensors` (encoder en fp32) mas la cabeza `head.pt`, por lo que el peso en memoria es del orden de pocos GB.
- GPU recomendadas: no se indican; al ser un encoder de ~2 GB en fp32, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) y en CPU para cargas moderadas.
- Cabe en GPU consumer: si, aunque el autor no publica mediciones concretas.
- Opciones de despliegue: el repositorio no es compatible con `pipeline()` ni con el Inference widget de Hugging Face; requiere descargar el snapshot y usar el script `intent_classifier.py` incluido (`torch` 2.11.0 y `transformers` 5.20.2 probados). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El propio autor no ofrece tablas frente a otros clasificadores de intenciones en vietnamita; la unica referencia externa es el modelo base `intfloat/multilingual-e5-large`, del que hereda la arquitectura y la licencia MIT.

## Limitaciones y advertencias

- El checkpoint publicado se entrena con los 4.435 mensajes completos, por lo que no tiene un test propio; las metricas presentadas son estimaciones ligeramente optimistas, ya que el numero de epocas se eligio sobre los folds retenidos.
- Los temas `ID-OOS` no vistos son el punto debil: algunos mensajes relacionados con la tienda pero no soportados se aceptan como dentro de alcance, y el rendimiento varia mucho entre temas (peor fold de `ID-OOS` en 77.4 %).
- Confusion conocida entre `modify_order` y `purchase`, por ejemplo cuando un cliente quiere repetir un pedido anterior.
- Clasifica un unico mensaje en vietnamita sin el historial de conversacion; otros idiomas y dominios no se han probado.
- Los umbrales (temperatura 2.276, OOS 0.1222, `ask_back` 0.9137) estan ajustados a estos datos y deben recalibrarse antes de usarlos con trafico distinto.
- Riesgo de sesgo y de alucinacion: no se documentan sesgos especificos; al ser un clasificador, el riesgo de alucinacion se limita a etiquetas incorrectas, no a texto generado.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y la atribucion al modelo base `intfloat/multilingual-e5-large`.
- El dataset de evaluacion no es publico, por lo que no es posible reproducir las cifras de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phule777/viec-intent-e5-large
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
