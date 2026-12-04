# poskyin/beto-qa-historia-es-onnx-int8

## Resumen

BETO-qa-historia-es-onnx-int8 es la version cuantizada a int8 del modelo poskyin/beto-qa-historia-es, un BETO ajustado para question answering extractivo sobre textos de historia en espanol. Lo desarrolla Gabriel Tarcaya Moreno (usuario poskyin) como proyecto final de la microcredencial "Mas alla de ChatGPT" de la UC3M en 2026. El modelo resuelve una tarea concreta: dada una pregunta y un contexto en espanol, localiza y devuelve el fragmento exacto del texto que contiene la respuesta.

La relevancia de esta version esta en el formato: se distribuye como un unico archivo ONNX con pesos QInt8, lo que permite ejecutarlo en CPU sin GPU y sin PyTorch. El modelo original pesa 438 MB en fp32; esta version ocupa 111 MB (4 veces menos) y responde aproximadamente 1.4 veces mas rapido en la misma CPU, con una perdida de calidad moderada (F1 de 79.3 a 78.4 sobre el test completo de SQAC).

Arquitectura BERT (BETO, aproximadamente 110 millones de parametros), ventana de 384 tokens, licencia CC-BY-SA-4.0 y soporte exclusivo de espanol. Es una pieza de infraestructura ligera para pipelines de QA historico en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BETO), transformer encoder, exportado a ONNX (opset 18) |
| Parametros totales | no disponible (BETO base, aproximadamente 110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (truncacion `only_second`) |
| Tipos de cuantizacion | int8 dinamica posentrenamiento (QInt8 en pesos de capas lineales, activaciones cuantizadas al vuelo) |
| Idiomas soportados | espanol (es) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`model_int8.onnx` + tokenizador) |

## Arquitectura y entrenamiento

La base es BETO, un transformer encoder de tipo BERT entrenado en espanol, ajustado para QA extractivo sobre el dataset SQAC (Spanish Question Answering Corpus). El ajuste se realizo con todo SQAC; los detalles de datos y entrenamiento se remiten a la ficha del modelo original poskyin/beto-qa-historia-es.

Esta version no reentrena nada: aplica cuantizacion dinamica posentrenamiento con ONNX Runtime (`quantize_dynamic`), sin datos de calibracion. El proceso es exportacion de PyTorch a ONNX (opset 18), cuantizacion de pesos de capas lineales a enteros de 8 bits y evaluacion en CPU. La cuantizacion dinamica evita la necesidad de un conjunto de calibracion, lo que simplifica el pipeline pero limita el control sobre el error introducido.

No se documentan innovaciones arquitectonicas adicionales (ni decodificacion especulativa, ni atencion lineal, ni modos de razonamiento). Se trata de una compresion de inferencia, no de un cambio de arquitectura.

## Capacidades

- Question answering extractivo: devuelve el fragmento del contexto que responde a la pregunta, no texto generado libremente.
- Dominio especializado en historia en espanol, con mejor rendimiento en ese subdominio que en el test general de SQAC.
- Ejecucion en CPU sin GPU y sin PyTorch, mediante ONNX Runtime.
- Deteccion de respuestas no presentes: el modelo no la detecta de forma fiable; siempre devuelve un fragmento (ver limitaciones).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- No soporta thinking mode.
- Multilingue: solo espanol.

## Casos de uso

- Asistente de consulta sobre corpus historicos: dado un texto de Wikipedia o un documento historico y una pregunta del usuario, el modelo extrae la frase exacta que contiene la respuesta. Adecuado por su tamano reducido y su especializacion en el dominio.
- Busqueda de respuestas en archivos digitalizados: integrado en un pipeline de recuperacion (retrieval) que primero selecciona parrafos candidatos y luego usa el modelo para extraer la respuesta concreta, reduciendo la carga de un LLM generativo.
- Educacion y materiales didacticos: un chatbot de historia que responde citando literalmente el fragmento del texto fuente, lo que facilita la verificacion por parte del estudiante y del docente.
- Despliegue en entornos sin GPU: servidores modestos, contenedores ligeros o dispositivos edge donde no hay acelerador grafico. El archivo de 111 MB y la ejecucion en CPU lo hacen viable.
- Preprocesado en pipelines de NLP: usar el modelo como extractor de respuestas para generar pares pregunta-respuesta que alimenten otros sistemas o para anotar datasets de historia.
- Prototipado rapido y docencia: al no requerir PyTorch ni GPU, permite montar una demo funcional de QA en minutos con ONNX Runtime, util para cursos y pruebas de concepto.
- Moderacion de contenido historico verificado: extraer afirmaciones factuales de textos y contrastarlas contra una base de conocimiento, usando el fragmento devuelto como evidencia textual.

## Benchmarks y rendimiento

Resultados publicados en la model card. Mediciones de tamano y velocidad en Google Colab, CPU Intel Xeon @ 2.00 GHz (2 nucleos), sobre las mismas 200 preguntas del test de SQAC.

| Variante | Tamano | ms por pregunta | EM | F1 |
|---|---|---|---|---|
| PyTorch fp32 | 438 MB | 1375.3 | 64.5 | 80.2 |
| ONNX fp32 | 438 MB | 1363.4 | 64.5 | 80.2 |
| ONNX int8 | 111 MB | 1001.4 | 61.5 | 76.7 |

Calidad frente al modelo sin cuantizar:

| Conjunto | n | EM original | F1 original | EM int8 | F1 int8 |
|---|---|---|---|---|---|
| SQAC test (todo) | 1910 | 63.5 | 79.3 | 62.6 | 78.4 |
| SQAC test (historia) | 166 | 59.0 | 79.7 | 59.0 | 77.8 |
| Historia propia | 114 | 75.4 | 90.4 | 76.3 | 91.6 |

El modelo int8 es 4.0 veces menor y aproximadamente 1.4 veces mas rapido que el original en PyTorch sobre la misma CPU. La aceleracion depende del procesador: es mayor en CPUs con instrucciones AVX-512 VNNI.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU. El archivo int8 ocupa 111 MB en disco y su huella en memoria es del orden de unos cientos de MB durante la inferencia.
- GPU recomendadas: no aplica; no se distribuye para GPU. Podria ejecutarse en GPU via ONNX Runtime con el proveedor CUDA, pero no es el caso de uso previsto.
- Cabe en cualquier consumer GPU y, sobre todo, en cualquier CPU moderna.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), con el tokenizador de transformers. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos, no a QA extractivo).
- Latencia: aproximadamente 1001 ms por pregunta en CPU Xeon de 2 nucleos; menor en CPUs con AVX-512 VNNI.
- Throughput: no disponible de forma agregada; se puede estimar a partir de la latencia por pregunta en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| poskyin/beto-qa-historia-es-onnx-int8 | ~110 M | 384 tokens | ONNX int8 | CC-BY-SA-4.0 | Version comprimida, CPU, sin PyTorch |
| poskyin/beto-qa-historia-es | ~110 M | 384 tokens | PyTorch | no disponible | Modelo original, mayor precision (F1 79.3 vs 78.4) |
| BETO base (BERT espanol) | ~110 M | 512 tokens | PyTorch / safetensors | no disponible | Base generalista, no ajustada a QA historico |

No se dispone de datos de benchmarks de otras alternativas en la informacion proporcionada para una comparacion cuantitativa homogenea.

## Limitaciones y advertencias

- Siempre devuelve un fragmento del contexto aunque la respuesta no este presente; no detecta preguntas sin respuesta.
- Ventana limitada a 384 tokens: contextos mas largos se truncan, lo que puede eliminar la respuesta.
- Perdida de precision por cuantizacion: F1 baja de 79.3 a 78.4 en el test completo de SQAC y de 79.7 a 77.8 en la parte de historia.
- Sesgos heredados de Wikipedia y de SQAC, que condicionan la cobertura y el enfoque del dominio historico.
- Solo espanol; no soporta otros idiomas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- La aceleracion depende de la CPU: en procesadores sin instrucciones para enteros de 8 bits (AVX-512 VNNI) la mejora es menor.
- Modelo de QA extractivo, no generativo: no redacta respuestas, solo localiza fragmentos; no es adecuado para tareas de generacion libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poskyin/beto-qa-historia-es-onnx-int8
- Modelo original: https://huggingface.co/poskyin/beto-qa-historia-es
- Dataset SQAC: https://huggingface.co/datasets/avacaondata/sqac_fixed
- ONNX Runtime: https://onnxruntime.ai/
- BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
