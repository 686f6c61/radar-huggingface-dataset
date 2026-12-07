# originedge/kama-1.2

## Resumen

KAMA 1.2 (Kötü Amaçlı Metinleri Ayıklama, "filtrado de textos malintencionados") es un clasificador de contenido dañino multietiqueta para turco e inglés, desarrollado por Origin Edge (oedge.xyz). No es un modelo generativo: es un encoder BERT afinado para clasificación de secuencias que asigna simultáneamente seis etiquetas (insulto, vejación, odio, amenaza, ciberacoso y autolesión) a un texto de entrada. Es la red neuronal que alimenta la API ai.oedge.xyz y el servicio de correo infantil aLfabe Mail.

El repositorio contiene en realidad dos modelos independientes: en la raíz, un BERTurk (`dbmdz/bert-base-turkish-128k-uncased`, vocabulario de 128k) para turco; en el subdirectorio `en/`, un DistilRoBERTa para inglés. El modelo turco tiene 184.349.958 parámetros según los pesos safetensors publicados, con un tamaño de repositorio de 1,1 GB (ambos modelos incluidos). La longitud de entrada en entrenamiento se fijó en 128 tokens.

Su relevancia práctica está en la moderación de comunidades y en la seguridad de menores: ofrece etiquetado multietiqueta con umbrales por clase ajustables, licencia Apache-2.0 para los pesos y un rendimiento declarado alto en conjuntos de prueba propios. Es un modelo pequeño, entrenable en una GPU de consumo (RTX 4060 Laptop, 8 GB) en menos de 20 minutos, lo que lo hace viable para despliegues de bajo coste en CPU con cuantización int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERTurk para turco; DistilRoBERTa para inglés), cabeza de clasificación multietiqueta con activación sigmoide |
| Parametros totales | 184.349.958 (modelo turco, dato real de safetensors); parámetros del submodelo inglés no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de truncado usada en entrenamiento e inferencia) |
| Tipos de cuantizacion | El autor reporta despliegue en int8 en CPU; no se documentan otros formatos cuantizados en el repositorio |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 (pesos); los modelos base y los datasets conservan sus propias licencias |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Dos encoders independientes con la misma receta de entrenamiento: 3 épocas, batch de 32, longitud máxima de 128, optimizador AdamW con learning rate 3e-5 y precisión fp16. El modelo turco parte de BERTurk uncased con vocabulario de 128k tokens; el inglés, de DistilRoBERTa. La cabeza es multietiqueta (seis salidas independientes con sigmoide, no softmax), de modo que un texto puede activar varias categorías a la vez. Los umbrales por etiqueta están publicados en el fichero `esikler.json` y deben aplicarse tras la sigmoide.

Datos de entrenamiento: 79.960 ejemplos para turco (Overfit-GM/turkish-toxic-language sin la parte traducida de Jigsaw, más Toygar/turkish-offensive-language-detection y ejemplos propios) y 83.923 para inglés (google/civil_comments más ejemplos escritos por Origin Edge). Durante el preprocesado se eliminan enlaces y menciones `@usuario`; para turco se aplica minúsculas con la regla İ→i, I→ı. No se documenta RLHF ni DPO (no aplica a un clasificador). El pico de memoria GPU durante el entrenamiento fue de 4,9 GB.

## Capacidades

- Clasificación multietiqueta de contenido dañino en seis categorías: insulto/argot (K), vejación a una persona (H), odio hacia un grupo por su identidad (N), amenaza de violencia, doxxing o chantaje (T), ciberacoso (Z) y pensamiento de autolesión o suicidio (KZ).
- Detección de insultos con escritura deformada (evasiones ortográficas) según la model card.
- Soporte bilingüe turco-inglés con dos modelos separados y una heurística de detección de idioma en el servicio del autor.
- Umbrales por etiqueta configurables y publicados, lo que permite ajustar el equilibrio entre falsos positivos y falsos negativos por categoría.
- Salida "TEMIZ" (limpio) cuando ninguna etiqueta supera su umbral.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es exclusivamente un clasificador de texto.
- Longitud de entrada limitada a 128 tokens, adecuada para mensajes cortos (comentarios, correos, chats), no para documentos largos.

## Casos de uso

- Moderación de comentarios en comunidades turcoparlantes: el modelo etiqueta cada comentario con las seis categorías y los umbrales de `esikler.json` permiten derivar a revisión humana solo los casos de riesgo, reduciendo la carga de moderadores.
- Filtrado de correo en servicios para menores (caso real de aLfabe Mail): clasificación en tiempo real de mensajes entrantes para bloquear o marcar amenazas, acoso y contenido de autolesión antes de que lleguen al menor.
- Detección de ciberacoso en chats y foros: la etiqueta Z permite activar avisos o escalado automático cuando se detectan patrones de exclusión o humillación, con la salvedad de que las formas implícitas pueden escaparse.
- Señalización de riesgo de autolesión con derivación a recursos de ayuda: en lugar de bloquear el contenido, la etiqueta KZ puede disparar la inserción de información de apoyo, tal como recomienda el autor.
- Triaje en pipelines de trust & safety: como primera etapa barata (modelo de 184M parámetros, inferencia en CPU int8) antes de modelos generativos o revisores humanos más costosos.
- Investigación sobre toxicidad en turco: el modelo y los umbrales son reproducibles y el código de entrenamiento y evaluación está publicado en GitHub, lo que facilita la comparación con otros clasificadores y la replicación de los conjuntos de prueba.
- Prefiltrado en plataformas educativas o de mensajería con mezcla de turco e inglés: la heurística de idioma del autor permite enrutar cada mensaje al submodelo correspondiente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre cuatro conjuntos de prueba etiquetados manualmente y no usados en entrenamiento. La medición se hizo sobre el sistema en producción (red neuronal + capa de reglas, int8, CPU), no sobre el modelo aislado.

| Test | Precisión 1.1.1 | Precisión 1.2 | Falsos positivos 1.2 | Falsos negativos 1.2 |
|---|---|---|---|---|
| Turco general (315 frases) | 97,5 % | 97,8 % | 3 / 135 | 4 / 180 |
| Turco difícil (102) | 90,2 % | 92,2 % | 0 / 48 | 8 / 54 |
| Turco funcional (71, enfoque HateCheck) | 81,7 % | 91,5 % | 2 / 47 | 4 / 24 |
| Inglés (68) | 61,8 % | 95,6 % | 3 / 34 | 0 / 34 |

Macro-F1 en el conjunto de validación: 0,936 para turco y 0,914 para inglés. No se han publicado comparaciones con otros clasificadores de toxicidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó 4,9 GB de pico con batch 32 y fp16; la inferencia en fp32 de un modelo de 184M parámetros ocupa del orden de 0,7-0,8 GB de pesos, y en int8 alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más sirve para entrenar (probado en RTX 3060 12 GB y RTX 4060 Laptop 8 GB); para inferencia basta una GPU de gama baja o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con al menos 8 GB para entrenamiento y prácticamente cualquiera para inferencia.
- Despliegue: transformers con PyTorch, Text Embeddings Inference (el modelo lleva la etiqueta `text-embeddings-inference`), endpoints compatibles y exportación a ONNX/int8 para CPU. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles de forma numérica. El autor sí documenta tiempos de entrenamiento: 17,2 min en RTX 3060 12 GB y 19,8 min en RTX 4060 Laptop para el modelo turco; 13,1 y 13,9 min para el inglés; unas 13 horas estimadas en CPU (i7-13620H) para el turco.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| KAMA 1.2 (turco) | BERTurk multietiqueta | 184 M | 128 tokens | tr, en (dos modelos) | Apache-2.0 |
| BERTurk base (`dbmdz/bert-base-turkish-128k-uncased`) | Encoder base sin cabeza de moderación | ~110 M (no confirmado en la información) | 512 tokens típicos (no confirmado) | tr | MIT |
| DistilRoBERTa base (`distilbert/distilroberta-base`) | Encoder base sin cabeza de moderación | ~82 M (no confirmado en la información) | 512 tokens típicos (no confirmado) | en | Apache-2.0 |

No se dispone de datos de benchmarks de clasificadores de toxicidad alternativos en la información proporcionada, por lo que la comparación de rendimiento con otros modelos de moderación no está disponible.

## Limitaciones y advertencias

- Los conjuntos de prueba son pequeños y escritos por el propio autor; los porcentajes reales en producción pueden diferir.
- Formas evasivas siguen escapándose: insultos indirectos ("no puedo decir que seas tonto, porque lo eres"), amenazas implícitas ("esta noche estaré delante de tu casa") y exclusión ("invité a todos menos a ti").
- Parte de los ejemplos ingleses de acoso y autolesión fueron redactados por el equipo, por lo que el F1 de validación en inglés es optimista según el propio autor.
- La frontera entre vejación y crítica dura no siempre es clara; se recomienda supervisión humana en decisiones críticas.
- Ante detección de autolesión, el autor recomienda mostrar información de apoyo en lugar de bloquear el contenido.
- Ventana de 128 tokens: textos largos se truncan y pueden perder la parte relevante.
- Solo turco e inglés; otros idiomas no están cubiertos.
- Licencia Apache-2.0 para los pesos, pero los modelos base (BERTurk MIT, DistilRoBERTa Apache-2.0) y los datasets (CC-BY-2.0, CC0, Apache-2.0) mantienen sus condiciones; conviene revisarlas para uso comercial.
- Riesgo de sesgo y de falsos positivos en lenguaje coloquial o dialectal no representado en el entrenamiento; no se documentan auditorías de sesgo.
- El modelo es un clasificador, no un generador: no puede explicar sus decisiones ni razonar sobre el contexto de la conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/originedge/kama-1.2
- Organización Origin Edge: https://oedge.xyz
- API del servicio: https://ai.oedge.xyz
- Repositorio de código y mediciones: https://github.com/Origin-Edge/kama-ai
- Heurística de detección de idioma: https://github.com/Origin-Edge/kama-ai/blob/main/servis/kama_model.py
- Capa de reglas: https://github.com/Origin-Edge/kama-ai/blob/main/katman/kama_core.py
- Modelo base turco: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Modelo base inglés: https://huggingface.co/distilbert/distilroberta-base
- Dataset turco: https://huggingface.co/datasets/Overfit-GM/turkish-toxic-language
- Dataset turco: https://huggingface.co/datasets/Toygar/turkish-offensive-language-detection
- Dataset inglés: https://huggingface.co/datasets/google/civil_comments
