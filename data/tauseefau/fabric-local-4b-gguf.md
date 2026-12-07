# tauseefau/fabric-local-4b-GGUF

## Resumen

fabric-local-4b es un ajuste fino (LoRA en bf16) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario tauseefau y distribuido en formato GGUF para su uso con Ollama. Está especializado en responder preguntas sobre Microsoft Fabric mediante un bucle de herramientas: busca en la documentación, lee documentos, ejecuta comandos de solo lectura (`fab`, `az`) y responde a partir de lo que ha encontrado. Además genera T-SQL y DAX a partir de un esquema dado.

El modelo resuelve un problema concreto y acotado: dar asistencia local sobre Fabric sin depender de un modelo grande en la nube. Con 4.022 millones de parámetros y una ventana de contexto configurada de 8192 tokens, se entrenó para el formato de tool calling de Qwen y se publica con plantilla de chat y parámetros (temperatura 0) ya incluidos, de modo que Ollama los aplica automáticamente.

Su relevancia actual radica en el enfoque de evaluación: el autor publica métricas de "grounded" (que cada comando, ruta de API o flag de la respuesta aparezca realmente en la salida de las herramientas) sobre conjuntos de tareas reservadas, incluyendo tareas sobre habilidades no vistas en entrenamiento. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507); ajuste fino LoRA en bf16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (num_ctx configurado en los params de Ollama) |
| Tipos de cuantizacion | GGUF; se documenta Q4_K_M (unos 2,5 GB); otras variantes no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 5,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros, y se ajusta mediante LoRA en bf16 con longitud máxima de 8192 tokens, 2 épocas y una única RTX 4090 alquilada durante aproximadamente 2 horas. No se modifica la arquitectura base; el ajuste se centra en el comportamiento de uso de herramientas y en el dominio de Microsoft Fabric.

Los datos de entrenamiento (versión v4) constan de 690 transcripciones de uso de herramientas grabadas por un modelo profesor contra un espacio de trabajo de demostración de Fabric, conservadas solo cuando la respuesta estaba fundamentada en la salida de las herramientas, más 805 filas de ejemplos de T-SQL, DAX, enrutamiento de habilidades y respuesta documental. El conjunto de datos es público. La versión v3 anterior permanece en el historial de commits del repositorio. El entrenamiento no se describe como RLHF ni DPO, sino como ajuste supervisado sobre transcripciones filtradas por fundamentación.

## Capacidades

- Generación de texto y respuesta a preguntas sobre Microsoft Fabric fundamentadas en documentación recuperada.
- Tool calling en el formato de Qwen: búsqueda en documentación, lectura de documentos, grep y ejecución de comandos de solo lectura `fab` y `az`.
- Razonamiento multi-paso dentro de un bucle de agente: decidir herramienta, ejecutarla, leer el resultado y responder.
- Generación de T-SQL y DAX a partir de un esquema proporcionado.
- Enrutamiento de habilidades (skill routing) hacia la documentación adecuada.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local para administradores de Microsoft Fabric: el modelo consulta la documentación y responde con comandos concretos, adecuado porque su entrenamiento prioriza que las rutas y flags citados provengan de la salida de las herramientas.
- Generación de T-SQL sobre un esquema conocido: se le entrega el esquema y produce consultas, útil para equipos que trabajan con almacenes de datos en Fabric sin salir del entorno local.
- Generación de medidas DAX para modelos semánticos: el ajuste incluye 805 filas de ejemplos de DAX y T-SQL, lo que lo hace apropiado para tareas repetitivas de modelado.
- Automatización de consultas operativas con `fab` y `az`: integrado en un bucle de agente, puede proponer comandos de solo lectura para inspeccionar recursos, con verificación humana antes de ejecutar.
- Atención a desarrolladores en local: al caber en una GPU de 4 GB con offload parcial a CPU y ser más rápido con 6 GB o más, sirve para entornos de desarrollo sin acceso a APIs externas.
- Enrutamiento de preguntas a la documentación correcta: su capacidad de skill routing permite usarlo como primera etapa de un pipeline RAG sobre documentación de Fabric.
- Evaluación de fundamentación en agentes: el modelo y sus conjuntos de prueba publicados sirven como referencia para medir si un agente cita solo lo que devolvieron las herramientas.

## Benchmarks y rendimiento

Datos publicados por el autor (v4), bucle de herramientas sobre la documentación de habilidades de Fabric, Q4_K_M en Ollama, temperatura 0. "Grounded" significa que cada comando, ruta de API y flag de la respuesta aparece en lo que devolvieron las herramientas.

| Conjunto de prueba | Modelo | Respondidas | Usó herramienta | Grounded |
|---|---|---|---|---|
| 30 tareas reservadas (set v3) | v4 | 100% | 100% | 100% |
| 30 tareas reservadas (set v3) | v3 | 77% | 97% | 77% |
| 30 tareas reservadas (set v3) | profesor (DeepSeek v4.1 flash) | 100% | 100% | 87% |
| 89 tareas reservadas nuevas | v4 | 100% | 100% | 96% |
| 89 tareas reservadas nuevas | v3 | 90% | 100% | 83% |
| 89 tareas reservadas nuevas | profesor | no disponible | no disponible | 84% |

De las 119 tareas de prueba, 76 corresponden a habilidades no vistas en entrenamiento (v4 fundamentó 72 de 76; v3, 59 de 76). Solo 26 respuestas de v4 contenían comandos o rutas de API, y 22 de ellas estaban completamente fundamentadas. Tiempo mediano por tarea en una RTX 4090: 16-24 s.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa unos 2,5 GB; funciona en una GPU de 4 GB con offload parcial a CPU y es notablemente más rápido con 6 GB o más.
- GPU recomendadas: RTX 4090 para el rendimiento medido (16-24 s por tarea); cualquier GPU consumer con 6 GB o más para uso fluido; A100/H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, desde 4 GB con offload parcial.
- Despliegue: Ollama es la vía documentada (`ollama pull hf.co/tauseefau/fabric-local-4b-GGUF:Q4_K_M`); el repo incluye plantilla de chat y params (temperatura 0, num_ctx 8192). Otros runners compatibles con GGUF (llama.cpp, etc.) no se documentan explícitamente.
- Latencia y throughput: mediana de 16-24 s por tarea en RTX 4090 dentro del bucle de agente; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fabric-local-4b | 4,02B | 8192 | Fabric, tool calling, T-SQL/DAX | Apache 2.0 | GGUF en HF, Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en la información | Generalista, instruct | Apache 2.0 | HF |
| DeepSeek v4.1 flash (profesor) | no disponible | no disponible | Generalista usado como profesor | no disponible | no disponible |

La comparación directa con el modelo base en tareas de Fabric no se ha publicado; el autor solo compara con su versión anterior (v3) y con el modelo profesor. En el conjunto de 30 tareas, v4 supera al profesor en fundamentación (100% frente a 87%) y en el de 89 tareas nuevas queda por encima (96% frente a 84%).

## Limitaciones y advertencias

- Es un modelo de 4B: puede inventar comandos o nombres de columnas; conviene verificar cualquier instrucción que proponga ejecutar.
- Rinde mejor dentro de un bucle de herramientas que le proporcione la documentación; sin herramientas recurre a lo memorizado.
- No es un producto oficial de Microsoft.
- Idioma limitado al inglés según la model card.
- Ventana de contexto de 8192 tokens, insuficiente para documentos muy extensos sin troceado.
- Los benchmarks son internos del autor, con conjuntos pequeños (30 y 89 tareas) y un único evaluador; no son comparables con evaluaciones estándar tipo MMLU o HumanEval, que no se han publicado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre comandos ejecutados en entornos reales recae en el operador.
- Riesgo de alucinación en rutas de API y flags cuando la herramienta no devuelve información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tauseefau/fabric-local-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código: https://github.com/tauseefau/fabric-local
- Conjunto de datos: https://huggingface.co/datasets/tauseefau/fabric-agent-data
- Apoyo al proyecto: https://buymeacoffee.com/fabriclocal
