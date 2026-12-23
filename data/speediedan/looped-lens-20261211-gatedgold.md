# speediedan/looped-lens-20261211-gatedgold

## Resumen

`gated_gold_U` (identificador P2-Q68b) es un modulo de interpretabilidad publicado por el usuario speediedan dentro del reto Looped Lens (interpretune/looped-lens-dynamics#176). No es un modelo de lenguaje autonomo, sino un corrector de logits de tipo "logit lens" que se acopla a las visitas de la coda de un modelo base con capas recurrentes o en bucle, y que se decodifica con la propia cabeza de salida del modelo original.

El componente implementa una arquitectura de mezcla de seis expertos con puerta de regimen softmax: por cada visita a la coda aplica correcciones de rango 64 sobre la concatenacion de la representacion normalizada `rmsn(h)` y los bloques finalizados normalizados, combinadas mediante una softmax calculada a partir de `rmsn(h)`, y sumadas a la normalizacion final de `h` antes de pasar por la cabeza del modelo. En la inicializacion las correcciones son nulas.

Su relevancia es metodologica: sirve para perfilar en NDIF la dinamica de representaciones internas en modelos con procesamiento en bucle, y demuestra que un lector entrenado sobre 88.552 filas de datos sinteticos y de benchmarks reduce la NLL de hold-out en las visitas 42-47 de 17,34 a 4,79. El repositorio ocupa 0,1 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de 6 expertos con puerta softmax sobre `[rmsn(h); rmsn(finished blocks)]`, correcciones de rango 64 por visita a la coda |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE de lenguaje; la mezcla de expertos es un mecanismo de correccion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB; el formato concreto no se detalla en la model card) |

## Arquitectura y entrenamiento

El modulo es un corrector de logits por visita a la coda. Para cada visita toma la representacion oculta `h`, la normaliza con RMSNorm junto con los bloques ya finalizados, y aplica seis expertos de correccion de rango 64 cuyas salidas se combinan con una puerta softmax derivada de `rmsn(h)`. El resultado se suma a la normalizacion final de `h` y se decodifica con la cabeza del modelo base. En la inicializacion las correcciones son cero, de modo que el modulo parte del comportamiento exacto del logit lens sin corregir. La arquitectura sigue la forma de la version v2 de prismane16, citada en la model card.

El entrenamiento usa 88.552 filas (84.122 de entrenamiento y 4.430 de hold-out) procedentes del almacen de estados #125/#137, con semilla 139, 4 epocas y restriccion a las visitas 42-47. El objetivo es la NLL del conjunto de nombres "gold" ponderada por el peso `w` de cada fila. La epoca 4 se fijo antes de leer el ajuste. Los datos cubren 31 familias de preguntas e incluyen generadores propios (38.206 filas, CC0 1.0), TwoHopFact (9.388), relaciones LRE (8.648), Calc-MathQA (4.063), GSM8K (3.831), listas de errores ortograficos de Wikipedia (4.074), NorthEuraLex (3.588), Concepticon (3.303), MuSiQue (2.224), MQuAKE (1.892), Hopping Too Late (1.465), TriviaQA (2.121), Natural Questions open (2.027) y ProPara (1.574), entre otras. Ninguna pregunta del reto se uso para entrenar. El modulo se perfila en NDIF.

## Capacidades

- Correccion de logits por visita a la coda en modelos con procesamiento en bucle o recurrente.
- Mezcla condicionada de seis expertos mediante puerta softmax sobre la representacion normalizada.
- Reduccion de la NLL de hold-out del objetivo gold en las visitas 42-47: de 17,34 en la inicializacion a 4,79 tras el ajuste.
- Integracion con la cabeza de salida del modelo base, sin necesidad de una cabeza nueva.
- Perfilado en NDIF dentro del reto Looped Lens.
- No es un modelo generativo autonomo: no tiene capacidades de chat, tool calling, agentes, vision ni audio documentadas.
- No se documentan capacidades multilingues; los datos incluyen NorthEuraLex y Wikidata, pero el modulo no genera texto por si mismo.

## Casos de uso

- Interpretabilidad de modelos en bucle: el modulo permite leer y corregir la representacion en cada visita a la coda, de modo que un investigador puede comparar la prediccion del logit lens sin corregir con la corregida y localizar en que visita emerge la respuesta correcta.
- Analisis de dinamica de capas recurrentes: al perfilarse en NDIF, sirve para estudiar como evoluciona la NLL del objetivo gold a lo largo de las visitas 42-47 y detectar si el modelo converge o oscila.
- Validacion de lectores entrenados: el modulo actua como lector de referencia para comprobar si una representacion intermedia contiene informacion suficiente para predecir la etiqueta, independientemente de la salida final del modelo.
- Reproduccion de experimentos del reto Looped Lens: el paquete esta preparado para el perfilado P2-Q68b, por lo que permite replicar los resultados publicados en el issue #176.
- Estudio de mezclas de expertos como mecanismo de correccion: los seis expertos con puerta softmax permiten analizar que regimen de representacion activa cada experto en funcion de `rmsn(h)`.
- Diagnostico de sesgos de lectura: al evaluar sobre familias de preguntas diversas (aritmetica, comparaciones, fechas, listas, relaciones, trivia), se puede medir en que familias el lector corregido falla mas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL gold en hold-out, visitas 42-47, inicializacion | 17,34 |
| NLL gold en hold-out, visitas 42-47, epoca 4 | 4,79 |
| Filas de entrenamiento | 84.122 |
| Filas de hold-out | 4.430 |
| Familias de preguntas | 31 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K como evaluacion del modulo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modulo es un corrector de rango 64 sobre representaciones del modelo base; el consumo dominante sera el del modelo base al que se acopla, no el del modulo.
- GPU recomendadas: no disponible. El perfilado se realiza en NDIF, que proporciona acceso remoto a modelos de gran tamano.
- Cabe en GPU de consumo: no disponible; depende del modelo base sobre el que se aplique el corrector.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es el perfilado en NDIF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gated_gold_U (P2-Q68b) | Corrector de logits por visita, 6 expertos, rango 64 | no disponible | no disponible | NLL hold-out 4,79 (visitas 42-47) | no disponible | Hugging Face, 0 descargas |
| Logit lens sin corregir | Lector lineal sobre representacion intermedia | no aplica | no disponible | NLL hold-out 17,34 en la misma tarea | no disponible | Referencia metodologica |
| Version v2 de prismane16 | Corrector de logits base citado como origen de la forma | no disponible | no disponible | no disponible | no disponible | Citado en la model card |

No se dispone de datos suficientes para comparar con otros correctores del reto Looped Lens.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto de forma autonoma ni puede usarse como chatbot o asistente.
- El modulo esta ajustado exclusivamente a las visitas 42-47 de la coda; su comportamiento fuera de ese rango no esta documentado.
- El objetivo de entrenamiento es la NLL del conjunto gold ponderada por `w`; el modulo puede sobreajustarse a la definicion de etiqueta gold y no reflejar la calidad de la respuesta final del modelo.
- Parte de las etiquetas de las filas de trivia en dominio abierto son la primera palabra de respuesta del propio modelo, lo que introduce circularidad en esa porcion del conjunto.
- Los datos de entrenamiento incluyen fragmentos de WikiText-103, GSM8K y otras fuentes con licencias diversas (CC BY-SA, MIT, Apache 2.0); la licencia del modulo empaquetado no se especifica, por lo que el uso comercial no esta claro.
- La model card no documenta sesgos, tasas de alucinacion ni cobertura idiomatica.
- El repositorio no tiene descargas ni likes, y no se ha validado de forma independiente fuera del reto.
- El formato de pesos y las instrucciones de carga no se detallan; habra que inspeccionar el repositorio para conocerlos.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-gatedgold
- Issue del reto Looped Lens (P2-Q68b): interpretune/looped-lens-dynamics#176
- TwoHopFact (Yang et al., ACL 2024): arXiv:2402.16837
- GSM8K (Cobbe et al.): arXiv:2110.14168
- Hopping Too Late (Biran et al., EMNLP 2024): arXiv:2406.12775
- NDIF (National Deep Inference Fabric): no disponible en la informacion proporcionada
