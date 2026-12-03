# xeditai/laiaric-open-GGUF

## Resumen

laiaric-open es un modelo de extraccion de texto a JSON (text-to-JSON) publicado por xeditai bajo licencia Apache 2.0. El repositorio que nos ocupa, `xeditai/laiaric-open-GGUF`, contiene las cuantizaciones en formato GGUF del modelo base `xeditai/laiaric-open`, pensadas para su ejecucion con llama.cpp y Ollama. El modelo se presenta como un sistema "System 1", es decir, orientado a respuestas rapidas y directas sin cadenas largas de razonamiento, especializado en extraccion estructurada.

Con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), se situa en la franja de modelos pequenos y medianos, lo que permite desplegarlo en hardware de consumo. La model card declara un rendimiento de 46 tokens por segundo en la cuantizacion Q8_0, un dato relevante para cargas de extraccion de alta frecuencia donde la latencia importa mas que la profundidad de razonamiento.

El interes actual del modelo reside en su enfoque: en lugar de competir en capacidades generales, se posiciona como una herramienta dedicada a convertir texto libre en JSON estructurado, un caso de uso muy demandado en pipelines de datos, integracion de sistemas y automatizacion de formularios. La licencia Apache 2.0 facilita su adopcion comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | Q8_0 (8,5 BPW) y Q4_K_M (5,1 BPW) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `xeditai/laiaric-open`. Por el numero de parametros y el ecosistema en el que se distribuye (GGUF, llama.cpp, plantilla de chat con etiquetas im_start/im_end), se trata de un transformer decoder-only compatible con el formato de chat tipo ChatML, pero esta afirmacion no se confirma explicitamente en la model card.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica innovacion tecnica declarada es el enfoque "System 1": el modelo esta disenado para producir salidas estructuradas de forma directa, sin razonamiento encadenado, lo que reduce la latencia y el consumo de tokens en tareas de extraccion. La model card recomienda temperatura 0 para la generacion, lo que sugiere un ajuste orientado a la determinacion y reproducibilidad de la salida JSON.

## Capacidades

- Extraccion de texto a JSON: capacidad principal del modelo, orientada a convertir texto libre en estructuras JSON segun un esquema.
- Extraccion estructurada (structured extraction): disenado para tareas de parsing y normalizacion de datos.
- Generacion de texto: el pipeline declarado es text-generation, por lo que puede generar texto libre ademas de JSON.
- Modo System 1: respuestas directas sin cadenas de razonamiento, con baja latencia.
- Conversacional: la model card incluye plantilla de chat con roles user/assistant.
- Tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Vision o audio: no disponibles.

## Casos de uso

- Extraccion de datos de correos y documentos: el modelo convierte el cuerpo de un correo o un documento en un JSON con campos definidos (remitente, fecha, importe, conceptos), lo que permite alimentar bases de datos sin parsing manual.
- Procesamiento de facturas y tickets: a partir de texto OCR, el modelo puede estructurar lineas de factura, totales e impuestos en un esquema JSON, aprovechando su enfoque en extraccion determinista con temperatura 0.
- Normalizacion de formularios y encuestas: respuestas en texto libre de usuarios se transforman en campos estructurados, facilitando su carga en CRM o sistemas de gestion.
- Pipelines de integracion de datos: el modelo actua como capa de conversion entre fuentes no estructuradas (logs, mensajes, articulos) y APIs que consumen JSON, desplegado con llama-server en un servicio interno.
- Enriquecimiento de registros en tiempo real: con 46 tokens por segundo en Q8_0 y un modelo de 4,2 mil millones de parametros, puede procesar lotes de documentos con latencia baja en hardware de consumo o una sola GPU.
- Clasificacion y etiquetado estructurado: extraccion de categorias, entidades y relaciones en JSON para tareas de moderacion, catalogacion o analisis de sentimiento con salida fija.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de atribucion adicionales mas alla de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara un rendimiento de 46 tokens por segundo para la cuantizacion Q8_0, sin especificar el hardware utilizado.

## Requisitos de hardware

- VRAM estimada para Q8_0 (4,2 GB de pesos): aproximadamente 5-6 GB de VRAM contando cache de contexto y overhead de llama.cpp.
- VRAM estimada para Q4_K_M (2,6 GB de pesos): aproximadamente 3,5-4,5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q8_0; una RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 o superiores son suficientes. Para Q4_K_M basta con 6 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6-8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: 46 tokens por segundo declarados para Q8_0, sin especificar hardware. El throughput de Q4_K_M no se indica.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de otros modelos de extraccion text-to-JSON en la informacion proporcionada. Se indica "no disponible" para una comparativa rigurosa. Como referencia de categoria, se trata de un modelo de 4,2 mil millones de parametros con licencia Apache 2.0, un perfil comparable al de modelos pequenos de proposito general de esa franja, pero sin datos publicados que permitan una comparacion objetiva.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en el JSON de salida, especialmente si el esquema no se especifica con precision.
- Idiomas soportados no declarados: no hay garantia de calidad fuera del idioma o idiomas de entrenamiento, que no se detallan.
- Longitud de contexto: el ejemplo de la model card usa 8192 tokens; contextos mayores no estan confirmados.
- La recomendacion de temperatura 0 sugiere que el modelo esta calibrado para extraccion determinista; usarlo con temperaturas altas puede degradar la validez del JSON.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su soporte en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y verificar las condiciones del modelo base.
- El repositorio tiene pocas descargas (279) y ningun "like", lo que indica una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/xeditai/laiaric-open-GGUF
- Modelo base: https://huggingface.co/xeditai/laiaric-open
- Repositorio GitHub: https://github.com/raycollabs/laiaric
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
