# YUGOROU/1m-japanese-lm

## Resumen

El modelo 1m-japanese-lm (identificador YUGOROU/1m-japanese-lm en Hugging Face) es un experimento de demostracion publicado por el desarrollador Yugo Ito. Se trata de un Transformer recurrente con bucle (looped Transformer) de apenas 682.240 parametros que no genera japones directamente, sino que aprende una lengua artificial disenada ("artificial language v0.1") que un conversor basado en reglas traduce posteriormente a japones. El objetivo no es competir con modelos de lenguaje convencionales, sino validar una arquitectura de representacion intermedia donde el modelo aprende la estructura semantica y el realizer solo produce la superficie.

El modelo se entrena con 300 millones de tokens a lo largo de 195.313 pasos sobre una NVIDIA L4, con un loss final de 1,0495 y un tiempo de entrenamiento de 2 horas y 10 minutos. Su vocabulario es minimo (193 tokens) y opera en el dominio de conversaciones cotidianas (comida, horarios, planes), con un lexico de 26 verbos, 49 sustantivos y 19 expresiones de tiempo.

Es relevante como caso de estudio academico sobre generalizacion combinatoria en modelos pequenos: la evaluacion reporta una tasa de validez gramatical de 1,000 y cero violaciones de restricciones incluso en el 26,4 % de combinaciones de significado no vistas durante el entrenamiento. No obstante, su utilidad practica como modelo de produccion es practicamente nula, dado su tamano, vocabulario y dominio cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (prelude 1 + recurrent 2 × 8 iteraciones + coda 1) |
| Parametros totales | 682.240 (vocabulario de 193 tokens) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (solo checkpoint en PyTorch) |
| Idiomas soportados | Japones como superficie de salida (el modelo opera sobre una lengua artificial de 193 tokens) |
| Licencia | MIT (segun la model card y el repositorio) |
| Formato de pesos | PyTorch state_dict (`checkpoint.pt`) acompanado de `config.json` |

## Arquitectura y entrenamiento

El modelo sigue un diseno de Looped Transformer: un bloque de preludio, un bloque recurrente que se ejecuta 8 iteraciones y un bloque final (coda), configurado con dim=128, FFN de 256 y 4 cabezas de atencion. El vocabulario de 193 tokens codifica una gramatica de lengua artificial con campos de tipo de frase (`@decl|@int`, `@plain|@polite`, `@past|@nonpast`, `@pos|@neg`), modificadores opcionales de tiempo, lugar, objetivo, acompanante y objeto, seguidos de un verbo y un marcador de fin.

El entrenamiento cubre 300 millones de tokens y 195.313 pasos, con un loss final de 1,0495, realizado en una NVIDIA L4 mediante HF Jobs en 2 horas y 10 minutos. La model card no especifica composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; en su lugar, describe un pipeline deterministico: encoder/parser inversos entre japones y tokens artificiales, y un realizer basado en diccionario y reglas explicitas para la superficie japonesa. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de secuencias token a token dentro de la gramatica de la lengua artificial v0.1.
- Finalizacion de prefijos con restricciones de marco (cortesia, tiempo, lugar, objeto, acompanante) especificadas en el prompt.
- Razonamiento composicional acotado: la evaluacion reporta generalizacion a combinaciones de significado no vistas (26,4 % en holdout) con cero violaciones.
- Traduccion al japones de la salida del modelo mediante un realizer basado en reglas (no es una capacidad del modelo en si).
- Dominio cerrado de conversacion cotidiana (comida, horarios, planes) con 26 verbos, 49 sustantivos y 19 expresiones de tiempo.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, uso de agentes ni modo pensamiento.

## Casos de uso

- Investigacion sobre generalizacion combinatoria: el modelo sirve para estudiar hasta que punto una red de menos de 1 millon de parametros puede aprender gramaticas con restricciones y extrapolar a combinaciones no vistas.
- Demostracion de diseno desacoplado semantica-superficie: util como referencia para prototipos que separan un modelo de planificacion/estructura y un realizer determinista que produce texto natural.
- Ensenanza de arquitecturas de Transformer recurrente: la implementacion (preludio + bucle + coda) y su `checkpoint.pt` permiten reproducir analisis de estabilidad de probabilidades tras N iteraciones del bloque recurrente.
- Pruebas de evaluacion con LLM judge: el diseno de la evaluacion (naturalidad, correspondencia de significado, adecuacion de dominio) es reutilizable como plantilla para otros modelos de dominio cerrado.
- Generacion controlada de frases en japones: en un escenario acotado se puede invocar la API de Python para construir marcos y que el modelo elija contenido, reservando el realizer para el texto final.
- Referencia para pipelines de sintesis de datos: el codigo puede usarse como generador de pares (significado, tokens, frase) en la ensenanza de modelos mas grandes.

## Benchmarks y rendimiento

Metricas reportadas en la model card para el checkpoint entrenado con 300 millones de tokens:

| Metrica | Valor |
|---|---|
| Tasa de gramatica valida | 1,000 |
| Tasa de restricciones cumplidas | 1,000 (0 violaciones) |
| Prefix continuacion limpia (distribucion de entrenamiento) | 1,000 |
| Prefix continuacion limpia (combinaciones no vistas) | 1,000 |
| Brecha de generalizacion | +0,000 |
| LLM judge: naturalidad | 3,94 / 5,00 |
| LLM judge: correspondencia de significado | 5,00 / 5,00 |
| LLM judge: adecuacion de dominio | 3,50 / 5,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, JGLUE u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB. El checkpoint (`checkpoint.pt`) ocupa unos pocos MB (682.240 parametros en precision completa), con picos adicionales por el bucle de 8 iteraciones y los estados intermedios, pero muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU. El entrenamiento se realizo en una NVIDIA L4.
- Cabe en GPU consumer: si, en todas las GPU actuales y en CPU.
- Opciones de despliegue: la model card propone CLI (`python -m m1_japanese_lm.chat --ckpt checkpoint.pt`) y un servidor web propio (`--serve --port 8000`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Dado el tamano y el bucle de 8 iteraciones, se espera que la generacion sea practicamente instantanea en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (una lengua artificial disenada con realizer basado en reglas y menos de 1 millon de parametros). Compararlo con LLMs japoneses convencionales no seria metodologicamente adecuado por la diferencia de escala (inferior a 1M frente a miles de millones de parametros), vocabulario (193 frente a decenas de miles) y dominio (reglas cerradas frente a lenguaje abierto).

## Limitaciones y advertencias

- El modelo no produce japones de forma directa: toda la superficie de salida depende de un realizer basado en reglas, por lo que el comportamiento end-to-end esta condicionado por ese componente externo.
- Dominio extremadamente restringido: 26 verbos, 49 sustantivos y 19 expresiones de tiempo. Cualquier generacion fuera de ese lexico es invalida.
- Vocabulario de 193 tokens: no es apto para generacion abierta ni para tareas generales de lenguaje natural.
- No hay informacion sobre sesgos ni sobre composicion del dataset, lo que impide evaluar riesgos de sesgo de genero, origen o estereotipos en las frases generadas.
- Riesgo de alucinacion acotado por la gramatica cerrada, pero no evaluado especificamente sobre combinaciones fuera de rango; el LLM judge con naturalidad de 3,94 puede indicar frases gramaticalmente validas pero poco idiomaticas.
- Licencia MIT segun la model card y el repositorio; no obstante, el identificador de Hugging Face no expone campo de licencia, por lo que conviene verificar el archivo LICENSE del repositorio GitHub antes de uso comercial.
- Modelo experimental (v0.1) con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: sin garantia de mantenimiento ni soporte.
- No dispone de tool calling, uso de agentes, vision, audio ni otras capacidades documentadas.
- La implementacion solo se publica como checkpoint PyTorch y codigo Python; no hay versiones GGUF ni integracion en servidores de inferencia populares.

## Enlaces

- Hugging Face: https://huggingface.co/YUGOROU/1m-japanese-lm
- Repositorio GitHub: https://github.com/YUGOROU/1m-lm
- Documento de diseno (referencia en la model card): `docs/1m-japanese-lm-design-v0.1.md`
- Documento de evaluacion (referencia en la model card): `docs/eval-design-v0.1.md`
- Contacto del autor: build@yugoito.dev
