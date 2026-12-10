# yosya1119/isom5160-hw3-web-attack

## Resumen

isom5160-hw3-web-attack es un clasificador binario de texto especializado en la deteccion de payloads de ataque web. Lo desarrolla el usuario yosya1119 como parte de la tarea 3 de la asignatura ISOM5160 y se construye mediante fine-tuning de microsoft/codebert-base sobre un subconjunto del dataset YangYang-Research/web-attack-detection. El modelo distingue entre trafico benigno (`benign`) y cargas maliciosas (`payload`), una tarea clasica de seguridad en aplicaciones web que normalmente se aborda con reglas, firmas o clasificadores entrenados ad hoc.

Tecnicamente es un transformer encoder de la familia RoBERTa (CodeBERT) con 124,6 millones de parametros, ventana de contexto de 512 tokens y pesos en formato safetensors. El autor reporta una precision del 99,70 % en validacion y del 99,66 % en un conjunto de desarrollo no visto, sobre 20.000 filas equilibradas y deduplicadas. Se trata de un prototipo docente, no de un control de seguridad listo para produccion, y el propio autor lo advierte explicitamente en la model card.

Su relevancia es limitada pero ilustrativa: muestra como un modelo preentrenado en codigo (CodeBERT) puede adaptarse con pocos recursos a la deteccion de patrones de inyeccion en peticiones HTTP, y sirve como referencia para quienes quieran replicar el flujo de fine-tuning con un dataset publico de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base de CodeBERT) |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre payloads tecnicos, predominantemente ASCII/codigo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/codebert-base, un transformer encoder de tipo RoBERTa preentrado conjuntamente con objetivos de modelado de lenguaje enmascarado sobre codigo y pares codigo-comentario en lenguaje natural. Sobre esa base se anade una cabeza de clasificacion de secuencia con dos etiquetas (`benign`, `payload`). No hay innovaciones arquitectonicas propias: es un fine-tuning estandar de clasificacion.

El entrenamiento se realizo sobre 20.000 filas equilibradas y deduplicadas del dataset YangYang-Research/web-attack-detection, con semilla 42, 3 epocas, tasa de aprendizaje 3e-5, batch efectivo de 16 y longitud maxima de 512 tokens. La seleccion del checkpoint se hizo sobre un conjunto de validacion de 5.000 filas y se evaluo sobre un conjunto de desarrollo de 5.000 filas no vistas. La model card no detalla si hubo aumento de datos, ponderacion de clases mas alla del balanceo ni tecnicas de regularizacion adicionales.

## Capacidades

- Clasificacion binaria de texto: distingue entre peticiones benignas y payloads de ataque web.
- Deteccion de patrones de inyeccion en cadenas tecnicas (SQLi, XSS, command injection y similares, segun la composicion del dataset de origen).
- Procesamiento de entradas de hasta 512 tokens, adecuado para lineas de peticion HTTP, parametros y fragmentos de cuerpo.
- Aprovecha el preentrenamiento en codigo de CodeBERT para reconocer sintaxis y tokens propios de lenguajes de programacion y payloads.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, vision ni audio.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Filtrado previo en un WAF experimental: el modelo puede puntuar parametros y cuerpos de peticion antes de aplicar reglas firmadas, usando sus 512 tokens de contexto para cubrir peticiones tipicas y reduciendo falsos positivos en comparacion con expresiones regulares.
- Etiquetado de datasets de seguridad: clasificar grandes volumenes de trafico historico para construir corpus etiquetados de ataques web, aprovechando que el modelo procesa cada muestra de forma independiente y es barato de ejecutar en lote.
- Docencia y experimentacion: sirve como referencia reproducible de un pipeline de fine-tuning de CodeBERT para clasificacion de seguridad, con hiperparametros y particiones documentados.
- Analisis de logs de aplicacion: extraer lineas de log con posibles intentos de explotacion y priorizar su revision manual, dado el bajo coste de inferencia de un encoder de 125 millones de parametros.
- Prototipado de deteccion en APIs: clasificar payloads JSON o query strings en un endpoint de pruebas antes de invertir en un sistema de deteccion mas robusto.
- Baseline para comparativas: establecer una linea base de rendimiento sobre el dataset web-attack-detection frente a clasificadores clasicos (TF-IDF + regresion logistica, fastText) o modelos mayores.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion (5.000 filas, seleccion de epoca) | Accuracy | 99,70 % |
| Desarrollo-test (5.000 filas no vistas) | Accuracy | 99,66 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas generales en la informacion disponible. Tampoco se reportan precision, recall, F1 ni matriz de confusion por clase, lo que limita la interpretacion del 99,66 % de accuracy en un problema de seguridad donde los falsos negativos tienen coste alto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos, mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En fp16: alrededor de 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequenos; para alto throughput, A100 o H100 no son necesarias pero permiten procesar miles de muestras por segundo.
- Cabe en GPU consumer y en CPU: si, sin problema.
- Opciones de despliegue: transformers con PyTorch, Text Embedding Inference (TEI), vLLM (soporte de clasificacion limitado), ONNX Runtime y TorchScript. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no estan disponibles de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isom5160-hw3-web-attack | 124,6 M | 512 | Clasificacion binaria de payloads | MIT | Hugging Face |
| microsoft/codebert-base | 124,6 M | 512 | Modelo base de codigo (MLM) | MIT | Hugging Face |
| roberta-base | 125 M | 512 | Modelo base de texto (MLM) | MIT | Hugging Face |
| Clasificadores TF-IDF + regresion logistica | no aplica | no aplica | Clasificacion de texto | no aplica | Implementacion propia |

La comparativa con alternativas especificas de deteccion de ataques web no esta disponible en la informacion proporcionada. Frente a codebert-base y roberta-base, la diferencia es que este modelo esta especializado en la tarea; frente a clasificadores clasicos, ofrece representaciones contextuales pero con mayor coste computacional y menor interpretabilidad.

## Limitaciones y advertencias

- Prototipo docente: el propio autor indica que no es un control de seguridad de produccion.
- Riesgo de sobreajuste al dataset: el 99,66 % de accuracy sobre un conjunto de desarrollo del mismo corpus no garantiza generalizacion a trafico real, que presenta distribuciones distintas.
- No se reportan precision, recall ni F1, por lo que el comportamiento ante clases desbalanceadas en produccion es desconocido.
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset especifico, puede heredar los sesgos de su composicion (tipos de ataque sobrerrepresentados, formatos concretos de peticion).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir falsos positivos y falsos negativos con alta confianza.
- Limitacion de contexto: entradas de mas de 512 tokens se truncan, lo que puede ocultar payloads situados al final de peticiones largas.
- Idiomas: no documentados; el modelo esta orientado a payloads tecnicos, no a texto en lenguaje natural multilingue.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- Fecha de creacion inusual (2026-12-10): conviene verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yosya1119/isom5160-hw3-web-attack
- Modelo base: https://huggingface.co/microsoft/codebert-base
- Dataset: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
- Paper de CodeBERT: https://arxiv.org/abs/2002.08155
