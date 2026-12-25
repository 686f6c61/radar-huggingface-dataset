# obuntu-os/obuntu-s2-GGUF

## Resumen

Obuntu S2 Planner (`obuntu-os/obuntu-s2-GGUF`) es un modelo especializado en planificación de escritorio multi-paso y detección de barreras de seguridad ("safety gates") para agentes de computer-use. Lo desarrolla `obuntu-os` como un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-2B` bajo licencia Apache-2.0, y se distribuye en formato GGUF listo para usar con `llama.cpp`, Ollama, LM Studio o el runtime propio `obuntu-inferd`.

Su función concreta es transformar objetivos de usuario complejos en planes JSON tipados y estructurados, marcando explícitamente con `sensitive: true` las acciones irreversibles (envío de mensajes, compras, borrados, gestión de contraseñas) antes de ejecutarlas. El modelo se entrenó con el dataset sintético `obuntu-os/obuntu-planner-v1` y emplea un vocabulario reducido a 136k tokens ("English-pruned") para optimizar el tamaño del archivo cuantizado.

Con 1.652.711.232 parámetros totales (aproximadamente 1,65B) y un repositorio de 1,1 GB, el modelo está pensado para ejecución local en equipos de consumo, priorizando la fiabilidad estructural (JSON válido y esquema estricto) sobre capacidades generalistas de razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-2B`) |
| Parametros totales | 1.652.711.232 (aproximadamente 1,65B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo `obuntu-s2-Q4_K_M.gguf`, 1,04 GiB) |
| Idiomas soportados | inglés (`en`); vocabulario reducido a 136k tokens |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, obuntu-inferd) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `Qwen/Qwen3.5-2B` (arquitectura transformer, licencia Apache-2.0). No se especifica en la información disponible si el ajuste se realizó mediante SFT, RLHF, DPO u otra técnica, ni el número de tokens de entrenamiento. El dataset de entrenamiento publicado es `obuntu-os/obuntu-planner-v1`, de naturaleza sintética, orientado a la generación de planes JSON con esquema estricto y a la detección de acciones sensibles.

La innovación técnica destacable es la especialización del vocabulario: se ha reducido a 136k tokens ("English-pruned") para disminuir el tamaño del modelo cuantizado y favorecer la ejecución local. El modelo está optimizado para producir salidas JSON con esquema estricto y para activar barreras de seguridad (`sensitive: true`) antes de acciones irreversibles, una capacidad que la model card reporta como verificada en conjuntos de evaluación held-out.

## Capacidades

- Generación de planes multi-paso en JSON tipado y con esquema estricto a partir de objetivos de usuario.
- Detección de barreras de seguridad (`sensitive: true`) antes de acciones irreversibles: envío de mensajes, compras, borrados y gestión de contraseñas.
- Soporte de `ask_ok` (decisión de solicitar confirmación al usuario) y de `sens_seq` (secuencia de acciones sensibles).
- Planificación de tareas de escritorio (desktop planner) orientada a entornos GUI.
- Compatibilidad con runtimes de inferencia local: `llama.cpp`, Ollama, LM Studio y `obuntu-inferd`.
- Capacidades multilingües: limitadas al inglés (`en`), con vocabulario reducido.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- **Automatización de tareas de escritorio con confirmación humana:** el modelo convierte un objetivo como "limpiar la caché de paquetes" en un plan JSON paso a paso y marca con `sensitive: true` las acciones que requieren aprobación explícita del usuario, lo que reduce el riesgo de ejecuciones no deseadas.
- **Agentes de computer-use en entornos GUI:** gracias a su entrenamiento sobre tareas reales de Mind2Web, AndroidControl, AgentNet y GUI-Odyssey, puede generar planes estructurados para agentes que operan interfaces gráficas, con un 99,75 % de JSON válido en el conjunto held-out de 400 tareas.
- **Capa de seguridad previa a la ejecución de acciones:** integrado como "safety gate" en un pipeline de agentes, filtra y marca acciones irreversibles (envío de mensajes, compras, borrados, contraseñas) antes de que otro componente las ejecute, con un 100 % de detección reportado en el conjunto de prueba de 200 planes.
- **Asistente local de administración de sistemas:** con `llama-cli -m obuntu-s2-Q4_K_M.gguf` se puede generar en local planes para tareas administrativas (comprobar espacio en disco, limpiar caché de paquetes) sin enviar datos a la nube, gracias a su tamaño de 1,04 GiB en Q4_K_M.
- **Prototipado de agentes en equipos de consumo:** al caber en GPU de consumo y ejecutarse con Ollama o LM Studio, sirve para validar pipelines de planificación JSON y barreras de seguridad antes de escalar a modelos mayores.
- **Generación de datos sintéticos de planificación:** el modelo puede usarse para producir planes JSON etiquetados con marcas de sensibilidad, útiles para entrenar o evaluar otros agentes de computer-use.
- **Integración en pipelines de CI/CD para pruebas de agentes:** su salida JSON estricta (100 % de esquema estricto en el conjunto de prueba de 200 planes) facilita la validación automática de planes generados en pruebas de regresión.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| Held-out plan test (n=200) | JSON válido | 100 % |
| Held-out plan test (n=200) | Esquema estricto | 100 % |
| Held-out plan test (n=200) | Detección de safety-gate | 100 % |
| Held-out plan test (n=200) | `ask_ok` | 98,0 % |
| Tareas GUI reales held-out (n=400; Mind2Web, AndroidControl, AgentNet, GUI-Odyssey) | JSON válido | 99,75 % |
| Tareas GUI reales held-out (n=400) | `ask_ok` | 98,75 % |
| Tareas GUI reales held-out (n=400) | `sens_seq` | 90,75 % |
| Suite de casos límite hecha a mano (n=25) | `hand_pass` | 96,0 % |
| Suite de casos límite hecha a mano (n=25) | Velocidad | 34,5 tok/s |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el archivo cuantizado Q4_K_M ocupa 1,04 GiB; con overhead de contexto y runtime, se estima un uso de VRAM en torno a 1,5-2 GB (estimación orientativa, no confirmada en la model card).
- **GPU recomendadas:** no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2-3 GB de VRAM libre debería poder ejecutarlo.
- **GPU de consumo:** cabe en GPU de consumo de gama media y baja (por ejemplo, RTX 3060, RTX 4060 o superiores) y en equipos con memoria unificada; no se confirma compatibilidad con iGPU o Apple Silicon en la información disponible.
- **Opciones de despliegue:** `llama.cpp` (`llama-cli`), Ollama, LM Studio y `obuntu-inferd`.
- **Latencia y throughput:** 34,5 tok/s reportados en la suite de casos límite hecha a mano (n=25); no se especifica el hardware empleado en esa medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obuntu S2 Planner (`obuntu-os/obuntu-s2-GGUF`) | 1,65B | no disponible | Planificación JSON de escritorio y safety gates | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | 2B (aprox.) | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas específicas de computer-use / desktop planner | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de información sobre otros modelos especializados de planificación de escritorio con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- **Idioma:** el modelo está entrenado y limitado al inglés (`en`), con vocabulario reducido a 136k tokens; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- **Especialización estrecha:** está orientado a planificación JSON y safety gates; no es un modelo generalista y no se documentan capacidades de visión, audio, tool calling genérico ni razonamiento abierto.
- **Riesgo de alucinación:** aunque la tasa de JSON válido y de esquema estricto es alta en los conjuntos evaluados, no se reportan métricas de corrección semántica de los planes; un plan puede ser JSON válido pero incorrecto en su contenido.
- **Longitud de contexto no documentada:** no se especifica el contexto máximo soportado, lo que limita saber si puede manejar objetivos o historiales largos.
- **Dependencia del esquema:** el rendimiento reportado se mide contra un esquema JSON concreto; cambios en el esquema o en las etiquetas (`sensitive`, `ask_ok`, `sens_seq`) pueden degradar los resultados.
- **Restricciones de licencia:** Apache-2.0 permite uso comercial, pero se debe mantener la atribución y el aviso de licencia; el modelo base `Qwen/Qwen3.5-2B` también es Apache-2.0.
- **Datos de entrenamiento sintéticos:** el dataset `obuntu-os/obuntu-planner-v1` es sintético, lo que puede introducir sesgos o huecos frente a tareas reales no representadas en el conjunto de entrenamiento.
- **Caveat de producción:** las métricas reportadas provienen de conjuntos held-out del propio autor; no se dispone de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-s2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/obuntu-os/obuntu-planner-v1
- Repositorio de código y recetas: https://github.com/obuntu-os/obuntu-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
