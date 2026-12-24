# saksornr/Qwen3.5-4B-LawFirm-Study-240steps

## Resumen

Qwen3.5-4B-LawFirm-Study-240steps (denominado "Study-Med" en el articulo del autor) es un punto de control de Qwen/Qwen3.5-4B sometido a un ajuste fino completo de 240 pasos sobre preguntas y respuestas que el propio autor genero a partir de los ficheros sinteticos de un bufete de abogados ficticio (Calderwood & Harkness, del proyecto Harvey LAB). Lo publica el usuario saksornr como reproducion a pequena escala de la idea de "study" de Engram, un experimento centrado en inyectar conocimiento documental en un modelo pequeno mediante ajuste supervisado.

El modelo conserva la arquitectura y el pipeline multimodal image-text-to-text de su base, con 4.539.265.536 parametros (aproximadamente 4,54 mil millones) y pesos en safetensors. Su relevancia no reside en el rendimiento, sino en el resultado negativo que documenta: con herramientas de busqueda indexada, la version ajustada aprueba el 26,2 % de los criterios de rubrica en 80 tareas de evaluacion frente al 32,1 % del modelo sin ajustar, aunque consume 9.971 tokens por consulta en lugar de 33.147. En preguntas cerradas de si/no sin herramientas, la tasa de acierto en respuestas "si" sube del 8,4 % al 18,5 %, pero la de "no" cae del 84,9 % al 65,0 %, lo que deja el equilibrio en 41,7 % frente al 46,6 % de la base.

El artefacto es de investigacion: el autor advierte explicitamente de que no debe usarse para trabajo legal real, que los datos de entrenamiento describen un bufete y unos asuntos ficticios, y que las puntuaciones provienen de un unico juez local (Qwen4-35B-A3B) y en su mayoria de una sola ejecucion. La diferencia del modelo frente a la base incluye el cero en su intervalo de confianza del 95 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal image-text-to-text (transformers); detalles internos de capas no disponibles |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible; los pesos se publican en bfloat16 y el ejemplo de carga usa dtype="bfloat16" |
| Idiomas soportados | ingles (en) segun los metadatos de la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se carga con la clase AutoModelForImageTextToText de transformers, lo que indica que mantiene la torre de vision y el flujo de entrada imagen-texto de la familia Qwen3.5. El ajuste es completo (full fine-tuning), no LoRA, durante 240 pasos. No se especifican hiperparametros, tasa de aprendizaje, tamano de lote, datos de RLHF o DPO, ni composicion exacta del conjunto de entrenamiento; la model card solo indica que las preguntas y respuestas se generaron a partir de los ficheros de un bufete sintetico.

La innovacion tecnica del experimento no esta en el modelo sino en el procedimiento: se genera un corpus documental sintetico (documents de Harvey LAB, con personas, empresas y asuntos ficticios) y se crea un conjunto de pares pregunta-respuesta derivados de esos ficheros para ensenar "facts del despacho" al modelo. El resultado cuantitativo muestra que este procedimiento altera el sesgo de respuesta del modelo: mejora la deteccion de "si" verdaderos a costa de empeorar la de "no", de modo que no se demuestra una adquisicion efectiva de hechos. El articulo enlazado detalla el diseno y las puntuaciones por tarea.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato de chat heredado de Qwen3.5.
- Entrada multimodal imagen-texto, segun el pipeline image-text-to-text declarado en el Hub.
- Uso con herramientas de busqueda indexada: en la evaluacion del autor el modelo las emplea de forma activa, reduciendo el consumo de tokens de 33.147 a 9.971 por consulta frente a la base.
- Responde a preguntas cerradas de si/no sobre un dominio documental concreto (el bufete sintetico), con una tasa de acierto en "si" del 18,5 % y en "no" del 65,0 %.
- No se documentan capacidades de razonamiento agente, tool calling estructurado ni modo de pensamiento especificas del ajuste; se heredan en su caso del modelo base y no estan verificadas en la informacion disponible.

## Casos de uso

- Estudio de reproduccion de tecnicas de inyeccion de conocimiento documental: el artefacto sirve como referencia negativa para evaluar si un ajuste supervisado sobre pares derivados de documentos transfiere hechos al modelo, comparando con la base sin ajustar en las mismas 80 tareas.
- Investigacion sobre calibracion si/no en modelos pequenos: permite analizar como el ajuste mueve el sesgo de respuesta (de 8,4 % a 18,5 % en "si") y disenar mecanismos de correccion de sesgo.
- Analisis de eficiencia con herramientas de recuperacion: sirve para estudiar por que el modelo ajustado consume un tercio de los tokens de la base (9.971 frente a 33.147) al usar busqueda indexada, y que trade-off existe con la precision.
- Evaluacion automatizada con juez LLM: los pares de preguntas y las rubricas del experimento pueden reutilizarse como conjunto de test para probar metodologias de juez local (Qwen4-35B-A3B) y su variabilidad entre ejecuciones.
- Docencia sobre riesgos de ajuste fino: ilustra un caso documentado en el que el rendimiento agente empeora (26,2 % frente a 32,1 %), un escenario util en cursos de ingenieria de modelos.
- Pruebas de carga de modelos multimodales: el ejemplo de carga con AutoModelForImageTextToText y tokenizer sirve como plantilla para validar entornos de transformadores con pesos bfloat16.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | Modelo base sin ajustar | Este modelo |
|---|---|---|
| Criterios de rubrica superados en 80 tareas con busqueda indexada | 32,1 % | 26,2 % |
| Tokens por consulta | 33.147 | 9.971 |
| Acierto en preguntas de si/no con respuesta "si" | 8,4 % | 18,5 % |
| Acierto en preguntas de si/no con respuesta "no" | 84,9 % | 65,0 % |
| Balanced (media equilibrada) | 46,6 % | 41,7 % |

El autor senala que la diferencia en rendimiento agente tiene un intervalo de confianza del 95 % que incluye el cero y que las puntuaciones provienen de un unico juez local y, en su mayoria, de una sola ejecucion. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 9,1 GB solo de pesos; con cache KV y activaciones, en torno a 12-16 GB para periodos cortos, dependiendo de la longitud de contexto, que no se especifica.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM para bfloat16; en cuantizacion de 8 bits bastaria con unas 6-8 GB y en 4 bits con unas 4-5 GB, aunque el autor no publica cuantizaciones GGUF ni verificaciones de estos valores.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4080/4090 (16-24 GB) con bfloat16; en tarjetas de 8 GB sera necesario cuantizar, con el riesgo de perdida de calidad que ello implica en un modelo de 4,54 mil millones de parametros.
- Opciones de despliegue: transformers con AutoModelForImageTextToText (unica via documentada por el autor); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-LawFirm-Study-240steps | 4,54 mil millones | no disponible | 26,2 % de criterios; balanced 41,7 % | apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-4B (base) | 4,54 mil millones | no disponible | 32,1 % de criterios; balanced 46,6 % | no disponible en la informacion | Hugging Face |
| Otros ajustes multimodales de ~4 mil millones en dominio legal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante dentro de la informacion disponible es con el modelo base del que deriva: el ajuste reduce el rendimiento agente publicado y empeora el equilibrio de respuestas si/no, a cambio de un uso notablemente menor de tokens con herramientas.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no debe usarse para trabajo legal real.
- Los datos de entrenamiento describen un bufete sintetico (Calderwood & Harkness, de Harvey LAB); personas, empresas y asuntos son ficticios, por lo que el modelo no contiene conocimiento legal aplicable.
- No se demuestra adquisicion de hechos: la mejora en respuestas "si" viene acompanada de una caida en "no", con un balanced inferior al de la base.
- Evaluacion debil: un unico juez local (Qwen4-35B-A3B) y, en su mayoria, ejecuciones unicas; la diferencia de rendimiento agente incluye el cero en su intervalo de confianza del 95 %.
- Riesgo de alucinacion y de sesgo de confirmacion en preguntas de si/no derivado del desequilibrio observado.
- Idioma limitado al ingles segun los metadatos; el comportamiento en castellano no esta evaluado.
- Sin datos sobre longitud de contexto, cuantizaciones verificadas ni benchmarks estandar.
- Licencia apache-2.0, permisiva para uso comercial, pero las condiciones del modelo base Qwen3.5-4B no estan documentadas en la informacion proporcionada y deben verificarse antes de produccion.
- Trabajo independiente: no esta afiliado a Engram, Harvey ni Qwen.
- Numero de descargas y likes en el Hub: 0, sin senales de adopcion ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/Qwen3.5-4B-LawFirm-Study-240steps
- Articulo del autor: https://saksornr.github.io/reproduce-engram/
- Codigo y puntuaciones por tarea: https://github.com/saksornr/reproduce-engram
- Proyecto Harvey LAB (datos sinteticos): https://github.com/harveyai/harvey-labs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
