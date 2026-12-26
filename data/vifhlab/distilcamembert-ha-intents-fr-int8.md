# vifhlab/distilcamembert-ha-intents-fr-int8

## Resumen
`distilcamembert-ha-intents-fr-int8` es un clasificador de intenciones en francés para el control de viviendas inteligentes (Home Assistant) mediante frases libres, sin depender de la nube. Lo publica el autor `vifhlab` como versión cuantizada en int8 de su modelo base `vifhlab/distilcamembert-ha-intents-fr`, del que hereda la definición de las 53 intenciones, los datos de entrenamiento y las convenciones.

Se distribuye como un único archivo ONNX de 69 MB pensado para ejecutarse en CPU, cuatro veces más pequeño y dos veces más rápido que la versión original en fp32 (273 MB y 5,3 ms por frase, frente a 69 MB y 2,6 ms). La ficha declara una exactitud del 98,37 % y un F1 macro del 98,54 % sobre 5 163 frases de test procedentes de ocho conjuntos de evaluación.

Su relevancia práctica está en la domótica local: permite clasificar instrucciones como encender, apagar o cerrar persianas desde un Raspberry Pi o un servidor pequeño, sin llamadas a APIs externas, con una licencia MIT que no restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Camembert destilado (transformer encoder, familia RoBERTa) cuantizado a int8 |
| Parametros totales | no disponible (el repo pesa 0,1 GB; archivo ONNX de 69 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 64 tokens) |
| Tipos de cuantizacion | int8 dinamica con ONNX Runtime (`quantize_dynamic`) |
| Idiomas soportados | fr (frances) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`, archivo unico) mas `tokenizer.json` y `config.json` |
| Libreria | onnx (ONNX Runtime) |
| Tarea | `text-classification` (clasificacion de intenciones, 53 etiquetas) |
| Modelo base | vifhlab/distilcamembert-ha-intents-fr |
| Dataset | vifhlab/ha-intents-fr |
| Version descrita | v1.1 (26 de diciembre de 2026); v1.0 accesible con `revision="v1.0"` |

## Arquitectura y entrenamiento
El modelo es la versión cuantizada de `distilcamembert-ha-intents-fr`, un clasificador de secuencias basado en Camembert destilado (encoder tipo RoBERTa) afinado para 53 intenciones de domótica en francés. La cuantización se aplicó con `quantize_dynamic` de ONNX Runtime: las matrices de pesos y las inclusiones (embeddings) se convierten a int8 de forma dinámica en tiempo de ejecución, tanto para las operaciones de peso como para las activaciones.

La model card de esta versión remite a la ficha del modelo original para la descripción completa de datos de entrenamiento, composición del dataset, convenciones y límites, por lo que no se dispone aquí de número de tokens de entrenamiento, composición del corpus ni de si hubo RLHF o DPO. Se indica únicamente que se realizó un solo intento de cuantización, sin seleccionarlo en función de los resultados de los tests, y que la respuesta difiere del modelo original para 35 frases de las 5 163, en ambos sentidos.

## Capacidades
- Clasificación de intenciones en francés en 53 etiquetas de domótica (por ejemplo, cerrar persianas, armar la alarma, ajustar temperatura, encender o apagar luces).
- Clasificación en una única pasada de encoder; no genera texto ni mantiene contexto conversacional por sí mismo.
- Ejecución local en CPU con ONNX Runtime, sin dependencias de nube.
- Devuelve logits por clase, lo que permite obtener una probabilidad por etiqueta con softmax y aplicar umbrales de confianza.
- Integración prevista con Home Assistant a través de la extensión `assist-fr-offline` y con el pipeline `text-embeddings-inference` (etiqueta `endpoints_compatible`).
- Capacidad de batching manual: la model card advierte que para clasificar varias frases a la vez es obligatorio usar máscara de atención a 0 sobre el relleno, o las respuestas cambian.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Control de voz o texto de luces y enchufes en Home Assistant: el modelo clasifica la frase del usuario y devuelve la intención con probabilidad, que la automatización traduce en una llamada al servicio correspondiente. Su tamaño de 69 MB permite mantenerlo en memoria junto al resto del sistema en un dispositivo doméstico.
- Automatización local en Raspberry Pi 4 o Pi 5: con unos 156 MB de memoria total con ONNX Runtime, cabe en un nodo de domótica que ya ejecuta Home Assistant, y evita enviar transcripciones a servicios externos.
- Puerta de seguridad con umbral de confianza: el programa puede rechazar instrucciones cuyo score máximo no supere un umbral y pedir confirmación para acciones sensibles como armar la alarma, dado que la ficha del modelo original documenta errores con confianza alta.
- Enrutado previo en asistentes de voz: clasificar una frase transcrita antes de invocar LLM u otro componente, para derivar solo las peticiones domóticas a la capa de automatización y el resto al asistente general.
- Clasificación en lote de registros de comandos o notas de usuario en francés: con el batching y la máscara de relleno adecuados, se pueden etiquetar conjuntos de frases para analizar patrones de uso de la vivienda.
- Demo web y pruebas en navegador: el repo dispone de un Space (`vifhlab/ha-intents-fr-demo`) para validar el comportamiento con frases propias antes de desplegarlo, útil en fases de validación con usuarios francofonos.
- Despliegue como servicio de inferencia HTTP en entornos compatibles con text-embeddings-inference o servicios propios de ONNX Runtime para un sistema domótico centralizado que atienda a varios hogares.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) sobre el dataset `vifhlab/ha-intents-fr`, splits de test (ocho conjuntos, 5 163 frases):

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 98,37 % |
| F1 macro (53 intenciones) | 98,54 % |

Comparación directa entre la versión original fp32 y esta int8, según la model card:

| Metrica | Original (ONNX fp32) | Esta version (int8) |
|---|---|---|
| Tamano | 273 MB | 69 MB |
| Tiempo por frase | 5,3 ms | 2,6 ms |
| Frases correctas sobre 5 163 | 5 085 (98,5 %) | 5 079 (98,4 %) |
| Sin las 311 frases presentes tambien en entrenamiento | 4 777 / 4 852 | 4 772 / 4 852 |
| F1 macro (53 intenciones) | 98,7 % | 98,5 % |
| Clasificadas por error a una accion con confianza >= 0,85 | 20 | 19 |
| Las mismas con confianza >= 0,95 | 18 | 16 |
| Errores de seguridad | 0 | 0 |
| Mensajes reales no publicados (228) | 225 | 223 |

El tiempo por frase se midió de una en una, en un procesador x86 de servidor a 12 núcleos con instrucciones VNNI y 4 hilos. No se publican medidas en x86 sin VNNI. En Raspberry Pi, la ficha estima 40-60 ms por frase en Pi 4 y 9-15 ms en Pi 5, sin mediciones reales en ARM y sin haber recalculado las frases correctas en esa arquitectura, donde el cálculo int8 no es idéntico bit a bit. No se proporcionan resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación de esta naturaleza.

## Requisitos de hardware
- Memoria en CPU: aproximadamente 156 MB con ONNX Runtime para esta versión int8, frente a 383 MB del modelo original fp32.
- Plataformas validadas: CPU x86 de servidor con 12 núcleos y VNNI, 4 hilos, con 2,6 ms por frase. No se ha medido en x86 sin VNNI.
- Raspberry Pi: estimación de 40-60 ms por frase en Pi 4 y 9-15 ms en Pi 5; no hay medición sobre hardware ARM real.
- GPU: no disponible. El modelo está diseñado y distribuido para ejecución en CPU mediante `CPUExecutionProvider`; no se documentan requisitos de VRAM ni provider CUDA/TensorRT.
- Cabe en cualquier GPU comercial o integrada, aunque no se aportan datos de rendimiento en GPU.
- Despliegue: ONNX Runtime en Python (`onnxruntime`, `tokenizers`, `numpy`, `huggingface_hub`), pipeline `text-embeddings-inference` por compatibilidad de etiqueta, extensión de Home Assistant `assist-fr-offline` y demo en Space de Hugging Face. No se ofrece GGUF ni Ollama.
- Longitud de entrada: el ejemplo de la ficha trunca a 64 tokens con `tokenizer.encode(phrase).ids[:64]`.
- Latencia declarada: 2,6 ms por frase en la configuración x86 indicada; el throughput no se especifica, y la ficha advierte que las mediciones se hicieron frase a frase sin relleno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilcamembert-ha-intents-fr-int8 (este) | no disponible (69 MB ONNX) | no disponible (ejemplo con 64 tokens) | 98,37 % accuracy; 98,54 % F1 macro en ha-intents-fr | MIT | Hugging Face, ONNX Runtime, Home Assistant via `assist-fr-offline` |
| distilcamembert-ha-intents-fr (original fp32) | no disponible (273 MB ONNX) | no disponible | 5 085/5 163 correctas; F1 macro 98,7 % | MIT | Hugging Face |
| Otros clasificadores de intenciones para Home Assistant en frances | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos comparables de la misma categoria (clasificadores de intenciones de domotica en frances) para establecer una comparacion con cifras.

## Limitaciones y advertencias
- El modelo clasifica frases; no decide acciones por si solo. La model card advierte de que puede equivocarse con confianza alta, incluso hacia acciones sensibles como armar la alarma (16 frases clasificadas a una acción con confianza >= 0,95 en la evaluación), por lo que el programa que lo use debe añadir sus propios controles de seguridad.
- Cobertura de idioma limitada al frances; no se declara soporte de otros idiomas.
- Dominio cerrado a 53 intenciones de domótica: cualquier frase fuera de ese dominio se asignara a alguna de las etiquetas existentes, con la confianza que corresponda.
- El resultado es en gran medida opaco frente a la cuantizacion: un solo intento de cuantizacion implica que una diferencia de unas pocas frases entre versiones int8 no es significativa.
- En la evaluación, 311 de las 5 163 frases de test también estaban presentes en el entrenamiento; excluyéndolas, la exactitud baja a 4 772/4 852 (98,4 % en esta versión), lo que conviene tener en cuenta al estimar el rendimiento en tráfico real. Sobre 228 mensajes reales no publicados, se acertaron 223.
- Rendimiento en ARM no verificado: las cifras de Raspberry Pi son estimaciones y el cálculo int8 en ARM no es idéntico bit a bit, por lo que las frases acertadas no se han recontado en esa plataforma.
- Requisito técnico de batching: sin máscara de atención a 0 en el relleno, los resultados con varias frases cambian.
- Licencia MIT: no hay restricción de uso comercial declarada, pero la ficha no incluye cláusulas adicionales del autor del dataset `vifhlab/ha-intents-fr`.
- Versión descrita v1.1 (26 de diciembre de 2026); las cifras de la v1.0 pueden variar.

## Enlaces
- Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-int8
- Modelo base: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Demo en el navegador: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Integracion Home Assistant: https://github.com/vifhlab/assist-fr-offline
- Home Assistant: https://www.home-assistant.io/
- Apoyo al autor: https://ko-fi.com/vifhlab
- Evaluacion por intencion (en el repo): `evaluation/scores_par_intention.md`
