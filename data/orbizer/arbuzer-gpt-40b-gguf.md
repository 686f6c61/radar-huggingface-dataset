# Orbizer/Arbuzer.gpt-40B-GGUF

## Resumen

Arbuzer.gpt-40B es un modelo de lenguaje de código abierto, publicado en formato GGUF, desarrollado por el usuario Orbizer y afinado a partir de DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 (licencia Apache-2.0). Resuelve la necesidad de un modelo local especializado en programación de sistemas (C, Rust, ensamblador x86/x86_64), ingeniería inversa, ciberseguridad defensiva (InfoSec, SOC, threat hunting) y OSINT, con soporte para ucraniano, inglés y ruso.

El modelo cuenta con 39,8 mil millones de parámetros y se distribuye unicamente en cuantizaciones GGUF (`Q4_K_M` de 22,56 GB y `Q3_K_M` de 18,12 GB), pensadas para ejecución local con llama.cpp u Ollama. Su relevancia actual radica en que ofrece capacidades especializadas de seguridad y sistemas con pesos abiertos, sin depender de APIs externas, lo que facilita su uso en entornos aislados y flujos de trabajo con datos sensibles.

El ajuste se realizó mediante QLoRA de 4 bits sobre 12.000 muestras de entrenamiento, con una pérdida de evaluación que bajó de 0,9379 a 0,8563. El repositorio ocupa 24,2 GB y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.8-40B; detalles internos no disponibles) |
| Parametros totales | 39,8B (39.772.402.160) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_seq_len = 1536`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (22,56 GB, 4,96 BPW) y `Q3_K_M` (18,12 GB, 3,98 BPW) |
| Idiomas soportados | ucraniano (uk), inglés (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2, un transformer de 39,8B parámetros; la model card no detalla la configuración de capas, cabezas de atención ni mecanismos de atención concreta. El ajuste fino se llevó a cabo con QLoRA de 4 bits (NF4, doble cuantización, cómputo en `bfloat16`, `paged_adamw_8bit` y SDPA), con LoRA de rango `r = 32`, `lora_alpha = 64`, `lora_dropout = 0.05` y exclusión de los módulos que coinciden con `.*visual.*`. Los parámetros entrenables son 239.075.328 sobre 39.772.402.160 (0,6011 %).

El entrenamiento usó 12.000 muestras de entrenamiento y 600 de evaluación, con enmascarado de pérdida solo en turnos del asistente, `max_seq_len = 1536`, una época y una pérdida final de entrenamiento de 0,8542. La especialización cubre C, Rust, ensamblador x86/x86_64, detección en ciberseguridad, OSINT y un subconjunto de matemáticas para preservar el razonamiento cuantitativo. No se documenta el uso de RLHF o DPO ni la composición detallada del conjunto de datos.

## Capacidades

- Generación de texto y razonamiento conversacional en ucraniano, inglés y ruso.
- Programación en C: análisis de seguridad de memoria, detección de comportamiento indefinido, desbordamientos de búfer y use-after-free, depuración de bajo nivel.
- Programación en Rust: propiedad y tiempos de vida, FFI, programación asíncrona y redes.
- Ensamblador x86/x86_64: generación y análisis de código NASM/GAS y descompilación x64 con `-O2`.
- Ciberseguridad defensiva: redacción de reglas Sigma, triaje de registros SIEM, clasificación conductual de malware y threat hunting en SOC con MITRE ATT&CK.
- OSINT: flujos de inteligencia de fuentes abiertas, pivoteo, análisis de telemetría y manejo de herramientas OSINT.
- Razonamiento matemático general (subconjunto de retención incluido durante el ajuste).
- Soporte de tool calling / function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el ajuste excluye explícitamente módulos visuales).

## Casos de uso

- Auditoría de seguridad en C: el modelo puede revisar código en busca de desbordamientos de búfer, use-after-free y comportamiento indefinido, y proponer parches, gracias a su entrenamiento específico en análisis de memoria.
- Desarrollo de sistemas en Rust: asistencia en diseño de APIs con propiedad y tiempos de vida, revisión de bloques `unsafe` y generación de código FFI para integrar bibliotecas C.
- Ingeniería inversa y análisis de binarios: generación y explicación de ensamblador x86/x86_64, incluida la descompilación de rutinas compiladas con `-O2` para entender su lógica.
- Operaciones de SOC y threat hunting: conversión de indicadores en reglas Sigma, triaje de registros SIEM y mapeo de comportamientos de malware a técnicas de MITRE ATT&CK.
- Investigación OSINT: apoyo en pivoteo de entidades, interpretación de telemetría y organización de flujos de trabajo con herramientas OSINT en inglés, ucraniano y ruso.
- Despliegue local en entornos aislados: al ejecutarse con Ollama o llama.cpp sobre pesos GGUF cuantizados, permite trabajar con datos sensibles de seguridad sin enviar información a servicios externos.
- Asistencia multilingüe en Europa del Este: atención técnica en ucraniano y ruso para documentación, informes de incidentes o soporte de desarrollo en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Solo se documentan métricas de entrenamiento: `eval_loss` de 0,9379 a 0,8563 y `train_loss` final de 0,8542, sin comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada: `Q4_K_M` requiere 24-32 GB de VRAM (o más de 32 GB de RAM con descarga a CPU); `Q3_K_M` requiere 20-24 GB de VRAM (o más de 24 GB de RAM con descarga a CPU).
- GPU recomendadas: no se especifican modelos concretos en la model card; por tamaño, encaja en GPU con 24 GB o más (por ejemplo, RTX 3090/4090 para `Q3_K_M` en el límite inferior) y en aceleradores de centro de datos (A100, H100) para mayor margen.
- GPU de consumo: cabe en consumer GPU de 24 GB o más únicamente con la cuantización `Q3_K_M` y margen ajustado; con `Q4_K_M` conviene 32 GB de VRAM o descarga parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/Orbizer/Arbuzer.gpt-40B-GGUF:Q4_K_M`) y llama.cpp; vLLM y TGI no están documentados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbuzer.gpt-40B-GGUF | 39,8B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (GGUF) |
| DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 | 40B (según nombre del modelo; no verificado) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas específicas de seguridad en C/Rust/OSINT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: como cualquier LLM, puede generar código inseguro, referencias inexistentes o análisis erróneos; el código y las reglas generadas deben revisarse antes de producción.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; el ajuste sobre 12.000 muestras puede introducir sesgos de dominio y de idioma.
- Cobertura lingüística limitada a ucraniano, inglés y ruso; el rendimiento en castellano u otros idiomas no está documentado.
- El modelo base está etiquetado como "Uncensored" y "Heretic": conviene evaluar los filtros de seguridad del modelo base antes de exponerlo en aplicaciones de cara al usuario.
- La licencia Apache-2.0 del repositorio aplica a los pesos publicados, pero conviene verificar las condiciones del modelo base antes de redistribuir o usar comercialmente.
- La longitud de contexto efectiva no está documentada; el entrenamiento usó `max_seq_len = 1536`, lo que sugiere que el ajuste se hizo con secuencias relativamente cortas.
- El alcance del recuento de parámetros no está verificado por la plataforma y los números de parámetros provienen de la model card.
- Repositorio sin descargas ni likes en el momento de la consulta: madurez y soporte de la comunidad no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Orbizer/Arbuzer.gpt-40B-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2
- Repositorio del proyecto: https://github.com/Orbizer/Arbuzer.gpt
- Documentación de Ollama: no disponible (no incluida en la información proporcionada)
