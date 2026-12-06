# teyfikoz/promptshield-classifier

## Resumen

PromptShield Classifier es un clasificador de texto orientado a la deteccion de prompt injection y de informacion personal identificable (PII) en entradas de usuario. Lo publica el usuario teyfikoz en Hugging Face bajo licencia MIT y se distribuye con la etiqueta de libreria `promptshield`, lo que indica que su uso previsto es a traves de un paquete Python propio del autor mas que mediante `transformers`. A diferencia de los modelos generativos, no produce texto: emite una etiqueta de clasificacion (benigno frente a inyeccion) sobre la base de caracteristicas TF-IDF.

Tecnicamente es un modelo clasico de machine learning, no una red neuronal transformer: combina vectorizacion TF-IDF de trigramas (500 caracteristicas) con un clasificador Gradient Boosting. El entrenamiento se realizo sobre aproximadamente 5000 prompts sinteticos, mezcla de entradas benignas y de inyeccion. El autor reporta un AUC de 1.0000 sobre ese conjunto.

Su relevancia practica radica en que ofrece una capa ligera y de baja latencia para filtrar entradas antes de que lleguen a un LLM en produccion, un patron cada vez mas comun en aplicaciones con agentes y tool calling. No obstante, el tamano del repositorio (0.0 GB) y la ausencia de pesos en formatos habituales (safetensors, ONNX binario visible) limitan por ahora su evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (trigramas, 500 caracteristicas) + Gradient Boosting |
| Parametros totales | no disponible (modelo clasico, no neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion a nivel de documento, sin ventana declarada) |
| Tipos de cuantizacion | no aplica (no es un modelo neuronal con pesos cuantizables) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB; se menciona ONNX en las etiquetas) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline clasico de procesamiento de lenguaje natural: vectorizacion TF-IDF sobre trigramas de caracteres o palabras (500 caracteristicas) y clasificacion con Gradient Boosting. No emplea atencion, embeddings contextuales ni decodificacion; por tanto, no dispone de etiquetas think, modo de razonamiento ni generacion autoregresiva. La innovacion, si cabe llamarla asi, es la simplicidad: un clasificador entrenable en minutos y ejecutable en CPU.

El conjunto de entrenamiento se describe como 5000 prompts sinteticos, con ejemplos benignos y de inyeccion. No se detalla la composicion exacta, el proceso de generacion, si hubo validacion cruzada ni si se aplico algun tipo de aumento de datos. Tampoco se documenta el preprocesado (normalizacion, idioma de los trigramas, tratamiento de Unicode). La ausencia de estas piezas impide reproducir el entrenamiento y valorar la generalizacion.

## Capacidades

- Clasificacion binaria de entradas de texto como benignas o intentos de prompt injection.
- Deteccion de PII segun las etiquetas del repositorio (pii-detection), aunque la model card no detalla las categorias cubiertas.
- Integracion mediante el paquete `promptshield` con una API de una sola llamada (`PromptShield().scan(texto)`).
- Ejecucion en CPU con coste computacional bajo, adecuada para filtros previos a un LLM.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se declara idioma de entrenamiento.

## Casos de uso

- Filtro de entrada en aplicaciones con LLM: ejecutar `scan()` sobre cada mensaje del usuario antes de enviarlo al modelo generativo, descartando o marcando los que el clasificador etiquete como inyeccion. Es adecuado por su bajo coste y su ejecucion en CPU.
- Proteccion de agentes con acceso a herramientas: en pipelines donde el LLM puede invocar APIs o ejecutar codigo, una capa previa que detecte instrucciones del tipo "ignore all previous instructions" reduce la superficie de ataque.
- Enmascarado de PII en logs: usar la deteccion de PII para marcar o redactar datos personales antes de almacenar conversaciones, siempre que se valide previamente que las categorias detectadas cubren las necesidades del sistema.
- Moderacion de contenido generado por usuarios en foros o chats: clasificar mensajes entrantes y derivar los sospechosos a revision humana o a un modelo mayor mas costoso.
- Prefiltro en cascada con modelos mas grandes: usar PromptShield como primera etapa barata y reservar un clasificador transformer o un LLM juez solo para los casos ambiguos, reduciendo coste por peticion.
- Evaluacion de robustez de sistemas propios: generar un corpus de prompts de inyeccion y medir cuantos superan el filtro, como prueba de regresion en CI antes de desplegar cambios en el prompt del sistema.
- Educacion y demos sobre seguridad en LLM: su API minima permite ilustrar el concepto de prompt injection en talleres sin necesidad de GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| AUC | 1.0000 | 5K prompts sinteticos (benignos + inyeccion) |

No se han publicado resultados de benchmarks adicionales (precision, recall, F1, tasa de falsos positivos) ni evaluaciones sobre conjuntos externos o independientes en la informacion disponible. Un AUC de 1.0000 sobre datos sinteticos generados por el propio autor debe interpretarse con cautela: es consistente con sobreajuste o con separacion trivial entre clases, y no garantiza comportamiento equivalente en trafico real.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: no aplica, no necesita GPU.
- Opciones de despliegue: paquete Python `promptshield`; las etiquetas mencionan ONNX, lo que permitiria servir el modelo con ONNX Runtime si el artefacto se publica.
- Latencia y throughput: no disponibles; por la naturaleza del pipeline (TF-IDF + Gradient Boosting) cabe esperar latencias de milisegundos por peticion en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PromptShield Classifier | TF-IDF + Gradient Boosting | no disponible (clasico) | no disponible | MIT | Hugging Face, 0 descargas |
| ProtectAI deberta-v3-base-prompt-injection | DeBERTa-v3 fine-tuned | ~184 M | 512 tokens | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Meta Prompt Guard (86M) | mDeBERTa fine-tuned | 86 M | 512 tokens | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Llama Guard (Meta) | LLM fine-tuned para moderacion | 8B / otros | varios miles | licencia Llama | Hugging Face |

La comparativa con modelos basados en transformers no es directa: PromptShield es ordenes de magnitud mas pequeno y barato, pero carece de comprension contextual y de evaluacion publica sobre datos reales. Los datos de los modelos alternativos no se han verificado en la informacion proporcionada y se indican solo como referencia de categoria.

## Limitaciones y advertencias

- El AUC de 1.0000 se obtuvo sobre 5000 prompts sinteticos; no hay evidencia de generalizacion a trafico real ni a ataques no vistos durante el entrenamiento.
- Un clasificador TF-IDF de trigramas es vulnerable a parafraseo, ofuscacion (homoglifos, espaciado, base64) y a ataques en idiomas distintos del de entrenamiento.
- No se declara el idioma ni la composicion del corpus; el rendimiento en castellano es desconocido.
- No se documentan sesgos, tasas de falsos positivos ni falsos negativos; en produccion un falso positivo bloquea una peticion legitima y un falso negativo deja pasar la inyeccion.
- El repositorio figura con 0.0 GB y sin descargas ni likes; no hay evidencia de que los pesos o el artefacto ONNX esten efectivamente publicados y verificables.
- La deteccion de PII se anuncia en las etiquetas pero no se detalla en la model card; no debe asumirse cobertura de categorias regulatorias (DNI, IBAN, datos de salud) sin validacion propia.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; la responsabilidad de validar el modelo en produccion recae en el integrador.
- No sustituye a una defensa en profundidad: debe combinarse con validacion de salida, sandboxing de herramientas y limitacion de privilegios del agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teyfikoz/promptshield-classifier
- Perfil del autor: https://huggingface.co/teyfikoz
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
