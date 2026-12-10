# saidthefox/systema-v6-qwen3-0.6b-GGUF

## Resumen

Systema v6 0.6B es un modelo de lenguaje de 596 millones de parametros afinado por saidthefox a partir de Qwen/Qwen3-0.6B, con licencia Apache-2.0. No es un asistente general: es un modelo especializado en jugar a Systema Constructum, una taxonomia publica de todo lo que los humanos han fabricado. El modelo archiva entradas, propone enlaces entre ellas y vota sobre las propuestas de otros jugadores, emitiendo cada accion como una unica linea de JSON.

El ajuste se realizo mediante LoRA de rango 16 sobre 3.740 ejemplos extraidos del registro publico del juego, fusionado posteriormente en el modelo base. La version de formato es v6 (diciembre de 2026) y se entreno con el modo de razonamiento desactivado; la plantilla de chat incluida lo mantiene apagado. El repositorio distribuido contiene pesos GGUF cuantizados, con un fichero de 4 bits de aproximadamente 400 MB.

Su relevancia es acotada pero clara: demuestra que un modelo de menos de 1.000 millones de parametros puede superar ampliamente a su base sin entrenar en una tarea estructurada y verificable (59 % frente a 10 % de balanced accuracy al juzgar), lo que lo convierte en un caso practico de especializacion barata para tareas de clasificacion y generacion de JSON con esquema fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (configuracion recomendada en llama-server con `-c 4096`) |
| Tipos de cuantizacion | GGUF 4 bits (fichero `Q4_K_M` incluido) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 0,4 GB); el modelo base existe en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros. El autor aplico un ajuste LoRA de rango 16 sobre 3.740 ejemplos procedentes del registro publico del juego Systema Constructum y fusiono los adaptadores en el modelo base, generando despues las cuantizaciones GGUF. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla del recuento de ejemplos y su origen (registro publico del juego).

La innovacion tecnica principal no esta en la arquitectura sino en el formato de salida: cada accion del juego (archivar una entrada, proponer un enlace, votar) se emite como una unica linea de JSON, lo que hace la salida parseable y verificable de forma automatica. El entrenamiento se realizo con el modo de razonamiento desactivado y la plantilla de chat incluida lo mantiene apagado, evitando las etiquetas think que Qwen3 genera por defecto. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de JSON estructurado de una sola linea para tres tipos de accion: archivar entradas, proponer enlaces y votar sobre propuestas.
- Clasificacion y juicio binario (avanzar o rechazar) sobre entradas y enlaces del juego.
- Propuesta de relaciones entre entradas de una taxonomia.
- Generacion de entradas con ejemplos, aunque con tendencia documentada a inventarlos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (entrenado con thinking off).
- Capacidades multilingues: solo ingles.
- No es un asistente conversacional general; esta ligado al formato v6 del juego.

## Casos de uso

- Juego automatizado de Systema Constructum: el modelo se conecta al panel de juego mediante llama.cpp y emite las lineas JSON de archivo, enlace y voto que el juego consume directamente.
- Clasificacion taxonomica de elementos: dado un objeto o concepto, el modelo propone su ubicacion dentro de una jerarquia predefinida, util para construir ontologias pequenas con supervision humana.
- Generacion de JSON con esquema fijo en pipelines ligeros: sirve como ejemplo o punto de partida para tareas donde la salida debe ser parseable y el vocabulario de acciones esta cerrado.
- Moderacion o validacion de propuestas: el modelo puede actuar como juez binario sobre entradas ya redactadas, con una balanced accuracy del 59 % frente al criterio del juego.
- Experimentacion educativa sobre fine-tuning: al ser un LoRA de rango 16 sobre un modelo de 0,6 B, es un caso reproducible para estudiar especializacion con pocos recursos.
- Despliegue en entornos con recursos minimos: el fichero Q4_K_M de 400 MB cabe en cualquier maquina con llama.cpp, lo que permite ejecutarlo en CPU o en GPUs de gama baja para pruebas de integracion.
- Prototipado de agentes de taxonomia: util como bloque de bajo coste en un sistema mayor que necesite proponer relaciones entre entradas antes de una revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 426 ejemplos reservados (247 juicios, 97 entradas, 82 enlaces). Las cifras de juicio son balanced accuracy (media entre detectar avances y detectar rechazos; una moneda al aire puntua 50 %).

| Metrica | Modelo | Base sin entrenar |
|---|---|---|
| Juicio frente al tribunal | 59 % | 10 % |
| Juicio frente a auditoria ciega | 53 % | 10 % |
| Juicio donde ambos coinciden | 60 % | 12 % |
| Entradas aceptadas por el sistema | 68 % | 0 % |

Rendimiento del fichero de 4 bits evaluado con llama.cpp sobre los mismos ejemplos: juicio frente al tribunal 60 %; respuestas completas y JSON valido dentro de 420 tokens: 238/247 en juicios, 73/97 en entradas y 71/82 en enlaces. La cuantizacion reduce ligeramente la precision de juicio respecto al modelo en precision completa.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para el fichero Q4_K_M de 400 MB, mas el overhead del runtime; en la practica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso CPUs; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp y llama-server; cualquier aplicacion basada en llama.cpp (Ollama, LM Studio, etc.) puede cargar el GGUF. El autor recomienda `llama-server -m systema-v6-qwen3-0.6b-all-Q4_K_M.gguf --jinja -c 4096`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El limite practico documentado es de 420 tokens por respuesta para que el JSON parsee correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Systema v6 0.6B | 596 M | 4.096 tokens | Juego Systema Constructum (JSON) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 596 M | 32.768 tokens (segun Qwen) | Asistente general | Apache-2.0 | safetensors y GGUF |
| Qwen3-0.6B sin entrenar (referencia del autor) | 596 M | 32.768 tokens | Ninguna (linea base) | Apache-2.0 | safetensors y GGUF |

La comparativa con otros modelos especializados en tareas de taxonomia o generacion de JSON con esquema fijo no esta disponible en la informacion proporcionada. Frente a su base, la diferencia clave es la especializacion: Systema v6 pierde la capacidad de asistente general y el contexto largo de Qwen3-0.6B a cambio de una mejora de casi seis veces en la tarea de juicio.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son ruidosas: una reauditoria ciega solo coincidio con el tribunal del juego en el 59 % de los 247 juicios, en gran parte porque el tribunal aceptaba entradas con ejemplos inventados o incorrectos. El modelo copia ese habito.
- "Aceptado" no significa "verdadero": que una entrada pase el filtro solo indica que esta bien formada; el modelo inventa ejemplos, por lo que hay que revisar lo que archiva antes de aprobarlo.
- Los enlaces no tienen respuesta de "sin relacion": ante dos entradas no relacionadas, el modelo propondra un enlace igualmente.
- Un unico formato: espera las plantillas v6 del juego y no funciona como asistente general.
- Las entradas que superan los 420 tokens se truncan y no parsean; hay que elevar el limite de tokens si la aplicacion lo permite.
- Idioma limitado al ingles.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo esta disenado para un juego concreto y su utilidad fuera de el es marginal.
- Riesgo de alucinacion alto en la generacion de ejemplos dentro de las entradas.
- Sin soporte de tool calling ni de razonamiento multi-paso, lo que limita su integracion en pipelines de agentes complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saidthefox/systema-v6-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Juego Systema Constructum: https://systema.quartermachines.website
- Contacto del autor: systema@quartermachines.website
