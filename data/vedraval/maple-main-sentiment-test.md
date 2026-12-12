# vedraval/maple-main-sentiment-test

## Resumen
El modelo `vedraval/maple-main-sentiment-test` es un ajuste fino de DistilBERT, la variante destilada de BERT desarrollada originalmente por Hugging Face, entrenado por el usuario vedraval para clasificacion de sentimiento binario sobre resenas ficticias de la panaderia "Maple and Main". Se trata de un modelo experimental de clasificacion de texto, no de un modelo generativo: recibe un texto y devuelve una etiqueta positiva o negativa.

El modelo parte de `distilbert-base-uncased` y se ha ajustado sobre un conjunto de datos muy reducido de 200 resenas (100 positivas y 100 negativas), dividido en 160 ejemplos de entrenamiento y 40 de prueba. La relevancia practica es limitada: sirve como ejemplo didactico de fine-tuning de un clasificador de sentimiento y como artefacto de prueba, no como modelo de produccion.

Con 66.955.010 parametros y un repositorio de 1,3 GB, el modelo es ligero y puede ejecutarse en hardware modesto, pero la ausencia de datos sobre licencia, idiomas y evaluacion mas alla de la perdida de validacion limita seriamente su uso en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base distilbert-base-uncased admite 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la base es uncased en ingles, no confirmado por el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento a partir de BERT-base. El modelo original reduce el numero de capas a la mitad y conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprension del lenguaje, con una huella de parametros de unos 66 millones, coherente con los 66.955.010 reportados.

El ajuste fino se realizo sobre `reviews_v2.csv`, un conjunto de 200 resenas de la panaderia ficticia Maple and Main, con 100 ejemplos positivos y 100 negativos, todos los textos unicos. La division fue de 160 ejemplos para entrenamiento y 40 para prueba, garantizando que los textos de prueba no aparecen en el entrenamiento. El autor solo reporta la perdida de evaluacion (0,4203) y advierte explicitamente que no se midio exactitud, por lo que no hay metricas de clasificacion publicadas. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo de este tipo.

## Capacidades
- Clasificacion de sentimiento binaria: asigna la etiqueta LABEL_1 (positiva) o LABEL_0 (negativa) a un texto de entrada.
- Inferencia de texto corto a medio, limitada por la ventana de contexto de la arquitectura base.
- Ejecucion rapida en CPU y GPU de gama baja gracias a su tamano reducido.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo base es uncased en ingles.

## Casos de uso
- Clasificacion de resenas de productos o servicios: el modelo puede etiquetar textos breves como positivos o negativos, aunque su entrenamiento con resenas de panaderia limita la generalizacion a otros dominios.
- Prototipado de pipelines de analisis de sentimiento: sirve como punto de partida para validar la integracion de un clasificador DistilBERT en una aplicacion antes de entrenar con datos reales.
- Docencia y experimentacion: util para demostrar el flujo completo de fine-tuning de un transformer pequeno con la libreria transformers.
- Filtrado rapido de comentarios en entornos de prueba: con 66 millones de parametros puede ejecutarse en CPU para preclasificar grandes volumenes de texto en un entorno controlado.
- Benchmark interno de latencia: su tamano permite medir tiempos de inferencia en distintos hardware como referencia comparativa.
- Pruebas de integracion en Hugging Face Hub: el repositorio sirve para verificar la carga de safetensors y la configuracion de pipelines de text-classification.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de evaluacion de 0,4203092157840729 sobre el conjunto de prueba de 40 ejemplos, sin exactitud, F1 ni matriz de confusion.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 270 MB solo para pesos, mas memoria para activaciones y overhead del runtime.
- VRAM estimada en FP16: aproximadamente 135 MB para pesos.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores, asi como en CPU.
- Despliegue posible con transformers, vLLM (soporte limitado para clasificacion), TGI y ONNX Runtime; llama.cpp y Ollama no son la via habitual para este tipo de modelo.
- Latencia y throughput no disponibles; en CPU se espera del orden de milisegundos por muestra para textos cortos, sin datos confirmados.
- El repositorio ocupa 1,3 GB, probablemente por incluir checkpoints de entrenamiento ademas de los pesos finales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vedraval/maple-main-sentiment-test | 66,9 M | no disponible | Clasificacion de sentimiento binaria | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Clasificacion de sentimiento binaria | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 tokens | Clasificacion de sentimiento (3 clases) | no disponible | Hugging Face |
| finiteautomata/bertweet-base-sentiment-analysis | 135 M | 128 tokens | Clasificacion de sentimiento | no disponible | Hugging Face |

El modelo de vedraval carece de la evaluacion estandarizada y la documentacion de licencia de las alternativas, por lo que en cualquier escenario de produccion las opciones publicas con licencia clara resultan preferibles.

## Limitaciones y advertencias
- Entrenado con solo 200 resenas de un dominio muy especifico (panaderia ficticia); la generalizacion a otros dominios es dudosa.
- Sin metrica de exactitud ni F1: solo se reporta la perdida de evaluacion, insuficiente para valorar el rendimiento real.
- Licencia no disponible: no se puede garantizar el uso comercial.
- Idiomas no documentados; el modelo base es uncased en ingles, por lo que el rendimiento en castellano seria probablemente pobre.
- Riesgo de sobreajuste elevado dado el tamano reducido del conjunto de entrenamiento (160 ejemplos).
- Las etiquetas LABEL_0 y LABEL_1 requieren mapeo manual a negativo y positivo respectivamente.
- No apto para decisiones automatizadas de produccion sin una evaluacion previa con datos representativos.
- El repositorio incluye checkpoints de entrenamiento que inflan el tamano a 1,3 GB, lo que puede confundir sobre la huella real del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vedraval/maple-main-sentiment-test
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
