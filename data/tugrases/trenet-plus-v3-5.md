# Tugrases/trenet-plus-v3.5

## Resumen

trenet+-v3.5 es un modelo de lenguaje experimental de aproximadamente 110 millones de parámetros, desarrollado por Tugrases y entrenado desde cero para turco con soporte ligero de inglés. Se trata de un transformer decoder-only de diseno propio, orientado a un objetivo acotado: explorar hasta dónde puede llegar un modelo pequeno en conversación cotidiana, seguimiento de contexto multi-turno, razonamiento básico y uso de herramientas.

El modelo es la tercera iteración de la familia trenet+, doblando la capacidad de su predecesor v2.5 (55M) y cuadruplicando la de v1.5 (25M). Incorpora una ventana de contexto de 4096 tokens, un modo opcional de razonamiento corto mediante etiquetas think y herramientas integradas para ejecución de código Python, búsqueda en Wikipedia y selección aleatoria. Está publicado bajo licencia MIT, lo que permite uso, modificación y redistribución con atribución.

Su relevancia es principalmente investigadora: sirve como referencia de hasta dónde rinde un modelo de ~100M parámetros en turco con un pipeline de preentrenamiento, adaptación a contexto largo, ajuste conversacional con herramientas y DPO. El propio autor advierte que es un experimento y que no debe usarse para tareas serias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, diseno propio para escala pequena |
| Parametros totales | 115.217.086 (inferencia declarada: 109,2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (principal), inglés (soporte ligero) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), con tokenizer.json y config.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura propia, dimensionado para un régimen de ~110M parámetros. No se publican detalles sobre número de capas, dimensión oculta, cabezas de atención ni tipo de atención (si es MHA, GQA o similar); la model card solo indica que la arquitectura es de diseno propio y que el tokenizer incorpora etiquetas de herramientas en turco.

El entrenamiento se realizó en varias fases: preentrenamiento sobre aproximadamente 3.500 millones de tokens, adaptación a contexto largo, ajuste fino conversacional y de uso de herramientas, y una etapa final de DPO. El dataset y los detalles de composición no se comparten. La innovación destacable no está en la arquitectura sino en el protocolo de herramientas embebido en el tokenizer y en el modo de razonamiento corto opcional, que el modelo activa con etiquetas think cuando se le solicita.

## Capacidades

- Generación de texto conversacional en turco natural, con empatía y seguimiento de restricciones y temas a lo largo de varios turnos.
- Razonamiento corto opcional mediante etiquetas think, activable por bandera (`--dusun`) o por prompt.
- Uso de herramientas integradas: ejecución segura de código Python, búsqueda en Wikipedia y selección aleatoria, invocadas mediante etiquetas específicas en el tokenizer.
- Resolución de problemas sencillos de porcentajes, probabilidades, ordenaciones y trazado de ejecución de código Python.
- Seguimiento de instrucciones cortas.
- Comprensión básica de inglés.
- Sin soporte documentado de visión, audio, function calling genérico estilo OpenAI ni agentes multi-paso complejos más allá de las herramientas integradas.

## Casos de uso

- Asistente conversacional en turco para entornos con recursos muy limitados: el modelo cabe en CPU y en GPUs de gama baja, por lo que puede desplegarse en dispositivos embebidos o servidores sin acelerador para chat cotidiano con contexto de hasta 4096 tokens.
- Prototipado de pipelines de agentes con herramientas: sirve para validar flujos de invocación de código, búsqueda y selección aleatoria antes de migrar a modelos mayores, gracias a su protocolo de etiquetas documentado.
- Educación y demostraciones: útil para ensenar cómo funciona un modelo de lenguaje pequeno, el efecto del DPO y el uso de herramientas, con ejemplos de razonamiento verificables (probabilidad con dados, ordenaciones).
- Evaluación comparativa de modelos turcos pequenos: su tabla de benchmarks públicos (XCOPA-TR, HellaSwag-TR, ARC-Challenge-TR, Belebele-TR, TurkishMMLU, GSM8K-TR) permite usarlo como línea base en experimentos académicos.
- Generación de respuestas cortas en turco para formularios, FAQs o asistentes de soporte de primer nivel, donde la latencia y el coste importan más que la profundidad.
- Trazado y explicación de fragmentos de código Python simples en contextos docentes, apoyándose en la herramienta de ejecución para verificar resultados.
- Filtrado o clasificación ligera de texto en turco dentro de pipelines, siempre que se valide el comportamiento por tratarse de un modelo experimental.

## Benchmarks y rendimiento

Resultados publicados por el autor en benchmarks turcos abiertos (0-shot; los seis primeros por log-probabilidad, GSM8K-TR generativo sobre subconjunto limpio con herramientas y razonamiento activados):

| Benchmark | Preguntas | Azar | v1.5 (25M) | v2.5 (55M) | v3.5 (110M) |
|---|---:|---:|---:|---:|---:|
| XCOPA-TR | 500 | 50,0% | 54,4% | 57,2% | 58,2% |
| HellaSwag-TR | 1.997 | 25,0% | 25,4% | 29,1% | 29,1% |
| WinoGrande-TR | 1.266 | 50,0% | 49,5% | 48,7% | 48,1% |
| ARC-Challenge-TR | 1.172 | 25,0% | 24,3% | 26,2% | 27,6% |
| Belebele-TR | 900 | 25,0% | 30,3% | 30,3% | 31,6% |
| TurkishMMLU | 900 | 20,0% | 18,3% | 19,3% | 20,2% |
| Media (6 MC) | 6.735 | 32,5% | 33,7% | 35,1% | 35,8% |
| GSM8K-TR (limpio, herramientas + razonamiento) | 56 | 0,0% | 0,0% | 1,6% | 7,1% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,25 GB para los pesos (115M parámetros), más overhead de activaciones y KV cache para 4096 tokens; en la práctica, menos de 1 GB.
- En cuantización de 8 bits o 4 bits (si se generan pesos compatibles) el modelo ocuparía del orden de 120 MB y 60 MB respectivamente; no se distribuyen variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada (RTX 3060, RTX 4090, etc.); también funciona en CPU, según indica el autor.
- Cabe en GPUs integradas y en dispositivos de borde con suficiente memoria.
- Opciones de despliegue: el repositorio incluye código propio (`trenet/`, `chat.py`, `arac.py`) basado en torch, tokenizers y safetensors. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| trenet+-v3.5 | ~110M | 4096 | tr, en | MIT | Experimental, herramientas integradas, benchmarks turcos publicados |
| trenet+-v2.5 | ~55M | no disponible | tr, en | MIT | Versión previa de la misma familia |
| trenet+-v1.5 | ~25M | no disponible | tr, en | MIT | Versión inicial de la familia |
| Alternativas de ~100M en turco | no disponible | no disponible | no disponible | no disponible | No se dispone de comparaciones publicadas en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explícitamente de que no debe usarse para tareas serias ni como fuente de información.
- Alto riesgo de alucinación: puede generar respuestas verosímiles pero falsas en temas que desconoce.
- Razonamiento limitado: no es adecuado para desarrollo de software complejo, matemáticas avanzadas multi-paso ni traducción fluida al inglés.
- Puede construir fórmulas incorrectas al invocar la herramienta de código en problemas complejos.
- En conversaciones muy largas puede confundir detalles antiguos pese a la ventana de 4096 tokens.
- Los benchmarks muestran rendimiento cercano al azar en varias tareas (WinoGrande-TR por debajo del azar, TurkishMMLU en el nivel del azar), lo que refleja la escala del modelo.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al entrenarse sobre datos no publicados, los sesgos son desconocidos.
- Licencia MIT: permite uso comercial, modificación y redistribución conservando el aviso de copyright; no obstante, la calidad del modelo hace desaconsejable su uso en producción sin validación exhaustiva.
- No se distribuyen pesos cuantizados ni integraciones con servidores de inferencia estándar, lo que limita el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v3.5
- Repositorio GitHub (código, terminal y benchmarks): https://github.com/Tuugr4/trenet-plus
