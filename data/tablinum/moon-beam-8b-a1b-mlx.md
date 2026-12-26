# tablinum/Moon-Beam-8B-A1B-MLX

## Resumen

Moon-Beam 1 (8B-A1B) es un modelo de lenguaje de mezcla de expertos (MoE) desarrollado por tablinum, distribuido en formato MLX mixed-bit para Macs con Apple silicon. Combina 8.000 millones de parametros totales con aproximadamente 1.000 millones de parametros activos por token, lo que permite ejecutarlo en un unico archivo de 4,92 GB con decodificacion eficiente en hardware de consumo.

El modelo esta entrenado especificamente para responder a partir de pasajes recuperados de una biblioteca consultable, un enfoque que el autor denomina "engram" y que se integra mediante la herramienta terrabeam. Con la biblioteca abierta, Moon-Beam 1 respondio correctamente 601 de 1.000 preguntas de SimpleQA, frente a 30 con la biblioteca cerrada, lo que ilustra el diseno del modelo como un sistema aumentado por recuperacion mas que como un modelo puramente parametrico.

La relevancia actual radica en su ventana de contexto de 131.072 tokens combinada con soporte de modo de pensamiento (thinking), tool calling y cuantizacion mixta de 4 bits para expertos y 8 bits para el resto, pensada para despliegue local en Apple silicon con mlx-lm. La licencia MIT facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con arquitectura bailing_hybrid; expertos cuantizados a 4 bits y resto a 8 bits (mixed-bit) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | Aproximadamente 1.000 millones (A1B) por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | MLX mixed-bit (expertos 4 bits, resto 8 bits); existe tambien version MLX 8-bit y versiones GGUF (Q8_0, Q6_K, Q4_K_M) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Moon-Beam 1 emplea una arquitectura de mezcla de expertos etiquetada como `bailing_hybrid`, con 8.000 millones de parametros totales y alrededor de 1.000 millones activos por token. La build MLX mixed-bit almacena los expertos en 4 bits y el resto de los componentes en 8 bits, lo que reduce el peso del archivo a 4,92 GB. El modelo soporta una ventana de contexto de 131.072 tokens y dispone de modo de pensamiento activado por defecto, desactivable mediante parametros de plantilla de chat (`enable_thinking: false`).

El entrenamiento esta orientado a la generacion aumentada por recuperacion: el modelo fue entrenado para responder a partir de pasajes que una biblioteca consultable le proporciona. Esta biblioteca se sirve mediante la herramienta `terrabeam`, que se interpone como proxy delante del servidor MLX y busca pasajes relevantes para cada peticion. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (thinking) activado por defecto.
- Soporte de tool calling y function calling.
- Capacidad de responder a partir de pasajes recuperados de una biblioteca externa (enfoque engram con terrabeam).
- Ventana de contexto de 131.072 tokens para conversaciones y documentos largos.
- Capacidades de razonamiento matematico (el ejemplo de la model card incluye una multiplicacion: "What is 17 * 23?").
- Ajuste de pensamiento por peticion via `chat_template_kwargs` en el servidor.
- Compatibilidad con servidor estilo OpenAI en `http://127.0.0.1:8000/v1` mediante `mlx_lm.server`.
- Memoria a largo plazo configurable en terrabeam (`--memory long-term`).

## Casos de uso

- Preguntas de conocimiento factual con recuperacion: el modelo puede responder preguntas tipo SimpleQA obteniendo pasajes de la biblioteca terrabeam; con la biblioteca abierta respondio correctamente 601 de 1.000 preguntas, frente a 30 sin ella.
- Asistencia local en Mac con Apple silicon: al ejecutarse como un archivo de 4,92 GB con mlx-lm, permite desplegar un asistente conversacional sin dependencias de nube, apropiado para desarrolladores que trabajan en local con privacidad de datos.
- Agentes con tool calling: el soporte de function calling permite integrar el modelo en flujos de recuperacion de informacion, consulta de bases de datos o ejecucion de acciones encadenadas.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite introducir manuales, articulos o historiales extensos junto con pasajes recuperados.
- Razonamiento con modo thinking controlable: aplicaciones que requieren mayor profundidad de razonamiento pueden mantener el pensamiento activado, mientras que las que priorizan latencia lo desactivan por peticion.
- Q&A sobre tablas de datos estructurados: el benchmark EngramBench (503 preguntas sobre las propias tablas de la biblioteca) paso de 12,1% a 86,5% con la biblioteca activa, un escenario aplicable a consultas sobre catalogos o registros internos.
- Evaluacion y pruebas de sistemas RAG: el modelo sirve como banco de pruebas para medir el impacto de la recuperacion, con script de evaluacion disponible en el dataset `tablinum/tablinum-3`.

## Benchmarks y rendimiento

| Prueba | Sin biblioteca | Con biblioteca |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 correctas | 601 correctas |
| EngramBench (503 preguntas) | 12,1% | 86,5% |
| AA-Omniscience (200 preguntas dificiles) | 10,5% | 28,0% |

Fidelidad de la build respecto a los pesos BF16 completos (coincidencia de siguiente token):

| Build | Tamano | Chat, codigo y matematicas | WikiText |
|---|---|---|---|
| MLX 8-bit | 8,87 GB | 99,20% | 97,40% |
| Q8_0 | no disponible | 99,18% | 97,20% |
| Q6_K | no disponible | 98,92% | 96,74% |
| Q4_K_M | no disponible | 97,65% | 92,74% |
| MLX mixed-bit (esta build) | 4,92 GB | 96,75% | 90,92% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Requiere un Mac con Apple silicon (GPU unificada; MLX no funciona en CUDA).
- VRAM/memoria unificada: el archivo pesa 4,92 GB; se necesita memoria adicional para el contexto de hasta 131.072 tokens y la biblioteca opcional de 6,6 GB por defecto (33,6 GB adicionales si se usa el pack de Wikipedia).
- Cabe en Macs de consumo con Apple silicon (por ejemplo, modelos con 16 GB o mas de memoria unificada), en funcion del contexto configurado y de si se activa la biblioteca.
- Despliegue con `mlx-lm>=0.32` (`mlx_lm.generate` y `mlx_lm.server`), con proxy opcional terrabeam.
- Opciones alternativas de despliegue: build GGUF para llama.cpp/Ollama en Mac.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`; sin ellos mlx-lm usa decodificacion greedy, que puede entrar en bucles de repeticion, y se detiene a los 100 tokens en `generate` o 512 en `server`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 8B-A1B (MLX mixed-bit) | 8B | ~1B | 131.072 | MIT | Hugging Face, MLX, GGUF |
| Moon-Beam 8B-A1B (pesos completos BF16) | 8B | ~1B | 131.072 | MIT | Hugging Face |
| Moon-Beam 8B-A1B MLX 8-bit | 8B | ~1B | 131.072 | MIT | Hugging Face (8,87 GB) |
| Moon-Beam 8B-A1B GGUF | 8B | ~1B | 131.072 | MIT | Hugging Face (Q8_0, Q6_K, Q4_K_M) |

No se han proporcionado en la informacion comparativas con modelos de terceros de la misma categoria; las alternativas listadas son builds del mismo modelo.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Fuerte dependencia de la biblioteca: sin recuperacion, el rendimiento en SimpleQA cae a 30 de 1.000, lo que indica un riesgo alto de respuestas incorrectas o inexistentes en conocimiento parametrico.
- La build mixed-bit coincide con el BF16 en un 96,75% de tokens en chat, codigo y matematicas, y en un 90,92% en WikiText; puede degradar tareas que requieran fidelidad maxima, para lo cual existe la build MLX 8-bit o los pesos completos.
- Requiere parametros de muestreo especificos; con decodificacion greedy puede entrar en bucles de repeticion y los limites de tokens por defecto de mlx-lm cortan las respuestas.
- El modo de pensamiento esta activado por defecto y aumenta el consumo de tokens; debe desactivarse explicitamente si no se desea.
- La licencia MIT permite uso comercial y modificacion, pero no se incluye en la informacion ninguna garantia adicional del autor sobre calidad o seguridad en produccion.
- La biblioteca por defecto pesa 6,6 GB y el pack de Wikipedia 33,6 GB; sin ellos el modelo pierde la mayor parte de su ventaja en conocimiento factual.
- El uso de `terrameam` como proxy anade un componente externo al despliegue que debe mantenerse actualizado (0.7.5 en diciembre de 2026 segun la model card).

## Enlaces

- Hugging Face (esta build): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX-8bit
- Dataset de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Resultados evaluados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
