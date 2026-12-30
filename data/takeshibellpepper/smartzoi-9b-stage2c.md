# Takeshibellpepper/SmartZOI-9B-stage2c

## Resumen

SmartZOI-9B-stage2c es un fine-tune de 9.197.093.888 parametros sobre `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, publicado por el usuario Takeshibellpepper en Hugging Face. Su proposito es sustituir el cerebro por defecto de los NPC "Smart Zoi" del videojuego inZOI (un modelo FRAPPE de 0,8B) por un agente mayor que toma decisiones dentro del juego mediante el protocolo de tool calling propio del titulo: `set_intent`, `get_actions` y `choose_option`.

El modelo no es un chat generalista: espera el prompt exacto de inZOI (bloque de esquema de herramientas mas estado actual del mundo) y devuelve un unico objeto JSON con la llamada a herramienta. La version stage2c se entrenó con un conjunto limpio y completo de 9.780 filas con formato identico al prompt real del juego, cubriendo recuperacion de resultados de herramienta, seleccion de listas de ubicaciones y sugerencias de olor/ubicacion.

Su relevancia radica en que demuestra que un modelo de 9B cuantizado a Q4_K_M puede servir trafico de juego en tiempo real (mediana de 413 ms por peticion en una RTX 4080) manteniendo una tasa de llamadas a herramienta validas del 100% en el conjunto de evaluacion, con licencia Apache-2.0 y despliegue sencillo via llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B abliterated); detalles de atencion no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento y configuracion recomendada) |
| Tipos de cuantizacion | GGUF Q4_K_M (recomendada), GGUF BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M de 5,78 GB y BF16 de 18,4 GB); safetensors fusionados en 16 bits si se incluyen en el repo |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una version sin censura de Qwen3.5-9B con 9.197.093.888 parametros. Sobre esa base se aplico un QLoRA con Unsloth: rango 32, alfa 64, dropout 0, modulos objetivo `q/k/v/o/gate/up/down` en las capas de texto, base cuantizada a 4 bits, longitud de secuencia 4.096, batch 4 con acumulacion de gradiente 4, packing activado, 2 epocas, learning rate 2e-4 lineal con 10 pasos de calentamiento y weight decay 0,01. El entrenamiento completo fueron 340 pasos con una perdida final de 0,116 y duro 2 horas y 53 minutos en una RTX 4080.

El dataset consta de 9.780 filas con forma identica al prompt real del juego: 9.063 filas de la etapa 2b, 589 filas con sugerencias de olor y 128 filas de seleccion de ubicacion. Cada fila combina un prompt de usuario (bloque de esquema de herramientas del juego mas estado del mundo) con una respuesta del asistente consistente en un JSON de tool call. El export se realizo fusionando a 16 bits, convirtiendo a GGUF BF16 y cuantizando a Q4_K_M (5,78 GB). No se mencionan RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de llamadas a herramienta en formato JSON estricto para tres herramientas: `set_intent`, `get_actions` y `choose_option`.
- Recuperacion tras resultados vacios: no repite la misma peticion cuando la lista de acciones llega vacia.
- Seleccion de elementos de listas de ubicaciones.
- Manejo de prompts con lineas en blanco finales sin generar bloques de codigo ni etiquetas think.
- Salida determinista con temperatura 0 y respuesta limpia en JSON sin delimitadores Markdown.
- Funcionamiento como agente de decision de un solo paso dentro del bucle de juego de inZOI.
- Soporte de function calling limitado al protocolo de inZOI (no generaliza a otros esquemas sin reentrenamiento).
- Capacidades multilingues: solo ingles.

## Casos de uso

- Sustitucion del cerebro Smart Zoi en inZOI: el modelo recibe el prompt con el estado del mundo y el esquema de herramientas y devuelve el JSON de la accion del NPC, mejorando la calidad de decisiones frente al FRAPPE de 0,8B con latencias por debajo de medio segundo.
- Servidor local de inferencia para el juego: desplegado con `llama-server` en el puerto 8080 y conectado al shim de Smart ZOI, atiende peticiones en serie (n_parallel 1) con una mediana de 413 ms y p90 de 500 ms.
- Generacion de trafico de prueba y evaluacion de protocolos de herramientas: util como generador de llamadas validas para construir mocks y validar el shim del juego antes de distribuir cambios.
- Investigacion de fine-tuning QLoRA: sirve como ejemplo reproducible de entrenamiento con Unsloth (configuracion, hiperparametros y export a GGUF documentados) sobre un modelo de 9B.
- Banco de pruebas de cuantizacion: permite comparar Q4_K_M (5,78 GB) frente a BF16 (18,4 GB) en tareas de generacion de JSON estricto y medir el impacto en la tasa de llamadas validas.
- Integracion en pipelines automatizados de mods: los mods de inZOI que reemplacen la IA de NPC pueden invocar este modelo como endpoint local sin dependencias en la nube.
- Estudio de modelos abliterated en tareas acotadas: permite evaluar el comportamiento de un Qwen3.5 sin censura cuando la tarea esta restringida a un esquema de herramientas cerrado.

## Benchmarks y rendimiento

Evaluacion del autor sobre mocks reservados 2500-2529, temperatura 0 y renderizado del prompt en vivo:

| Test | Resultado |
|---|---|
| Llamada `get_actions` valida | 30/30 |
| Llamada `choose_option` valida | 27/27 (3 sin etiquetas candidatas) |
| Recuperacion tras lista vacia (sin repetir la pregunta) | 27/27 |
| Seleccion de elemento de lista de ubicaciones | 27/27 |
| Prompt en vivo con lineas en blanco finales a JSON limpio | Correcto (sin etiquetas think ni bloques de codigo) |

Rendimiento medido en una RTX 4080 sirviendo trafico con forma de juego (232 peticiones al modelo stock frente a 27 al modelo de 9B):

| Metrica | FRAPPE v29.1 EN stock (0,8B Q8) | SmartZOI 9B stage2c |
|---|---|---|
| Parametros | 0,8B | 9B |
| Decode (tok/s) | ~77 | ~106 |
| Prefill (tok/s) | ~9.231 | ~2.499 |
| Latencia por peticion (mediana) | ~288 ms | ~413 ms |
| Latencia p90 | No disponible | 500 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: entre 6 y 8 GB contando pesos (5,78 GB) y margen para contexto de 4.096 tokens; BF16 requiere aproximadamente 19-20 GB.
- GPU recomendadas: RTX 4080 (medicion oficial a 106 tok/s de decodificacion y 413 ms por peticion); cualquier GPU con 8 GB o mas para Q4_K_M; A100, H100 y similares sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3070, 4070, 4080, 4090, etc.) usando Q4_K_M; en 6 GB puede caber con contexto reducido.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), y en general cualquier backend compatible con GGUF; no se documentan configuraciones para vLLM, TGI u Ollama.
- Latencia y throughput: mediana de 413 ms y p90 de 500 ms por peticion en RTX 4080 con `n_parallel 1`, temperatura 0 y contexto 4.096; 106 tok/s de decodificacion y 2.499 tok/s de prefill.
- Configuracion recomendada por el autor: `--temp 0 -c 4096 -ngl 99` y servidor con `n_parallel 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartZOI-9B-stage2c | 9B | 4.096 | 30/30, 27/27 y 27/27 en evaluacion de tool calls; 413 ms mediana en RTX 4080 | Apache-2.0 | GGUF en Hugging Face |
| FRAPPE v29.1 EN stock (inZOI) | 0,8B | No disponible | 288 ms mediana en RTX 4080; tasa de acierto no documentada | No disponible | Incluido en el juego |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated (base) | 9B | No disponible | Modelo base abliterado; no entrenado para el protocolo de inZOI | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado unicamente con la forma del prompt FRAPPE en ingles y las tres herramientas de Smart Zoi (`set_intent`, `get_actions`, `choose_option`); no generaliza a otros protocolos de herramienta sin reentrenamiento.
- Solo soporta ingles.
- Las etiquetas de salida deben venir de los resultados actuales de las herramientas; si el estado del juego esta mal formado, el modelo solo puede elegir entre lo que recibe.
- El modelo base es una version abliterated (sin censura); hay que aplicar filtros de contenido propios si el caso de uso lo requiere.
- Ventana de contexto limitada a 4.096 tokens, adecuada para el prompt del juego pero insuficiente para tareas documentales largas.
- No es un modelo conversacional generalista: usarlo fuera del protocolo de inZOI produce salidas invalidas o ruido.
- Requiere temperatura 0 y ejecucion en serie (`n_parallel 1`) para garantizar determinismo; sin esas condiciones el formato JSON puede degradarse.
- Sin descargas ni likes registrados en Hugging Face y sin pipeline declarado; el mantenimiento futuro del repositorio no esta garantizado.
- La ausencia de benchmarks estandar impide comparar su calidad general frente a otros modelos de 9B mas alla de la evaluacion de tool calls del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takeshibellpepper/SmartZOI-9B-stage2c
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Perfil del autor del base: https://huggingface.co/huihui-ai
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
