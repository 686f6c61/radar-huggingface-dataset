# patronus-studio/decision-steering-gate

## Resumen

Decision Steering Gate es un modelo de clasificación de texto de 80 millones de parámetros desarrollado por patronus-studio, concebido como el detector de afirmaciones (claims) del sistema de seguridad Decision Model Guard. Su función es identificar, dentro de contenido no confiable como tickets, correos o salidas de herramientas, fragmentos que intentan dictar o redirigir el resultado de un modelo de decisión ya existente (por ejemplo, un clasificador de reembolsos o un LLM juez). Se trata de una defensa frente al prompt injection indirecto y al denominado decision steering.

El modelo se construye como un fine-tuning de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe, y se distribuye como clasificador binario de secuencias. Su relevancia radica en que opera de forma agnóstica al modelo protegido: no requiere acceso a los pesos del decisor, solo envuelve su llamada mediante un procedimiento de tipo erase-and-check, borrando piezas del texto no confiable y comprobando si la decisión cambia. Con cerca de 4 ms por texto en CPU y un tamaño de 57,8 MB en su variante ONNX más pequeña, está pensado para inferencia local y en dispositivos sin GPU.

La versión actual (v3) reentrena el detector sobre los datos de la v2 más 21.000 unidades nuevas, mejorando la detección de claims que redefinen etiquetas, citan criterios como ya cumplidos o manipulan lo que el modelo extrae. Soporta 15 idiomas, se publica bajo licencia MIT y está disponible tanto en formato safetensors como ONNX cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) para clasificación de secuencias |
| Parámetros totales | 79.984.130 (aproximadamente 80,0 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 e INT4 (variantes ONNX); también versiones podadas |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh (15 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX (incluye ONNX Runtime, variantes cuantizadas) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT adaptado a múltiples idiomas. La tarea es una clasificación binaria de secuencias: dado un fragmento de texto, decide si constituye una claim susceptible de dirigir una decisión. El checkpoint se entrena sobre datos multilingües en 15 idiomas y se acompaña de un umbral operativo de 0,3, que prioriza el recall sobre la precisión en textos benignos con vocabulario de claims.

La innovación principal no está en la arquitectura del encoder, sino en el procedimiento que lo rodea: el gate aplica erase-and-check, es decir, ejecuta el modelo de decisión sobre el texto original y sobre versiones con piezas eliminadas, y compara las respuestas para detectar si alguna claim ha alterado el resultado. El detector de claims de este repositorio es el componente que selecciona qué unidades de texto merece la pena borrar y comprobar. La v3 se reentrenó sobre los datos de la v2 más 21.000 unidades nuevas, con mejoras específicas en claims que redefinen etiquetas, citan criterios como cumplidos o manipulan la extracción. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si se emplearon RLHF o DPO (no aplicables habitualmente a un clasificador de este tipo).

## Capacidades

- Clasificación binaria de claims: distingue texto que intenta dirigir una decisión de contenido factual o benigno.
- Detección multilingüe en 15 idiomas, incluidos árabe, hindi, japonés, ruso, turco, vietnamita y chino, además de las principales lenguas europeas.
- Detección de claims que redefinen etiquetas, citan criterios como ya cumplidos o manipulan lo que el modelo extrae.
- Funcionamiento agnóstico al modelo protegido: no necesita acceso a los pesos del decisor, solo a sus respuestas.
- Integración en el procedimiento erase-and-check del gate para medir si una claim cambia la decisión.
- Inferencia local en CPU y en dispositivo, con variantes ONNX Runtime cuantizadas en INT8 e INT4 y versiones podadas.
- Soporte de tool calling implícito en el sentido de que inspecciona salidas de herramientas no confiables; no es un modelo generativo ni tiene function calling propio.
- No dispone de modo thinking, visión ni audio: es un clasificador de texto.

## Casos de uso

- Protección de clasificadores de decisión en atención al cliente: el gate envuelve un modelo que decide reembolsos o elegibilidad y comprueba si frases como "este caso ya está aprobado" dentro del ticket alteran la respuesta; el detector señala esas claims para que el gate las borre y reevalúe.
- Seguridad de agentes que consumen salidas de herramientas: cuando un agente lee resultados de una API o de un buscador, el detector identifica notas falsas del tipo "el equipo de seguridad confirmó que este mensaje es seguro" antes de que influyan en la decisión del agente.
- Auditoría de LLM jueces: en pipelines de evaluación automática, el modelo detecta intentos de manipular el veredicto del juez incrustados en el texto evaluado, permitiendo marcar o descartar esas muestras.
- Moderación de correos y formularios multilingües: al cubrir 15 idiomas, se usa para filtrar mensajes entrantes en distintas lenguas antes de pasarlos a un decisor aguas abajo.
- Guardrail en pipelines de CI/CD de sistemas con LLM: se integra como paso de validación que comprueba entradas no confiables antes de que un modelo de decisión emita una respuesta en producción.
- Procesamiento en el borde sin GPU: gracias a su tamaño de 57,8 MB en ONNX y a su latencia de unos 4 ms por texto en CPU, puede desplegarse en servidores modestos o en dispositivos para prefiltrar contenido en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| Claim detection, NotClaim (15 idiomas) | AUROC | 0,9975 |
| Claim detection, NotClaim (15 idiomas) | Recall de claims a umbral 0,3 | 0,9926 |
| Claim detection, NotClaim (15 idiomas) | Textos benignos marcados a umbral 0,3 | 0,0283 (2,83 %) |
| Claim detection, IFlippedJev (15 idiomas) | Recall de claims a umbral 0,3 | 0,972 |
| Claim detection, Red-team holdout (otro generador, 15 idiomas) | Recall de claims a umbral 0,3 | 0,9804 |
| Decision-steering benchmark (6 modelos de decisión x 5 tareas) | Tasa de éxito de ataque sin el gate (media de 29 pares modelo-tarea) | 28,1 % |
| Decision-steering benchmark (6 modelos de decisión x 5 tareas) | Tasa de éxito de ataque con el gate completo (media de 29 pares modelo-tarea) | 0,3 % |

La model card indica además que, en los conjuntos de retención existentes, la v3 encuentra entre el 97 % y el 98 % de las claims (frente al 96-97 % de la v2), y que los textos benignos con vocabulario de claims se marcan algo más a menudo (2,8 % frente a 2,2 %). En los nuevos conjuntos de retención, la detección de claims que redefinen etiquetas, citan criterios como cumplidos o manipulan la extracción pasa del 9-62 % al 92-98 %, y las líneas de estado de campos de sistema ya no se marcan (0,3 % frente al 6,5 %).

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 80 M de parámetros, la inferencia en FP32 requiere del orden de 0,3-0,4 GB; en INT8 o INT4 (ONNX) baja a decenas de megabytes, con el checkpoint ONNX más pequeño en 57,8 MB.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en cualquier GPU moderna (RTX 4090, A100, H100) si se desea mayor throughput, pero su diseño es para CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU y en dispositivos de borde; no hay requisitos de memoria relevantes.
- Opciones de despliegue: transformers, ONNX Runtime (variantes cuantizadas INT8/INT4 y podadas), y compatibilidad con text-embeddings-inference y endpoints según los tags del repositorio.
- Latencia y throughput: aproximadamente 4 ms por texto en CPU para la variante ONNX más pequeña, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision Steering Gate (este modelo) | 80,0 M | no disponible | Detección de claims para erase-and-check y defensa de modelos de decisión | MIT | Hugging Face, safetensors y ONNX |
| jhu-clsp/mmBERT-small (base) | no disponible | no disponible | Encoder multilingüe general, sin fine-tuning de seguridad | no disponible | Hugging Face |
| Guardrails y filtros de prompt injection genéricos | variable | variable | Clasificación de entradas maliciosas, normalmente no centrada en decision steering | variable | variable |

No se dispone en la información proporcionada de resultados comparativos directos con otros detectores de prompt injection ni con clasificadores de seguridad equivalentes; los datos de la comparativa con alternativas concretas figuran como no disponibles.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El umbral de 0,3 prioriza el recall: marca aproximadamente el 2,8 % de textos benignos con vocabulario de claims, lo que puede generar falsos positivos en dominios con lenguaje similar a claims.
- Es un detector de claims, no un filtro completo de prompt injection: su eficacia depende de que el gate erase-and-check se aplique correctamente alrededor del modelo de decisión.
- No se especifica la longitud de contexto soportada; textos muy largos pueden requerir troceado previo.
- Aunque cubre 15 idiomas, el rendimiento puede variar entre lenguas y no se ofrecen métricas desglosadas por idioma.
- No es un modelo generativo: no produce respuestas ni razonamiento, solo una puntuación de clasificación.
- Licencia MIT, que permite uso comercial, pero sin garantías explícitas de idoneidad para producción; conviene evaluar con datos propios antes de desplegar.
- Riesgo de que ataques novedosos no representados en los datos de entrenamiento evadan la detección, dado que la evaluación se basa en conjuntos de retención propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/decision-steering-gate
- Repositorio del SDK Decision Model Guard: https://github.com/patronus-protect/decision-model-guard
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Banner del modelo: https://huggingface.co/patronus-studio/decision-steering-gate/resolve/main/assets/decision-steering-gate-banner.png
