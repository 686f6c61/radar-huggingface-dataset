# Wotygi/Wotygi_AI

## Resumen

Wotygi_AI es un modelo de lenguaje publicado en Hugging Face por el usuario Wotygi bajo licencia Apache 2.0. El repositorio contiene pesos en formato GGUF y esta etiquetado como compatible con endpoints y de uso conversacional. El recuento de parametros reportado en los metadatos de safetensors asciende a 4.205.751.296 parametros (aproximadamente 4,2 mil millones), lo que lo situa en la franja de modelos pequenos, aptos para inferencia en hardware de consumo.

La model card publicada es practicamente vacia: solo incluye la declaracion de licencia Apache 2.0, sin descripcion, sin arquitectura declarada, sin datos de entrenamiento ni resultados de evaluacion. El repositorio tiene un tamano de 3,4 GB, coherente con pesos cuantizados de un modelo de ~4B parametros en formato GGUF. No consta pipeline declarado, ni idiomas soportados, ni informacion sobre el proceso de entrenamiento.

Por tanto, esta ficha se limita a documentar los datos verificables del repositorio y a marcar explicitamente como "no disponible" todo aquello que el autor no ha publicado. Es relevante advertir que, sin model card tecnica ni benchmarks, la evaluacion previa a un uso en produccion exige pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 3,4 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. El recuento de parametros (4,2B) y el formato GGUF son los unicos datos tecnicos verificables. No consta si se trata de un transformer denso, un modelo MoE, un hibrido o cualquier otra variante, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, idiomas), sobre si se aplicaron tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, modo de razonamiento). La model card no aporta ninguna de estas secciones.

## Capacidades

- Generacion de texto conversacional: la unica capacidad declarada de forma explicita mediante la etiqueta "conversational".
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el formato de pesos puede servirse mediante infraestructura de inferencia estandar (por ejemplo, soluciones tipo text-generation-inference o servidores compatibles con la API de chat).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Prototipado de chatbots conversacionales: al ser un modelo de ~4B en GGUF, puede desplegarse en una estacion de trabajo para validar flujos de conversacion multi-turno antes de invertir en modelos mayores. La falta de datos de contexto obliga a medir la ventana real en pruebas propias.
- Inferencia local en hardware de consumo: con 3,4 GB de pesos GGUF, encaja en GPUs de gama media y en CPU con llama.cpp, lo que permite experimentar sin coste de API.
- Generacion de texto asistida en herramientas de escritorio: integrable en aplicaciones locales mediante Ollama o llama.cpp para tareas de redaccion y resumen, siempre que las pruebas propias confirmen la calidad en el idioma objetivo.
- Servicio de chat autohospedado: la licencia Apache 2.0 permite desplegarlo en infraestructura propia sin restricciones de uso comercial, util para entornos con requisitos de soberania del dato.
- Evaluacion comparativa interna: sirve como linea base de modelos pequenos frente a alternativas de la misma franja (Llama 3.2 3B, Qwen2.5 3B/7B, Phi-3.5 mini) en pruebas propias de calidad y latencia.
- Filtrado y clasificacion de texto a pequena escala: para tareas simples de etiquetado o enrutamiento de consultas, un modelo de este tamano reduce coste y latencia frente a modelos de 70B, previa validacion de su precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos GGUF de 3,4 GB, cabe en GPUs con 4-6 GB de VRAM en cuantizaciones de 4 bits; en cuantizaciones de 8 bits o superiores se requeririan aproximadamente 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 no son necesarias para este tamano salvo despliegue de alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de chat (el tag "endpoints_compatible" apunta a este tipo de integracion); vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponible; dependera del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wotygi_AI | ~4,2B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | Hugging Face, amplia adopcion |
| Qwen2.5 3B | 3,1B | 32K (128K en variantes) | Apache 2.0 | Hugging Face, amplia adopcion |
| Phi-3.5 mini | 3,8B | 128K | MIT | Hugging Face, amplia adopcion |

La comparacion se limita a parametros y licencia: no hay datos publicados de rendimiento de Wotygi_AI que permitan contrastar calidad, contexto real o capacidades multilingues frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos de entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad sin pruebas propias.
- Riesgo de alucinacion: desconocido y no documentado; en modelos pequenos sin alineacion declarada suele ser elevado, por lo que conviene validar las salidas en produccion.
- Sesgos conocidos: no documentados; al no conocer el corpus de entrenamiento no puede evaluarse la composicion ni los sesgos potenciales.
- Contexto e idiomas no declarados: no puede asumirse soporte de ventanas largas ni de castellano sin verificacion empirica.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias; la responsabilidad sobre el uso recae en el integrador.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validacion externa, lo que aumenta el riesgo de comportamiento inesperado.
- Fecha de creacion futura en los metadatos (2026-12-06): conviene verificar la integridad y procedencia del repositorio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wotygi/Wotygi_AI
