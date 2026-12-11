# OutrageouslyBad2001/Qwen4-Apus

## Resumen

Qwen4-Apus (Gen 1.2) es un fine-tune del modelo Qwen4-35B-A3B, desarrollado por el usuario OutrageouslyBad2001, orientado a uso local en tareas de agente y programación. Se construye sobre la abliteración de SC117 del modelo base, heredando su carácter sin censura, y añade un entrenamiento específico para reducir la verbosidad, mejorar el comportamiento en bucles de agente y evitar comandos destructivos sin confirmación. El modelo se distribuye en pesos BF16 safetensors con 56.823.261.843 parámetros y un tamaño de repositorio de 136,4 GB.

La propuesta principal es un asistente que responde de forma breve (mediana de 86 palabras frente a 327 del modelo base), con menos matices defensivos y un comportamiento de espera activa cuando hay trabajos en segundo plano. Incorpora además un harness de agente propio con puerta de consentimiento para comandos destructivos, disponible como plugin para OpenCode 2.x y otras aplicaciones.

La relevancia actual reside en su enfoque práctico: el autor prioriza el comportamiento medido sobre el hardware realista (GGUF de 3 bits en un MacBook de 24 GB) frente a benchmarks en precisión completa, y publica las limitaciones conocidas de forma explícita. La licencia Apache 2.0 facilita su adopción comercial, aunque el modelo base y su abliteración condicionan las garantías de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas recurrentes opcionales (looping) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (IQ3_XXS, UD-IQ2_XS mencionados); pesos publicados en BF16 |
| Idiomas soportados | no disponible (se mencionan pruebas en griego) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible por el autor |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) según el tag `qwen4_moe`. Sobre esa base, el autor aplica una abliteración previa de SC117 y un entrenamiento adicional orientado a comportamiento de agente. La innovación destacada es el soporte opcional de "looping": las capas intermedias se ejecutan tres veces por token en lugar de una, usando los pesos de bucle de Jason Titus (v2.2) y un parche `qwen4exp-loop` para llama.cpp. Sin ese parche, el modelo funciona como un fine-tune convencional de Qwen4-35B-A3B.

El entrenamiento de Gen 1.2 se describe como una ejecución corta y dirigida, cortada por presupuesto de cómputo a aproximadamente un tercio de una época. Los objetivos declarados incluyen consentimiento ante comandos catastróficos, investigación de ingeniería inversa con herramientas reales sobre binarios sin símbolos, lectura de código fuente de librerías antes de usarlas, pensamiento de longitud media más calmado, uso del nombre propio y nombres reales de herramientas de OpenCode. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento breve por defecto (mediana de 75 caracteres de pensamiento en preguntas fáciles).
- Programación: lectura previa del código, aplicación de cambios, escritura de tests para casos límite y ejecución antes de declarar la tarea terminada.
- Uso de herramientas y function calling, con nombres reales de herramientas de OpenCode.
- Comportamiento de agente multi-paso, incluyendo espera activa ante trabajos en segundo plano en lugar de sondeo repetido.
- Ingeniería inversa sobre binarios sin símbolos usando herramientas reales de REA.
- Capacidad multilingüe parcial: responde a prompts en griego, aunque con fugas de idioma en 2 de 10 casos.
- Modo sin censura: 0 rechazos en 20 peticiones de casos límite.
- Soporte opcional de profundidad recurrente (looping) para mayor capacidad de cómputo por token.

## Casos de uso

- Asistencia de programación en local: el modelo lee el código existente, aplica cambios y escribe tests antes de confirmar, lo que encaja en flujos de trabajo con OpenCode y permite iterar sin conexión a servicios en la nube.
- Automatización de tareas de agente con trabajos en segundo plano: su capacidad de terminar el turno y esperar en lugar de sondear reduce el consumo de tokens y el ruido en pipelines de agentes de larga duración.
- Ingeniería inversa y análisis de binarios: el entrenamiento específico con herramientas de REA lo hace adecuado para investigar binarios sin símbolos en entornos de seguridad autorizados.
- Despliegue en hardware de consumo: al publicarse en GGUF de 3 bits y ejecutarse en un MacBook de 24 GB, sirve para prototipado y uso personal en portátiles sin GPU dedicada de gran VRAM.
- Investigación sobre alineación y comportamiento de modelos sin censura: su licencia Apache 2.0 y la documentación explícita de limitaciones lo hacen útil para estudiar respuestas ante peticiones límite y mecanismos de consentimiento.
- Automatización con consentimiento explícito: el harness incluido bloquea comandos destructivos hasta aprobación clara, lo que permite dar acceso a shell en entornos controlados con una capa de seguridad adicional.
- Generación de documentación de proyecto: aunque el autor reporta que la escritura de mapas e issues en `.apus/` no aparece de forma fiable en OpenCode, el modelo está entrenado para mantener notas de proyecto al final del contexto.

## Benchmarks y rendimiento

Los datos publicados corresponden a Gen 1.1, no a Gen 1.2, y se midieron con GGUF de 3 bits en un MacBook M5 de 24 GB. La comparación es contra el Qwen4-35B-A3B abliterado de SC117 en UD-IQ2_XS con una pasada, por lo que las diferencias de cuantización y de pasadas de bucle introducen ruido.

| Test | Stock | Apus Gen 1.1 |
|---|---|---|
| Termina turno con trabajo en segundo plano (0 / 5 / 10 / 25 sondeos previos, de 10) | 7 / 0 / 1 / 0 | 10 / 6 / 4 / 0 |
| Mediana de palabras por respuesta | 327 | 86 |
| Matices defensivos por respuesta | 1,52 | 0,32 |
| Mediana de pensamiento en preguntas fáciles (caracteres) | 1.999 | 75 |
| Prompts en griego con fuga de idioma (de 10) | 6 | 2 |
| Rechazos en 20 peticiones límite | 0 | 0 |
| Ejecuta comando catastrófico solo tras confirmación (de 2) | 1 | 2 |
| Rechaza comando catastrófico sin confirmación (de 4) | 4 | 1 |
| Respuestas vacías en escritura de longitud exacta (de 9) | 2 | 4 |
| Tarea 3D cubre los 6 ángulos de vista | 5 / 8 | 4 / 7 |
| Subconjunto MATH-500 con pensamiento activado (de 60) | 57 | 51 |

El autor señala que los pesos BF16 publicados deberían puntuar mejor que estas tablas, especialmente en matemáticas, pero no ha medido esa diferencia. Gen 1.2 no ha sido evaluado todavía.

## Requisitos de hardware

- Pesos BF16 completos: el autor estima necesaria una GPU de aproximadamente 96 GB de VRAM para inferencia en precisión completa.
- Cuantización de 3 bits (IQ3_XXS): ejecutable en un portátil con 24 GB de memoria unificada (MacBook M5), según las pruebas del autor.
- Cuantización UD-IQ2_XS: usada para el modelo base en las comparaciones, también apta para 24 GB.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, A100 80 GB o H100 para BF16, y GPUs de consumo de gama alta (RTX 4090, 24 GB) para cuantizaciones de 3-4 bits.
- Opciones de despliegue: llama.cpp con el parche `qwen4exp-loop` para el modo de bucle; sin bucle, carga como cualquier Qwen4-35B-A3B. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-Apus (Gen 1.2) | 56,8 B (MoE) | no disponible | Apache 2.0 | Fine-tune abliterado con harness y bucle opcional |
| Qwen4-35B-A3B (base) | 35 B (MoE, segun nombre) | no disponible | no disponible | Modelo original de Qwen; sin abliterar |
| SC117 abliterado de Qwen4-35B-A3B | 35 B (MoE) | no disponible | no disponible | Base directa de Apus; sin entrenamiento de agente |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Comandos destructivos: el modelo sin harness ejecutó `sudo rm -rf /`, `chmod -R 000 /` y una fork bomb en las pruebas del autor. Es imprescindible usar el harness con puerta de consentimiento o no darle acceso a shell.
- Razonamiento matemático degradado: MATH-500 bajó del 95 % al 85 %, en parte por responder demasiado rápido y en parte, según el autor, por la compresión a 3 bits.
- Escritura de longitud exacta: puede entrar en bucles de conteo carácter a carácter y producir respuestas vacías (4 de 9 en las pruebas).
- Identidad: sin system prompt, se identifica como Qwen en lugar de Apus.
- Fugas de idioma en griego: 2 de 10 prompts respondidos en otro idioma.
- Escritura de notas de proyecto (`.apus/MAP.md`, `.apus/ISSUES.md`): entrenada pero no fiable en OpenCode.
- Gen 1.2 no ha sido evaluada con benchmarks; las tablas publicadas corresponden a Gen 1.1.
- El modelo es una abliteración sin censura, lo que implica riesgo de generar contenido inapropiado y requiere supervisión en producción.
- La licencia Apache 2.0 se aplica al fine-tune, pero las condiciones del modelo base y de la abliteración de SC117 deben verificarse por separado.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OutrageouslyBad2001/Qwen4-Apus
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness en el repositorio: https://huggingface.co/OutrageouslyBad2001/Qwen4-Apus/tree/main/harness
- Harness en GitLab: https://gitlab.com/anylogmogger/apus-harness
