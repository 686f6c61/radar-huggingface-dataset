# nishparadox/atomizer-gliner-small

## Resumen

atomizer-gliner-small es un modelo de extraccion de spans (token-classification) desarrollado por nishparadox que convierte texto libre en "atomos": afirmaciones cortas y autocontenidas, cada una acompanada de dos puntuaciones: `verifiable` (si es una afirmacion factica comprobable) y `checkworthy` (si merece la pena verificarla). No es un modelo generativo: selecciona palabras del texto de entrada, resuelve referencias ("She" → "Marie Curie") sustituyendolas por spans anteriores y anade palabras funcionales cerradas ("is", "the", "'s"), sin poder introducir nombres o cifras que no esten en la entrada.

El modelo se construye sobre GLiNER small v2.5 (163M parametros) y anade cuatro cabezas de prediccion. Funciona en un unico forward pass, con latencias de pocos milisegundos en GPU y unos 40 ms en CPU de portatil. Es la pieza inicial de pipelines de fact-checking, deteccion de alucinaciones y triaje de comprobabilidad, donde la calidad del troceado en afirmaciones condiciona todos los pasos posteriores.

La version publicada en `main` es la v0.6 (15 de octubre de 2026), que amplia el recetario de v0.5 con datos de WiCE, FActScore y sinteticos. Se declara explicitamente como prototipo de investigacion. La integracion con la herramienta del autor, fact-assessor, esta en curso y aun no completada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER small v2.5 (encoder tipo transformer para NER de zero-shot) con cuatro cabezas de prediccion |
| Parametros totales | 163M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 6,5 GB; no se detalla el desglose) |

## Arquitectura y entrenamiento

El modelo parte de GLiNER small v2.5, un encoder de reconocimiento de entidades zero-shot, y le anade cuatro cabezas que producen, en un solo paso, los spans que forman cada atomo y las dos puntuaciones asociadas (`verifiable` y `checkworthy`). La tarea es de etiquetado de tokens con seleccion de spans, no de generacion: el modelo solo puede copiar palabras del input o insertar glue words de clase cerrada. Cuando una referencia no tiene antecedente en el texto, la conserva tal cual en lugar de inventar un nombre, y los valores numericos se copian byte a byte.

El entrenamiento combina tres conjuntos de datos: `nishparadox/atomizer-chat-synthetic` (texto conversacional y de agentes), `chentong00/propositionizer-wiki-data` (proposiciones de Wikipedia) y `nfliu/decontextualization` (descontextualizacion de afirmaciones). La v0.6 anade WiCE, FActScore y datos sinteticos de la v0.4 al recetario de la v0.5. Segun el autor, frente a v0.5 logra seis mejoras significativas y ninguna regresion, con el mismo tamano y velocidad. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de afirmaciones atomicas: divide un texto en unidades autocontenidas y verificables de forma independiente.
- Puntuacion de comprobabilidad: asigna `verifiable` (afirmacion factica comprobable) y `checkworthy` (merece verificacion) a cada atomo.
- Descontextualizacion de referencias: resuelve pronombres y sintagmas definidos contra spans anteriores del texto ("The company" → "Tesla").
- Manejo de texto conversacional y de agentes: primera persona, saludos, hedges ("I think...", que desenvuelve) y opiniones (emitidas como atomos con `verifiable` bajo).
- Resolucion de auto-referencias del autor: convierte "I am Paradox. ... My lab is in Quorna." en "Paradox's lab is in Quorna."
- Conservacion de referencias sin antecedente: mantiene la referencia escrita en lugar de forzar una resolucion incorrecta.
- Garantia de fidelidad lexica: ningun atomo puede contener un nombre o cifra ausente en la entrada; los valores se copian literalmente ("8846m").
- No soporta generacion de texto, tool calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de afirmaciones en respuestas de LLM: trocear la salida del modelo en atomos, filtrar por `checkworthy` y verificar cada uno contra evidencia recuperada; el pipeline completo funciona sin llamadas a API.
- Deteccion de alucinaciones y calculo de precision factica: medir la proporcion de afirmaciones de una respuesta que estan respaldadas por las fuentes, usando los atomos como unidad de evaluacion.
- Triaje para verificadores humanos: ordenar las afirmaciones de un articulo o post por `checkworthy` para que los periodistas prioricen las mas relevantes.
- Unidad de indexacion para retrieval: indexar proposiciones autocontenidas en lugar de fragmentos arbitrarios, mejorando la precision de la recuperacion de evidencia.
- Procesamiento de transcripciones y chats de atencion al cliente: el modelo maneja primera persona, saludos y hedges, por lo que puede extraer afirmaciones de conversaciones reales para auditoria factual.
- Preprocesado en pipelines de evaluacion de RAG: convertir documentos y respuestas en atomos comparables para calcular metricas de soporte factual sin coste de inferencia por API.
- Moderacion de contenido factual en redes: extraer y puntuar afirmaciones de publicaciones para enrutar las comprobables a un verificador.

## Benchmarks y rendimiento

La model card reporta mejoras de v0.6 frente a v0.5, sin valores absolutos de los benchmarks:

| Benchmark | Metrica | Delta v0.6 vs v0.5 |
|---|---|---|
| FActScore | soft F1 | +0,097 |
| WiCE | exact match | +0,095 |
| Factcheck-Bench | no especificada | +0,027 |
| Sintetico | exact match | +0,021 |
| PropSegmEnt | no especificada | +0,017 |

No se han publicado en la informacion disponible resultados absolutos de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; con 163M parametros en fp16 el modelo ocupa aproximadamente 0,3 GB, aunque el repo pesa 6,5 GB (probablemente por versiones multiples o artefactos adicionales).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo es holgadamente ejecutable en tarjetas consumer como RTX 3060, RTX 4090 o incluso GPUs integradas.
- CPU: segun el autor, unos 40 ms por texto en un portatil, lo que permite despliegue sin GPU.
- Opciones de despliegue: la libreria `atomizer` (declarada como `library_name`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estos runners no aplican directamente.
- Latencia y throughput: pocos milisegundos por texto en GPU y ~40 ms en CPU de portatil; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Notas |
|---|---|---|---|---|
| atomizer-gliner-small (este) | 163M | Atomizacion de afirmaciones con puntuaciones | CC-BY-4.0 | Un forward pass, sin generacion |
| atomizer-gliner-large | 456M | Atomizacion de afirmaciones | no disponible | Misma familia, backbone mayor |
| atomizer-gliner2.5-base | 202M | Atomizacion de afirmaciones | no disponible | Sobre Fastino GLiNER2.5, sin BiLSTM; ~1,5x mas lento en CPU |
| atomizer-gliner2.5-base-native | 192M | Atomizacion de afirmaciones | no disponible | Cabezas preentrenadas propias de GLiNER2.5 |
| atomizer-gliner2.5-base-xhead | 217M | Atomizacion de afirmaciones | no disponible | Con bloque de interaccion de cabezas |

No se dispone de comparaciones con modelos de atomizacion de otros autores ni con alternativas generativas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de prototipo de investigacion: la version v0.6 no debe considerarse lista para produccion sin validacion propia.
- La integracion con fact-assessor no esta terminada; la comparacion end-to-end con el atomizador basado en LLM esta en curso.
- Un atomo incorrecto puede originarse en una resolucion de referencia erronea, aunque el modelo conserva la referencia cuando no encuentra antecedente.
- `verifiable` significa "comprobable", no "correcto": el modelo no decide la veracidad de una afirmacion.
- No genera texto, por lo que no puede reformular ni resumir; su salida esta limitada a spans del input y glue words.
- No se documentan sesgos conocidos, cobertura idiomatica ni comportamiento multilingue; los idiomas soportados figuran como no disponibles.
- No se detallan restricciones adicionales de la licencia CC-BY-4.0 para uso comercial mas alla de la atribucion.
- El repo de 6,5 GB es desproporcionado para 163M parametros, lo que puede complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishparadox/atomizer-gliner-small
- Modelo base GLiNER small v2.5: https://huggingface.co/gliner-community/gliner_small-v2.5
- Repositorio atomizer: https://github.com/NISH1001/atomizer
- Herramienta fact-assessor: https://github.com/NISH1001/fact-assessor
- Variante large: https://huggingface.co/nishparadox/atomizer-gliner-large
- Variante gliner2.5-base: https://huggingface.co/nishparadox/atomizer-gliner2.5-base
- Variante gliner2.5-base-native: https://huggingface.co/nishparadox/atomizer-gliner2.5-base-native
- Variante gliner2.5-base-xhead: https://huggingface.co/nishparadox/atomizer-gliner2.5-base-xhead
- Backbone Fastino GLiNER2.5 base: https://huggingface.co/fastino/gliner2.5-base-v1
