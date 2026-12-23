# zachsents/jot-0.8b

## Resumen

jot-0.8b es un modelo de lenguaje de 0,8 mil millones de parametros (752.393.024 pesos en los metadatos del Hub) desarrollado por zachsents, obtenido mediante fine-tuning completo de Qwen/Qwen3.5-0.8B. Su tarea es muy concreta: generar codigo fuente en Jot, un lenguaje declarativo y conciso de interfaz de usuario que un agente escribe en lugar de HTML o JSX y que compila a un widget funcional en el navegador. El modelo recibe una peticion breve en lenguaje natural (por ejemplo, "mi lista de tareas de esta semana, permiteme marcarlas y ver que esta atrasado") y, opcionalmente, datos de colecciones en formato JSON, y devuelve unicamente el codigo Jot correspondiente.

Es relevante porque demuestra que un modelo de menos de mil millones de parametros, ajustado sobre un dataset muy especifico y de alta calidad (19.804 widgets generados por Claude Opus 5.5 y Sonnet 5.5, todos validados por el checker de Jot y con puntuacion 4 o 5 sobre 5 de un juez), puede compilar el 96,0 % de las peticiones y superar al propio Claude Sonnet 5.5 en tasa de compilacion (91,3 %) y en puntuacion media de juez (2,88 frente a 3,05 en el caso de Sonnet, que es ligeramente superior). Su tamano le permite ejecutarse en una pestana del navegador y generar un widget completo en unos 5 segundos en un Mac mini M4, o en 1,0 segundo en una A100 con vLLM.

Esta es la version v4 del modelo; la v3 (8.897 widgets de entrenamiento) esta disponible en la rama `v3` del repositorio. El autor recomienda usar jot-2b cuando la calidad prime sobre la velocidad o el tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B, fine-tuning completo; familia Qwen3.5) |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 4096` y las respuestas se truncan a 2.048 tokens |
| Tipos de cuantizacion | Q8_0 (unico formato publicado); el entrenamiento se hizo en bf16 pero no se conservaron los pesos |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`jot-0.8b-q8_0.gguf`, 0,8 GB) y ficheros de configuracion, tokenizer y chat template de Hugging Face; no hay safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se somete a un fine-tuning completo sobre 19.804 widgets (el mismo dataset que emplea jot-2b), todos ellos generados por Claude Opus 5.5 y Sonnet 5.5, verificados por el checker de Jot, renderizados correctamente en navegador y puntuados con 4 o 5 sobre 5 por un juez. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica principal no reside en la arquitectura, sino en el objetivo: el modelo aprende a emitir Jot, un lenguaje de UI terso que compila a widgets vivos, en lugar de HTML o JSX. El prompt debe respetar exactamente el formato de entrenamiento: marcadores de chat de Qwen, una linea de sistema fija ("You write Jot UI for the request."), el brief como turno de usuario y, si hay datos, un bloque por coleccion con `@nombre (N filas)` seguido de las tres primeras filas en JSON, una por linea. La decodificacion recomendada es greedy (temperatura 0) con parada en `<|im_end|>`, y la respuesta es codigo Jot plano sin bloque de codigo ni etiquetas think. Existe una gramatica (`jot.gbnf`) para decodificacion restringida, aunque el autor indica que aporta poco dado el 96 % de compilacion ya alcanzado.

## Capacidades

- Generacion de codigo de interfaz de usuario en el lenguaje Jot a partir de peticiones breves en lenguaje natural.
- Binding de datos: incorpora colecciones JSON en el prompt y genera widgets que las muestran y permiten operar sobre ellas (marcar tareas, ver vencimientos, etc.).
- Generacion de codigo en sentido estricto: la salida es codigo fuente compilable por el compilador de Jot.
- Soporte conversacional de un solo turno con formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`).
- Compatibilidad con llama.cpp (builds que conozcan Qwen3.5, b13494 o superior) y con el pipeline `text-generation` de transformers a nivel de metadatos.
- Capacidad de ejecutarse en el navegador (demo en jotui.sents.dev/model).
- No dispone de modo de razonamiento (no hay bloque de pensamiento en entrenamiento), ni de vision, audio, tool calling ni capacidades de agente multi-paso documentadas.
- Multilingue: solo ingles.

## Casos de uso

- Generacion de widgets de lista de tareas: el modelo recibe un brief como "mi lista de tareas de esta semana, permiteme marcarlas y ver que esta atrasado" junto con la coleccion `@tasks (12 rows)` y sus tres primeras filas en JSON; devuelve el Jot que compila a un widget interactivo. Es adecuado porque el entrenamiento cubre exactamente este patron de brief mas datos.
- Prototipado rapido de interfaces en el navegador: al ejecutarse en una pestana (demo jotui.sents.dev/model), permite iterar sobre una UI sin backend ni servidor de inferencia, gracias a que el GGUF Q8_0 ocupa 0,8 GB.
- Integracion en un agente MCP: el servidor MCP de Jot (github.com/zachsents/jot) puede invocar a jot-0.8b como generador de UI para responder a peticiones de usuario en tiempo real; con 100 tokens/s en un Mac mini M4 el widget completo tarda unos 5,1 segundos.
- Generacion de UI de baja latencia en produccion: sobre una A100 con vLLM, el primer token llega en 30 ms, la primera linea dibujada en 74 ms y el widget completo en 1,0 segundo a 485 tokens/s, aproximadamente 9 veces mas rapido que la API de Claude Sonnet 5.5 (9,0 s por widget).
- Generacion de dashboards y vistas de datos: el modelo acepta varias colecciones (un bloque `@nombre (N rows)` por coleccion) y genera widgets que las muestran; es util para vistas de tablas, listas y tarjetas con datos estructurados.
- Evaluacion y comparacion de generadores de UI: al ser un modelo pequeno, reproducible y con licencia Apache 2.0, sirve como linea base para medir calidad de generacion de UI frente a modelos mayores o APIs comerciales.
- Educacion y demostraciones de compilacion de lenguajes declarativos: el par modelo mas compilador Jot ilustra como un LLM puede emitir un DSL de dominio especifico en lugar de HTML/JSX.

## Benchmarks y rendimiento

Evaluacion sobre 300 peticiones de test reservadas (117 con datos para vincular; 72 pequenas, 160 medianas y 68 grandes). Cada respuesta pasa por el checker de Jot, se dibuja en el harness de Jot y recibe una puntuacion de 1 a 5 de un juez (Claude Sonnet 5.5); despues Claude Opus 5.5 compara cara a cara los widgets de dos modelos en orden aleatorio.

| Metrica | jot-2b | jot-0.8b | Claude Sonnet 5.5 | jot-0.8b v3 |
|---|---|---|---|---|
| Compila | 97,0 % | 96,0 % | 91,3 % | 98,0 % |
| Pasa el checker de Jot | 93,0 % | 91,3 % | 77,7 % | 87,7 % |
| Puntuacion media del juez (sobre 5) | 3,11 | 2,88 | 3,05 | 2,66 |
| Juez da 4 o 5 | 31,7 % | 25,0 % | 30,0 % | 18,7 % |
| Cara a cara vs Sonnet: victorias o empates | 47,3 % | 36,0 % | — | 30,3 % |

Velocidad, una peticion cada vez, medianas sobre 30 peticiones de test:

| Modelo | Entorno | Primer token | Primera linea dibujada | Widget completo | Tokens/s |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | API de Anthropic | 841 ms | ~1,3 s | 9,0 s | 147 |
| jot-2b | A100, vLLM | 34 ms | 111 ms | 1,7 s | 281 |
| jot-2b | Mac mini M4, llama.cpp Q8_0 | 211 ms | 660 ms | 10,2 s | 46 |
| jot-0.8b | A100, vLLM | 30 ms | 74 ms | 1,0 s | 485 |
| jot-0.8b | Mac mini M4, llama.cpp Q8_0 | 92 ms | 313 ms | 5,1 s | 100 |

Datos adicionales: 18 de las 300 respuestas alcanzaron el limite de 2.048 tokens, lo que explica en gran parte la menor tasa de compilacion de la v4 frente a la v3; la mediana de longitud de respuesta de la v4 es de 499 tokens frente a 380 de la v3. En la comparacion cara a cara, Sonnet es preferido el 64 % de las veces frente a jot-0.8b (96 victorias, 12 empates y 192 derrotas para jot-0.8b; para jot-2b, Sonnet es preferido el 53 %). El modelo obtuvo 1 o 2 sobre 5 en 106 de los 300 widgets (Sonnet: 95).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB con cuantizacion Q8_0 (tamano del fichero GGUF); no se publican pesos en bf16, por lo que no hay una cifra oficial para precision completa.
- GPU recomendadas: A100 con vLLM (30 ms hasta el primer token, 485 tokens/s); funciona tambien en Apple Silicon (Mac mini M4 con llama.cpp Q8_0: 92 ms hasta el primer token, 100 tokens/s).
- Cabe en GPU de consumo: si, por el tamano del GGUF Q8_0 (0,8 GB), aunque la model card no documenta pruebas en tarjetas concretas como RTX 4090.
- Opciones de despliegue: llama.cpp (build b13494 o superior, que conozca Qwen3.5) mediante `llama-server -hf zachsents/jot-0.8b:Q8_0 -c 4096 --port 8090`, usando el endpoint `/completion` con `"temperature": 0` y `"stop": ["<|im_end|>"]`; vLLM (usado en la evaluacion sobre A100); navegador (demo jotui.sents.dev/model). No hay safetensors, por lo que no hay carpeta para transformers ni vLLM desde el repositorio.
- Latencia y throughput: ver tabla de benchmarks. En A100 con vLLM, 1,0 s por widget completo; en Mac mini M4, 5,1 s por widget completo.
- Advertencia de despliegue: usar el prompt en bruto en lugar de `/v1/chat/completions`, porque la plantilla de chat de Qwen3.5 puede anadir un bloque de pensamiento que el modelo nunca vio en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compila (test 300) | Puntuacion media juez | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jot-0.8b | 0,8B | no disponible | 96,0 % | 2,88 | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| jot-2b | no disponible | no disponible | 97,0 % | 3,11 | no disponible en la informacion proporcionada | repositorio Hugging Face (con safetensors) |
| Claude Sonnet 5.5 | no disponible (API) | no disponible | 91,3 % | 3,05 | propietaria | API de Anthropic |
| jot-0.8b v3 | 0,8B | no disponible | 98,0 % | 2,66 | Apache 2.0 | rama `v3` del repositorio |

El autor recomienda jot-2b si la calidad prima sobre la velocidad o el tamano; jot-0.8b se justifica cuando importan la velocidad (5,1 s frente a 10,2 s por widget en Mac mini M4) o la capacidad de ejecutarse en el navegador.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion y errores de diseño: en la comparacion cara a cara, el widget de Sonnet es preferido el 64 % de las veces; los problemas mas frecuentes senalados por el juez son dejar secciones vacias o ausentes y vincular mal los datos o ignorarlos.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada, aunque el ejemplo de despliegue usa 4.096 tokens y las respuestas se cortan a 2.048 tokens (18 de 300 respuestas alcanzaron ese limite en la v4, lo que reduce la tasa de compilacion).
- Restricciones de licencia: Apache 2.0, por lo que el uso comercial esta permitido; no se indican restricciones adicionales.
- Caveats para produccion: no existen pesos en safetensors (solo GGUF Q8_0), por lo que no se puede cargar directamente con transformers ni con vLLM desde el repositorio; el prompt debe construirse a mano respetando el formato exacto de entrenamiento; hay que evitar `/v1/chat/completions` por el riesgo de que la plantilla de Qwen3.5 anada un bloque de pensamiento; la decodificacion debe ser greedy con parada en `<|im_end|>`; la salida es Jot plano, sin bloque de codigo; el modelo no soporta tool calling, agentes multi-paso, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachsents/jot-0.8b
- Rama v3: https://huggingface.co/zachsents/jot-0.8b/tree/v3
- Modelo jot-2b: https://huggingface.co/zachsents/jot-2b
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de Jot (compilador, renderer, servidor MCP, gramatica `jot.gbnf`): https://github.com/zachsents/jot
- Sitio y documentacion: https://jotui.sents.dev
- Pagina sobre los modelos: https://jotui.sents.dev/model
- Demo en vivo: https://jotui.sents.dev/model
