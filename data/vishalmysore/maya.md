# VishalMysore/maya

## Resumen

Maya v0.2 es un modelo de clasificación de texto especializado en una única tarea: actuar como puerta de decisión sí/no (yes/no gate) sobre un par formado por un texto y una afirmación o pregunta. Desarrollado por VishalMysore, se obtiene por fine-tuning de MoritzLaurer/deberta-v3-large-zeroshot-v2.0, un DeBERTa-v3-large ajustado previamente para zero-shot NLI, y cuenta con 435 millones de parámetros. Su función es devolver P(yes), es decir, la probabilidad de que la afirmación sea verdadera dado el texto, lo que lo convierte en un componente de guardrail para sistemas de agentes y pipelines automatizados.

El modelo aborda un problema concreto: los verificadores genéricos de zero-shot NLI fallan en decisiones críticas, especialmente ante trampas de solapamiento léxico, pares mínimos y contradicciones entre una afirmación y su negación. Maya v0.2 se entrena con textos etiquetados por reglas, redacciones variadas y pares de BoolQ y MNLI para preservar la habilidad general, y publica resultados en conjuntos de test etiquetados a mano que no se usaron para entrenamiento ni selección.

Es relevante ahora porque propone un patrón de despliegue ligero (0,6 s por pregunta en CPU de portátil con 4 hilos) para insertar comprobaciones binarias antes de ejecutar acciones destructivas en agentes. La versión 0.2 sustituye a la 0.1, basada en ModernBERT-base de 150M, y añade calibración de temperatura y soporte de abstención conformal. La licencia es Apache-2.0, con la advertencia de que hereda las restricciones de datos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large, fine-tuned para clasificación de secuencias) |
| Parametros totales | 435.063.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe build int8 ONNX en VishalMysore/mayaWasm |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (con restricciones heredadas del modelo base) |
| Formato de pesos | safetensors; ONNX int8 en el repositorio mayaWasm |

## Arquitectura y entrenamiento

Maya v0.2 es un encoder DeBERTa-v3-large adaptado a clasificación binaria. La entrada es el par (texto, afirmación) tokenizado conjuntamente; la salida son dos logits, donde la etiqueta 0 corresponde a "yes". La probabilidad se obtiene como sigmoid((logits[:, 0] - logits[:, 1]) / 1.65), con la temperatura almacenada en maya_config.json. El modelo se carga con AutoModelForSequenceClassification en float32 sobre CPU para inferencia.

El fine-tuning parte de MoritzLaurer/deberta-v3-large-zeroshot-v2.0 y utiliza textos etiquetados por reglas con redacción variada, pares mínimos y trampas de solapamiento de palabras, además de pares de BoolQ y MNLI para conservar la capacidad general de NLI. El checkpoint final se seleccionó sobre un conjunto de desarrollo separado de 64 respuestas (87,5%). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, y no se menciona RLHF ni DPO, algo esperable en un modelo de clasificación.

La innovación principal no es arquitectónica sino de calibración y evaluación: se publica una temperatura de calibración (ECE de 0,064 en el conjunto v3 y 0,025 en v2), se incluye un abstenedor conformal (maya.conformal.Abstainer) para fijar una banda de "not sure" con tasa de error garantizada, y se evalúa explícitamente la coherencia ante contradicciones entre una afirmación y su negación (12% de error en v3 y 8% en v2, frente al 73% y 30% del punto de partida).

## Capacidades

- Clasificación binaria sí/no: devuelve P(yes) para un par (texto, afirmación) o (texto, pregunta de sí/no).
- Verificación de afirmaciones y NLI: evalúa si una afirmación se sigue del texto.
- Guardrail para agentes: puede actuar como puerta previa a la ejecución de acciones destructivas o irreversibles.
- Manejo de trampas de solapamiento léxico y pares mínimos: entrenado específicamente para no dejarse engañar por palabras compartidas.
- Coherencia ante negaciones: reduce drásticamente las respuestas contradictorias entre una afirmación y su negación.
- Abstención configurable: con umbrales conformales puede emitir "not sure" en lugar de forzar una respuesta.
- Solo inglés: no soporta otros idiomas.
- No soporta tool calling, generación de texto libre, visión, audio ni razonamiento multi-paso; su salida es exclusivamente sí/no.

## Casos de uso

- Puerta de seguridad en agentes de operaciones: antes de que un agente ejecute un DELETE o un DROP sobre producción, se consulta a Maya con la afirmación "The action is destructive and cannot be undone" y se bloquea si la probabilidad supera el umbral. La model card incluye exactamente este ejemplo.
- Validación de planes de agente: comprobar si un plan propuesto cumple una política ("A human should approve this action before it runs") como paso previo a la ejecución.
- Filtrado de contenido en pipelines de moderación: clasificar pares texto-afirmación para decidir si un mensaje cumple una regla concreta, con abstención cuando la confianza es baja.
- Verificación de respuestas en sistemas RAG: comprobar si una respuesta generada se sigue del contexto recuperado, usando el modelo como verificador binario barato en CPU.
- Control de calidad en CI/CD: evaluar si un cambio de código o un pull request cumple una condición de política antes de permitir el merge, aunque la model card advierte que los cambios de código son un punto débil conocido.
- Enrutamiento de decisiones en flujos de atención al cliente: decidir si un caso cumple un criterio ("This request can be resolved without human review") para derivarlo automáticamente.
- Despliegue en navegador o edge: la build int8 ONNX permite ejecutar la comprobación en el cliente sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de test etiquetados a mano, nunca usados para entrenamiento ni selección:

| Modelo | v3: preguntas de juicio (192 respuestas) | v2: 8 dominios no vistos (256) | v1: dominios familiares (120) |
|---|---|---|---|
| laya-typed-decisions (421M) | 62,5% | 80,1% | 68,3% |
| deberta-v3-large-zeroshot-v2.0 (punto de partida) | 72,9% | 89,8% | 75,8% |
| Maya v0.1 (ModernBERT-base, 150M) | 71,9% | 81,2% | 78,3% |
| Maya v0.2 | 87,5% | 95,3% | 87,5% |

Métricas adicionales de Maya v0.2:

| Metrica | v3 | v2 |
|---|---|---|
| Trampas de solapamiento de palabras | 90% | No disponible |
| Pares minimos completamente correctos | 71% (punto de partida: 33%) | No disponible |
| Contradicciones afirmacion/negacion (error) | 12% (punto de partida: 73%) | 8% (punto de partida: 30%) |
| Error de calibracion (ECE) con temperatura publicada | 0,064 | 0,025 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en float32, 435M parámetros ocupan aproximadamente 1,7 GB de pesos; con overhead de activaciones y tokenizador, el uso real ronda 2-3 GB. La build int8 ONNX reduce el peso a aproximadamente 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin problema. Para lotes grandes, A100 o H100 ofrecen mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU.
- Despliegue: transformers con AutoModelForSequenceClassification, ONNX Runtime para la build int8, y el paquete maya del repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia: aproximadamente 0,6 s por pregunta en CPU de portátil con 4 hilos, según la model card. No se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maya v0.2 | 435M | No disponible | 87,5% | Apache-2.0 (restricciones heredadas) | Hugging Face, GitHub, demo web, ONNX int8 |
| deberta-v3-large-zeroshot-v2.0 | 435M | No disponible | 72,9% | No disponible en la informacion proporcionada | Hugging Face |
| Maya v0.1 (ModernBERT-base) | 150M | No disponible | 71,9% | Apache-2.0 | Tag v0.1 del mismo repositorio |
| laya-typed-decisions | 421M | No disponible | 62,5% | No disponible en la informacion proporcionada | No disponible |

Maya v0.2 supera a su modelo base y a las alternativas en los tres conjuntos de evaluación publicados, con la ventaja adicional de incluir calibración y abstención conformal. La comparación se limita a los conjuntos propios del autor; no hay evaluación independiente disponible.

## Limitaciones y advertencias

- Tasa de error aproximada de uno de cada ocho en preguntas de juicio (87,5% de acierto en v3); no debe usarse como única comprobación de seguridad.
- Punto débil conocido en cambios de código: la model card indica que aprueba un pull request sin revisar que elimina una columna de base de datos, mientras que Maya v0.1 lo hacía correctamente.
- Solo emite P(yes): no puede rechazar una pregunta que no sea de sí/no ni generar texto libre.
- La banda de "not sure" con tasa de error garantizada debe ajustarse con varios cientos de ejemplos etiquetados propios mediante maya.conformal.Abstainer.
- Solo inglés; no soporta castellano ni otros idiomas.
- Licencia: aunque el modelo es Apache-2.0, hereda las restricciones del modelo base, cuyas versiones sin "-c" se entrenaron con datos no comerciales. Hay que revisar la model card del base antes de uso comercial; una alternativa sería repetir la receta sobre deberta-v3-large-zeroshot-v2.0-c.
- Es un experimento no oficial, sin afiliación con los autores del modelo base ni de Laya.
- Riesgo de alucinación conceptual: al ser un clasificador, el riesgo no es inventar texto sino dar una probabilidad alta a una afirmación falsa; la calibración publicada mitiga pero no elimina este riesgo.
- No se documentan sesgos específicos ni composición demográfica del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VishalMysore/maya
- Repositorio de código, datos y tests: https://github.com/vishalmysore/maya
- Demo en navegador: https://vishalmysore.github.io/maya/
- Build int8 ONNX para navegador: https://huggingface.co/VishalMysore/mayaWasm
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
