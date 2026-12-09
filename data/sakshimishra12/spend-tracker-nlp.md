# Sakshimishra12/spend-tracker-nlp

## Resumen

Spend tracker NLP es un conjunto de dos modelos DistilBERT fine-tuneados para extraer y clasificar informacion de transacciones financieras en mensajes SMS de banca y UPI (sistema de pagos indio). El modelo lo desarrolla Sakshimishra12 como proyecto de estudiante y se publica bajo licencia Apache 2.0. Su proposito es sustituir heuristicas basadas en expresiones regulares por un modelo neuronal capaz de identificar importes, comercios, fechas y cuentas, ademas de clasificar el tono de las notas de pago.

El repositorio contiene dos cabezas sobre `distilbert-base-uncased`: una tarea de reconocimiento de entidades nombradas (NER) con etiquetas BIO para AMOUNT, MERCHANT, DATE y ACCOUNT, y una tarea de clasificacion de sentimiento con cuatro clases (positivo, neutro, negativo y arrepentimiento). Ambos modelos se exportan a ONNX con cuantizacion int8, lo que reduce el peso del repo a unos 0,1 GB y permite inferencia en CPU.

La relevancia es acotada: es un ejemplo de fine-tuning de DistilBERT para un dominio muy especifico (SMS financieros indios) con un pipeline de despliegue ligero. No es un modelo generalista ni compite con LLMs; su valor esta en la tarea concreta y en la comparacion documentada frente a reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base) |
| Parametros totales | aproximadamente 66 millones (DistilBERT base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de DistilBERT) |
| Tipos de cuantizacion | int8 (exportacion ONNX) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles; los SMS de entrenamiento son indios, probablemente con mezcla ingles-hindi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos int8 (repo de 0,1 GB) |

## Arquitectura y entrenamiento

Ambos modelos parten de `distilbert-base-uncased`, un encoder transformer de 6 capas y unos 66 millones de parametros obtenido por destilacion de BERT base. La cabeza NER usa etiquetado BIO sobre cuatro tipos de entidad (AMOUNT, MERCHANT, DATE, ACCOUNT); la cabeza de mood es una clasificacion multiclase con cuatro etiquetas. La exportacion a ONNX con cuantizacion int8 es la innovacion practica del repo: reduce el coste de inferencia y permite ejecutar en CPU.

El entrenamiento se realizo exclusivamente con SMS sinteticos (plantillas y textos generados con Groq) y notas de pago tambien generadas por Groq. No se uso ningun dato real de clientes, lo que elimina riesgos de privacidad pero limita la variabilidad linguistica del conjunto de entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo ajuste fino adicional (RLHF/DPO no aplica en este tamano).

## Capacidades

- Extraccion de entidades en SMS financieros: importe (AMOUNT), comercio (MERCHANT), fecha (DATE) y cuenta (ACCOUNT) con etiquetado BIO.
- Clasificacion de tono de notas de pago en cuatro clases: positivo, neutro, negativo y arrepentimiento.
- Inferencia en CPU gracias a la exportacion ONNX int8, con latencias del orden de decenas de milisegundos por elemento.
- Procesamiento de texto corto (SMS y notas), no de documentos largos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue no documentada; el modelo base es uncased en ingles.

## Casos de uso

- Extraccion automatica de gastos desde SMS bancarios: el modelo NER identifica importe, comercio, fecha y cuenta en cada mensaje, sustituyendo regex fragiles. La precision de 96,2% y el recall de 95,6% en el conjunto de prueba lo hacen viable para un prototipo de finanzas personales.
- Clasificacion de notas de pago para analisis de comportamiento: la cabeza de mood etiqueta cada nota como positiva, neutra, negativa o arrepentimiento, lo que permite agregar metricas de satisfaccion del usuario tras una compra.
- Preprocesado para dashboards de gasto: el modelo alimenta un pipeline que normaliza transacciones antes de agregarlas por categoria o comercio.
- Filtrado de ruido en bandejas de entrada: clasificar SMS financieros frente a promociones usando las entidades detectadas como senal.
- Prototipos educativos y de investigacion: ejemplo reproducible de fine-tuning de DistilBERT con exportacion ONNX int8 para estudiantes que quieran comparar reglas frente a modelos neuronales.
- Despliegue en dispositivos con recursos limitados: al pesar 0,1 GB y ejecutarse en CPU, puede integrarse en aplicaciones moviles o servicios serverless sin GPU.
- Analisis de sentimiento en notas de pago para atención al cliente: detectar notas con arrepentimiento para priorizar seguimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de prueba verificados manualmente (200 SMS y 200 notas):

| Sistema | Precision importe | Precision comercio | Precision fecha | Precision cuenta | Precision global | Recall | F1 | Todos los campos correctos | ms por elemento |
|---|---|---|---|---|---|---|---|---|---|
| Reglas (regex) | 100,0% | 48,0% | 78,0% | 46,0% | 89,4% | 64,0% | 74,6% | 21,0% | 13,6 |
| DistilBERT fine-tuned (ONNX int8) | 99,0% | 85,5% | 100,0% | 100,0% | 96,2% | 95,6% | 95,9% | 85,0% | 55,42 |

| Sistema | Accuracy (mood) | Macro F1 | ms por elemento |
|---|---|---|---|
| Reglas (palabras clave) | 51,5% | 49,4% | 11,3 |
| DistilBERT fine-tuned (ONNX int8) | 96,5% | 96,5% | 10,29 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX int8 ocupa aproximadamente 0,1 GB y se ejecuta en CPU.
- GPU recomendadas: ninguna imprescindible; cualquier GPU moderna (RTX 3060 en adelante, A100, H100) puede ejecutarlo pero no aporta ventaja significativa frente a CPU para este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria, aunque el despliegue natural es CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), y conversion a otros runtimes si se necesita; no hay pesos PyTorch ni GGUF publicados.
- Latencia y throughput estimados: 55,42 ms por SMS y 10,29 ms por nota en la configuracion medida por el autor (ONNX int8); el throughput depende del hardware y del batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spend tracker NLP (este) | aprox. 66 M | 512 | NER financiero + mood | Apache 2.0 | ONNX int8 en HF |
| distilbert-base-uncased | aprox. 66 M | 512 | Modelo base general | Apache 2.0 | HF |
| BERT base uncased | aprox. 110 M | 512 | Modelo base general | Apache 2.0 | HF |
| Reglas regex (linea base del autor) | no aplica | no aplica | Extraccion por patrones | no aplica | Codigo propio |

La comparativa con otros modelos NER financieros especificos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con SMS y notas sinteticos generados por plantillas y Groq; puede fallar ante variaciones reales de lenguaje, abreviaturas o errores tipograficos no representados.
- El conjunto de prueba es pequeno (200 elementos por tarea) y verificado manualmente por el autor; los resultados pueden no generalizar.
- El modelo base es uncased en ingles; el soporte de mezcla ingles-hindi habitual en SMS indios no esta documentado ni evaluado.
- Riesgo de alucinacion en entidades: al ser un modelo extractivo, puede etiquetar fragmentos incorrectos como importe o comercio cuando el formato se aleja del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un proyecto de estudiante sin mantenimiento declarado.
- No apto para decisiones financieras automatizadas sin validacion humana; la precision del 99% en importes deja un margen de error en produccion.
- Sin datos sobre sesgos demograficos o linguisticos; la ausencia de datos reales reduce el riesgo de privacidad pero tambien la representatividad.
- No dispone de pesos en safetensors ni GGUF; solo ONNX int8, lo que limita su integracion en ecosistemas como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sakshimishra12/spend-tracker-nlp
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
