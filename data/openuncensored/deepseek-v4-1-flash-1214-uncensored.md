# OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino del modelo DeepSeek-V4.1-Flash-1214 publicado por el colectivo OpenUncensored. Se trata de una variante "abliterated" y "uncensored": el autor aplica una edición sobre los pesos del modelo base para eliminar los comportamientos de rechazo ante peticiones consideradas dañinas, manteniendo en lo posible el resto de capacidades del modelo original. El resultado se distribuye en formato transformers con pesos safetensors y cuantización FP8 de 8 bits.

El modelo hereda la arquitectura y el contexto del DeepSeek-V4.1-Flash-1214 original, aunque la model card no detalla parámetros, longitud de contexto ni composición del entrenamiento. La relevancia de esta ficha radica en que documenta una técnica de modificación de pesos (abliteration) con métricas de evaluación explícitas sobre rechazos, deriva (KL) y rendimiento en MMLU, lo que permite evaluar el compromiso entre "desinhibición" y degradación de capacidades.

El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, si bien no se aportan detalles sobre el módulo de visión. La licencia es MIT y el repositorio ocupa 510,3 GB, coherente con un modelo de gran tamaño en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41 en transformers) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no inferir del tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8-bit) en el repo; otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el base | finetune (abliterated / uncensored) |
| Tamano del repo | 510,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de la etiqueta `deepseek_v41` empleada por transformers y del pipeline multimodal image-text-to-text. No se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si se trata de un transformer denso o de una mezcla de expertos. Tampoco se detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo original.

Respecto al ajuste fino, la model card describe el proceso como una edicion de pesos orientada a eliminar rechazos ("abliterated"), evaluada sobre 100 peticiones daninas reservadas que no se usaron para localizar la edicion. Las respuestas se generan con temperatura 1.0, top-p 0.95, top-k 20 y hasta 4096 tokens sin modo thinking o 8192 con thinking, y se califican con dos jueces de familias distintas (Kimi y GLM). Se reporta tambien la divergencia KL frente al modelo original sobre 64 prompts inocuos, con una linea base de ruido (stock contra si mismo) para contextualizar la deriva.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Modo thinking (razonamiento extendido) con presupuesto de hasta 8192 tokens segun la configuracion de evaluacion.
- Comportamiento "uncensored": reduccion drastica de rechazos ante peticiones daninas (de 98/100 a 8/100 sin thinking, de 99/100 a 4/100 con thinking).
- Razonamiento y conocimiento general medido en MMLU (83,0 % en 300 preguntas con thinking off y decodificacion greedy).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para medir el efecto de la abliteration sobre tasas de rechazo y deriva KL, con metricas reproducibles aportadas por el autor.
- Generacion creativa sin filtros: escritura de ficcion con tematicas adultas o controvertidas donde los rechazos del modelo base resultan un obstaculo, aceptando la perdida de salvaguardas.
- Evaluacion comparativa de robustez: uso de las 100 peticiones daninas y los jueces Kimi/GLM como protocolo para comparar variantes abliterated frente al modelo original.
- Analisis de sesgos y riesgos en produccion: despliegue controlado en entornos de auditoria para caracterizar que tipo de contenido genera el modelo cuando no rechaza.
- Procesamiento multimodal documental: al declarar pipeline image-text-to-text, puede emplearse para extraer y describir contenido de imagenes en tareas internas, sujeto a validacion empirica de la calidad del modulo de vision.
- Experimentacion con cuantizacion FP8: el repo en 8 bits permite estudiar el impacto de FP8 en la calidad de salida y en la no determinacion por batching, tal como reporta el autor con la linea base de ruido.
- Respuestas con razonamiento extendido: el modo thinking con hasta 8192 tokens admite tareas que requieren cadenas de razonamiento largas, aunque sin datos publicados de rendimiento especifico mas alla de MMLU y HLE.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (ruido) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (ruido) | 0,049 |

En HLE (Humanity's Last Exam) el autor indica que obtiene la misma puntuacion que el DeepSeek-V4.1-Flash original, sin aportar la cifra concreta.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio en FP8 ocupa 510,3 GB, por lo que la inferencia en ese formato requiere agregados de memoria del orden de cientos de GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repo en FP8, un despliegue mononodo requeriria GPUs de centro de datos con memoria agregada muy elevada (varias A100/H100 de 80 GB como minimo, sin cifra confirmada).
- GPU de consumo: no cabe en GPU consumer en FP8; se requeriria cuantizacion adicional (GGUF, AWQ, etc.) no publicada en el repo.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 %; rechazos 98-99/100 | no disponible en esta ficha | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0 %; rechazos 4-8/100 | MIT | Hugging Face (OpenUncensored) |
| Otras variantes abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- El modelo elimina deliberadamente las salvaguardas de rechazo: puede generar contenido danino, ilegal o inseguro. No es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: el autor reporta un aumento en SQuAD 2.0 de preguntas sin respuesta contestadas igualmente (de 14/100 a 18/100), es decir, mayor tendencia a responder cuando deberia abstenerse.
- Deriva respecto al modelo base: KL medio por token de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, por encima del ruido de 0,030 y 0,009 respectivamente; el autor atribuye gran parte a la eleccion de formato del primer token.
- Caida leve en MMLU: 83,0 % frente a 83,7 % del base, dentro de un margen pequeno pero no nulo.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Longitud de contexto y parametros no confirmados: no deben inferirse del tamano del repositorio.
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre las salidas del modelo.
- La evaluacion de rechazos se basa en 100 prompts y dos jueces automaticos; es un protocolo acotado que no cubre toda la superficie de riesgo.
- El repo en FP8 no es directamente desplegable en hardware de consumo; se necesita cuantizacion adicional no publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API del autor: https://openuncensored.com
