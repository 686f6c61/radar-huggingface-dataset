# TreyPrograms/Oscar-Flash-v1-GGUF

## Resumen

Oscar Flash v1 (GGUF) es un ajuste fino por LoRA de openbmb/MiniCPM4-0.5B, un modelo de 434 millones de parametros, publicado por TreyPrograms en formato GGUF para inferencia local. Forma parte de la familia Oscar v1 (Flash, Thinking y Pro) y esta orientado a respuestas directas sin trazas de razonamiento, con el objetivo declarado de maximizar la velocidad en dispositivos moviles.

El ajuste se realizo con LoRA de rango 16 sobre 352 filas de datos propios (codigo, hechos, general, identidad, multimodal y razonamiento) durante 6 epocas, usando un entrenador casero en PyTorch puro sobre Colab. El modelo emplea formato de chat ChatML y se distribuye con cuantizaciones que van de F32 a Q1_0, con Q6_K como cuantizacion recomendada por el autor.

Su relevancia practica radica en que cabe en cualquier movil o CPU moderna con muy poca memoria, permite ejecucion con llama.cpp mediante una unica llamada a `llama-cli` y esta licenciado bajo Apache 2.0, lo que facilita su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM4-0.5B); detalles internos no disponibles |
| Parametros totales | 434M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ejemplo de ejecucion con 2048 tokens (`-c 2048`); contexto nativo no disponible |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openbmb/MiniCPM4-0.5B, un transformer denso de 434 millones de parametros. Sobre esa base, TreyPrograms aplico un ajuste fino con LoRA de rango 16 (`r=16`) entrenado durante 6 epocas sobre 352 filas de datos, con la siguiente composicion: 40 de codigo, 50 de hechos, 20 generales, 52 de identidad, 60 multimodales y 130 de razonamiento. El entrenamiento se realizo con un entrenador escrito a mano en PyTorch puro, sin usar `transformers` ni `peft`, en un entorno de Colab.

El ajuste no introduce nuevas capacidades de vision: el modulo "multimodal" se corresponde con datos de texto en los que se describe una imagen, tabla, diagrama o captura de pantalla y el modelo aprende a razonar sobre esa descripcion (observar, inferir, responder). Es decir, es un modelo exclusivamente de texto que trabaja sobre descripciones textuales de contenido visual. El formato de chat es ChatML y el modo de respuesta es directo, sin etiquetas think.

## Capacidades

- Generacion de texto conversacional en formato ChatML con respuestas directas.
- Razonamiento sobre descripciones textuales de imagenes, tablas, diagramas y capturas de pantalla (observar, inferir, responder). No procesa imagenes directamente.
- Codigo y tareas de programacion basicas, segun la composicion de datos de entrenamiento (40 filas de codigo).
- Respuestas factuales generales, con un conjunto especifico de 50 filas de hechos.
- Coherencia de identidad: el modelo reconoce su nombre (Oscar Flash v1), su tier dentro de la familia Oscar y su autor (TreyPrograms).
- Sin modo de razonamiento extendido: el autor indica explicitamente "no reasoning traces", a diferencia de Oscar Thinking v1.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Asistente conversacional en movil: el modelo esta disenado para ejecutarse en telefono con `llama-cli`, cuantizacion Q6_K o inferiores y una ventana de 2048 tokens, lo que permite respuestas rapidas sin conexion.
- Chatbot de respaldo en CPU: al tener 434M de parametros y formato GGUF, puede desplegarse en servidores sin GPU para tareas de atencion basica de baja concurrencia.
- Analisis de capturas y diagramas descritos: si un pipeline de vision externo genera una descripcion textual de una captura o diagrama, el modelo puede razonar sobre esa descripcion y responder preguntas concretas.
- Generacion asistida de codigo sencillo: para autocompletado o explicaciones breves de fragmentos de codigo en entornos con recursos muy limitados.
- Prototipado de asistentes con identidad propia: las 52 filas de datos de identidad permiten usar el modelo como base para demos con personalidad y nombre definidos.
- Educacion y pruebas de concepto: su tamano reducido y las cuantizaciones de 1 a 3 bits lo hacen util para experimentar con cuantizacion extrema y medir degradacion de calidad.
- Evaluacion de despliegue en edge: permite comparar latencia y consumo de memoria entre cuantizaciones (Q6_K frente a Q4_K_M o Q3_K) en hardware de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 434M de parametros, una cuantizacion de 4 bits ocupa aproximadamente 0,22 GB de pesos mas la sobrecarga de contexto; Q6_K ronda los 0,35 GB; F16 aproximadamente 0,87 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es sobradamente suficiente; el modelo esta pensado incluso para CPU y telefono.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en muchas integradas.
- Opciones de despliegue: llama.cpp (comando recomendado por el autor: `llama-cli -hf TreyPrograms/Oscar-Flash-v1-GGUF:Q6_K -c 2048 -t 4 --jinja`). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oscar Flash v1 (TreyPrograms) | 434M | Ejemplo con 2048; nativo no disponible | Apache 2.0 | GGUF en Hugging Face |
| openbmb/MiniCPM4-0.5B (modelo base) | 0.5B (aprox.) | No disponible en esta ficha | Apache 2.0 | Pesos originales en Hugging Face |
| Oscar Thinking v1 (misma familia) | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Oscar Pro v1 (misma familia) | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha |

La comparativa con otros modelos de 0.5B de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se realizo sobre solo 352 filas de datos, lo que limita la cobertura y puede producir respuestas poco generales fuera de los dominios entrenados.
- Riesgo de alucinacion alto en modelos de este tamano, especialmente en tareas factuales y de codigo.
- No procesa imagenes directamente: la capacidad "multimodal" depende de descripciones textuales previas generadas por otro sistema.
- No dispone de modo de razonamiento extendido; para tareas complejas de codigo o matematicas el autor remite a Oscar Thinking v1 u Oscar Pro v1.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a OpenBMB como base y a TreyPrograms como autor del ajuste.
- Las cuantizaciones Q2_0 y Q1_0 degradan la calidad de forma notable, segun el propio autor ("quality suffers, for science").
- El repositorio ocupa 12.8 GB porque incluye todas las cuantizaciones, desde F32 hasta Q1_0; conviene descargar solo el archivo necesario.
- No hay benchmarks publicados que respalden afirmaciones de rendimiento; la validacion debe hacerse en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Flash-v1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM4-0.5B
