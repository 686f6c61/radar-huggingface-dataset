# reaperdoesntknow/DNA-175M

## Resumen

DNA-175M es un modelo de generacion de texto de aproximadamente 175 millones de parametros publicado en Hugging Face por el usuario reaperdoesntknow, vinculado a Convergent Intelligence LLC: Research Division. Segun las etiquetas del repositorio, emplea una arquitectura denominada "liquid-former" y esta orientado a generacion de texto y conversacion. El repositorio, de 0,7 GB, usa la libreria transformers con pesos en PyTorch y declara compatibilidad con endpoints.

La model card es practicamente un esqueleto autogenerado por Hugging Face: la mayoria de los campos (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion) aparecen como "[More Information Needed]". El unico contenido sustantivo es una seccion sobre el marco teorico "Discrepancy Calculus" (DISC) de Convergent Intelligence, que describe conceptos como operador de discrepancia, conjuntos de salto y "ghost imprinting", sin aportar detalles tecnicos verificables sobre el entrenamiento del modelo.

Por tanto, esta ficha se basa en los metadatos del repositorio y en las etiquetas declaradas; cualquier dato no presente en la informacion disponible se indica explicitamente como no disponible. El modelo tiene 1089 descargas y ningun "like" en el momento de la consulta, y su ultima actualizacion figura en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | liquid-former (segun etiqueta del repositorio); detalles no disponibles |
| Parametros totales | ~175M (inferido del nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se listan variantes GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (libreria transformers); safetensors no confirmado |
| Tamano del repositorio | 0,7 GB |
| Pipeline | text-generation |
| Etiquetas adicionales | convergentintel, conversational, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

La unica referencia arquitectonica es la etiqueta "liquid-former", que sugiere una variante de transformer con componentes de tipo "liquid" (posiblemente inspirados en redes neuronales liquidas o en mecanismos de estado continuo), pero la model card no describe la arquitectura, el objetivo de entrenamiento ni la composicion de las capas. No se especifica si es un transformer denso, un modelo hibrido ni si incorpora atencion lineal u otras innovaciones.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni los hiperparametros. La seccion de entrenamiento de la model card esta vacia ("[More Information Needed]"). El unico marco conceptual mencionado es el "Discrepancy Calculus" de Convergent Intelligence, presentado como un enfoque de teoria de la medida para analizar la brecha entre la salida esperada y la observada, pero no se aportan datos concretos de como se aplico al entrenamiento de este modelo.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, por lo que el modelo esta pensado para producir texto autoregresivo.
- Conversacion: la etiqueta "conversational" indica un uso orientado a dialogos, aunque no se detalla el formato de chat ni las plantillas de prompt.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse mediante la infraestructura de inference endpoints de Hugging Face.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de chatbots ligeros: con ~175M de parametros, el modelo puede ejecutarse en hardware modesto para experimentar con dialogos multi-turno, aunque se desconoce su ventana de contexto real y su calidad conversacional.
- Generacion de texto en entornos con recursos limitados: su tamano reducido permite desplegarlo en CPU o GPU de gama baja para tareas de completado de texto o generacion de borradores.
- Experimentacion con arquitecturas "liquid-former": investigadores interesados en variantes no estandar de transformers pueden usar el modelo como referencia para estudiar su comportamiento.
- Pruebas de integracion con transformers y endpoints: util para validar pipelines de despliegue (por ejemplo, inference endpoints) antes de migrar a modelos mayores.
- Filtrado o generacion de texto auxiliar en pipelines: tareas de preprocesamiento o generacion de etiquetas donde no se requiera alta precision.
- Educacion y demos: modelo pequeno para talleres o demostraciones de generacion de texto sin necesidad de infraestructura costosa.

En todos los casos, la ausencia de benchmarks y de documentacion sobre el entrenamiento hace recomendable una evaluacion propia antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~175M de parametros, en fp16 se necesitarian aproximadamente 0,35 GB solo para los pesos; en fp32, unos 0,7 GB. El repositorio ocupa 0,7 GB, coherente con pesos en fp32 o fp16 mas archivos auxiliares.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) deberia ser suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en sistemas integrados.
- Opciones de despliegue: transformers (libreria declarada), endpoints de Hugging Face (etiqueta endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, llama.cpp y Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DNA-175M | ~175M (inferido) | no disponible | no disponible | Hugging Face (transformers) |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 tokens (aprox.) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar de los que se dispone de datos publicos; para DNA-175M no hay informacion verificable sobre contexto, licencia ni rendimiento, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es un esqueleto autogenerado sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce si el modelo esta entrenado en ingles, castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano, agravado por la falta de evaluacion publicada.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos.
- Contexto y formato de chat no disponibles: no se puede garantizar un comportamiento correcto en conversaciones multi-turno largas.
- Marco teorico no verificado: las referencias al "Discrepancy Calculus" no vienen acompanadas de resultados reproducibles en la informacion disponible.
- Madurez del repositorio: 0 "likes" y fecha de actualizacion futura (2026) sugieren un proyecto en fase temprana o experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DNA-175M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento "Discrepancy Calculus: Foundations and Core Theory": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
