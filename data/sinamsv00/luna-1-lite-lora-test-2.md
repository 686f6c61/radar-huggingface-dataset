# sinamsv00/Luna-1-Lite-LoRA-Test-2

## Resumen

Luna 1 Lite Test 2 es un adaptador LoRA de tipo QLoRA (4 bits) entrenado sobre el modelo base Qwen2.5-Coder-3B-Instruct de Alibaba Cloud. Lo desarrolla el autor independiente sinamsv como una prueba temprana de su pipeline de entrenamiento para un modelo agéntico de programación orientado a planificar antes de actuar y a invocar herramientas de forma eficiente. No se trata de un modelo completo, sino de un adaptador de aproximadamente 0,1 GB que requiere cargar los pesos del modelo base para su uso.

El objetivo del ajuste fino no es enseñar a programar al modelo base, sino modificar tres comportamientos concretos: generar un plan breve antes de ejecutar acciones, usar herramientas (lectura y escritura de ficheros, búsqueda, ejecución de comandos y tests) sin pasos innecesarios, y actualizar el conocimiento sobre librerías. Forma parte de una familia prevista de dos modelos, donde el mayor se denominaría Quasar.

Es relevante ahora porque ejemplifica el patrón de adaptación de un modelo de código de 3B parámetros hacia comportamiento agéntico con un presupuesto de entrenamiento mínimo (76 registros de entrenamiento, 4 épocas, una GPU T4 gratuita de Colab). El propio autor advierte que es una demo temprana, no un modelo terminado, y que no debe usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4 bits) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima de entrenamiento); contexto del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (no comercial, solo investigación y evaluación) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B parámetros. El ajuste se realizó con QLoRA en 4 bits, con rango r=16 y alpha=16, durante 4 épocas con tasa de aprendizaje 2e-4, scheduler coseno y tamaño de batch efectivo de 4. La longitud máxima de secuencia fue de 4096 tokens y la función de pérdida se calculó únicamente sobre los turnos del asistente. El entrenamiento se ejecutó con Unsloth y TRL en una GPU T4 gratuita de Google Colab.

El conjunto de datos es sinamsv00/Luna, con 76 registros de entrenamiento y 14 de evaluación, excluyendo ejemplos etiquetados como "wasteful". El formato de conversación es ChatML y el modelo produce turnos agénticos con bloques plan y tools. Una innovación destacable del autor es el uso de etiquetas tools en lugar de la etiqueta especial tool_call: el modelo base no fue capaz de producir el token especial tool_call con un ajuste fino solo de LoRA, por lo que se optó por un formato textual alternativo. Las herramientas vistas en entrenamiento son read_file, write_file, list_dir, grep_search, run_tests y run_command.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Planificación breve antes de actuar mediante bloques plan.
- Invocación de herramientas con salida JSON en bloques tools (lectura y escritura de ficheros, listado de directorios, búsqueda con grep, ejecución de tests y de comandos).
- Comportamiento agéntico de un solo paso: el modelo emite la llamada a herramienta, pero la aplicación debe ejecutarla y devolver el resultado en un turno de usuario envuelto en etiquetas tool_response.
- Conocimiento de código heredado del modelo base Qwen2.5-Coder-3B-Instruct.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de agentes de código en investigación: sirve para validar pipelines de entrenamiento y evaluación de comportamiento agéntico con un coste mínimo, dado que el adaptador se entrena en una T4 y se distribuye en 0,1 GB.
- Asistente de exploración de repositorios: el modelo puede emitir llamadas a list_dir y grep_search para localizar ficheros antes de leerlos, integrándose en un bucle de agente que ejecute las herramientas y devuelva los resultados.
- Generación de llamadas a herramientas en formato JSON: útil como componente de un sistema mayor donde otro modelo o servicio se encargue de la ejecución y validación de las llamadas.
- Automatización de tareas de edición de ficheros en entornos controlados: con write_file el modelo puede proponer cambios, siempre que un humano o un validador revise cada escritura antes de aplicarla.
- Ejecución guiada de tests: el modelo puede invocar run_tests o run_command para reproducir fallos y proponer siguientes pasos, aunque el autor advierte que el comportamiento multi-turno no está evaluado.
- Base para experimentos de ajuste fino: al ser un adaptador pequeño y con licencia de investigación, es adecuado como punto de partida para estudiar técnicas de QLoRA, formatos de tool calling y evaluación de agentes.
- Docencia y demostración: la demo en Hugging Face Spaces permite mostrar el patrón de planificación y uso de herramientas sin infraestructura propia.

## Benchmarks y rendimiento

Los únicos datos publicados comparan el primer turno del asistente sobre 14 registros reservados para evaluación, frente al modelo base.

| Métrica | Base | Test 2 |
|---|---|---|
| El plan coincide con la referencia | 7% | 93% |
| Llama a una herramienta cuando se espera | 12% | 100% |
| La primera herramienta coincide con la referencia | 0% | 75% |
| El JSON de la llamada a herramienta se parsea | 33% | 100% |

El autor advierte que la muestra es muy pequeña (un solo registro mueve la puntuación 7 puntos o más), que el prompt de sistema lista las herramientas pero no el formato de llamada (lo que penaliza al modelo base en métricas dependientes del formato), que las métricas no penalizan llamar a una herramienta cuando no se necesita y que no se trata de un benchmark general de código. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,1 GB; los pesos del modelo base Qwen2.5-Coder-3B-Instruct deben cargarse aparte.
- VRAM estimada para inferencia: en FP16 el modelo base de 3B requiere en torno a 6-7 GB; en cuantización de 4 bits puede caber en 2-3 GB, aunque no se proporcionan cifras oficiales en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en una T4 de 16 GB; para inferencia cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4090, así como en A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, con cuantización adecuada del modelo base.
- Opciones de despliegue: transformers con PEFT (patrón documentado en la model card), Unsloth y TRL para entrenamiento; no se documentan recetas específicas para vLLM, llama.cpp, Ollama ni TGI, aunque el adaptador podría fusionarse con el modelo base para usarse en esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna 1 Lite Test 2 | Adaptador LoRA sobre base de 3B | 4096 (entrenamiento) | Agéntico de código con planificación y tool use | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct | 3B | No disponible en la información proporcionada | Código e instrucciones generales | Qwen Research / Apache 2.0 según variante (no confirmado) | Hugging Face |
| Modelos agénticos de código de mayor tamaño (p. ej. familia Quasar, no publicada) | No disponible | No disponible | Agéntico de código | No disponible | No disponible |

La comparación cuantitativa con alternativas no está disponible: no se han publicado resultados de benchmarks estándar para este adaptador ni métricas comparables con otros modelos agénticos de código en la información proporcionada.

## Limitaciones y advertencias

- Es una demo temprana entrenada con 76 registros; el autor desaconseja explícitamente su uso en producción.
- Llama a herramientas cuando una respuesta directa sería suficiente.
- Adivina rutas de ficheros en lugar de buscarlas primero.
- Afirma hechos incorrectos sobre librerías y APIs con seguridad, con riesgo alto de alucinación.
- Solo se evaluó el primer turno; el comportamiento multi-turno y multi-paso no está probado.
- El modelo solo escribe llamadas a herramientas; la aplicación debe ejecutarlas y validarlas. Revisar cada llamada antes de ejecutarla, especialmente write_file y run_command.
- Idioma limitado al inglés.
- Licencia Qwen Research License: uso exclusivamente no comercial (investigación y evaluación). El dataset y el código son MIT, pero esa licencia no se aplica a los pesos.
- El formato de tool calling usa etiquetas tools en lugar de la etiqueta especial tool_call del modelo base, lo que puede requerir adaptación en frameworks que esperen el formato estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinamsv00/Luna-1-Lite-LoRA-Test-2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset: https://huggingface.co/datasets/sinamsv00/Luna
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/sinamsv00/Luna-1-Lite-Demo
- Repositorio de código: https://github.com/sinamsv/Luna
- Perfil del autor: https://github.com/sinamsv
- Unsloth: https://github.com/unslothai/unsloth
