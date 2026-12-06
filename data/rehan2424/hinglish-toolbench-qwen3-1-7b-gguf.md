# Rehan2424/hinglish-toolbench-qwen3-1.7b-GGUF

## Resumen

Hinglish ToolBench es un ajuste fino mediante LoRA del modelo Qwen3-1.7B de Alibaba, desarrollado por Rehan2424, especializado en convertir peticiones escritas en hinglish (mezcla de hindi y ingles propia de la India), hindi en devanagari o ingles indio en llamadas validadas a un conjunto fijo de 17 herramientas de aplicacion (pagos, trenes, vuelos, taxis, comida, recordatorios, meteorologia, entre otras). El problema que aborda es concreto: los modelos genericos rinden mal cuando el usuario escribe como escribe en la mensajeria real, con code-mixing, abreviaturas y erratas propias de teclado movil.

El modelo tiene 1.720.574.976 parametros (1,7B) y se distribuye en formato GGUF cuantizado, ademas del adaptador LoRA en PEFT. Su interes practico esta en el despliegue local: corre en CPU de portatil mediante llama.cpp y en el navegador mediante WebAssembly, sin necesidad de GPU ni de conexion. Con licencia Apache-2.0 y un pipeline de evaluacion publicado, es un ejemplo util de ajuste fino pequeno y orientado a una tarea estrecha con validacion estricta de argumentos.

La relevancia actual reside en la combinacion de tres factores: tamano reducido (apto para dispositivos), soporte nativo de tool calling con esquemas JSON y evaluacion honesta contra modelos mucho mayores (compara con Gemma 4 26B), incluyendo un conjunto de prueba con mensajes reales de usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA r=16 sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (1,8 GB) y Q4_K_M (1,1 GB); adaptador LoRA en fp16 (70 MB) |
| Idiomas soportados | hi, en (incluye hinglish y hindi en devanagari) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp), LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se ajusta con LoRA de rango 16, alpha 32, dropout 0,05 y tasa de aprendizaje 2e-4 durante 1,7 epocas en fp16 sobre una GPU Kaggle T4, con un tiempo de entrenamiento de 148 minutos. Posteriormente el adaptador se fusiona en el modelo base y se cuantiza con llama.cpp en Q8_0 y Q4_K_M.

El conjunto de datos de entrenamiento consta de 4.214 filas: 2.245 ejemplos sinteticos generados con una pipeline "label-first" en la que primero se muestrean las etiquetas (accion, herramienta y argumentos) y despues un modelo profesor las convierte en enunciados; 669 copias con erratas de estilo movil; 850 filas de Hinglish-TOP (Apache-2.0) y 450 de xLAM function-calling-60k (CC-BY-4.0). De los ejemplos sinteticos, 1.338 usan estilos mixtos y 907 imitan el estilo de escritura de uno de los dos voluntarios reales. No se menciona RLHF ni DPO. El modelo espera un system prompt con instrucciones, las 17 herramientas, fecha y hora actuales y la ciudad del usuario, y responde con un unico objeto JSON.

## Capacidades

- Generacion de llamadas a funciones (tool calling) en formato JSON validable contra esquemas de herramientas.
- Deteccion de tres tipos de accion: invocar herramienta, formular pregunta de seguimiento o declinar indicando que ninguna herramienta sirve.
- Comprension de hinglish, hindi en devanagari e ingles indio, incluida la mezcla de idiomas dentro de una misma frase.
- Tolerancia a erratas de teclado movil y estilos de escritura informal (el conjunto con erratas alcanza 82,0 de exactitud).
- Extraccion de argumentos con normalizacion semantica: fechas relativas ("kal subah"), clases de viaje ("3AC" a "3A"), horas y ciudades.
- Ejecucion en local: CPU via llama.cpp y navegador via WebAssembly.
- Compatible con endpoints OpenAI (tag endpoints_compatible) y con el modo sin razonamiento (enable_thinking false).
- No dispone de vision, audio ni generacion de codigo general; su alcance es la conversion de intenciones a llamadas de herramienta.

## Casos de uso

- Asistentes de reserva de transporte en la India: el modelo traduce peticiones como "kal subah 7 baje ke baad Delhi se Jaipur ki train dikhao, 3AC chahiye" a una llamada `search_trains` con origen, destino, fecha, clase y hora de salida, cubriendo el hueco que dejan los modelos genericos con entrada code-mixed.
- Atencion al cliente por WhatsApp: al ejecutarse en CPU o en el navegador, permite desplegar un bot de intenciones en dispositivos de bajo coste y sin conexion, con validacion de la respuesta contra los esquemas de herramienta antes de ejecutar cualquier accion.
- Pagos y transferencias por chat: convierte "Priya ko dedh hazaar bhej do" en una llamada de pago con destinatario y cantidad, adecuado para prototipos de banca conversacional en hinglish siempre que se anada confirmacion explicita del usuario.
- Recordatorios y agenda: las peticiones con fecha y hora relativas se normalizan a argumentos estructurados, lo que facilita la integracion con calendarios y sistemas de notificacion.
- Pedidos de comida y taxi: la tarea encaja con el conjunto de 17 herramientas y el modelo propone la llamada con los parametros extraidos, dejando la ejecucion real al backend.
- Evaluacion de pipelines de function calling multilingue: el repositorio y el benchmark publicados permiten usar el modelo como referencia para medir la calidad de extraccion de argumentos en entradas informales.
- Demostracion en navegador: el Space asociado ejecuta el GGUF mediante WebAssembly, util para validar la experiencia de usuario sin infraestructura.

## Benchmarks y rendimiento

La exactitud de tarea solo cuenta como correcta una respuesta si coinciden la accion, todos los nombres de herramienta y todos los argumentos.

| Prueba | n | Este modelo (v3) | v1 | Qwen3-1.7B base | Gemma 4 26B |
|---|---|---|---|---|---|
| Conjunto de prueba del benchmark (sintetico, verificado) | 703 | 78,9 (IC 95%: 75,8-81,9) | 73,7 | 29,0 | 80,4 |
| Mismos mensajes con erratas de movil | 317 | 82,0 | 75,4 | no disponible | no disponible |
| Mensajes de usuarios reales, GGUF 8 bits en CPU | 72 | 52,8 | 40,3 | 18,1 | 48,6 |
| Hinglish-FC (fuera del benchmark, otras herramientas) | 674 | 56,7 | 54,4 | 28,8 | no disponible |

Datos adicionales: las llamadas falsas (invocar una herramienta cuando tocaba preguntar o declinar) son del 3,0%, frente al 13,6% de v1 y el 7,1% de Gemma 4 26B. En la prueba con usuarios reales, la diferencia v3 frente a v1 es significativa (McNemar exacto p = 0,02) y la diferencia frente a Gemma 4 26B no lo es. El modelo de los autores de Hinglish-FC, entrenado para ese formato, alcanza 73,6 en su propio conjunto.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 1,8-2,2 GB; Q4_K_M aproximadamente 1,1-1,5 GB; el adaptador LoRA solo necesita unos 70 MB adicionales sobre el modelo base.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y en CPU de portatil sin GPU.
- GPU recomendadas para produccion: no disponibles en la informacion; por tamano, una T4 o una RTX 4090 son sobredimensionadas para inferencia, y el cuello de botella sera la concurrencia, no la memoria.
- Despliegue: llama.cpp (`llama-server`), Ollama (formato GGUF compatible), vLLM o TGI con los pesos safetensors fusionados; el modelo es compatible con endpoints OpenAI.
- Latencia y throughput: no disponibles en la informacion; el autor documenta ejecucion en CPU y en WebAssembly, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en la tarea (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish ToolBench v3 (este) | 1,7B | no disponible | 78,9 (sintetico) / 52,8 (usuarios reales) | Apache-2.0 | GGUF y LoRA en Hugging Face |
| Qwen3-1.7B base | 1,7B | no disponible | 29,0 (sintetico) / 18,1 (usuarios reales) | Apache-2.0 | Hugging Face |
| Gemma 4 26B | 26B | no disponible | 80,4 (sintetico) / 48,6 (usuarios reales) | no disponible | no disponible |
| Modelo de los autores de Hinglish-FC | no disponible | no disponible | 73,6 en su propio conjunto Hinglish-FC | no disponible | Hugging Face (dataset de referencia) |

La comparacion muestra que un modelo de 1,7B ajustado supera ampliamente a su base y se acerca a un modelo 15 veces mayor en el conjunto sintetico, aunque en mensajes reales la ventaja frente a Gemma 4 26B no es estadisticamente significativa con la muestra disponible.

## Limitaciones y advertencias

- Entrenado sobre 17 herramientas fijas: sigue la lista incluida en el prompt, pero la transferencia a herramientas no vistas es debil (56,7 en Hinglish-FC frente a 73,6 del modelo especifico de ese conjunto).
- Sobre mensajes de usuarios reales acierta aproximadamente la mitad de las veces; los fallos tipicos son ortografias inusuales, autocorreccion y peticiones que omiten un dato sin hacerlo evidente.
- Las herramientas son ficticias: el modelo solo propone llamadas y debe conectarse a servicios reales detras de validacion de esquemas y pasos de confirmacion del usuario.
- Riesgo de alucinacion en argumentos: aunque el benchmark mide errores de argumento, no se documentan tasas de invencion de valores fuera de la validacion estricta.
- El conjunto de prueba sintetico esta pendiente de revision manual completa; los resultados deben interpretarse con esa cautela.
- La prueba con usuarios reales tiene solo 72 mensajes y no se publica por privacidad, lo que limita la reproducibilidad.
- Idiomas limitados a hindi e ingles (con hinglish); no se documenta soporte de castellano ni de otras lenguas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B conserva sus propios terminos, que deben verificarse.
- No se documentan sesgos especificos; al entrenarse con datos de la India, el sesgo geografico y cultural hacia ese contexto es esperable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rehan2424/hinglish-toolbench-qwen3-1.7b-GGUF
- Repositorio con codigo, benchmark, pipeline de datos y resultados: https://github.com/Rehan2424/hinglish-toolbench
- Demo en el navegador: https://huggingface.co/spaces/Rehan2424/hinglish-toolbench
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Hinglish-FC: https://huggingface.co/datasets/MukulVashistha/hinglish-fc-test
