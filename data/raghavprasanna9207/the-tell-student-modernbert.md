# RaghavPrasanna9207/the-tell-student-modernbert

## Resumen

The Tell es un clasificador multietiqueta de tecnicas de manipulacion basado en ModernBERT-base y afinado por RaghavPrasanna9207. Con 149,6 millones de parametros, recibe un mensaje de texto y devuelve las tecnicas de manipulacion detectadas entre un conjunto de 11 etiquetas (urgencia fabricada, falsa autoridad, aislamiento, teatro de verificacion, cambio de canal, etc.). Se obtuvo por destilacion de un profesor Qwen2.5-7B y no pretende sustituirlo, sino actuar como filtro de alta exhaustividad (high-recall gate) previo: decide si merece la pena invocar al modelo grande, lo que segun el autor resuelve alrededor del 71 % de los mensajes sin necesidad de este.

El contexto de uso declarado es un pre-filtro para una herramienta de explicacion de estafas orientada a guiones de "detencion digital" y fraude UPI en India. La distincion importante frente a un detector binario es que clasifica tecnicas, no la mera condicion de estafa, permitiendo explicar que manipulacion se intenta. El modelo tiene publicacion reciente (29 de diciembre de 2026), 0 descargas y 0 likes en el Hub en el momento de la consulta.

Su relevancia practica esta en el compromiso latencia/tamano: aproximadamente 100-300 ms de latencia y 574 MB de pesos frente a los ~4,5 GB del profesor, con un Macro-F1 de ~0,48 en la calibracion de umbrales en held-out. El autor insiste en que se lea como una contrapartida de latencia y tamano, no como una mejora gratuita de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (encoder transformer), clasificacion multietiqueta |
| Parametros totales | 149.613.323 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; ModernBERT-base admite 8.192 tokens, pero el autor no lo declara para esta variante) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documenta cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de ModernBERT-base, un encoder transformer, sobre la tarea de clasificacion multietiqueta de 11 tecnicas de manipulacion. Se entreno mediante destilacion a partir de un profesor Qwen2.5-7B etiquetando mensajes (etiquetas plateadas). Los datos de entrenamiento combinan mensajes etiquetados por el profesor procedentes de un corpus publico de spam SMS y 78 mensajes escritos a mano para India, destinados a cubrir tecnicas ausentes del corpus. El autor declara que el conjunto de evaluacion gold queda excluido por id del entrenamiento: una ejecucion anterior filtro 190 de los 250 mensajes gold al entrenamiento y fue reentrenada tras detectarlo.

No se informa de RLHF, DPO, composicion exacta del dataset ni numero de tokens de entrenamiento. Tampoco se describe ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa u otras); el principal elemento diferencial declarado es la calibracion de umbrales por tecnica mediante validacion cruzada de 5 particiones, de modo que cada mensaje se puntua con un umbral que nunca vio su propia etiqueta.

## Capacidades

- Clasificacion multietiqueta de tecnicas de manipulacion: `manufactured_urgency`, `false_authority`, `isolation`, `fear_of_consequence`, `verification_theater`, `channel_switch`, `payment_irreversibility`, `trust_transfer`, `reciprocity_hook`, `fake_scarcity` y `sunk_cost_pressure`.
- Puntuacion a nivel de mensaje con umbrales por tecnica calibrados en validacion cruzada.
- Funciona como filtro de alta exhaustividad delante de un modelo mayor: decide si se invoca el profesor.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multietapa: es un encoder de clasificacion.
- Sin nocion de fragmentos literales (spans verbatim): no puede fundamentar explicaciones por si mismo.
- Capacidades multilingues: no disponibles / no documentadas.

## Casos de uso

- Pre-filtro de coste en una herramienta de explicacion de estafas: el modelo puntua cada mensaje entrante y solo los casos con señal positiva se envian al profesor Qwen2.5-7B. Segun el autor, alrededor del 71 % de los mensajes se resuelven sin invocar al modelo grande, reduciendo latencia y coste de inferencia.
- Clasificacion de spam SMS en trabajos por lotes: al ser un encoder de 150M, se puede ejecutar sobre grandes volumenes de mensajes para asignar tecnicas de manipulacion con ~100-300 ms por mensaje y priorizar la revision manual.
- Investigacion sobre taxonomias de manipulacion: permite generar etiquetas a nivel de tecnica sobre corpus de mensajes para estudiar la distribucion de tecnicas, siempre leyendo las filas por tecnica y no solo el Macro-F1 agregado.
- Prototipado rapido de un clasificador de giro social en entornos con memoria limitada: el repositorio de 0,6 GB cabe en GPU de gama de consumo y en CPU, lo que facilita experimentos locales.
- Demostracion de un sistema de dos etapas (destilado + profesor) en arquitecturas de moderacion: muestra como separar la deteccion barata de la explicacion costosa en un pipeline.
- Generacion de colas de revision para operadores: los mensajes con etiquetas de tecnicas de alto soporte (`manufactured_urgency`, `false_authority`, etc.) se elevan a revisores humanos con la tecnica detectada como etiqueta prioritaria.

## Benchmarks y rendimiento

Calibracion de umbral en held-out, N=250 gold:

| Sistema | Macro-F1 | Latencia | Tamano |
|---|---|---|---|
| TF-IDF + LR baseline | 0,41 | despreciable | despreciable |
| Profesor (Qwen2.5-7B) | ver repositorio | lento | ~4,5 GB |
| Este modelo | ~0,48 | ~100-300 ms | 574 MB / 150M parametros |

Notas del autor: en las cuatro tecnicas de mayor soporte el estudiante supera al profesor; la ventaja del profesor se concentra en tecnicas con soporte de entrenamiento de un solo digito. El F1 por tecnica es muy desigual: `payment_irreversibility` colapsa a F1 0,00 en held-out y `channel_switch` se queda en F1 0,12. Se recomienda leer las filas por tecnica y no la linea macro.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~600 MB solo de pesos (149,6M parametros); con overhead de activaciones y batch, del orden de 1-2 GB. No se publica una medicion especifica de VRAM.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM, incluidas RTX 4090, A100 y H100; el modelo es lo bastante pequeno para no necesitar aceleradores de centro de datos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles en el Hub; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: ~100-300 ms por mensaje segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Tell (este modelo) | 149,6M | no disponible | Macro-F1 ~0,48 en held-out (N=250) | MIT | Hugging Face |
| TF-IDF + LR baseline | despreciable | no aplica | Macro-F1 0,41 | no disponible | interno del repositorio |
| Qwen2.5-7B (profesor) | ~7B | no disponible en esta ficha | ver repositorio | no disponible en esta ficha | Hugging Face |

No se dispone de comparativas con otros clasificadores ModernBERT similares en la informacion proporcionada.

## Limitaciones y advertencias

- No tiene nocion de spans verbatim: nunca debe usarse su salida para citar o construir explicaciones textuales fundamentadas; eso corresponde al profesor.
- Silencio no equivale a seguridad: medido de extremo a extremo, el filtro silencia 9 de 69 mensajes de estafa del conjunto held-out. La ausencia de deteccion es ausencia de evidencia.
- `payment_irreversibility` tiene F1 0,00 en held-out: aprendio la señal superficial "cantidad en rupias + verbo de pago" y produce falsos positivos en avisos legitimos de OTP, recordatorios de factura de luz y advertencias del propio banco sobre no compartir el PIN.
- `channel_switch` apenas aprendio (F1 0,12) por contar con solo 13 ejemplos positivos de entrenamiento.
- Clases de bajo soporte son inestables entre ejecuciones: un unico error en una clase con 3 ejemplos mueve su F1 en 0,33 y arrastra la media macro.
- Distribucion de evaluacion muy especifica: 250 mensajes, 190 de ellos spam SMS del Reino Unido de los anos 2000, y 45 de 69 positivos escritos y etiquetados por el mismo autor de la taxonomia. La concordancia interanotador en un subconjunto de 80 mensajes es kappa de Cohen 0,68. Los resultados describen ese reparto, no trafico real de estafas en India.
- Entrenamiento con etiquetas plateadas generadas por el profesor, lo que hereda los sesgos y errores de este.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de precision en produccion sobre dominios distintos al evaluado.
- No documenta idiomas soportados, por lo que el comportamiento fuera del ingles/contexto india no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaghavPrasanna9207/the-tell-student-modernbert
- Repositorio con pipeline completo, evaluaciones, analisis de errores y estudio humano: https://github.com/RaghavPrasanna9207/the-tell
- Resultado de busqueda irrelevante descartado (tienda JD Sports): https://www.jdsports.fr/c/chaussures/
