# rmmorg/MiniClass-QCA-Massive

## Resumen

MiniClass-QCA-Massive es un modelo de clasificación de texto (token-classification) desarrollado por el usuario rmmorg, entrenado sobre el conjunto de datos AmazonScience/massive para la tarea de detección de intenciones (intent detection) con 60 clases. Su propósito principal es demostrar el funcionamiento de la arquitectura Linear QCA en tareas de clasificación de texto, según indica el propio autor en la model card.

El modelo está etiquetado para los idiomas ruso (ru) e inglés (en) y se distribuye con la licencia mitnc-1.0, aunque la model card menciona Apache 2.0 en su presentación visual, lo que supone una discrepancia que conviene verificar antes de un uso comercial. El repositorio ocupa 0.0 GB según los metadatos de Hugging Face, lo que sugiere un modelo de tamaño muy reducido.

La relevancia de este modelo radica en su carácter experimental: explora una arquitectura alternativa (Linear QCA) aplicada a una tarea consolidada como es la clasificación de intenciones sobre el benchmark MASSIVE, con un número de descargas muy bajo (35) y sin likes, lo que indica que se trata de un proyecto de investigación incipiente más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linear QCA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | mitnc-1.0 (la model card menciona tambien Apache 2.0) |
| Formato de pesos | no disponible |
| Tarea | token-classification (clasificacion de intenciones, 60 clases) |
| Dataset de entrenamiento | AmazonScience/massive, mteb/massive_intent |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura denominada Linear QCA, presentada por el autor como una alternativa para tareas de clasificación de texto. No se dispone de detalles técnicos sobre la composición interna de dicha arquitectura (número de capas, dimensiones de atención, mecanismo de agregación de tokens ni si se trata de un transformer estándar o de una variante lineal).

El entrenamiento se realizó sobre el dataset AmazonScience/massive, un corpus multilingüe de detección de intenciones con 60 clases, y se referencia también mteb/massive_intent. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset utilizado, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura Linear QCA.

## Capacidades

- Clasificación de texto en 60 clases de intención, orientada a detección de intenciones en asistentes conversacionales.
- Soporte multilingüe limitado a ruso e inglés según los metadatos del modelo.
- Tarea de token-classification, lo que implica etiquetado a nivel de token o de secuencia según la implementación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- No se documenta generación de texto libre; el modelo está orientado exclusivamente a clasificación.

## Casos de uso

- Detección de intenciones en asistentes virtuales: el modelo clasifica una consulta del usuario en una de las 60 categorías de intención del dataset MASSIVE, lo que permite enrutar la petición al flujo de diálogo correspondiente en sistemas de atención al cliente.
- Enrutamiento de tickets de soporte: dado un mensaje entrante en ruso o inglés, el modelo asigna una etiqueta de intención que puede mapearse a colas de soporte o departamentos concretos, reduciendo la clasificación manual.
- Filtrado y preprocesado en pipelines de datos: el modelo puede etiquetar grandes volúmenes de consultas para construir datasets anotados o para segmentar corpus por intención antes de entrenar otros modelos.
- Investigación sobre arquitecturas alternativas: al ser una demostración de Linear QCA, resulta adecuado como punto de partida para reproducir experimentos de clasificación con arquitecturas no transformer y comparar su comportamiento frente a baselines.
- Clasificación de comandos en interfaces de voz o chatbots de dominio cerrado: con 60 clases predefinidas, puede integrarse en un sistema de diálogo que necesite identificar la acción solicitada por el usuario en ruso o inglés.
- Evaluación comparativa en benchmarks multilingües: el modelo puede servir como baseline experimental en pruebas sobre MASSIVE o massive_intent para medir el rendimiento de Linear QCA frente a clasificadores estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB según Hugging Face, lo que sugiere un modelo muy pequeño que probablemente quepa en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible; por el tamaño aparente del modelo, no se requieren GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido del repositorio, aunque no se especifican requisitos concretos.
- Opciones de despliegue: no disponible; al ser un modelo de token-classification, podría servirse con frameworks estándar de Hugging Face (transformers, pipelines) o con servidores de inferencia como TGI o vLLM si el formato de pesos es compatible, dato que no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. Como referencia de categoría, los clasificadores de intenciones sobre MASSIVE suelen basarse en modelos transformer multilingües (por ejemplo, variantes de XLM-R o mBERT), pero no se han proporcionado datos de rendimiento ni especificaciones de este modelo que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniClass-QCA-Massive | no disponible | no disponible | no disponible | mitnc-1.0 | Hugging Face (35 descargas) |
| Alternativas transformer sobre MASSIVE | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al entrenarse sobre MASSIVE (corpus de asistentes virtuales), el modelo puede heredar los sesgos de dominio y de idioma del dataset.
- Riesgo de alucinación: en una tarea de clasificación con 60 clases cerradas el riesgo de alucinación en el sentido generativo es bajo, pero sí existe riesgo de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: solo se declaran ruso e inglés; no hay información sobre la longitud máxima de entrada soportada.
- Restricciones de licencia: la licencia declarada es mitnc-1.0, mientras que la model card muestra Apache 2.0; esta discrepancia debe resolverse consultando el archivo LICENSE.txt antes de cualquier uso comercial.
- Caveats para producción: el modelo tiene 35 descargas y 0 likes, sin benchmarks publicados ni documentación de arquitectura detallada; no es recomendable para producción sin una evaluación propia exhaustiva.
- El propósito declarado del modelo es demostrar la arquitectura Linear QCA, no ofrecer un clasificador optimizado para uso real.

## Enlaces

- Hugging Face: https://huggingface.co/rmmorg/MiniClass-QCA-Massive
- Licencia: https://huggingface.co/rmmorg/MiniClass-QCA-Massive/blob/main/LICENSE.txt
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Dataset mteb/massive_intent: https://huggingface.co/datasets/mteb/massive_intent
