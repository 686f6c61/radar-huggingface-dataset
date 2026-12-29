# XformAI-india/Qwen3.5-2B-xrt

## Resumen

Qwen3.5-2B-xrt es un conjunto de paquetes cuantizados en formato `.xrt` del modelo base Qwen/Qwen3.5-2B, publicados por el usuario XformAI-india para el runtime XformAI. Su proposito es habilitar inferencia multimodal (chat con imagenes y video) en dispositivos moviles, en concreto telefonos con SoC Dimensity 1200, ejecutando el modelo en CPU con 4 hilos. Cada pack (`q16`, `q8`, `q6`, `q5`, `q4`, `q3`) se genero directamente desde el checkpoint original y no a partir de otro pack, con el codificador de imagenes en 8 bits en todos ellos.

Los packs cubren un rango de tamano de entre 1236 MB (q3) y 4110 MB (q16). La model card reporta metricas de acuerdo con la eleccion de siguiente token del pack de 16 bits, que van del 100% (q16) al 82,0% (q3), asi como velocidades de generacion de entre 3 y 22 tokens por segundo segun cuantizacion y entorno (linea de comandos o aplicacion). El repositorio ocupa 31,9 GB en Hugging Face.

Es relevante ahora porque muestra un enfoque de despliegue multimodal orientado a movil de bajo consumo, con cuantizaciones agresivas (hasta q3) que caben en telefonos de gama media, algo poco comun en publicaciones de Hugging Face. No obstante, el repositorio no incluye informacion sobre parametros, contexto ni benchmarks estandar, y su licencia hereda la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Qwen/Qwen3.5-2B; no se detalla en la model card) |
| Parametros totales | No disponible (el nombre indica 2B en el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pack q16 (4110 MB), q8 (2233 MB), q6 (1995 MB), q5 (1760 MB), q4 (1408 MB), q3 (1236 MB); codificador de imagenes en 8 bits en todos los packs |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (formato del runtime XformAI); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni su proceso de entrenamiento: no se indica si es un transformer denso, MoE o hibrido, ni datos sobre tokens de preentrenamiento, composicion del dataset o fases de RLHF/DPO. Toda la informacion disponible se refiere a la cuantizacion y al empaquetado para el runtime `.xrt`.

El trabajo publicado consiste en generar seis anchuras de cuantizacion (q16 a q3) desde el checkpoint original de Qwen/Qwen3.5-2B, con fecha de generacion 2026-12-04, y validar su fidelidad frente al pack de 16 bits mediante la coincidencia de siguiente token. Se reportan tasas de acuerdo del 100% (q16), 97,7% (q8 y q6), 92,2% (q5), 83,6% (q4) y 82,0% (q3). En pruebas cualitativas textuales y visuales ("pregunta de texto", "12 plus 30?", "pregunta de imagen") los packs q16 a q4 aciertan, mientras que q3 produce explicaciones confusas y responde mal a la suma. Como innovacion tecnica destacable, la cuantizacion mantiene el codificador de imagenes en 8 bits en todas las anchuras, lo que permite conservar capacidades multimodales incluso en el pack mas pequeno.

## Capacidades

- Generacion de texto en espanol e ingles (idiomas exactos no disponibles).
- Razonamiento aritmetico basico: la model card valida "12 plus 30?" correctamente con los packs q16 a q4.
- Comprension de imagenes: "chat with pictures" con codificador de imagenes en 8 bits; los packs q16 a q4 responden correctamente a preguntas de imagen.
- Soporte de video: la model card indica chat con imagenes y video.
- Ejecucion en CPU de movil (Dimensity 1200, 4 hilos) con el runtime XformAI.
- No se documenta soporte de tool calling, function calling, modo agente o razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de audio.

## Casos de uso

- Asistente visual en movil de gama media: usar el pack q4 (1408 MB) en telefonos con 4-6 GB de RAM libre para responder preguntas sobre fotos capturadas por la camara; la model card valida respuestas correctas a preguntas de imagen con throughput de 16-20 tokens/s en linea de comandos.
- Analisis de video en dispositivo: desplegar el pack q8 (2233 MB) en un Dimensity 1200 para resumir o describir clips cortos sin enviar datos a la nube; el runtime genera unos 12-14 tokens/s, adecuado para interacciones breves.
- Asistente de accesibilidad: lectura y descripcion de escenas, etiquetas o documentos para usuarios con discapacidad visual, con la ventaja de que la inferencia se ejecuta localmente y no requiere conexion.
- Chat textual offline: usar el pack q6 (1995 MB) como modelo de conversacion sin red, con 10-12 tokens/s, para aplicaciones de notas o soporte personal en movilidad.
- Clasificacion y respuesta a consultas visuales en campo (tecnico, inspeccion, retail): el pack q5 (1760 MB) ofrece el mejor equilibrio entre calidad reportada (92,2% de acuerdo con 16 bits, respuestas correctas en las pruebas) y tamano.
- Prototipado rapido de cuantizacion: emplear los seis packs para comparar en la misma app la relacion calidad-velocidad-tamano antes de elegir una anchura de despliegue.
- Objetivo para equipos con restricciones de memoria: el pack q3 (1236 MB) cabe en telefonos con menos de 2 GB de RAM dedicada, aceptando errores conocidos en aritmetica y explicaciones.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. La unica tabla de rendimiento disponible es la de fidelidad y velocidad del autor:

| Pack | Tamano | Acuerdo con siguiente token de 16 bits | Pregunta de texto | "12 plus 30?" | Pregunta de imagen | Linea de comandos (tokens/s) | App (tokens/s) |
|---|---|---|---|---|---|---|---|
| q16 | 4110 MB | 100% | correcto | correcto | correcto | 4,6 | 3 |
| q8 | 2233 MB | 97,7% | correcto | correcto | correcto | 14 | 12 |
| q6 | 1995 MB | 97,7% | correcto | correcto | correcto | 11-12 | 10 |
| q5 | 1760 MB | 92,2% | correcto | correcto | correcto | 14 | 10 |
| q4 | 1408 MB | 83,6% | correcto | correcto | correcto | 20 | 16 |
| q3 | 1236 MB | 82,0% | explicacion confusa | incorrecto (48) | correcto | 22 | 16-18 |

Velocidades medidas en un Dimensity 1200 con CPU a 4 hilos. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM estimada segun pack: q3 1236 MB, q4 1408 MB, q5 1760 MB, q6 1995 MB, q8 2233 MB, q16 4110 MB (tamano de fichero; la model card indica que q16 necesita un telefono con 8 GB de memoria).
- Referencia de ejecucion del autor: SoC Dimensity 1200, CPU, 4 hilos, entorno movil.
- No hay datos de ejecucion en GPU: el runtime `.xrt` documentado es para movil en CPU, no para CUDA, ROCm ni Metal.
- No se especifican GPU recomendadas ni compatibilidad con A100, H100 o RTX 4090.
- Opciones de despliegue: solo se menciona el runtime XformAI (packs `.xrt`). No se ofrece GGUF, safetensors, vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Throughput reportado: entre 3 tokens/s (q16 en app) y 22 tokens/s (q3 en linea de comandos); latencia no medida explicitamente.
- El conteo de parametros activos no aplica/no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-xrt (este repo) | 2B indicados en el nombre; totales no disponibles | No disponible | `.xrt` | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Multimodal en movil CPU; packs q3-q16 |
| Qwen/Qwen3.5-2B | No disponible en esta informacion | No disponible | No disponible | Apache 2.0 (segun base_model) | Hugging Face (modelo base referenciado) | Modelo original del que se derivan los packs |
| No disponible | - | - | - | - | - | No se dispone de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo; al ser un derivado de Qwen3.5-2B, hereda los del base, no documentados aqui.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de fiabilidad ni de alucinacion.
- Calidad de cuantizacion: q3 produce explicaciones confusas y falla la suma 12+30 (responde 48); q4 y superiores aciertan en las pruebas cualitativas del autor, pero solo con acuerdo de siguiente token del 83,6% en q4 y 92,2% en q5.
- Rendimiento limitado: 3 tokens/s en app con q16; las anchuras menores llegan a 16-22 tokens/s pero con menor fidelidad.
- Restriccion de memoria: q16 requiere un telefono de 8 GB; el resto de anchuras no documentan requisito minimo de RAM.
- Formato propietario `.xrt`: no es compatible con herramientas estandar de inferencia como vLLM, llama.cpp o Ollama.
- Licencia Apache 2.0: permite uso comercial, pero la model card recuerda que "the weights are the base model's, under its licence", por lo que conviene verificar la licencia del base Qwen/Qwen3.5-2B.
- Idiomas soportados no documentados: no se puede asumir calidad multilingue sin evaluacion previa.
- Repositorio con 0 descargas y 0 likes y actualizado el 2026-12-29: su mantenimiento y soporte no estan garantizados.
- No hay informacion sobre tool calling, agentes ni modo de razonamiento: no debe asumirse soporte en produccion.
- No se documenta la longitud de contexto: no es posible planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Qwen3.5-2B-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
