# trommatic/samantha-hands-gguf

## Resumen
Samantha hands (GGUF) es un modelo de selección de herramientas (tool picker) derivado de Qwen2.5-0.5B-Instruct, desarrollado por trommatic para el proyecto Turing (un asistente local de escritorio). Su única función es interpretar peticiones en lenguaje natural y elegir qué herramienta ejecutar y con qué argumentos, un rol auxiliar que permite orquestar agentes locales sin cargar un modelo grande.

El modelo parte de la base Qwen2.5-0.5B-Instruct (494 millones de parámetros), sobre la que se aplicó un LoRA posteriormente fusionado y cuantizado a Q8_0 en formato GGUF. El resultado es un archivo de 506 MB pensado para inferencia en dispositivos con recursos limitados mediante llama.cpp y llama-cpp-python, con soporte tanto en Windows como en Linux (en macOS el proyecto recomienda una variante de 1,5B en formato MLX).

Es relevante como ejemplo de especialización extrema de un modelo pequeño: en lugar de competir en razonamiento general, se optimiza para una tarea acotada de enrutamiento de herramientas, alcanzando un 82 % de acierto en frases de prueba no vistas según los datos publicados por el autor. Su licencia Apache 2.0 facilita su integración en aplicaciones comerciales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct) con LoRA fusionado y cuantizacion Q8_0 |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (506 MB); el autor menciona ademas una copia de 283 MB en el release portable |
| Idiomas soportados | No disponible (la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Sobre Qwen2.5-0.5B-Instruct se entrenó un adaptador LoRA específico para elegir herramientas a partir de enunciados del usuario. El adaptador se fusionó en los pesos base y el modelo resultante se cuantizó a Q8_0 para su distribución en GGUF. No se han publicado detalles sobre el conjunto de datos de entrenamiento, el número de tokens utilizados ni el procedimiento exacto de optimización (como RLHF o DPO).

Según el autor, el modelo fue evaluado frente al adaptador original sin cuantizar, con coincidencia en 16 de 20 prompts fijos (las discrepancias corresponden a formulaciones ambiguas). Existe también una versión portátil de 283 MB para equipos con menos de 2 GB de memoria, que acierta 563 de 900 peticiones frente a las 591 de este archivo.

## Capacidades
- Selección de herramientas (tool calling): identifica qué herramienta del conjunto de Turing debe ejecutarse y con qué parámetros.
- Comprensión de peticiones en lenguaje natural conversacional, con tono de chat.
- Integración con llama.cpp y llama-cpp-python, orientada a ejecución local en escritorio.
- Capacidad multilingüe: no disponible en la documentación del modelo (aunque Qwen2.5 soporta varios idiomas, no se especifica para esta variante).
- Sin soporte documentado de razonamiento extendido, matemáticas complejas ni generación de código de propósito general.
- No se documenta modo de razonamiento ni etiquetas think en la model card.

## Casos de uso
- Orquestación de agentes locales: como router en un asistente de escritorio (Turing), el modelo traduce peticiones como "abre el correo y busca facturas" en llamadas a herramientas concretas, lo que permite construir agentes ligeros que no requieren un LLM grande en cada paso.
- Automatización de escritorio con bajo consumo: con 506 MB y ejecución en CPU vía llama.cpp, encaja en equipos modestos (incluso con menos de 2 GB de RAM con la cuantización portátil).
- Asistentes de productividad personal: selección de acciones sobre calendario, archivos o correo a partir de instrucciones ambiguas del usuario, con una tasa de acierto del 82 % en frases no vistas.
- Prototipado rápido de sistemas de function calling: como punto de partida para pipelines de asignación de herramientas en entornos privados, sin dependencia de APIs externas.
- Enrutamiento previo en arquitecturas de dos niveles: usar este modelo para decidir si la petición requiere una herramienta y, solo en caso afirmativo, invocar un modelo mayor para la ejecución.
- Evaluación de cuantización y fusión de LoRA: referencia práctica de cómo cuantizar en Q8_0 afecta el rendimiento (16/20 de coincidencia con el adaptador original), útil para decisiones de despliegue.

## Benchmarks y rendimiento
| Prueba | Resultado | Notas |
|---|---|---|
| Selección correcta de herramienta en phrasings no vistos | 395 de 484 (82 %) | Datos medidos por el autor |
| Coincidencia con el adaptador original | 16 de 20 prompts fijos | Los fallos son enunciados ambiguos |
| Versión portátil (283 MB) | 563 de 900 aciertos | Frente a 591 de 900 en este archivo |
| Peticiones selladas (sealed requests) | No ejecutadas | El 94 % citado por Turing corresponde al picker de 1,5B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~0,5 GB para inferencia en CPU; no requiere GPU dedicada en la configuración estándar.
- Ejecutable en CPU vía llama.cpp y llama-cpp-python, también con la versión portátil de 283 MB para sistemas con menos de 2 GB de memoria.
- Compatible con GPU consumer para aceleración opcional (RTX de gama media/alta), aunque no se especifican modelos concretos.
- Despliegues documentados: llama-cpp-python (instaladores oficiales para Windows y Linux); es compatible con el endpoint de Hugging Face (endpoints_compatible).
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en selección de herramientas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trommatic/samantha-hands-gguf | 494 M | No disponible | 82 % en 484 frases no vistas | Apache 2.0 | Hugging Face, GGUF |
| trommatic/samantha-hands-1.5b-mlx | 1,5 B (aprox.) | No disponible | 94 % (según autor) | No disponible | Hugging Face, MLX |
| Qwen2.5-0.5B-Instruct (base) | 494 M | No disponible | No documentado para esta tarea | Apache 2.0 | Hugging Face |
| Versión portátil (283 MB) | No disponible | No disponible | 563/900 (62,6 %) | Apache 2.0 | Release portable de Turing |

La comparación se limita a las variantes del mismo proyecto, ya que no se han publicado referencias de otros modelos especializados en selección de herramientas con este tamaño.

## Limitaciones y advertencias
- El modelo solo selecciona herramientas; el autor indica explícitamente que no razona, no gasta matemáticas complejas ni escribe código como un modelo grande.
- Riesgo de error en enunciados ambiguos: aunque el rendimiento es del 82 %, los fallos se concentran en formulaciones poco claras.
- Seguridad: la aplicación Turing solicita confirmación antes de escribir, enviar o borrar, pero este archivo GGUF por sí solo no incluye esa salvaguarda; si se integra en producción, hay que añadir una capa de validación.
- No se documentan sesgos, idiomas soportados ni comportamiento con contextos largos.
- Las métricas publicadas son del autor y no están verificadas por terceros.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los pesos base de Qwen si se redistribuye.

## Enlaces
- [Hugging Face: trommatic/samantha-hands-gguf](https://huggingface.co/trommatic/samantha-hands-gguf)
- [Repositorio de Turing](https://github.com/nulljosh/turing)
- [Benchmarks de Turing](https://github.com/nulljosh/turing/blob/main/docs/BENCHMARKS.md)
- [Release portable](https://github.com/nulljosh/turing/releases/tag/portable)
- [Modelo base: Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- [Variante 1.5B MLX](https://huggingface.co/trommatic/samantha-hands-1.5b-mlx)
- [Demo en navegador](https://turing.jaybulb.com)
