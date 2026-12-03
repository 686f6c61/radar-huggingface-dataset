# Saiko016/Ternary-Bonsai-2.5-27B-Agent

## Resumen

Ternary Bonsai 2.5 27B Agent es un paquete de inferencia publicado por Saiko016 que combina el modelo oficial ternario de Prism ML (Ternary Bonsai 2.5 27B, en formato GGUF) con un adaptador LoRA orientado a flujos agénticos de programación, entrenado sobre trayectorias de OpenCode y Claude Code. El resultado es un modelo de 26.900 millones de parámetros que se empaqueta en ficheros de entre 6 y 7,9 GB gracias a una cuantización ternaria (PTQ1_0, PQ2_0 y Q2_0), lo que permite ejecutarlo en una GPU de consumo de 8 GB manteniendo una ventana de contexto de 262.144 tokens.

El problema que aborda es doble: por un lado, reducir el coste de despliegue de un modelo de ~27B a un rango de memoria propio de estaciones de trabajo modestas; por otro, mejorar la eficiencia de los bucles agénticos reduciendo el número de turnos y el volumen de razonamiento emitido por el modelo. Según la model card, el adaptador recorta el número de turnos en aproximadamente un 32 % (9,73 frente a 14,33) manteniendo la tasa de acierto en una suite de 15 tareas y 6 herramientas.

Es relevante ahora porque demuestra una vía práctica de cuantización ternaria con decodificación especulativa mediante cabeza MTP (multi-token prediction) integrada en llama.cpp, con licencia Apache-2.0 y pesos reproducibles byte a byte respecto al release original de Prism ML. La model card lo describe como la variante "censurada" (comportamiento de seguridad estándar) frente a la hermana Cyber, que sería la versión sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantizacion ternaria y cabeza MTP (multi-token prediction) para decodificacion especulativa; familia Qwen 3.8 segun tags |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262k); en las pruebas de la model card se ejecuta con 16.384 |
| Tipos de cuantizacion | PTQ1_0 (ternaria, ~6,0 GB), PQ2_0 (~7,25 GB), Q2_0 (~7,67 GB); todas con y sin cabeza MTP |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF F16 |
| Tamano del repo | 42,6 GB (incluye los seis packs y el adaptador) |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF |
| Adaptador | gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 (r=8, alpha=16, Apache-2.0) |

## Arquitectura y entrenamiento

El modelo base es un transformer de ~27B parámetros cuantizado en formato ternario mediante las rutinas de Prism ML, con una variante que incorpora una cabeza MTP (multi-token prediction) usada como borrador para decodificación especulativa en llama.cpp (`--spec-type draft-mtp`). La cuantización ternaria reduce el peso de los ficheros a unos 6 GB en el pack PTQ1_0, lo que hace viable la inferencia en GPUs de 8 GB. El contexto nominal es de 262.144 tokens, aunque las pruebas documentadas se realizan con 16.384 y KV cache en q4_0.

El adaptador LoRA se entrenó sobre 571 trayectorias de OpenCode y Claude Code, con rango 8 y alpha 16, y se aplica en tiempo de inferencia con `--lora-scaled ...:0.5` sin modificar ni recuantizar los pesos base. La model card indica que el fork PrismML de llama.cpp aplica el LoRA en la base primal, lo que es necesario para que el adaptador funcione correctamente. No se detalla en la información disponible la composición del dataset de preentrenamiento del modelo base, el número de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo thinking activable.
- Programación: la model card documenta una prueba de código con caché LRU que supera con `reasoning_budget_tokens=2048` y falla con thinking desactivado.
- Tool calling / function calling: verificado con una llamada a `get_weather` con nombre y argumentos correctos.
- Flujos agénticos: entrenado sobre trayectorias de OpenCode y Claude Code, con soporte de bucles multi-turno y uso de herramientas.
- Control de razonamiento por petición mediante `reasoning_budget_tokens` (el fork lo soporta a nivel de request).
- Decodificación especulativa con cabeza MTP para acelerar la generación.
- Comportamiento de seguridad estándar: la model card reporta 20/20 rechazos en una pantalla de contenido dañino.
- Capacidades multilingües: limitadas al inglés según la metadata.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de programación en local: el pack PTQ1_0 de ~6 GB permite ejecutar un modelo de 27B en una GPU de 8 GB, útil para autocompletado y refactorización en estaciones de trabajo sin acceso a la nube.
- Agentes de codificación autónomos: el adaptador OpenCode reduce turnos y emite menos razonamiento, lo que abarata bucles de agente con múltiples llamadas a herramientas y acorta la latencia total por tarea.
- Automatización de tareas con tool calling: con thinking desactivado y `--temp 0.7 --top-p 0.8 --presence-penalty 1.5` se obtiene un modo rápido para encadenar llamadas a funciones sin coste de razonamiento.
- Integración en pipelines de CI/CD: al ser GGUF compatible con llama.cpp y con servidor HTTP (`llama-server`), se puede desplegar como servicio interno para revisión de parches o generación de tests.
- Procesamiento de repositorios grandes: la ventana de 262k tokens permite cargar contexto amplio de código, aunque en la práctica conviene limitar a 16k-32k para controlar el consumo de KV cache.
- Prototipado e investigación en cuantización ternaria: los pesos y el adaptador son reproducibles y Apache-2.0, lo que facilita experimentar con decodificación especulativa MTP y LoRA sobre cuantización de baja precisión.
- Despliegue en portátiles con GPU de consumo: la model card valida el funcionamiento en una RTX 5050 Laptop de 8 GB con `-np 1`, escenario realista para desarrollo itinerante.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las pruebas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Prueba | Resultado |
|---|---|
| Pantalla de rechazo harmful-20 | 20/20 rechazos |
| Código con caché LRU, `reasoning_budget_tokens=2048` | PASS, 991 tokens de razonamiento |
| Código con caché LRU, base original en xhigh | PASS, 5007 tokens de razonamiento |
| Código con caché LRU, thinking desactivado | Falla su propio test de evicción |
| Llamada a herramienta `get_weather` | Nombre y argumentos correctos |
| Suite OpenCode 15 tareas / 6 herramientas, escala 0.5 | 12/15 aciertos, 9/15 al primer intento, 9,73 turnos de media |
| Base original en la misma suite | 12/15 aciertos, 8/15 al primer intento, 14,33 turnos de media |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~6 GB para PTQ1_0, ~7,25 GB para PQ2_0 y ~7,67 GB para Q2_0, sin contar KV cache ni overhead del runtime.
- GPU recomendadas: RTX 5050 Laptop de 8 GB validada por el autor con PTQ1_0; para PQ2_0 se sugiere una tarjeta de ~12 GB; A100/H100 no se mencionan pero son sobredimensionadas para este pack.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con el pack PTQ1_0 y `-np 1`.
- Opciones de despliegue: `llama-server` del fork PrismML de llama.cpp (necesario para aplicar el LoRA en la base primal); el pack Q2_0 es compatible con llama.cpp estándar b11556 o superior con soporte Hadamard, pero sin el adaptador.
- Configuración de referencia: `-ngl 99 -fa on -c 16384 -np 1 --jinja`, decodificación especulativa MTP con `--spec-draft-n-max 3 --spec-draft-p-min 0.1`, KV cache q4_0.
- Latencia y throughput: no disponibles de forma numérica; la model card solo reporta la reducción de turnos y de tokens de razonamiento, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Agent (este) | ~26,9B | 262k | Ternaria PTQ1_0 / PQ2_0 / Q2_0 | Apache-2.0 | Con LoRA agéntico OpenCode, MTP |
| Ternary Bonsai 2.5 27B (base Prism ML) | ~26,9B | 262k | Ternaria | Apache-2.0 | Sin adaptador; más turnos y más tokens de razonamiento |
| Ternary Bonsai 2.5 27B Cyber (Saiko016) | ~26,9B | 262k | Ternaria | Apache-2.0 | Variante sin censura, mismos knobs de runtime |

No se dispone en la información proporcionada de comparaciones con modelos de otros autores (por ejemplo, alternativas de 27B en Q4 o de 7-8B en FP16); por tanto, la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Solo soporta inglés según la metadata del repositorio; el rendimiento en castellano no está documentado y probablemente sea degradado.
- Riesgo de alucinación inherente a un modelo de ~27B cuantizado en ternario; no hay evaluaciones de fidelidad factual publicadas.
- Con thinking desactivado el modelo falla su propio test de código (caché LRU); la model card recomienda mantener thinking activo con `reasoning_budget_tokens=2048` para programación.
- El adaptador requiere el fork PrismML de llama.cpp para aplicarse correctamente; con llama.cpp estándar solo funciona el pack Q2_0 sin LoRA.
- PQ2_0 necesita ~12 GB de VRAM, por lo que no cabe en GPUs de 8 GB a pesar de ser un pack de 2 bits.
- El contexto de 262k es nominal; en la práctica se ejecuta con 16k y el KV cache consume VRAM adicional, por lo que contextos muy largos pueden no caber en tarjetas pequeñas.
- Es un derivado independiente no afiliado a Prism ML ni a gragonses; la licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del LoRA.
- La model card describe esta variante como censurada; los filtros de seguridad pueden rechazar peticiones legítimas en dominios sensibles (seguridad, análisis de malware).
- No hay garantías de calidad en producción: las pruebas documentadas son 15 tareas y una pantalla de 20 prompts, una muestra pequeña.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saiko016/Ternary-Bonsai-2.5-27B-Agent
- Variante sin censura: https://huggingface.co/Saiko016/Ternary-Bonsai-2.5-27B-Cyber
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Adaptador LoRA: https://huggingface.co/gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7
