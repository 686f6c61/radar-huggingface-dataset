# zachsents/jot-0.8b

## Resumen

`jot-0.8b` es un ajuste fino completo de Qwen3.5-0.8B (752 millones de parametros) desarrollado por zachsents para generar Jot, un lenguaje de interfaz de usuario conciso que compila a widgets interactivos en lugar de HTML o JSX. El modelo recibe una peticion breve de UI (y, opcionalmente, la forma de los datos que debe mostrar) y devuelve unicamente el codigo Jot correspondiente, sin bloques de codigo ni explicaciones.

Su relevancia practica radica en el tamano y la velocidad: con 0,8 GB de pesos en GGUF Q8_0, es lo bastante pequeno para ejecutarse en una pestana de navegador y completa un widget en unos 0,8 s sobre una A100 con vLLM o 3,9 s en un M4 Mac mini con llama.cpp. El autor lo posiciona explicitamente como alternativa cuando la velocidad o el tamano pesan mas que la calidad, recomendando su hermano `jot-2b` para maxima calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B, tipo `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Q8_0 (GGUF); no hay pesos bf16 ni safetensors publicados |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`jot-0.8b-q8_0.gguf`, 0,8 GB); no se publico carpeta safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (no LoRA) de Qwen3.5-0.8B, una arquitectura transformer con 752 millones de parametros. El entrenamiento se realizo sobre los mismos 8.897 widgets empleados en `jot-2b`, generados por Claude Opus 5.5 y filtrados con criterios estrictos: cada widget de entrenamiento paso el checker de Jot, se dibujo correctamente en un navegador y obtuvo una puntuacion de 4 o 5 sobre 5 de un juez automatico. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO.

El formato de prompt es critico y debe coincidir exactamente con el de entrenamiento: marcadores de chat de Qwen (`<|im_start|>` / `<|im_end|>`), una linea de sistema fija ("You write Jot UI for the request.") y la peticion como turno de usuario. Si el widget debe mostrar datos, se anade un bloque por coleccion tras una linea en blanco con el formato `@nombre (N filas)` seguido de las 3 primeras filas en JSON. La decodificacion debe ser codiciosa (temperatura 0) con parada en `<|im_end|>`. El autor advierte de que la plantilla de chat de Qwen3.5 puede anadir un bloque de razonamiento (etiquetas think) que el modelo nunca vio en entrenamiento, por lo que recomienda usar el prompt en bruto en lugar de `/v1/chat/completions`.

## Capacidades

- Generacion de codigo Jot a partir de una peticion de UI en lenguaje natural.
- Vinculacion de datos: el modelo interpreta la forma de las colecciones de datos y genera el codigo que las enlaza en tiempo de ejecucion.
- Generacion de widgets interactivos: listas de tareas, secciones, controles de marcado, etc., compilables a UI viva.
- Salida limpia: devuelve solo codigo Jot sin vallas de codigo, sin bloque de razonamiento y sin texto adicional.
- Alta tasa de compilacion: 98,0% de las respuestas compilan correctamente.
- No dispone de tool calling, modo agente, capacidades multimodales ni soporte multilingue (solo ingles).

## Casos de uso

- Generacion de widgets en aplicaciones de productividad: el modelo convierte una peticion como "mi lista de tareas de esta semana, permiteme marcarlas y ver las atrasadas" en un widget Jot funcional en menos de 4 s en un Mac mini, adecuado para interfaces generativas bajo demanda.
- Ejecucion en el navegador: con 0,8 GB en Q8_0, puede desplegarse dentro de una pestana del navegador (el autor lo demuestra en jotui.sents.dev/model), habilitando widgets generados en cliente sin backend.
- Prototipado rapido de UI interna: equipos que necesitan paneles o listas interactivas sin escribir HTML o JSX pueden generar el widget a partir de una descripcion breve y previsualizarlo con `jot serve`.
- Integracion en servidores MCP: el codigo generado puede pasarse como `source` a la herramienta `render` del servidor MCP de Jot, que dibuja el widget directamente en hosts compatibles con MCP Apps.
- Generacion de UI con datos reales: al recibir la forma de las colecciones (por ejemplo, `@tasks` con 12 filas), el modelo produce el codigo que enlaza esas filas en tiempo de ejecucion, util para paneles de datos ligeros.
- Despliegue de baja latencia en GPU: con vLLM sobre A100 genera un widget completo en 0,8 s (488 tokens/s), adecuado para experiencias interactivas donde la espera debe ser imperceptible.
- Uso en entornos con recursos limitados: al ser un modelo de 0,8B en Q8_0, puede ejecutarse en portatiles y mini-PC con llama.cpp, sirviendo como alternativa local a llamadas a API.

## Benchmarks y rendimiento

Evaluacion sobre 300 peticiones de test reservadas (117 con datos que enlazar; 72 pequenas, 160 medianas, 68 grandes). Cada respuesta pasa el checker de Jot, se dibuja en el harness y recibe una puntuacion de 1 a 5 de un juez (Claude Sonnet 5.5). Ademas, Claude Opus 5.5 compara cara a cara los widgets de ambos modelos para la misma peticion.

| Metrica | jot-2b | jot-0.8b | Claude Sonnet 5.5 |
|---|---|---|---|
| Compila | 98,0% | 98,0% | 91,3% |
| Pasa el checker de Jot | 89,3% | 87,7% | 77,7% |
| Puntuacion media del juez (sobre 5) | 2,99 | 2,66 | 3,05 |
| Juez asigna 4 o 5 | 28,7% | 18,7% | 30,0% |
| Cara a cara vs Sonnet: victorias o empates | 37,3% | 30,3% | — |

En comparacion cara a cara, Sonnet es preferido el 70% de las veces frente a jot-0.8b (82 victorias, 9 empates y 209 derrotas para jot-0.8b). Las quejas mas frecuentes del juez son el enlazado incorrecto o ignorado de los datos y secciones ausentes o vacias.

Rendimiento (medianas sobre 30 peticiones de test, una peticion cada vez):

| Modelo | Entorno | Primer token | Primera linea dibujada | Widget completo | Tokens/s |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | API de Anthropic | 841 ms | ~1,3 s | 9,0 s | 147 |
| jot-2b | A100, vLLM | 38 ms | 109 ms | 1,8 s | 282 |
| jot-2b | M4 Mac mini, llama.cpp Q8_0 | 198 ms | 650 ms | 11,2 s | 45 |
| jot-0.8b | A100, vLLM | 36 ms | 79 ms | 0,8 s | 488 |
| jot-0.8b | M4 Mac mini, llama.cpp Q8_0 | 100 ms | 318 ms | 3,9 s | 99 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8-1 GB para los pesos en Q8_0, mas la memoria de contexto y el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: A100 o H100 para maxima velocidad con vLLM (488 tokens/s en A100); cualquier RTX con 4 GB o mas de VRAM es suficiente para inferencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en Apple Silicon (M4 Mac mini medido a 99 tokens/s).
- Opciones de despliegue: llama.cpp (build b13494 o posterior, que conozca Qwen3.5) mediante `llama-server -hf zachsents/jot-0.8b:Q8_0 -c 4096`; vLLM sobre A100; ejecucion en navegador segun la demo del autor. No hay safetensors, por lo que transformers y TGI no son opciones directas.
- Latencia y throughput: 0,8 s por widget completo en A100 con vLLM; 3,9 s en M4 Mac mini con llama.cpp Q8_0. El autor senala que las cifras de Mac se midieron con la maquina ejecutando otras tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (juez medio / compila) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jot-0.8b | 752 M | no disponible | 2,66 / 98,0% | Apache 2.0 | GGUF unicamente |
| jot-2b | no disponible (2B nominal) | no disponible | 2,99 / 98,0% | no disponible en la informacion | safetensors y GGUF |
| Claude Sonnet 5.5 | no disponible | no disponible | 3,05 / 91,3% | propietaria | API de Anthropic |

`jot-2b` es superior en todas las metricas de calidad (2,99 frente a 2,66 de media del juez; 28,7% frente a 18,7% de puntuaciones 4 o 5) y gana o empata el 37,3% de las comparaciones cara a cara frente al 30,3% de jot-0.8b, pero es mas lento (11,2 s frente a 3,9 s por widget en M4 Mac mini). Claude Sonnet 5.5 obtiene la mejor puntuacion media del juez (3,05) pero compila menos (91,3%) y tarda 9,0 s por widget via API.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el enlazado incorrecto o ignorado de datos y las secciones ausentes o vacias son las quejas mas frecuentes del juez; el modelo puede omitir datos proporcionados.
- Limitaciones de idioma: solo ingles; no hay soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B impone sus propios terminos que deben verificarse.
- Caveat de produccion: el prompt debe coincidir exactamente con el formato de entrenamiento; usar `/v1/chat/completions` puede introducir un bloque de razonamiento (etiquetas think) que el modelo nunca vio, degradando la salida. Se recomienda decodificacion codiciosa y parada en `<|im_end|>`.
- No hay pesos bf16 ni safetensors: solo existe el GGUF Q8_0, lo que limita el despliegue a llama.cpp y similares.
- Calidad inferior a jot-2b y a Claude Sonnet 5.5 en diseno y manejo de datos; el autor recomienda jot-2b cuando la calidad prima sobre la velocidad.
- El contexto maximo no esta documentado; el ejemplo de despliegue usa 4096 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachsents/jot-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo hermano jot-2b: https://huggingface.co/zachsents/jot-2b
- Repositorio de Jot (compilador, renderer, servidor MCP): https://github.com/zachsents/jot
- Gramatica de Jot para decodificacion restringida: https://github.com/zachsents/jot (archivo `jot.gbnf`)
- Sitio y documentacion: https://jotui.sents.dev
- Pagina sobre los modelos: https://jotui.sents.dev/model
