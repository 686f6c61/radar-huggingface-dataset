# originedge/kama-1.1.1

## Resumen

KAMA 1.1.1 (Kötü Amaçlı Metinleri Ayıklama) es un clasificador de texto multi-etiqueta para turco, especializado en deteccion de contenido danino: insultos, acoso, discurso de odio, amenazas, ciberacoso y autolesiones. Lo desarrolla Origin Edge y es la red neuronal que alimenta su API ai.oedge.xyz y el servicio de correo infantil aLfabe Mail. El modelo deriva de dbmdz/bert-base-turkish-128k-uncased mediante ajuste fino supervisado.

Tecnicamente es un BERT base (184,3 millones de parametros, encoder transformer de 12 capas) adaptado a clasificacion multi-etiqueta con activacion sigmoide y umbrales por etiqueta, no softmax. La ventana de contexto efectiva es de 128 tokens, suficiente para mensajes cortos y comentarios, que es el dominio objetivo.

Su relevancia actual radica en que el turco cuenta con pocos recursos abiertos para moderacion de contenido y este modelo publica umbrales calibrados, conjuntos de test propios y una evaluacion honesta de sus limitaciones, ademas de licencia MIT que permite uso comercial sin friccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas) para clasificacion multi-etiqueta |
| Parametros totales | 184.349.958 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens (longitud de entrenamiento y truncado recomendado) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | turco (tr) unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de dbmdz/bert-base-turkish-128k-uncased, un BERT base con vocabulario turco de 128k subpalabras. La cabeza de clasificacion es multi-etiqueta: cada una de las seis etiquetas (KUFUR, HAKARET, NEFRET, TEHDIT, SIBER_ZORBALIK, KENDINE_ZARAR) se predice de forma independiente mediante sigmoide, de modo que un texto puede acumular varias etiquetas. El autor publica un fichero esikler.json con umbrales de decision por etiqueta, calibrados sobre el conjunto de validacion segun el F1 de cada clase.

El entrenamiento se realizo en tres rondas con perdida BCE (con pos_weight para las etiquetas raras), learning rate 3e-5, maximo de 128 tokens y una unica GPU RTX 4060 Laptop. Los datos combinan Overfit-GM/turkish-toxic-language (filtrado para excluir la parte de Jigsaw traducida automaticamente), Toygar/turkish-offensive-language-detection y plantillas escritas por el propio equipo para amenazas, acoso, autolesiones, odio por estereotipos y contraejemplos limpios dificiles. Se incluyeron contraejemplos que mencionan grupos de forma positiva para evitar que el modelo trate terminos identitarios como senal de odio. En preprocesado se eliminan enlaces y menciones @usuario, y se recomienda normalizar a minusculas turcas (İ→i, I→ı).

## Capacidades

- Clasificacion multi-etiqueta de texto turco en seis categorias de contenido danino.
- Deteccion de insultos y argot ofuscado (por ejemplo, sustituciones tipo s1kt1r o a.m.k).
- Deteccion de discurso de odio dirigido a grupos por origen, religion, genero, orientacion sexual o discapacidad.
- Deteccion de amenazas de violencia, doxxing o chantaje.
- Deteccion de ciberacoso (exclusion, burla, humillacion).
- Deteccion de ideacion de autolesion o suicidio en el propio autor del texto.
- Distincion entre mencion neutra y uso insultante en muchos casos, aunque con falsos positivos documentados.
- No soporta tool calling, function calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comentarios en comunidades turcoparlantes: el modelo puntua cada mensaje con seis probabilidades independientes y aplica los umbrales de esikler.json para ocultar, marcar o escalar a revision humana, con coste de inferencia minimo por ser un BERT base.
- Filtrado de correo y mensajeria para menores: integrado en el pipeline de aLfabe Mail, permite detectar acoso, amenazas y autolesion en correos entrantes antes de la entrega, con la etiqueta KENDINE_ZARAR como disparador de recursos de apoyo.
- Moderacion en foros y chats en tiempo real: al requerir solo 128 tokens y un encoder de 184M de parametros, puede ejecutarse en CPU con latencia de decenas de milisegundos por mensaje y sostener alto throughput en una sola GPU consumer.
- Triaje previo a revision humana en plataformas de noticias: clasificar automaticamente la cola de comentarios y priorizar los marcados como TEHDIT o NEFRET, reduciendo el volumen que llega a los moderadores.
- Monitorizacion de redes sociales para equipos de confianza y seguridad: procesar menciones y respuestas dirigidas a una marca o figura publica y agregar senales de ciberacoso y amenaza por ventana temporal.
- Investigacion en PLN turco: servir como linea base reproducible (codigo y conjuntos de test publicos en GitHub) para comparar tecnicas de deteccion de toxicidad en turco, un idioma con pocos recursos anotados abiertos.
- Prefiltrado en pipelines de generacion: bloquear o reescribir entradas y salidas de un LLM en turco antes de mostrarlas al usuario, usando el modelo como guardarrail barato y determinista.

## Benchmarks y rendimiento

Resultados publicados por el autor, solo modelo (sin la capa de reglas de la API), sobre dos conjuntos anotados manualmente y nunca usados en entrenamiento:

| Metrica | Test 1 (315 frases) | Test dificil (102 frases) |
|---|---|---|
| Decision correcta (danino si/no) | 96,8 % | 89,2 % |
| Falsas alarmas sobre textos limpios | 5 / 135 | 3 / 48 |
| Daninos no detectados | 5 / 180 | 8 / 54 |
| F1 insulto / vejacion / odio | 0,88 / 0,90 / 0,94 | 0,86 / 0,96 / 1,00 |
| F1 amenaza / acoso / autolesion | 0,81 / 0,92 / 0,94 | 0,79 / 0,90 / 0,82 |

El conjunto dificil incluye amenazas implicitas sin insulto, menciones positivas a grupos, simple mencion de tacos, acoso a terceros y autolesion indirecta. Comparativa interna del autor en ese mismo conjunto dificil: KAMA 1.0 obtuvo 61,8 % y KAMA 1.1 un 70,6 % (ambos con capa de reglas en produccion); KAMA 1.1.1 alcanza 89,2 % solo con el modelo. No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,75 GB de pesos; en fp16 aproximadamente 0,37 GB. Con overhead de activaciones y batch pequeno, cabe holgadamente en 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante). Para alto throughput, RTX 4090, A100 o H100 permiten lotes grandes y miles de inferencias por segundo.
- Cabe en GPU consumer y tambien en CPU: al ser un BERT base con secuencias de 128 tokens, la inferencia en CPU es viable para volumenes moderados.
- Opciones de despliegue: transformers (referencia del autor), Text Embeddings Inference (el repo incluye el tag text-embeddings-inference), endpoints compatibles, ONNX Runtime u otras runtimes de BERT. No se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de pocos milisegundos por muestra en GPU y de decenas de milisegundos en CPU, sin cifras publicadas por el autor.
- Entrenamiento reproducido por el autor en una unica RTX 4060 Laptop, lo que confirma que el ajuste fino es asequible en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| KAMA 1.1.1 | 184 M | 128 tokens | Turco | Clasificacion multi-etiqueta de toxicidad (6 clases) | MIT |
| dbmdz/bert-base-turkish-128k-uncased | ~110 M (BERT base) | 512 tokens | Turco | Modelo base, sin cabeza de clasificacion | MIT |
| Overfit-GM/turkish-toxic-language (modelos derivados) | variable | variable | Turco | Clasificacion binaria/multiclase de toxicidad | segun autor |
| Modelos multilingues tipo XLM-R base ajustados a toxicidad | ~278 M | 512 tokens | Multilingue | Clasificacion de toxicidad | MIT / varias |

La comparativa cuantitativa de rendimiento frente a alternativas no esta disponible en la informacion proporcionada; el autor solo compara contra sus propias versiones anteriores (KAMA 1.0 y 1.1). Frente al BERT base turco original, KAMA 1.1.1 anade la cabeza multi-etiqueta, umbrales calibrados y datos especificos de moderacion; frente a modelos multilingues, sacrifica cobertura de idiomas a cambio de especializacion y menor coste.

## Limitaciones y advertencias

- Solo funciona en turco; no hay soporte multilingue.
- Puede pasar por alto amenazas muy implicitas ("Los frenos del coche algun dia no agarraran") y frases ambiguas ("Te espero a la salida del colegio").
- Puede marcar como insulto menciones neutras de tacos ("Hay una pelicula que se llama X").
- La frontera entre vejacion y critica dura no siempre es clara; el autor recomienda supervision humana en decisiones que afecten a menores o a personas.
- En amenazas mezcladas con insultos, el modelo tiende a devolver solo KUFUR y HAKARET; la capa de reglas de la API anade TEHDIT, pero esa capa no forma parte del modelo publicado.
- La etiqueta KENDINE_ZARAR es un disparador de apoyo, no una herramienta diagnostica; no debe usarse para evaluacion clinica.
- Los conjuntos de test son pequenos (315 y 102 frases) y fueron escritos por el mismo equipo que redacto las plantillas de entrenamiento, por lo que las cifras pueden ser optimistas pese a excluir frases identicas.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si hay riesgo de falsos positivos y negativos en los limites de decision.
- Licencia MIT para el modelo; el modelo base y los conjuntos de datos mantienen sus propias licencias (Toygar es CC-BY-2.0 y requiere atribucion).
- El repo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa independiente del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/originedge/kama-1.1.1
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Dataset Overfit-GM/turkish-toxic-language: https://huggingface.co/datasets/Overfit-GM/turkish-toxic-language
- Dataset Toygar/turkish-offensive-language-detection: https://huggingface.co/datasets/Toygar/turkish-offensive-language-detection
- Codigo de entrenamiento y conjuntos de test: https://github.com/Origin-Edge/kama-ai
- Capa de reglas (kama_core.py): https://github.com/Origin-Edge/kama-ai/blob/main/katman/kama_core.py
- Web de Origin Edge: https://oedge.xyz
- API: https://ai.oedge.xyz
