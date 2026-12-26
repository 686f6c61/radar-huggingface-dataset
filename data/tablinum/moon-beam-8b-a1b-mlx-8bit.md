# tablinum/Moon-Beam-8B-A1B-MLX-8bit

## Resumen

Moon-Beam 1 · 8B-A1B · MLX 8-bit es una cuantizacion en 8 bits del modelo base tablinum/Moon-Beam-8B-A1B, publicada por el desarrollador tablinum para ejecutarse con MLX sobre Macs con Apple silicon. Se trata de un modelo de mezcla de expertos (MoE) con 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token, con una ventana de contexto de 131.072 tokens. Su entrenamiento esta orientado a responder a partir de pasajes recuperados que una biblioteca consultable le entrega en cada peticion.

La relevancia del modelo radica en su rendimiento en tareas de conocimiento factual cuando se combina con recuperacion: con la biblioteca abierta respondio 601 de 1.000 preguntas de SimpleQA, frente a solo 30 con la biblioteca cerrada. Ademas, incluye modo de razonamiento (etiquetas think) activado por defecto y soporte de tool calling, lo que permite integrarlo en flujos de agentes y de recuperacion aumentada.

Esta build concreta ocupa 8,87 GB, es la mas fiel al modelo completo de las dos variantes MLX publicadas (la otra, de bits mixtos, ocupa 4,92 GB) y requiere mlx-lm 0.32 o superior. Su licencia es MIT y esta etiquetada unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) bajo la arquitectura personalizada bailing_hybrid; requiere custom_code |
| Parametros totales | 8B (segun la model card) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 8 bits (MLX); el repo tambien publica una variante de bits mixtos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos identificada en los metadatos como bailing_hybrid, con 8B de parametros totales y unos 1B activos por token. La model card no detalla la composicion exacta de capas, el numero de expertos ni el esquema de enrutamiento, y tampoco se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica central declarada es el entrenamiento para responder a partir de pasajes recuperados por una biblioteca consultable (sistema denominado engram y servido mediante la herramienta terrabeam). La model card reporta mejoras sustanciales al activar esa biblioteca: en SimpleQA se pasa de 30 a 601 respuestas correctas sobre 1.000 preguntas, en EngramBench de 12,1% a 86,5% sobre 503 preguntas, y en AA-Omniscience de 10,5% a 28,0% sobre 200 preguntas dificiles. Esta build de 8 bits reproduce el siguiente token del modelo BF16 completo el 99,20% de las veces en chat, codigo y matematicas, y el 97,40% en WikiText.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de contexto de 131.072 tokens.
- Modo de razonamiento (thinking) activado por defecto, configurable mediante el parametro enable_thinking de la plantilla de chat.
- Tool calling y function calling, con soporte explicito para el uso de herramientas de biblioteca (library-tool).
- Flujos de agentes y razonamiento multi-paso mediante la integracion con terrabeam y memoria a largo plazo.
- Respuesta fundamentada en pasajes recuperados: el modelo esta entrenado para citar y responder a partir del contexto suministrado.
- Soporte de servidor con API compatible con OpenAI (mlx_lm.server en el puerto 8000).
- Capacidad de razonamiento aritmetico basico y matematicas (por ejemplo, multiplicaciones simples), segun los ejemplos de la model card.

## Casos de uso

- Busqueda factual con recuperacion aumentada: el modelo responde preguntas de conocimiento general apoyandose en pasajes de una biblioteca local servida por terrabeam, lo que multiplica su precision en SimpleQA (de 30 a 601 aciertos sobre 1.000).
- Asistente de documentacion tecnica interna: integrar el modelo detras de un proxy terrabeam con la biblioteca de la organizacion para que responda consultas sobre tablas y datos propios; en EngramBench alcanza un 86,5% con la biblioteca abierta.
- Agentes multi-paso con memoria a largo plazo: la opcion --memory long-term de terrabeam y el soporte de tool calling permiten mantener estado entre interacciones en flujos de agentes sobre macOS.
- Aplicaciones locales en macOS con privacidad: al ejecutarse con MLX sobre Apple silicon, permite desplegar un asistente conversacional sin enviar datos a la nube, con 8,87 GB de pesos en disco.
- Generacion de codigo asistida por contexto recuperado: el modelo mantiene un 99,20% de coincidencia en el siguiente token con el BF16 en chat, codigo y matematicas, lo que lo hace adecuado para autocompletado y explicacion de codigo en entornos locales.
- Prototipado de API compatible con OpenAI: usar mlx_lm.server para exponer el modelo en http://127.0.0.1:8000/v1 y conectar clientes existentes sin cambios, con ajuste de plantilla de chat para desactivar el modo thinking por peticion.

## Benchmarks y rendimiento

| Prueba | Sin biblioteca | Con biblioteca |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 correctas | 601 correctas |
| EngramBench (503 preguntas) | 12,1% | 86,5% |
| AA-Omniscience (200 preguntas dificiles) | 10,5% | 28,0% |

Fidelidad de la build MLX 8-bit frente al modelo BF16 completo:

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token (chat, codigo, matematicas) | 99,20% |
| Coincidencia de siguiente token (WikiText) | 97,40% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos de esta build ocupan 8,87 GB; la variante MLX de bits mixtos ocupa 4,92 GB.
- Hardware objetivo: Macs con Apple silicon (M1, M2, M3, M4 y posteriores), dado que la libreria MLX solo se ejecuta en esa plataforma.
- No esta soportado en GPUs NVIDIA ni en consumer GPU x86 con CUDA; para esos entornos la model card remite a la build GGUF (tablinum/Moon-Beam-8B-A1B-GGUF).
- Biblioteca predeterminada de terrabeam: 6,6 GB adicionales de descarga en el primer arranque; el pack de Wikipedia es una descarga separada de 33,6 GB.
- Despliegue: mlx_lm.generate para peticiones unicas y mlx_lm.server para API compatible con OpenAI; el proxy terrabeam se situa delante en el puerto 8090.
- Ajustes recomendados de inferencia: temperatura 1.0, top-p 0.95, top-k 20 y max-tokens 32768; sin ellos, mlx-lm usa decodificacion voraz y puede entrar en bucles de repeticion, y por defecto se detiene a los 100 tokens en generate o 512 en server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| tablinum/Moon-Beam-8B-A1B-MLX-8bit | 8B totales, ~1B activos | 131.072 tokens | MIT | MLX 8-bit | 601/1000 SimpleQA con biblioteca; 99,20% fidelidad de siguiente token |
| tablinum/Moon-Beam-8B-A1B-MLX (bits mixtos) | 8B totales, ~1B activos | 131.072 tokens | MIT | MLX bits mixtos (4,92 GB) | 96,75% y 90,92% de fidelidad de siguiente token |
| tablinum/Moon-Beam-8B-A1B-GGUF | 8B totales, ~1B activos | 131.072 tokens | MIT | GGUF (Q8_0, Q6_K, Q4_K_M) | Fidelidad Q8_0 99,18%; Q6_K 98,92%; Q4_K_M 97,65% |
| tablinum/Moon-Beam-8B-A1B (pesos completos) | 8B totales, ~1B activos | 131.072 tokens | MIT | safetensors BF16 | Modelo de referencia |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una pequena perdida de fidelidad frente al BF16: 99,20% en chat, codigo y matematicas y 97,40% en WikiText, ligeramente inferior al 99,18% y 97,20% de la build GGUF Q8_0.
- Depende en gran medida de la biblioteca externa: sin recuperacion, el rendimiento en conocimiento factual cae drasticamente (30 frente a 601 respuestas correctas en SimpleQA).
- El modelo esta etiquetado solo para ingles; no se declara soporte multilingue.
- Es obligatorio configurar los parametros de muestreo recomendados (temperatura 1.0, top-p 0.95, top-k 20, max-tokens 32768); la decodificacion voraz puede provocar bucles de repeticion y el limite por defecto de tokens es demasiado bajo.
- La libreria MLX restringe el despliegue a Apple silicon; no se ejecuta en Linux ni en GPU NVIDIA.
- Errores de imprecision en nombres y cifras de titulos de la model card: la etiqueta del modelo base y el campo base_model apuntan a tablinum/Moon-Beam-8B-A1B sin sufijo, mientras que la tarjeta lo denomina "Moon-Beam 1".
- La arquitectura custom_code (bailing_hybrid) requiere confiar en codigo remoto del repositorio al cargar el modelo.
- Riesgo de alucinacion: la model card no reporta tasas de alucinacion, y el bajo rendimiento sin biblioteca (3% de acierto en SimpleQA) sugiere un riesgo alto cuando el modelo responde sin pasajes recuperados.
- Licencia MIT sin restricciones conocidas de uso comercial, pero conviene verificar las condiciones de los datos y la biblioteca tablinum-3 por separado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX-8bit
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Build MLX de bits mixtos: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Biblioteca de datos: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion de Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Instalador de terrabeam: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Release de terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
