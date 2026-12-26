# roman220220/Dory2.0-4B-gptq-mlx-jang-small

## Resumen

Dory2.0-4B-gptq-mlx-jang-small es una conversión cuantizada en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por roman220220 (IPSupport LLC). Se trata de una variante de 4 bits pensada para entornos con memoria muy ajustada en Apple Silicon, con un tamaño de repositorio de 3,4 GB. El modelo base es un modelo "looped" de NVIDIA: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token, lo que permite obtener respuestas mejores y razonamiento más corto con los mismos pesos según el número de vueltas configurado.

La conversión a MLX no es directa: el mlx-lm publicado no puede cargar Dory 2.0 y requiere el fork de ipsupport-llc. La cuantización emplea GPTQ con precisión mixta (8 bits en atención, 6 bits en capas delta y 4 bits en el MLP, grupo de 64) y mantiene en BF16 los componentes críticos del mecanismo de bucle. Frente al BF16 original en el mismo código MLX, la pérdida medida es de en torno al 1 % de perplejidad con 4 vueltas y 0,6-1,0 % con 2 vueltas, con una coincidencia del token top del 92-94 %. Es relevante ahora porque ofrece una vía práctica de ejecutar un modelo de razonamiento con blucle recurrente en Macs o equipos con poca VRAM unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recurrente compartido (looped): 24 capas compartidas, 1-4 vueltas por token |
| Parametros totales | 4B (según nombre del modelo base; recuento del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ mixto: 8-bit atención, 6-bit capas delta, 4-bit MLP, grupo 64; embeddings y head 8-bit; acondicionamiento de bucle, actualización de estado y puertas de delta rule en BF16; weights 4-bit según tag |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW License Agreement, versión 1.1 (other) |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Tamaño del repositorio | 3,4 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Pipeline | text-generation / conversational |

## Arquitectura y entrenamiento

El modelo base Dory 2.0 4B de NVIDIA es una arquitectura de bucle recurrente: un único bloque de 24 capas se comparte entre todas las vueltas y se ejecuta entre 1 y 4 veces por token. Aumentar el número de vueltas mejora la respuesta y acorta el razonamiento sin cambiar los pesos; NVIDIA recomienda empezar con 2 vueltas y usar 4 para trabajo agéntico. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La conversión a MLX se realizó con GPTQ: 8 bits para atención, 6 bits para capas delta y 4 bits para el MLP, con grupo de 64, más embeddings y head en 8 bits con redondeo simple. Como el bloque compartido tiene un único conjunto de pesos para todas las vueltas, las estadísticas GPTQ acumulan las entradas de todas las vueltas (de ejecuciones con 4 y con 2). Las escalas y sesgos se redondean a BF16 antes de elegir los códigos para que GPTQ corrija también ese redondeo. La calibración usó 128 × 512 tokens, mitad wikitext-2 train y mitad código Python. El propio port MLX se validó contra la rama llama.cpp de NVIDIA sobre pesos BF16, con un KL de 0,00003-0,00005 en fp32 sobre los mismos tokens.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento por bucle recurrente configurable entre 1 y 4 vueltas por token, con soporte de las etiquetas think para modo razonamiento.
- Razonamiento matemático básico (prueba de humo aritmética superada por el autor).
- Tool calling / function calling (el autor verificó una llamada a herramienta correcta en la prueba de humo; no es un benchmark).
- Adecuado para trabajo agéntico con 4 vueltas según NVIDIA.
- Decodificación con caché KV por vuelta o compartida (`--recurrent-kv-cache last_loop`).
- No incluye visión, audio ni capacidades multimodales en la información disponible.
- Soporte multilingüe limitado a inglés.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con `mlx_lm.server` y 2-4 vueltas permite obtener respuestas razonadas en equipos Apple Silicon con 8-16 GB de memoria unificada, donde un modelo BF16 de 4B no cabría cómodamente.
- Agentes locales paso a paso: el modo de 4 vueltas y su compatibilidad con tool calling lo hacen apto para frameworks de agentes que llaman funciones y razonan antes de actuar, aunque la ventana de contexto no está documentada.
- Generación y revisión de código en local: la calibración incluyó código Python y la PPL medida en código es 4,648 (frente a 4,615 en BF16), por lo que es usable en asistentes de completado y refactorización en el editor.
- Prototipado de herramientas de IA con API compatible con OpenAI: `mlx_lm.server` expone un endpoint OpenAI-compatible, útil para pruebas de aplicaciones antes de escalar a GPU.
- Evaluación de arquitecturas recurrentes: investigadores que quieran medir el efecto del número de vueltas (1-4) sobre calidad y latencia sin incurrir en el coste del BF16.
- Chat local en escritorio con LLMTray: el stack de IPSupport (LLMTray en macOS y Windows) integra este runtime, que recibe el modelo con una actualización posterior.
- Inferencia en entornos sin NVIDIA: al ser MLX, no requiere CUDA y puede ejecutarse en Apple Silicon, cubriendo equipos que no pueden usar GPUs NVIDIA.

## Benchmarks y rendimiento

Los únicos datos medidos disponibles son los del autor frente al modelo BF16 en el mismo código MLX, con 20 × 512 tokens de wikitext-2 test y de código Python de la biblioteca estándar:

| Vueltas | Dominio | PPL BF16 | PPL esta build | KL | Mismo top token |
|---|---|---|---|---|---|
| 4 | wikitext | 8,528 | 8,622 (+1,1 %) | 0,0232 | 92,5 % |
| 4 | código | 4,615 | 4,648 (+0,7 %) | 0,0253 | 94,6 % |
| 2 | wikitext | 8,818 | 8,905 (+1,0 %) | 0,0245 | 92,1 % |
| 2 | código | 4,727 | 4,756 (+0,6 %) | 0,0265 | 94,2 % |

El port MLX del modelo BF16 se validó contra la rama llama.cpp de NVIDIA con KL 0,00003-0,00005 en fp32. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta conversión; NVIDIA publica las puntuaciones de BF16 y no están disponibles en la información proporcionada. La prueba de aritmética y la de tool calling son pruebas de humo, no benchmarks, y la velocidad en Mac no se ha medido.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,4 GB de pesos; con overhead de runtime MLX la inferencia debería caber en torno a 4-5 GB, aunque el autor no da una cifra medida.
- Cabe en Apple Silicon de 8 GB (M1/M2/M3/M4 con 8 GB o más) y con más margen en 16 GB o superior.
- No requiere GPU NVIDIA; es formato MLX, lo que restringe su ejecución a macOS con Apple Silicon.
- Alternativa para GPUs NVIDIA: la versión GGUF publicada por el mismo autor (Dory2.0-4B-GGUF-jang-imatrix) o la build MLX mayor (Dory2.0-4B-gptq-mlx-jang, unos 0,7 GB más).
- Despliegue: `mlx_lm.server` del fork ipsupport-llc/mlx-lm (main) con `--recurrent-loops 2` (o 4) y `--temp 1.0 --top-p 0.95`; LLMTray lo incorporará en una actualización del runtime.
- Latencia y throughput no medidos. El modelo razona de forma extensa antes de responder (a menudo entre 1.000 y 3.000 tokens en preguntas simples), por lo que hay que dejar margen en el límite de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Comentario |
|---|---|---|---|---|---|
| Dory2.0-4B-gptq-mlx-jang-small (este) | 4B (recuento sin verificar) | no disponible | 4-bit MLX GPTQ | OpenMDW 1.1 | Build mínima, 3,4 GB |
| Dory2.0-4B-gptq-mlx-jang | 4B | no disponible | 4-bit MLX GPTQ | OpenMDW 1.1 | 0,7 GB más, sin pérdida medible |
| Dory2.0-4B-GGUF-jang-imatrix | 4B | no disponible | GGUF imatrix | OpenMDW 1.1 | Para llama.cpp / GPUs NVIDIA |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | no disponible | BF16 | OpenMDW 1.1 | Referencia original |

No se dispone de datos de rendimiento de modelos comparables de la misma categoría fuera de la familia Dory; la única comparación medida por el autor es contra la versión BF16 de Dory 2.0 descrita arriba.

## Limitaciones y advertencias

- El modelo base solo soporta inglés; no hay garantías de calidad multilingüe.
- Riesgo de alucinación no documentado; no hay benchmarks de fidelidad publicados.
- La longitud de contexto no está documentada, lo que complica dimensionar la caché y las aplicaciones multi-turno largas.
- Requiere un fork de mlx-lm (ipsupport-llc/mlx-lm, rama main); la versión publicada de mlx-lm no lo carga.
- El modo de razonamiento consume muchos tokens incluso en preguntas simples (1.000-3.000 tokens según el autor), lo que impacta la latencia y el coste si se delega a APIs.
- Es una conversión cuantizada de terceros, ofrecida "as is", sin garantía; IPSupport declara no ser responsable de las salidas ni del cumplimiento legal del usuario.
- La licencia OpenMDW 1.1 debe revisarse antes de cualquier uso comercial; el autor remite a LICENSE del repositorio base.
- Los parámetros del repo no están verificados y no deben inferirse de ellos el tamaño real de pesos ni la VRAM.
- La temperatura recomendada es 1.0; otras configuraciones no están validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang-small
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build MLX mayor: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang
- Build GGUF: https://huggingface.co/roman220220/Dory2.0-4B-GGUF-jang-imatrix
- Fork de mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
