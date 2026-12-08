# preferedev/gpt-oss-apex

## Resumen

gpt-oss-apex es un ajuste fino por LoRA del modelo abierto gpt-oss-20b de OpenAI, desarrollado de forma independiente por el usuario preferedev. El modelo parte del checkpoint en BF16 publicado por Unsloth (unsloth/gpt-oss-20b-BF16) y aplica un post-entrenamiento de estilo GRPO offline con un objetivo de acortamiento estricto: premiar las completaciones correctas mas cortas dentro de cada grupo de problemas. El resultado se fusiona en un checkpoint completo en BF16, sin adaptadores separados.

La propuesta es concreta: mantener el razonamiento de alta intensidad del modelo base pero reducir la cola de tokens improductiva. Segun la model card, sobre una evaluacion congelada de 871 problemas matematicos, el modelo alcanza un 91,27% de acierto (795/871) con una media de 11.279,8 tokens de razonamiento, lo que supone +2,07 puntos porcentuales de precision y un 30,76% menos de tokens de razonamiento frente al modo high del modelo base.

Es relevante para quien despliega razonamiento matematico de alta calidad y necesita controlar el coste por consulta: el modelo conserva el comportamiento de razonamiento alto, pero recorta aproximadamente 5.000 tokens por problema respecto al base high. La arquitectura subyacente es la de gpt-oss-20b (transformer denso de unos 20.900 millones de parametros), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gpt-oss-20b de OpenAI), ajuste fino LoRA fusionado en BF16 |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible (el modelo base no se documenta como MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo BF16, libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b original y aplica sobre ella un post-entrenamiento de estilo GRPO offline mediante LoRA. La configuracion del adaptador es rango 16, alpha 32, dropout 0,05 y modulos objetivo q/k/v/o de las proyecciones de atencion. Tras el entrenamiento, el adaptador se fusiona en un checkpoint BF16 completo. La revision base utilizada es 5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e.

El entrenamiento se realizo en 50 pasos de optimizador sobre una cohorte de 459 grupos de problemas exclusivos de entrenamiento, con 1.778 completaciones (1.743 correctas y 35 incorrectas, sin filas de parada por longitud). El objetivo es un acortamiento estricto fijo: dentro de cada grupo de problemas, las completaciones correctas se ordenan por longitud relativa y reciben ventaja 1 − posicion_en_longitud; las incorrectas reciben −0,5. Los tokens de control de Harmony se protegieron mediante la mascara de perdida y no se usaron filas de evaluacion reservadas. Se probo tambien una variante con precios de longitud adaptativos por problema, que no mejoro el checkpoint fijo (diferencia de −0,57 pp de precision y +21,5 tokens de razonamiento por problema), por lo que el autor la descarta como resultado negativo.

## Capacidades

- Razonamiento matematico de alta intensidad: resolucion de problemas paso a paso con modo de razonamiento alto y formato de respuesta Harmony.
- Generacion de texto conversacional multi-turno mediante la plantilla de chat de Transformers, que aplica el formato Harmony automaticamente.
- Razonamiento de multiples pasos con cadena de razonamiento extensa (media de 11.279,8 tokens de razonamiento por problema en la evaluacion).
- Salida de respuesta final en formato boxed parseable (95,41% de finales parseables de forma natural en la evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Etiquetas think: el modelo base usa el formato Harmony, que incluye canal de razonamiento; la model card advierte que el canal de razonamiento completo es una superficie de depuracion y no debe exponerse directamente al usuario final.

## Casos de uso

- Evaluacion de investigacion en razonamiento matematico: el modelo sirve como checkpoint de referencia para comparar recetas de post-entrenamiento (GRPO offline, LoRA) sobre el mismo conjunto de problemas congelado, ya que el autor documenta protocolo, semillas y ajustes de generacion.
- Resolucion de problemas matematicos en produccion con control de coste: para cargas donde se necesita precision cercana al modo high del base pero el coste por token es limitante, el recorte del 30,76% en tokens de razonamiento reduce directamente la factura de inferencia.
- Generacion de soluciones paso a paso para plataformas educativas: el modelo produce razonamiento detallado y una respuesta final parseable, lo que permite separar el canal de razonamiento del resultado mostrado al estudiante.
- Benchmarking interno de modelos de razonamiento: al estar disponible como checkpoint BF16 en safetensors y con licencia Apache 2.0, se puede integrar en pipelines de evaluacion comparativa frente al gpt-oss-20b base en sus modos low, medium y high.
- Depuracion y analisis de cadenas de razonamiento: el canal de razonamiento completo permite inspeccionar como el modelo llega a la respuesta, util para auditar fallos de formato o de logica en entornos de investigacion.
- Prototipado de asistentes de matematicas con vLLM: la model card etiqueta el modelo con vllm, lo que indica compatibilidad con ese motor de inferencia para servir el modelo con batching y throughput alto en entornos de investigacion.
- Ajuste fino posterior sobre dominio especifico: al ser un checkpoint completo fusionado y con licencia permisiva, sirve como punto de partida para nuevos ajustes en dominios cientificos o de ingenieria.

## Benchmarks y rendimiento

Evaluacion congelada de 871 problemas matematicos (500 test-ID, 171 fresh, 200 OOD), una semilla de generacion por item, temperatura 1.0, top-p 1.0, penalizacion de repeticion 1.08 y longitud maxima de salida de 65.536 tokens. Las filas con parada por longitud y con final de longitud cero se contaron como fallos.

| Modelo | Precision | Correctas | Tokens de razonamiento medios | Tokens de salida totales medios |
|---|---:|---:|---:|---:|
| base gpt-oss-20b, low effort | 67,16% | 585/871 | 757,3 | 935,2 |
| base gpt-oss-20b, medium effort | 85,76% | 747/871 | 4.066,6 | 4.366,6 |
| base gpt-oss-20b, high effort | 89,21% | 777/871 | 16.291,6 | 16.766,4 |
| gpt-oss-apex | 91,27% | 795/871 | 11.279,8 | 11.569,9 |

Desglose por split del modelo gpt-oss-apex:

| Split | Items | Precision | Tokens de razonamiento medios | Paradas por longitud | Finales de longitud cero |
|---|---:|---:|---:|---:|---:|
| test-ID | 500 | 91,60% | 10.673,2 | 9 | 11 |
| fresh | 171 | 80,12% | 23.192,9 | 13 | 15 |
| OOD | 200 | 100,00% | 2.610,7 | 0 | 0 |
| overall | 871 | 91,27% | 11.279,8 | 22 | 26 |

Intervalos de confianza bootstrap pareados al 95% frente al base high: precision +0,11 a +4,02 pp; tokens de razonamiento −5.697 a −4.328 tokens por problema. Frente al base medium, la precision mejora 5,51 puntos (+3,33 a +7,81) usando mas tokens de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en BF16 con 20.914.757.184 parametros, lo que supone aproximadamente 41,8 GB solo en pesos; con cache KV y overhead de ejecucion se necesita un margen adicional. No se documentan requisitos oficiales en la informacion proporcionada.
- GPU recomendadas: por el tamano en BF16, se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) para inferencia en precision completa sin cuantizar; en configuraciones multi-GPU se puede repartir con device_map="auto".
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en BF16 sin cuantizacion; no se han publicado variantes cuantizadas en la informacion disponible, por lo que no se puede confirmar su viabilidad en RTX 4090 u otras consumer.
- Opciones de despliegue: transformers (pipeline de text-generation), vLLM (etiqueta vllm en la model card) y Unsloth (etiqueta unsloth). No se documenta soporte explicito de llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponible. La model card menciona un apartado de coste y procedencia de la infraestructura, pero el contenido esta truncado y no incluye cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (eval 871) | Tokens de razonamiento | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| gpt-oss-apex | ~20,9 mil millones | no disponible | 91,27% | 11.279,8 | Apache 2.0 | Hugging Face |
| base gpt-oss-20b (high) | ~20,9 mil millones | no disponible | 89,21% | 16.291,6 | Apache 2.0 | Hugging Face |
| base gpt-oss-20b (medium) | ~20,9 mil millones | no disponible | 85,76% | 4.066,6 | Apache 2.0 | Hugging Face |
| base gpt-oss-20b (low) | ~20,9 mil millones | no disponible | 67,16% | 757,3 | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base y sus modos de esfuerzo, ya que la informacion proporcionada no incluye datos de modelos de otros desarrolladores con la misma evaluacion.

## Limitaciones y advertencias

- Una sola semilla de generacion por item: los resultados no estan replicados con multiples semillas, lo que limita la robustez estadistica de las cifras.
- Los problemas fresh siguen siendo la cola dura: 80,12% de precision, 13 paradas por longitud y 15 finales de longitud cero en ese split.
- El formato mejora pero no es perfecto: 40 de 871 filas carecen de una respuesta boxed parseable de forma natural.
- Los resultados son especificos de esta distribucion matematica y de esta configuracion de generacion; no se pueden extrapolar a otros dominios sin nueva evaluacion.
- El modelo sigue usando bastante mas razonamiento que el modo medium nativo del base, por lo que el ahorro es relativo al modo high, no al medium.
- El canal de razonamiento completo es una superficie de depuracion; no debe exponerse directamente al usuario final.
- No se documentan sesgos conocidos ni comportamiento multilingue en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara que es un ajuste fino de investigacion independiente, no afiliado ni respaldado por OpenAI.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo de razonamiento con cadenas largas, conviene validar las respuestas finales en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/preferedev/gpt-oss-apex
- Modelo base de entrenamiento: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI (referencia del upstream): https://huggingface.co/openai/gpt-oss-20b
