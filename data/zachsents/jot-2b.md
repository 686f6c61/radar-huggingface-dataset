# zachsents/jot-2b

## Resumen

jot-2b es un modelo de 2.000 millones de parametros desarrollado por zachsents, obtenido mediante un ajuste fino completo (fine-tuning) de Qwen/Qwen3.5-2B. Su proposito es especializado: a partir de una breve peticion de interfaz de usuario (UI), genera codigo en Jot, un lenguaje conciso de UI que un agente escribe en lugar de HTML o JSX y que compila a un widget funcional.

El modelo se entreno con 19.804 widgets generados por Claude (Opus 5.5 y Sonnet 5.5) que superaron el validador de Jot, se renderizaron correctamente en navegador y obtuvieron puntuaciones de 4 o 5 sobre 5 por parte de un juez. La version actual es la v4; existe una version anterior (v3) en la rama `v3` del repositorio.

Su relevancia radica en que demuestra que un modelo pequeno (2B) ajustado de forma muy especifica puede superar a un modelo frontera mucho mayor (Claude Sonnet 5.5) en una tarea concreta y de formato estricto, con una latencia mucho menor en GPU (1,7 s frente a 9,0 s por widget completo en A100 con vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona un limite de 2.048 tokens en la generacion de respuestas) |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF); no se documentan otras |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 3,8 GB) y GGUF (Q8_0, 2,0 GB) |

## Arquitectura y entrenamiento

jot-2b parte de Qwen/Qwen3.5-2B, un transformer de 1,88 B parametros con arquitectura `qwen3_5_text` integrada en la libreria transformers. Sobre esa base se realizo un ajuste fino completo (no LoRA ni adaptadores) con 19.804 widgets generados por Claude: las cinco primeras oleadas con Opus 5.5 y seis oleadas posteriores con Sonnet 5.5, orientadas a cubrir los puntos debiles detectados en la version anterior. Todos los widgets de entrenamiento pasaron el checker de Jot, se renderizaron limpiamente en navegador y recibieron una puntuacion de 4 o 5 sobre 5 de un juez.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de dominio: el modelo aprende a emitir un lenguaje de UI muy compacto (Jot) con una gramatica estricta, sin bloques de razonamiento (no hay etiquetas think). La model card indica que la gramatica de Jot (`jot.gbnf`) puede usarse para restringir la decodificacion, aunque el modelo ya compila correctamente en la mayoria de los casos sin ella. El prompt debe seguir el formato de chat de Qwen con una linea de sistema fija y, opcionalmente, bloques de datos con nombre, numero de filas y las tres primeras filas en JSON.

## Capacidades

- Generacion de codigo en Jot, un lenguaje conciso de UI que compila a widgets funcionales.
- Generacion de interfaces a partir de peticiones breves en lenguaje natural en ingles.
- Enlace de datos: acepta bloques `@nombre (N filas)` seguidos de las tres primeras filas en JSON para que el modelo conozca la forma de los datos y los vincule en el widget.
- Generacion de texto conversacional de un solo turno (pipeline `text-generation`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de decodificacion restringida por gramatica mediante `jot.gbnf` en llama.cpp.
- No dispone de modo de razonamiento explicito (no hay etiquetas think), vision, audio ni tool calling documentados.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de widgets de interfaz bajo demanda: un agente recibe una peticion como "mi lista de tareas de esta semana, permiteme marcarlas y ver las vencidas" y el modelo devuelve directamente el codigo Jot que compila a un widget interactivo, sin pasar por HTML o JSX.
- Prototipado rapido de UI en aplicaciones de agentes: integrado en el servidor MCP de Jot, el modelo permite que un agente construya pantallas funcionales en una sola llamada, con latencia de 1,7 s por widget en A100 con vLLM.
- Paneles de datos dinamicos: gracias al enlace de datos por bloques JSON, el modelo puede generar tablas, listas o tarjetas que muestran colecciones reales (tareas, facturas, registros) con su forma conocida en tiempo de generacion.
- Despliegue en local o en portatil: la version GGUF Q8_0 (2,0 GB) corre en llama.cpp sobre un M4 Mac mini con 46 tokens/s y 10,2 s por widget completo, lo que permite usarlo en herramientas de escritorio sin conexion a API.
- Generacion de UI en pipelines de CI/CD o pruebas: al compilar el 97,0% de las veces y pasar el checker el 93,0%, puede usarse para generar fixtures de interfaz o validar el propio compilador de Jot con casos sinteticos.
- Comparacion y evaluacion de calidad de UI: el modelo sirve como referencia local para medir la calidad de generadores de UI frente a APIs comerciales, con un coste marginal practicamente nulo.
- Educacion y demostraciones de lenguajes de dominio especifico: muestra como un modelo de 2B ajustado con datos filtrados por un checker puede especializarse en un lenguaje formal compacto.

## Benchmarks y rendimiento

Evaluacion sobre 300 peticiones de test retenidas (117 con datos para vincular; 72 pequenas, 160 medianas, 68 grandes). La comparacion con Claude Sonnet 5.5 usa el prompt de sistema de Jot y una peticion por llamada. Cada respuesta pasa por el checker de Jot, se dibuja en el harness y recibe una puntuacion de 1 a 5 de un juez (Claude Sonnet 5.5). Ademas, Claude Opus 5.5 compara ambos widgets en orden aleatorio.

| Metrica | jot-2b | jot-0.8b | Claude Sonnet 5.5 | jot-2b v3 |
|---|---|---|---|---|
| Compila | 97,0% | 96,0% | 91,3% | 98,0% |
| Pasa el checker de Jot | 93,0% | 91,3% | 77,7% | 89,3% |
| Puntuacion media del juez (sobre 5) | 3,11 | 2,88 | 3,05 | 2,99 |
| Juez da 4 o 5 | 31,7% | 25,0% | 30,0% | 28,7% |
| Cara a cara vs Sonnet: victorias o empates | 47,3% | 36,0% | - | 37,3% |
| Puntuacion del juez, 117 peticiones con datos | 2,93 | 2,75 | 2,80 | 2,69 |
| Cara a cara, 117 peticiones con datos | 56,4% | no disponible | - | 38,5% |

Rendimiento por peticion (medianas sobre 30 peticiones de test, una peticion cada vez):

| Modelo | Entorno | Primer token | Primera linea dibujada | Widget completo | Tokens/s |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | API de Anthropic | 841 ms | ~1,3 s | 9,0 s | 147 |
| jot-2b | A100, vLLM | 34 ms | 111 ms | 1,7 s | 281 |
| jot-2b | M4 Mac mini, llama.cpp Q8_0 | 211 ms | 660 ms | 10,2 s | 46 |
| jot-0.8b | A100, vLLM | 30 ms | 74 ms | 1,0 s | 485 |
| jot-0.8b | M4 Mac mini, llama.cpp Q8_0 | 92 ms | 313 ms | 5,1 s | 100 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bf16 (pesos de 3,8 GB mas overhead) y alrededor de 2,2-2,5 GB en GGUF Q8_0 (2,0 GB de pesos).
- GPU recomendadas: A100 con vLLM para maxima velocidad (281 tokens/s, 1,7 s por widget); cualquier GPU con 4-6 GB de VRAM puede ejecutar la version bf16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) usando la version Q8_0 o cuantizaciones menores.
- Opciones de despliegue: vLLM (formato safetensors bf16), llama.cpp (GGUF Q8_0), transformers; no se documenta soporte explicito para Ollama ni TGI, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput estimados: en A100 con vLLM, 34 ms hasta el primer token y 281 tokens/s; en M4 Mac mini con llama.cpp Q8_0, 211 ms hasta el primer token y 46 tokens/s. La decodificacion debe ser greedy (temperatura 0) con parada en `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compila | Pasa checker | Puntuacion juez | Licencia |
|---|---|---|---|---|---|---|
| jot-2b | 1,88 B | no disponible | 97,0% | 93,0% | 3,11 | Apache 2.0 |
| jot-0.8b | no disponible (~0,8 B) | no disponible | 96,0% | 91,3% | 2,88 | no disponible |
| Claude Sonnet 5.5 (con prompt de Jot) | no disponible (API) | no disponible | 91,3% | 77,7% | 3,05 | propietaria |
| jot-2b v3 | 1,88 B | no disponible | 98,0% | 89,3% | 2,99 | Apache 2.0 |

jot-2b supera a Claude Sonnet 5.5 en tasa de compilacion, tasa de paso del checker y puntuacion media del juez, y empata o gana en el 47,3% de las comparaciones cara a cara. Frente a su hermano menor jot-0.8b, mejora en todas las metricas de calidad a cambio de menor velocidad (281 frente a 485 tokens/s en A100). Frente a la version anterior v3, mejora en todas las metricas salvo en la tasa de compilacion (97,0% frente a 98,0%).

## Limitaciones y advertencias

- En comparacion cara a cara, Sonnet sigue siendo preferido el 53% de las veces (134 victorias, 8 empates y 158 derrotas para jot-2b). En peticiones sin datos, jot-2b solo gana o empata el 41,5%.
- El ajuste fino pasa el checker mas a menudo porque solo vio widgets limpios, pero pierde en diseno.
- Obtuvo puntuacion de 1 o 2 en 86 de los 300 widgets (Sonnet: 95). Las quejas mas frecuentes del juez son secciones vacias o ausentes (30 casos) y datos vinculados de forma incorrecta o ignorados (23 casos).
- Sus respuestas son mas largas que las de v3 y 9 de 300 alcanzaron el limite de 2.048 tokens, lo que explica en parte la menor tasa de compilacion.
- El prompt debe coincidir exactamente con el formato de entrenamiento (marcadores de chat de Qwen, linea de sistema fija y peticion como turno de usuario); un formato distinto degrada la salida.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No dispone de modo de razonamiento, vision, audio ni tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta especializado exclusivamente en la generacion de codigo Jot y no es util como modelo generalista.
- La decodificacion debe ser greedy (temperatura 0) con parada en `<|im_end|>`; no se recomienda muestreo aleatorio.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos mas alla de los errores de generacion de UI descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachsents/jot-2b
- Rama v3: https://huggingface.co/zachsents/jot-2b/tree/v3
- Modelo hermano jot-0.8b: https://huggingface.co/zachsents/jot-0.8b
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio y documentacion de Jot: https://jotui.sents.dev
- Pagina del modelo en el sitio de Jot: https://jotui.sents.dev/model
- Repositorio de Jot (compilador, renderer, servidor MCP, gramatica `jot.gbnf`): https://github.com/zachsents/jot
