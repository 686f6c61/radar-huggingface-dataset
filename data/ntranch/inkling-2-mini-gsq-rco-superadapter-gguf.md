# NTRanch/Inkling-2-Mini-GSQ-RCO-SuperAdapter-GGUF

## Resumen

Inkling-2-Mini GSQ-RCO SuperAdapter (GGUF, IQ3_S) es un artefacto de un solo archivo publicado por el usuario NTRanch: una copia preservada de un archivo GGUF del repositorio `pragmaticcs/Inkling-2-Mini-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF`, verificado por SHA-256. El modelo subyacente es un merge de `thinkingmachines/Inkling-2-Mini` con adaptadores ("superadapter") y cuantizaciones GSQ-RCO procedentes de ISTA-DASLab y pragmaticcs, orientado a generación de texto conversacional y a flujos de código (por los nombres de los adaptadores: Hermes, OpenCode, Codex, OMP).

Se trata de un modelo Mixture of Experts (MoE) de arquitectura `inkling2_loop` con aproximadamente 26.070 millones de parámetros en total, según los metadatos del Hub. El archivo publicado ocupa 12.898.971.776 bytes (unos 12,9 GB) y está cuantizado en IQ3_S, lo que permite ejecutarlo con llama.cpp en hardware de consumo de gama alta. La licencia declarada es Apache-2.0.

Su relevancia ahora es acotada: el repositorio tiene 0 descargas y 0 likes, y la model card del autor es explícitamente una nota de preservación, no una ficha de rendimiento: indica que el artefacto nunca fue cargado ni servido por el "estate" que lo aloja y que no se emite ninguna afirmación de calidad sobre él. Para desarrollar en producción, conviene tratarlo como una instantánea reproducible de un modelo comunitario, no como un modelo recomendado por benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), identificador GGUF `inkling2_loop`; transformer con bucle iterativo de capas (según el nombre de arquitectura) |
| Parámetros totales | 26.070.385.152 (~26,1 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_S (única cuantización incluida en el repo) |
| Idiomas soportados | inglés (`en`), multilingüe (etiqueta genérica, sin idiomas concretos enumerados) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (12,9 GB; SHA-256 `fbfb1a7dcb3bc8aa2a236f36267c4c7c9778ba2d5747bca90a447ee59e012d48`) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de mezcla de expertos (MoE) con el identificador de arquitectura GGUF `inkling2_loop`, derivado de `thinkingmachines/Inkling-2-Mini`. Tal y como indica la etiqueta `inkling2-loop`, el diseño incorpora un esquema de bucle iterativo sobre capas, típico de modelos que reaplican bloques para aumentar la profundidad efectiva sin multiplicar los parámetros residentes. La suma de parámetros totales (26,07 B) sugiere un MoE relativamente pequeño en número de parámetros totales, aunque no se publica el número de parámetros activos ni el número de expertos.

El "superadapter" es el resultado de un merge de pesos: los repositorios base son `thinkingmachines/Inkling-2-Mini`, la cuantización GSQ-RCO de ISTA-DASLab (`ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF`) y la SuperAdapter de pragmaticcs orientada a agentes de código (`Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter`). El proceso de merge combina esos pesos y después se convierte a GGUF con cuantización IQ3_S mediante llama.cpp (con matriz de importancia `imatrix`, según la etiqueta del repo). No se proporcionan datos sobre volumen de entrenamiento, composición del dataset, número de tokens, técnicas de alineamiento (RLHF, DPO) ni recetas de destilación.

## Capacidades

- Generación de texto conversacional multiturno (etiquetas `conversational` y `text-generation`).
- Capacidad orientada a código: los nombres de los adaptadores (Pi, Hermes, OpenCode, Codex, OMP) apuntan a ajustes para asistencia de programación y agentes de terminal.
- Razonamiento iterativo: la arquitectura `inkling2-loop` apunta a capacidad de reflexión/iteración, aunque la model card no documenta si el modelo emite etiquetas think en sus respuestas.
- Soporte multilingüe declarado, sin listado de idiomas concretos.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.
- No se documentan capacidades de agentes, decodificación especulativa ni modo de razonamiento explícito.

## Casos de uso

- Inferencia local en estación de trabajo: el archivo IQ3_S (~12,9 GB) cabe en una GPU de 16-24 GB con llama.cpp, permitiendo servir el modelo sin conexión a servicios en la nube para prototipos de asistentes conversacionales.
- Reproducción de experimentos de cuantización MoE: al incluir el hash SHA-256 y la procedencia exacta, permite reproducir y auditar el impacto de IQ3_S frente a las versiones sin cuantizar del modelo base de ISTA-DASLab.
- Evaluación comparativa de merges y adaptadores: útil para medir, con los mismos prompts, cómo cambia el comportamiento de `Inkling-2-Mini` al fusionar la SuperAdapter orientada a código frente al modelo base.
- Asistencia de programación en local: para autocompletado o generación de código en editores sin envío de datos a terceros, aprovechando el ajuste de Hermes/OpenCode en el merge.
- Banchmark interno de llama.cpp: al ser GGUF v3 con `imatrix`, sirve como caso de prueba para medir throughput y latencia en hardware concreto y decidir si el modelo es viable en producción.
- Conservación de artefactos para archivo: es explícitamente un artefacto de preservación que garantiza que el binario exacto del commit `bbbe99d` sobrevive a la retirada del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que el artefacto nunca fue cargado ni ejecutado antes de su subida y que no se emite ninguna afirmación de rendimiento o calidad.

## Requisitos de hardware

- VRAM estimada: unos 12,9 GB para los pesos IQ3_S; con caché KV y overhead de llama.cpp, planificar 14-16 GB en producción para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) para inferencia consumer; A100/H100 para servir en lote o con contextos largos.
- Cabe en GPU consumer de 16 GB o superior; con offload parcial a CPU también funciona en tarjetas de 8-12 GB, a costa de latencia.
- Despliegue: llama.cpp (`llama-server`), Ollama (importando el GGUF manualmente), o cualquier runtime compatible con GGUF v3; la arquitectura `inkling2_loop` requiere una versión de llama.cpp que la reconozca.
- Latencia y throughput: no disponibles. Tampoco se publica el número de parámetros activos necesario para estimar tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización disponible | Licencia | Notas |
|---|---|---|---|---|---|
| NTRanch/Inkling-2-Mini-GSQ-RCO-SuperAdapter-GGUF (este) | 26,07 B totales (MoE) | no disponible | IQ3_S | Apache-2.0 | Merge comunitario con superadapter de código; 0 descargas |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base original de esta familia |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | no disponible | no disponible | GGUF (GSQ-RCO) | no disponible | Cuantización base sin superadapter |
| pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter | no disponible | no disponible | safetensors/GDQ | no disponible | Origen directo del merge y del GGUF copiado aquí |

No se dispone de datos sobre otros modelos de la misma categoría (MoE de ~26 B con soporte de bucle iterativo) para comparar con más detalle; las métricas de contexto, rendimiento y parámetros activos de las alternativas no están publicadas en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, alineamiento, ni datos de entrenamiento; no es posible evaluar riesgos de contenido sesgado sin probar el modelo.
- Riesgo de alucinación no cuantificado; es un modelo de ~26 B cuantizado a 3 bits (IQ3_S), lo que típicamente degrada el rendimiento frente a cuantizaciones de 4-5 bits.
- La cuantización IQ3_S puede producir degradaciones notables en matemáticas, código y seguimiento de instrucciones en comparación con los pesos originales; si se requiere fidelidad, usar el modelo base de ISTA-DASLab o la SuperAdapter en BF16/FP16.
- Licencia Apache-2.0 declarada por el autor, apta para uso comercial, pero el repositorio es una copia de terceros y el autor no emite garantías; los términos del modelo base `thinkingmachines/Inkling-2-Mini` no se han verificado en esta ficha.
- Arquitectura `inkling2_loop`: requiere versiones recientes de llama.cpp que soporten ese identificador; versiones antiguas pueden fallar al cargar el GGUF.
- Contexto máximo desconocido; planificar prompts cortos hasta verificar la longitud de contexto real en runtime.
- Es un repositorio con 0 descargas y sin validación de rendimiento por parte del autor: tratarlo como artefacto experimental, no como modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/NTRanch/Inkling-2-Mini-GSQ-RCO-SuperAdapter-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- SuperAdapter de origen (safetensors): https://huggingface.co/pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- SuperAdapter de origen (GGUF): https://huggingface.co/pragmaticcs/Inkling-2-Mini-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
