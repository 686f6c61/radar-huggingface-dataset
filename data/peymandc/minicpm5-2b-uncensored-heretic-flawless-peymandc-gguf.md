# Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF

## Resumen

MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF es la version cuantizada en formato GGUF de un modelo derivado de openbmb/MiniCPM5-2B, un transformer de 2.516.756.480 parametros (aproximadamente 2,5 B) desarrollado originalmente por OpenBMB. El autor Peymandc ha aplicado la herramienta Heretic v2.1.0 para eliminar el comportamiento de rechazo (refusal) integrado en el modelo original sin reentrenarlo ni hacer fine-tuning sobre datos nuevos, un proceso conocido como abliteration o decensoring.

El modelo conserva las capacidades del MiniCPM5-2B original: ventana de contexto nativa de 131.072 tokens, soporte de tool calling, buen rendimiento en codigo y matematicas, y un diseno orientado a ejecucion local y en dispositivos edge. Segun los datos del autor, el modelo original rechaza 100 de 100 prompts de prueba, mientras que esta version rechaza solo 2 (una reduccion del 98%) manteniendo una divergencia KL de 0,0086 respecto al original, lo que indica que la distribucion de salida permanece muy cercana.

La relevancia de esta ficha radica en que ofrece un asistente de 2B parametros ejecutable en hardware modesto, con contexto muy largo y sin las restricciones de rechazo del modelo base, lo que lo hace util para aplicaciones donde el filtrado excesivo resulta problematico. No obstante, la eliminacion de salvaguardas conlleva implicaciones eticas y de seguridad que deben considerarse antes de su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5-2B, no se detalla variante concreta) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (nativo) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base, MiniCPM5-2B de OpenBMB, es un transformer de aproximadamente 2,5 B de parametros disenado para ejecucion en dispositivo (on-device) y entornos edge. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectonicas concretas mas alla de las capacidades declaradas: contexto nativo de 131.072 tokens, tool calling y buen rendimiento en codigo y matematicas.

La modificacion realizada por Peymandc consiste en aplicar Heretic v2.1.0, una herramienta que edita el modelo sin reentrenarlo ni hacer fine-tuning sobre datos nuevos. El objetivo es eliminar el comportamiento de rechazo (refusal) integrado. Segun las metricas del autor medidas sobre el modelo BF16, el original rechaza 100 de 100 prompts de prueba y esta version rechaza solo 2 (2%), con una divergencia KL de 0,0086 respecto al original. Estas metricas no se han vuelto a medir en cada archivo cuantizado. La cuantizacion GGUF se realizo a partir del modelo BF16 del autor.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento, codigo y matematicas, segun las capacidades declaradas del MiniCPM5-2B original.
- Soporte de tool calling / function calling.
- Ventana de contexto nativa de 131.072 tokens, adecuada para conversaciones largas y documentos extensos.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento de rechazo reducido: segun el autor, solo 2 de 100 prompts de prueba son rechazados, frente a 100 de 100 en el original.
- Orientado a ejecucion local y en dispositivos edge mediante llama.cpp, Ollama y LM Studio.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el hilo de la conversacion sin truncar historial en sesiones extensas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar fragmentos de codigo en ingles, con la ventaja de ejecutarse en hardware modesto.
- Asistente local en dispositivos edge: al ocupar entre 1,56 GB (Q4_K_M) y 5,04 GB (BF16), puede desplegarse en portatiles, mini-PC o dispositivos con GPU integrada mediante Ollama o LM Studio.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos sin dividirlos en fragmentos.
- Chat sin filtrado excesivo para investigacion: util en entornos de investigacion donde las respuestas del modelo base resultan demasiado restrictivas, siempre que se apliquen las salvaguardas adecuadas a nivel de aplicacion.
- Agentes multi-paso: el soporte de tool calling y el contexto largo permiten construir agentes que encadenan llamadas a herramientas y mantienen estado a lo largo de muchas iteraciones.
- Educacion y tutoria en ingles y chino: generacion de explicaciones y ejercicios en ambos idiomas, con la ventaja de ejecucion local sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye las siguientes metricas propias del autor, medidas sobre el modelo BF16:

| Metrica | Valor | Notas |
|---|---|---|
| Tasa de rechazo (refusal rate) | 2% (2/100) | Original: 100% (100/100) |
| Divergencia KL respecto al original | 0,0086 | 0 = identico al original |
| Rendimiento del modelo base (OpenBMB) | Media de 53,9 en su clase 2B | Segun OpenBMB, supera a modelos de clase 4B de su conjunto de comparacion |

Estas metricas no se han vuelto a medir en cada archivo cuantizado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamano del archivo mas espacio extra para la cache KV. Q4_K_M: ~1,56 GB; Q6_K: ~2,07 GB; Q8_0: ~2,68 GB; BF16: ~5,04 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el tamano del modelo, cabe en GPU consumer como RTX 3060, RTX 4060, RTX 4090 y similares, asi como en Apple Silicon con memoria unificada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2-6 GB de VRAM libre segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp (llama cli / llama serve), Ollama, LM Studio y otras aplicaciones basadas en llama.cpp. El modelo base en safetensors soporta Transformers, vLLM y SGLang segun la model card del autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por OpenBMB: temperature 1.0, top_p 0.95, min_p 0.0, repetition penalty 1.05 (solo si se observa repeticion). Se advierte que el valor por defecto min_p=0.05 de llama.cpp puede causar salidas repetitivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF | ~2,5 B | 131.072 tokens | Apache-2.0 | Version decensored; rechazo 2% |
| openbmb/MiniCPM5-2B (original) | ~2,5 B | 131.072 tokens | Apache-2.0 | Modelo base; rechazo 100% en la prueba del autor |
| Modelos de clase 4B del conjunto de comparacion de OpenBMB | ~4 B | No disponible | No disponible | Segun OpenBMB, MiniCPM5-2B obtiene media 53,9 y supera a estos en su conjunto de comparacion |

No se dispone de datos detallados de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion del comportamiento de rechazo (abliteration) implica que el modelo puede generar contenido inapropiado, peligroso o danino sin las salvaguardas del modelo original. Es responsabilidad del desplegador aplicar filtros y politicas a nivel de aplicacion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de un modelo entrenado principalmente en ingles y chino, es probable que presente sesgos propios de esos datos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta version.
- Limitaciones de idioma: solo ingles y chino; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el desplegador debe asumir la responsabilidad sobre el contenido generado tras la eliminacion de salvaguardas.
- Las metricas de rechazo y divergencia KL se midieron solo sobre el modelo BF16; las versiones cuantizadas pueden comportarse de forma ligeramente distinta.
- La cuantizacion introduce perdida de precision; las versiones de menor bit pueden divergir mas del BF16.
- El modelo tiene solo ~2,5 B de parametros, por lo que su capacidad de razonamiento complejo es inferior a la de modelos de mayor tamano.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base (datos, RLHF/DPO), lo que limita la evaluacion de sus sesgos y limitaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF
- Modelo base (safetensors): https://huggingface.co/Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc
- Modelo original OpenBMB: https://huggingface.co/openbmb/MiniCPM5-2B
- Heretic: https://heretic-project.org
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
- Articulos referenciados en los tags: arxiv:2506.07900 y arxiv:2602.09003 (no se dispone de detalles adicionales en la informacion proporcionada)
