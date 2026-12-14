# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3-4B-SafeRL, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante la pila TT-Metal/TT-NN. El modelo base es un Qwen3-4B de 4.000 millones de parámetros ajustado con aprendizaje por refuerzo para alinear su comportamiento en materia de seguridad, usando Qwen3Guard-Gen como señal de recompensa híbrida (seguridad, utilidad y minimización de rechazos innecesarios). Esta versión redistribuye los pesos en formatos de bloque de coma flotante (block-floating-point, BFP) propios de Tensix, en dos variantes: BFP4 y BFP8.

La relevancia de esta ficha radica en que no es un checkpoint estándar de Hugging Face: los pesos están almacenados como mosaicos Tensix (tiles) que requieren `tensix-runner` o la herramienta `tensix-bfp-gptq` para desempaquetarse a bf16. El repositorio ocupa 7,5 GB e incluye dos carpetas empaquetadas (`bfp4-packed/` de 3,612 GB y `bfp8-packed/` de 5,428 GB), con métricas de divergencia KL frente a bf16 publicadas por el autor. El modelo está orientado a inferencia de texto en inglés y coreano, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en formato block-floating-point para Tensix |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-SafeRL) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en decoder, resto bf16) y BFP8 (`bfloat8_b` en decoder, resto bf16), almacenados como mosaicos Tensix |
| Idiomas soportados | Ingles y coreano (segun tags del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Mosaicos Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL parte de la arquitectura Qwen3-4B (transformer decoder-only denso de 4.000 millones de parámetros) y se somete a un proceso de alineación mediante aprendizaje por refuerzo con una función de recompensa híbrida de tres objetivos: maximización de seguridad (penalizando contenido inseguro detectado por Qwen3Guard-Gen-4B), maximización de utilidad (evaluada por WorldPM-HelpSteer2) y minimización de rechazos innecesarios (también identificados por Qwen3Guard-Gen-4B). Este esquema busca evitar el comportamiento por defecto de rechazar sistemáticamente cualquier prompt, manteniendo garantías de seguridad sin degradar la experiencia de usuario.

La cuantización a Tensix se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs, que convierte los pesos del decoder a formatos de bloque de coma flotante (`bfloat4_b` o `bfloat8_b`) mientras el resto de capas permanece en bf16. Los pesos resultantes se almacenan como mosaicos Tensix (tile bytes) que se cargan directamente en TT-NN. El autor reporta métricas de divergencia KL frente a bf16 sobre 16.240 posiciones evaluadas con textos en inglés y coreano (cuatro fragmentos de cada uno): 0,0672 para BFP4 y 0,00115 para BFP8, lo que indica que la variante BFP8 es prácticamente indistinguible del modelo en bf16 y la BFP4 introduce una degradación moderada pero medible.

## Capacidades

- Generación de texto en inglés y coreano con el comportamiento de alineación de seguridad heredado de Qwen3-4B-SafeRL.
- Razonamiento de múltiples pasos y resolución de problemas, con el rendimiento reportado por el modelo base en benchmarks como AIME25, LCB-v6 y GPQA (modo non-think).
- Generación de código y matemáticas, según los resultados del modelo base en LCB-v6 y AIME25.
- Modo de razonamiento "non-think" documentado en los benchmarks del modelo base; el modelo card no detalla explícitamente el modo think para esta versión cuantizada.
- Capacidad de ejecución en aceleradores Tenstorrent Tensix mediante TT-NN y `tensix-runner`, lo que permite desplegar el modelo en hardware NPU de Tenstorrent (Blackhole y Wormhole).
- Desempaquetado a bf16 para uso con Transformers 5.23.0 y PyTorch, recuperando el checkpoint estándar si se necesita portabilidad.
- Soporte de cuantización dual: BFP4 (menor huella, mayor divergencia) y BFP8 (mayor fidelidad, mayor tamaño).
- No se documentan capacidades de visión, audio, tool calling ni modo agente en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está diseñado para ejecutarse en NPUs Tensix (Blackhole/Wormhole) mediante `tensix-runner`, lo que permite inferencia de texto en entornos con aceleradores Tenstorrent sin depender de GPUs NVIDIA.
- Evaluación de cuantización BFP en producción: las dos variantes (BFP4 y BFP8) permiten comparar el compromiso entre huella de memoria (3,612 GB frente a 5,428 GB) y fidelidad (KL 0,0672 frente a 0,00115), útil para decidir qué formato usar según la restricción de memoria del dispositivo.
- Asistentes conversacionales con alineación de seguridad: el modelo base está entrenado con RL para reducir contenido inseguro sin caer en rechazos excesivos, lo que lo hace adecuado para chatbots de atención al cliente o asistentes internos donde se requiere un equilibrio entre seguridad y utilidad.
- Generación de código y resolución de problemas técnicos: los benchmarks del modelo base (LCB-v6, AIME25, GPQA) indican capacidad para tareas de programación y razonamiento matemático, aprovechable en pipelines de asistencia al desarrollador.
- Procesamiento de texto multilingüe inglés-coreano: el repositorio declara soporte para ambos idiomas, útil en aplicaciones que atiendan a usuarios coreanohablantes.
- Investigación en cuantización de bajo bit: el repositorio publica métricas de KL y scripts de desempaquetado, lo que lo convierte en material de referencia para estudiar el impacto de BFP4/BFP8 en modelos de 4B.
- Portabilidad a Transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint bf16 utilizable con Transformers 5.23.0 y PyTorch, permitiendo integrar el modelo en stacks estándar cuando no se dispone de hardware Tensix.

## Benchmarks y rendimiento

El modelo card incluye métricas de fidelidad de cuantización (KL frente a bf16) y una tabla parcial de rendimiento del modelo base Qwen3-4B-SafeRL en modo non-think. La tabla del modelo base aparece truncada en la información disponible, por lo que solo se reproducen las filas completas.

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 3,612 | 5,428 |
| KL medio frente a BF16 | 0,067215654 | 0,001148298 |
| Posiciones evaluadas | 16.240 (ingles/coreano, 4 fragmentos de cada) | 16.240 (ingles/coreano, 4 fragmentos de cada) |

Rendimiento del modelo base Qwen3-4B-SafeRL (modo non-think, según el modelo card upstream):

| Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (Winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---|---|---|---|---|---|
| Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Qwen3-4B-SafeRL | No disponible (fila truncada en la informacion proporcionada) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks específicos de esta versión cuantizada para Tensix en la información disponible, salvo las métricas de KL. El autor indica que ninguna carpeta del repositorio tiene todavía un resultado destacado en Blackhole (TT-QuietBox 2) y remite a `BENCHMARKS.md` para la comparativa completa.

## Requisitos de hardware

- VRAM/RAM estimada: BFP4 ocupa 3,612 GB empaquetado y BFP8 5,428 GB; el repositorio completo pesa 7,5 GB. Al desempaquetar a bf16 el tamaño aumenta (no se especifica cifra exacta, pero un modelo de 4B en bf16 ronda los 8 GB).
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante TT-Metal/TT-NN. El modelo card menciona Tenstorrent Blackhole (TT-QuietBox 2) como plataforma de referencia, aunque sin resultado destacado publicado todavía.
- GPU consumer: el formato empaquetado no está pensado para GPUs NVIDIA/AMD; para ejecutarlo en GPU es necesario desempaquetar a bf16 y usar Transformers 5.23.0 con PyTorch. No se proporcionan requisitos de VRAM para ese caso.
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior) para ejecución nativa en Tensix; `tensix-bfp-gptq` (`tensix_bfp.packed`) para desempaquetar a bf16; Transformers 5.23.0 con PyTorch para el checkpoint desempaquetado.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix (este) | 4B | No disponible | Mosaicos Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-4B-SafeRL | 4B | No disponible | Safetensors bf16 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen/Qwen3-4B | 4B | No disponible | Safetensors bf16 | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita al linaje directo del modelo, ya que la información proporcionada no incluye otros modelos cuantizados para Tensix ni alternativas de la misma categoría con datos verificables. Frente a Qwen3-4B-SafeRL, esta versión añade la cuantización BFP4/BFP8 para Tensix y reduce el tamaño empaquetado a 3,612 GB (BFP4) o 5,428 GB (BFP8), a costa de una divergencia KL medible. Frente a Qwen3-4B, el modelo base SafeRL incorpora la alineación de seguridad por RL con recompensa híbrida.

## Limitaciones y advertencias

- Los pesos están en formato propietario de mosaicos Tensix; no se cargan directamente con Transformers ni con llama.cpp sin desempaquetar antes a bf16.
- Requiere `tensix-runner` e4361257 o posterior; versiones anteriores no son compatibles.
- El autor advierte de que ninguna carpeta del repositorio tiene todavía un resultado destacado en Blackhole (TT-QuietBox 2), por lo que el rendimiento en esa plataforma no está validado.
- La cuantización BFP4 introduce una divergencia KL de 0,0672 frente a bf16, notablemente mayor que la de BFP8 (0,00115); para tareas sensibles a la fidelidad conviene usar BFP8 o desempaquetar a bf16.
- El modelo solo declara soporte para inglés y coreano; el rendimiento en castellano no está documentado.
- La alineación de seguridad del modelo base no elimina el riesgo de alucinación ni de respuestas dañinas en casos adversarios; los benchmarks de seguridad reportados corresponden al modelo base, no a esta versión cuantizada.
- La tabla de benchmarks del modelo base está truncada en la información disponible, por lo que no se pueden verificar los resultados de Qwen3-4B-SafeRL frente a Qwen3-4B.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio para conocer los cambios documentados por Xylolabs.
- El repositorio eliminó las carpetas desempaquetadas (`bfp4/`, `bfp8/`) el 2026-12-12; solo permanecen las empaquetadas, lo que obliga a desempaquetar para usar Transformers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base Qwen3-4B-SafeRL: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe técnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Model card upstream de Qwen3-4B-SafeRL: https://huggingface.co/Qwen/Qwen3-4B-SafeRL/blob/1b95ccb88cabaf284ffb6968719c40ae6cd4085b/README.md
