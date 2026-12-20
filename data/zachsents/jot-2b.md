# zachsents/jot-2b

## Resumen

jot-2b es un modelo de lenguaje de 2B parámetros desarrollado por zachsents, obtenido mediante un ajuste fino completo (full fine-tune) de Qwen/Qwen3.5-2B. Su propósito es muy específico: generar código en Jot, un lenguaje declarativo y conciso para interfaces de usuario que compila a widgets interactivos, en lugar de escribir HTML o JSX. El modelo recibe una petición breve de UI (y opcionalmente datos de ejemplo) y devuelve únicamente el código Jot correspondiente.

El ajuste se realizó sobre 8.897 widgets generados por Claude Opus 5.5, todos ellos validados por el checker de Jot, renderizados correctamente en navegador y puntuados con 4 o 5 sobre 5 por un juez. El modelo está disponible en formato safetensors (bf16) para transformers y vLLM, y en GGUF Q8_0 para llama.cpp, con licencia Apache 2.0.

Su relevancia radica en que demuestra que un modelo pequeño (1.881.825.088 parámetros según metadatos del Hub) puede especializarse en un lenguaje de dominio muy concreto y superar en tasa de compilación a modelos frontera como Claude Sonnet 5.5 en esa tarea, aunque pierda en calidad de diseño y manejo de datos en comparaciones cara a cara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y se somete a un ajuste fino completo sobre 8.897 widgets escritos por Claude Opus 5.5. Todos los ejemplos de entrenamiento pasaron el checker de Jot, se renderizaron limpiamente en navegador y obtuvieron una puntuación de 4 o 5 sobre 5 de un juez. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de ese conjunto de widgets.

El formato de prompt es estricto y debe coincidir con el de entrenamiento: marcadores de chat de Qwen, una línea de sistema fija (`You write Jot UI for the request.`) y la petición como turno de usuario. Si el widget debe mostrar datos, se añade un bloque por colección tras una línea en blanco con `@name (N rows)` y las tres primeras filas en JSON, una por línea; el host enlaza todas las filas en tiempo de ejecución. La decodificación recomendada es greedy (temperatura 0), con parada en `<|im_end|>`, sin bloque de razonamiento ni valla de código. Existe una gramática (`jot.gbnf`) para restringir la decodificación, aunque el autor señala que aporta poco porque el modelo ya compila el 98% de las veces.

## Capacidades

- Generación de código en Jot: traduce peticiones breves de UI a código Jot compilable.
- Generación de widgets interactivos: listas de tareas, tablas, formularios y otros componentes que compilan a widgets vivos.
- Enlace de datos: acepta bloques de datos de ejemplo (`@name (N rows)` con filas JSON) para que el widget muestre colecciones.
- Generación de código: el modelo está especializado en un lenguaje de dominio concreto, no en código general.
- Conversacional: etiquetado como `conversational`, aunque el uso previsto es de un solo turno petición-respuesta.
- Multilingüe: no soportado; solo inglés.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no soportado; no hay bloque de razonamiento (`thinking mode`).
- Capacidades especiales: ninguna adicional (sin visión ni audio).

## Casos de uso

- Generación de widgets de lista de tareas: el modelo recibe una petición como "my todo list for this week, let me check things off and see what's overdue" y devuelve el código Jot del widget, que el renderer de Jot compila a una interfaz interactiva.
- Paneles de datos a partir de colecciones: si se le pasan bloques `@name (N rows)` con filas JSON, el modelo genera widgets que muestran esas colecciones (tablas, listas, tarjetas) con el enlace de datos gestionado por el host en tiempo de ejecución.
- Generación de UI en aplicaciones con modo en vivo: el modelo está pensado para el modo live de Jot, con una petición por llamada; en A100 con vLLM produce el widget completo en 1,8 s de mediana, unas 5 veces más rápido que la API de Claude Sonnet 5.5.
- Prototipado rápido de interfaces: con 98,0% de compilación y 89,3% de paso del checker, sirve para iterar sobre ideas de UI sin escribir HTML o JSX a mano.
- Despliegue local en portátil: la variante GGUF Q8_0 (2,0 GB) corre en llama.cpp sobre un M4 Mac mini con 45 tokens/s y primer token en 198 ms; útil para demos y pruebas sin GPU.
- Integración en servidores MCP: Jot incluye un servidor MCP en su repositorio, de modo que el modelo puede alimentar agentes que generan y renderizan widgets bajo demanda.
- Generación de UI restringida por gramática: aunque el modelo ya compila el 98% de las veces, `jot.gbnf` permite forzar salidas válidas en pipelines donde un fallo de compilación no es aceptable.

## Benchmarks y rendimiento

Evaluación sobre 300 peticiones de test reservadas (117 con datos para enlazar; 72 pequeñas, 160 medianas, 68 grandes). La comparación es con Claude Sonnet 5.5 usando el prompt de sistema de Jot, una petición por llamada. Cada respuesta pasa por el checker de Jot, se dibuja en el harness y recibe una puntuación de 1 a 5 de un juez (Claude Sonnet 5.5). Después, Claude Opus 5.5 compara ambos widgets para la misma petición en orden aleatorio.

| Métrica | jot-2b | jot-0.8b | Claude Sonnet 5.5 |
|---|---|---|---|
| Compila | 98,0% | 98,0% | 91,3% |
| Pasa el checker de Jot | 89,3% | 87,7% | 77,7% |
| Puntuación del juez (media de 5) | 2,99 | 2,66 | 3,05 |
| Juez da 4 o 5 | 28,7% | 18,7% | 30,0% |
| Cara a cara vs Sonnet: gana o empata | 37,3% | 30,3% | — |

En comparación cara a cara, Sonnet es preferido el 63% de las veces (103 victorias, 9 empates y 188 derrotas para jot-2b). Las quejas más frecuentes del juez en las puntuaciones bajas son datos enlazados mal o ignorados, y secciones ausentes o vacías.

Velocidad (medianas sobre 30 peticiones de test, una petición por llamada):

| Modelo | Entorno | Primer token | Primera línea dibujada | Widget completo | tokens/s |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | API de Anthropic | 841 ms | ~1,3 s | 9,0 s | 147 |
| jot-2b | A100, vLLM | 38 ms | 109 ms | 1,8 s | 282 |
| jot-2b | M4 Mac mini, llama.cpp Q8_0 | 198 ms | 650 ms | 11,2 s | 45 |
| jot-0.8b | A100, vLLM | 36 ms | 79 ms | 0,8 s | 488 |
| jot-0.8b | M4 Mac mini, llama.cpp Q8_0 | 100 ms | 318 ms | 3,9 s | 99 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en bf16 (tamaño de `model.safetensors`); unos 2,0 GB en GGUF Q8_0.
- GPU recomendadas: A100 con vLLM (medido por el autor: 282 tokens/s, widget completo en 1,8 s); cualquier GPU con al menos ~4 GB de VRAM para bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más para bf16 y con 2 GB o más para Q8_0 (por ejemplo, RTX 3060, RTX 4060 o superiores).
- Opciones de despliegue: vLLM (bf16 safetensors), llama.cpp b13494 o superior (GGUF Q8_0), transformers 5.x (guardado con 5.27.1). No se mencionan Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: en A100 con vLLM, 38 ms hasta el primer token y 282 tokens/s; en M4 Mac mini con llama.cpp Q8_0, 198 ms hasta el primer token y 45 tokens/s. Las cifras de Mac se midieron mientras la máquina ejecutaba otras tareas.
- Nota de despliegue: usar el prompt crudo en `/completion` de llama.cpp en lugar de `/v1/chat/completions`, porque la plantilla de chat de Qwen3.5 puede añadir un bloque de razonamiento que el modelo nunca vio en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jot-2b | 1.881.825.088 | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) | Especializado en Jot; 98,0% compila; 89,3% pasa checker |
| jot-0.8b | No disponible | No disponible | No disponible | Hugging Face | Hermano menor de jot-2b; más rápido en portátil, algo peor (98,0% compila, 87,7% pasa checker, juez 2,66) |
| Claude Sonnet 5.5 | No disponible | No disponible | Propietaria | API de Anthropic | Modelo frontera general; 91,3% compila, 77,7% pasa checker, juez 3,05; preferido 63% en cara a cara |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo puede generar widgets con datos enlazados mal o ignorados, y secciones ausentes o vacías; son las quejas más frecuentes del juez en las puntuaciones bajas.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada (el ejemplo de despliegue usa 4096 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B.
- Caveats para producción: el prompt debe coincidir exactamente con el formato de entrenamiento (marcadores de chat de Qwen, línea de sistema fija, bloques de datos con `@name (N rows)` y tres filas JSON); usar `/v1/chat/completions` puede introducir un bloque de razonamiento no visto en entrenamiento; la decodificación debe ser greedy con parada en `<|im_end|>`; el modelo no soporta tool calling, agentes ni razonamiento multi-paso; en comparación cara a cara con Sonnet pierde en diseño y manejo de datos (63% de preferencia para Sonnet).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachsents/jot-2b
- Modelo hermano jot-0.8b: https://huggingface.co/zachsents/jot-0.8b
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio y documentación de Jot: https://jotui.sents.dev
- Página del modelo en el sitio: https://jotui.sents.dev/model
- Repositorio de Jot (compilador, renderer, servidor MCP): https://github.com/zachsents/jot
- Gramática de Jot para restringir decodificación: https://github.com/zachsents/jot (archivo `jot.gbnf`)
- Vídeo de comparación en tiempo real: https://huggingface.co/zachsents/jot-2b/resolve/main/images/race.mp4
