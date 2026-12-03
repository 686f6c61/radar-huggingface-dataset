# valentinenzeakor/fly-oss-120b

## Resumen

fly-oss-120b es un repositorio alojado en Hugging Face por el usuario valentinenzeakor que contiene una copia de los pesos del modelo gpt-oss-120b de OpenAI, el modelo abierto de mayor tamano de la familia gpt-oss. Se trata de un transformer con arquitectura Mixture-of-Experts (MoE) de 116.829.156.672 parametros totales (aproximadamente 117B) y unos 5.1B parametros activos por token, disenado para razonamiento de alta intensidad, tareas agenticas y uso general en produccion.

El modelo resuelve el problema de desplegar capacidades de razonamiento de nivel frontera en infraestructura propia: gracias a la cuantizacion MXFP4 de los pesos MoE, cabe en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X). Emplea el formato de respuesta harmony de OpenAI, que es obligatorio para su correcto funcionamiento, y expone un modo de razonamiento configurable (low, medium, high) con cadena de pensamiento completa accesible.

Es relevante ahora porque combina licencia Apache 2.0 sin restricciones copyleft, capacidades nativas de function calling, navegacion web y ejecucion de codigo Python, y un peso que lo hace viable en un solo nodo. El repositorio aqui referenciado es una redistribucion no oficial del original openai/gpt-oss-120b, con 195,8 GB de tamano y 135 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia gpt_oss |
| Parametros totales | 116.829.156.672 (~117B) |
| Parametros activos | ~5.1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos MoE post-entrenados en MXFP4); etiqueta 8-bit; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer con capas Mixture-of-Experts: de los ~117B parametros totales solo se activan ~5.1B por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Los pesos de las capas MoE fueron post-entrenados con cuantizacion MXFP4, de modo que el modelo corre en una sola GPU de 80 GB; todas las evaluaciones publicadas por OpenAI se realizaron con esa misma cuantizacion MXFP4, por lo que el rendimiento reportado corresponde al modelo cuantizado.

El entrenamiento sigue el formato de respuesta harmony, un protocolo de plantilla de chat que estructura turnos, canales de razonamiento y llamadas a herramientas; el modelo no funciona correctamente fuera de ese formato. Se desconoce el numero exacto de tokens de entrenamiento, la composicion del dataset y los detalles de RLHF/DPO, ya que la model card redistribuida no los detalla. Entre las innovaciones destacables estan el esfuerzo de razonamiento configurable, la cadena de pensamiento completa expuesta para depuracion y la integracion nativa de herramientas (function calling, navegacion web, ejecucion de Python y salidas estructuradas).

## Capacidades

- Generacion de texto y razonamiento de alta intensidad con cadena de pensamiento completa accesible (no pensada para mostrarse al usuario final).
- Esfuerzo de razonamiento configurable en tres niveles (low, medium, high) para ajustar latencia y calidad.
- Function calling y tool calling nativos bajo el formato harmony.
- Capacidades agenticas: navegacion web, ejecucion de codigo Python y salidas estructuradas (structured outputs).
- Razonamiento multi-paso y descomposicion de tareas complejas.
- Generacion de codigo y matematicas, segun el posicionamiento del modelo para tareas de razonamiento.
- Ajuste fino completo (fine-tuning) permitido por la licencia y el formato de pesos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Razonamiento de alta exigencia en produccion: con el modo high el modelo puede abordar problemas de analisis complejo, planificacion y sintesis documental; cabe en una H100 de 80 GB, lo que simplifica el despliegue en un solo nodo.
- Agentes autonomos con herramientas: el soporte nativo de function calling y salidas estructuradas permite construir agentes que consulten APIs, ejecuten codigo Python y encadenen pasos intermedios con validacion de esquema.
- Asistente de codigo en pipelines de CI/CD: integrado via vLLM con endpoint compatible con OpenAI, puede generar parches, revisar diffs y ejecutar pruebas mediante la herramienta de Python.
- Automatizacion de investigacion y navegacion web: el modelo puede navegar y extraer informacion de paginas para tareas de recopilacion y resumen, usando el modo de razonamiento medio para equilibrar latencia.
- Atencion al cliente tecnica multi-turno: el formato harmony estructura conversaciones con canales de razonamiento separados de la respuesta final, lo que permite auditar el proceso sin exponerlo al usuario.
- Generacion de datos sinteticos y destilacion: la licencia Apache 2.0 y el acceso a la cadena de pensamiento completa facilitan generar trazas de razonamiento para entrenar modelos menores.
- Despliegue local en hardware de gama alta: con MXFP4 y Ollama o LM Studio el modelo puede ejecutarse en estaciones con suficiente memoria, aunque 117B parametros exigen configuraciones de gama muy alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card redistribuida no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas; solo remite al paper arXiv:2508.10925 y al blog de OpenAI para los resultados oficiales.

## Requisitos de hardware

- VRAM estimada: el modelo en MXFP4 ocupa aproximadamente 60-65 GB de pesos, por lo que requiere una GPU de 80 GB para inferencia comoda; el repo completo en safetensors pesa 195,8 GB.
- GPU recomendadas: NVIDIA H100 80 GB y AMD MI300X 80 GB son las referencias oficiales; A100 80 GB es viable con margen ajustado.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB (RTX 4090) en su forma completa; requiere offloading a RAM o cuantizaciones adicionales no documentadas.
- Opciones de despliegue: transformers (pipeline y transformers serve), vLLM (version 0.10.1+gptoss con wheels especificos), Ollama (gpt-oss:120b), LM Studio y las implementaciones de referencia en PyTorch/Triton del repositorio gpt-oss.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fly-oss-120b (gpt-oss-120b) | ~117B | ~5.1B | no disponible | Apache 2.0 | Hugging Face (redistribucion) |
| gpt-oss-20b | ~21B | ~3.6B | no disponible | Apache 2.0 | Hugging Face (openai/gpt-oss-20b) |
| Otros modelos de ~100B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es con gpt-oss-20b, el modelo menor de la misma familia, orientado a baja latencia y uso local o especializado. No se dispone de datos de benchmarks para comparar rendimiento entre ambos.

## Limitaciones y advertencias

- Es una redistribucion no oficial: el autor es valentinenzeakor y no OpenAI; conviene verificar la integridad de los pesos frente al repositorio original openai/gpt-oss-120b.
- El modelo solo funciona correctamente con el formato harmony; usarlo con otras plantillas de chat produce respuestas incorrectas.
- La cadena de pensamiento completa no debe mostrarse al usuario final; esta pensada para depuracion y auditoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas concretas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- Longitud de contexto: no disponible, lo que impide planificar cargas con documentos largos sin medirla empiricamente.
- Requiere hardware de 80 GB para su despliegue previsto; no es apto para GPUs de consumo sin tecnicas adicionales de offloading.
- La licencia Apache 2.0 permite uso comercial sin copyleft, pero el modelo se distribuye sin garantias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/valentinenzeakor/fly-oss-120b
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Modelo menor de la familia: https://huggingface.co/openai/gpt-oss-20b
- Paper (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Pagina del proyecto: https://gpt-oss.com
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Coleccion en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
