# Thamo31/Llama-3.2-3B-4bit-classification-routing-merged

## Resumen

Thamo31/Llama-3.2-3B-4bit-classification-routing-merged es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el usuario Thamo31. El modelo está especializado en una tarea muy concreta: actuar como agente de enrutamiento (routing agent) que analiza una consulta de entrada y devuelve como salida el nombre de un único departamento. Es, por tanto, un clasificador de consultas orientado a sistemas multiagente.

La motivación declarada por el autor es reducir el coste computacional y la latencia en arquitecturas multiagente: en lugar de emplear un LLM grande para razonar sobre qué agente debe atender cada consulta, este modelo de 3.200 millones de parámetros realiza la clasificación directamente. Según la model card, esto mitiga los problemas de coste y complejidad temporal asociados al razonamiento con LLMs de mayor tamaño.

El modelo se construye sobre la variante de 4 bits del Llama 3.2 3B Instruct (unsloth/Llama-3.2-3B-Instruct-bnb-4bit) y se ha entrenado con Unsloth y la librería TRL de Hugging Face, lo que según el autor permite un entrenamiento el doble de rápido. La licencia es Apache 2.0 y el único idioma declarado es el inglés. El modelo tiene un volumen de descargas muy bajo, lo que sugiere que se trata de un experimento personal más que de un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado sobre una variante cuantizada en 4 bits |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128.000 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | Pesos derivados de una base bnb-4bit; el repositorio contiene safetensors. Otras cuantizaciones (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only de Meta, en su variante cuantizada a 4 bits mediante bitsandbytes (bnb-4bit) publicada por Unsloth. Sobre esa base se ha realizado un ajuste fino supervisado con Unsloth y TRL, orientado a una tarea de clasificacion: dada una consulta, generar como salida un unico nombre de departamento.

La model card no proporciona detalles sobre el dataset de entrenamiento (numero de ejemplos, composicion, numero de tokens), ni sobre si se aplicaron tecnicas de RLHF, DPO o preferencias. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para acelerar el entrenamiento. La informacion disponible sobre el proceso de entrenamiento es, por tanto, muy limitada.

## Capacidades

- Clasificacion y enrutamiento de consultas: devuelve el nombre de un unico departamento como salida, lo que lo hace apto como componente de decision en sistemas multiagente.
- Generacion de texto conversacional heredada del modelo base Llama 3.2 3B Instruct.
- Reduccion de coste y latencia en pipelines multiagente al sustituir el razonamiento con LLM por una clasificacion directa.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes multi-paso: no documentado; el modelo esta pensado como primer paso de enrutamiento, no como agente autonomo.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: el modelo recibe el mensaje del usuario y devuelve el departamento correspondiente (por ejemplo, facturacion, soporte tecnico, ventas), permitiendo dirigir la conversacion al agente o cola adecuada sin invocar un LLM mayor.
- Orquestacion de sistemas multiagente: como clasificador de entrada que decide que agente especializado debe procesar cada peticion, reduciendo el numero de llamadas a modelos grandes y el coste por consulta.
- Clasificacion de tickets de soporte: integrado en un pipeline de gestion de incidencias para etiquetar automaticamente tickets por area funcional antes de su asignacion.
- Triaje de correos o formularios: procesamiento por lotes de mensajes entrantes para asignar categoria departamental y priorizar la atencion.
- Enrutamiento en asistentes internos de empresa: derivar consultas de empleados al equipo de RRHH, TI, finanzas o legal segun el contenido.
- Filtrado previo en pipelines RAG: clasificar la consulta antes de decidir que base de conocimiento o indice recuperar, mejorando la precision de la recuperacion.
- Prototipado rapido de clasificadores: al ser un ajuste pequeno (3B) y con licencia Apache 2.0, sirve como base para experimentar con clasificacion de texto por departamentos en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al derivar de una base cuantizada en 4 bits, la inferencia en ese formato requiere aproximadamente 2-3 GB de VRAM; en precision completa (fp16) seria del orden de 6-7 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para la variante de 4 bits; A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 8 GB o mas, especialmente con cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (segun los tags del repositorio), llama.cpp y Ollama si se generan conversiones GGUF (no incluidas en el repositorio), vLLM para servir en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thamo31/Llama-3.2-3B-4bit-classification-routing-merged | 3,2 B | No disponible | Clasificacion/enrutamiento | Apache 2.0 | Hugging Face, 9 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | Generacion general | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| unsloth/Llama-3.2-3B-Instruct-bnb-4bit | 3,2 B | 128.000 tokens | Generacion general, cuantizado 4 bits | Llama 3.2 Community License | Hugging Face, muy usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Generacion general multilingue | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano y categoria similares; no se dispone de datos de rendimiento especificos de este ajuste frente a alternativas especializadas en clasificacion.

## Limitaciones y advertencias

- Modelo experimental con muy baja adopcion (9 descargas, 0 likes) y model card generada automaticamente en gran parte; la documentacion sobre entrenamiento y evaluacion es escasa.
- La model card declara el tipo de modelo como "Embedding", lo que contradice su uso real como generador de texto para clasificacion; conviene verificar el comportamiento real antes de integrarlo.
- Idioma limitado al ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir nombres de departamento no previstos en el conjunto de etiquetas si la consulta queda fuera de distribucion.
- No hay informacion sobre el conjunto de departamentos ni sobre la robustez del clasificador ante entradas ambiguas o adversariales.
- Sesgos conocidos: no documentados; hereda los posibles sesgos del modelo base Llama 3.2 3B Instruct.
- Aunque la licencia declarada es Apache 2.0, el modelo base Llama 3.2 esta sujeto a la Llama 3.2 Community License; conviene revisar las condiciones de uso comercial derivadas del modelo original.
- El contexto maximo real del ajuste no esta confirmado en la model card; no asumir los 128.000 tokens del modelo base sin verificacion.
- No recomendado para produccion sin una evaluacion previa sobre el dominio concreto y sin un mecanismo de fallback ante clasificaciones invalidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thamo31/Llama-3.2-3B-4bit-classification-routing-merged
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
