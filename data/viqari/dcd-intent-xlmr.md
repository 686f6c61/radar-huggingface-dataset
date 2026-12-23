# Viqari/dcd-intent-xlmr

## Resumen

`Viqari/dcd-intent-xlmr` es un encoder XLM-RoBERTa base afinado para clasificación de intenciones en frases cortas en polaco, orientado a una aplicación de asistente doméstico (organizador del hogar). El modelo reconoce intenciones como "añadir", "hecho", "mover", "borrar" o preguntas sobre planes. Lo desarrolla el usuario Viqari y se distribuye en formato GGUF cuantizado a q8_0 para ejecutarse en teléfono mediante llama.cpp.

El modelo parte de `FacebookAI/xlm-roberta-base` (277 millones de parámetros) y se ha entrenado exclusivamente con frases sintéticas generadas por el propio generador de plantillas de la aplicación, sin datos de usuarios ni texto escrito por personas u otros modelos. Las cabezas de clasificación no se incluyen en este repositorio: se empaquetan dentro de la app y se emparejan con el fichero mediante la clave de metadatos GGUF `md.classifier.run_id`.

Es relevante porque muestra un patrón de despliegue en dispositivo (on-device) para clasificación de intenciones multilingüe con un encoder pequeño y cuantizado, aunque su alcance es muy específico: un dominio cerrado, un único idioma (polaco) y un pipeline declarado de forma ambigua entre `token-classification` e `intent-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 277.451.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base XLM-RoBERTa soporta hasta 512 tokens; no se especifica en la ficha) |
| Tipos de cuantizacion | GGUF q8_0 |
| Idiomas soportados | polaco (pl) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa base (transformer bidireccional con 277 millones de parámetros) afinado como clasificador de intenciones. El pipeline declarado en el Hub es `token-classification`, aunque las etiquetas incluyen `intent-classification` y `feature-extraction`; la model card describe el uso como clasificación de la intención de frases cortas, con las cabezas de clasificación fuera del repositorio.

El entrenamiento se realizó únicamente con frases sintéticas producidas por el generador de plantillas de la aplicación. No se emplearon datos de usuarios ni texto generado por personas u otros modelos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste con RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la conversión a GGUF q8_0 para inferencia en llama.cpp.

## Capacidades

- Clasificación de intenciones en frases cortas en polaco dentro del dominio de un organizador doméstico (añadir, marcar como hecho, mover, borrar, consultar planes).
- Extracción de características (feature extraction) al ser un encoder XLM-RoBERTa.
- Ejecución en dispositivo (on-device) en teléfono mediante llama.cpp con pesos GGUF q8_0.
- Emparejamiento con cabezas de clasificación externas a través de la clave de metadatos GGUF `md.classifier.run_id`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- Capacidad multilingüe: no disponible; el modelo está declarado solo para polaco.

## Casos de uso

- Clasificación de comandos en un asistente doméstico móvil: el modelo recibe una frase corta en polaco y devuelve la intención (añadir, hecho, mover, borrar), permitiendo a la app enrutar la acción sin conexión gracias a los pesos GGUF q8_0.
- Procesamiento en dispositivo sin red: al ejecutarse en llama.cpp en el teléfono, permite clasificar intenciones localmente sin enviar texto del usuario a servidores, lo que encaja con el entrenamiento sin datos reales de usuarios.
- Enrutado de consultas en un chatbot de dominio cerrado: usar el encoder como primera etapa para decidir si una frase es una pregunta sobre planes o una acción sobre una tarea antes de invocar la lógica de negocio.
- Etiquetado previo en pipelines de la app: aprovechar la salida del encoder como señal de intención para priorizar o agrupar entradas en el organizador.
- Prototipado de clasificadores de intenciones en polaco: servir como punto de partida afinable con datos propios del dominio, dado que la licencia MIT facilita su reutilización.
- Extracción de características para tareas auxiliares: usar el encoder como extractor de representaciones para clasificadores ligeros adicionales dentro de la misma aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF q8_0 ocupa 0,3 GB, por lo que la huella de pesos ronda los 300 MB; con overhead de contexto y runtime, el consumo es inferior a 1 GB.
- GPU recomendadas: no disponible; el caso de uso declarado es ejecución en teléfono mediante llama.cpp, no en GPU de servidor.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) y en CPU; también en dispositivos móviles.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Viqari/dcd-intent-xlmr | 277 M | no disponible | pl | MIT | Encoder afinado para intenciones, GGUF q8_0, cabezas fuera del repo |
| FacebookAI/xlm-roberta-base | 277 M | 512 tokens | 100 idiomas | MIT | Modelo base sin afinar; no es un clasificador de intenciones |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se conocen alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- Entrenado solo con frases sintéticas de plantillas: puede degradarse ante formulaciones reales, coloquiales o fuera de plantilla.
- Dominio muy restringido (organizador doméstico); no es un clasificador de intenciones general.
- Un solo idioma declarado (polaco); el rendimiento en otros idiomas no está garantizado pese a partir de XLM-RoBERTa.
- Las cabezas de clasificación no están en el repositorio: sin la app y su `run_id` correspondiente, el fichero no produce etiquetas de intención por sí solo.
- Ambigüedad de pipeline en el Hub (`token-classification` frente a `intent-classification`): conviene verificar el formato de salida esperado antes de integrarlo.
- Riesgo de alucinación no aplica como en modelos generativos, pero sí hay riesgo de clasificación errónea en entradas ambiguas o fuera de distribución.
- Licencia MIT: permite uso comercial, pero el copyright del modelo base corresponde a Facebook, Inc. y sus filiales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Viqari/dcd-intent-xlmr
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
