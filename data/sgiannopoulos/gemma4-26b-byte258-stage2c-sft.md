# sgiannopoulos/gemma4-26b-byte258-stage2c-sft

## Resumen

`sgiannopoulos/gemma4-26b-byte258-stage2c-sft` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre `google/gemma-4-26B-A4B-it`, un modelo base de tipo Mixture-of-Experts con 25.806.837.326 parámetros totales. Lo desarrolla el usuario sgiannopoulos en el contexto de la competición "white-circle-halo", y su propósito es muy específico: enseñar al modelo a escribir ficheros binarios ejecutables en formato ELF64 mediante un razonamiento intermedio a nivel de byte ("inline-byte CoT") y, además, ampliar el vocabulario con 258 tokens de byte hasta `vocab_size=262464`.

El modelo parte de la base de puente de bytes `gxenos/gemma4-26b-byte258-stage2a` y se entrena con la herramienta Halo 1.3.0 (`whitehalo.sft`, BF16, 2 épocas) sobre el dataset `sgiannopoulos/halo-binary-stage2c-inline-sft` (10.636 filas de entrenamiento, 24,38M tokens, 100% verificado bit-exacto y sin solapamiento con el conjunto de evaluación). Es relevante porque aborda una tarea poco habitual en modelos de lenguaje —generación de binarios ejecutables válidos— y publica métricas de evaluación sobre 260 tareas con un 64% fuera de distribución.

Los resultados son modestos pero medibles: Pass@1 global del 8,46% frente al 4,62% de la línea base RL de un solo turno, y una tasa de ELF64 válido del 95,38%. La licencia es Apache 2.0 y el repo ocupa 51,6 GB en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (MoE, según el modelo base `google/gemma-4-26B-A4B-it`) |
| Parámetros totales | 25.806.837.326 |
| Parámetros activos | no disponible (el sufijo A4B del base sugiere ~4B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 262.464 tokens (base + 258 tokens de byte) |
| Modelo base | gxenos/gemma4-26b-byte258-stage2a (a su vez derivado de google/gemma-4-26B-A4B-it) |
| Dataset de SFT | sgiannopoulos/halo-binary-stage2c-inline-sft (10.636 filas / 24,38M tokens) |
| Herramienta de entrenamiento | Halo 1.3.0 (whitehalo.sft) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Gemma 4 de Google en su variante `26B-A4B-it`, es decir, un transformer con mezcla de expertos según la nomenclatura del modelo base. Sobre esa base se aplica una modificación de tokenizador: se añaden 258 tokens de byte para alcanzar un vocabulario de 262.464 entradas, lo que permite al modelo emitir secuencias de bytes de forma explícita y verificar copias exactas durante el razonamiento.

El entrenamiento es un SFT de parámetros completos en BF16 durante 2 épocas, arrancando desde el checkpoint de puente de bytes Stage 2a (no desde el modelo original de Google). El dataset de 24,38M tokens está compuesto íntegramente por ejemplos de "inline-byte CoT" verificados bit a bit, es decir, cadenas de razonamiento en las que el modelo intercala bytes concretos antes de producir el binario final. No se menciona RLHF ni DPO en esta etapa; el autor la describe como SFT puro. La innovación técnica destacable es la combinación de vocabulario extendido con byte tokens y un formato de CoT que obliga a copiar exactamente los bytes intermedios (la métrica "CoT Exact Copy" alcanza 1,0 cuando ambos extremos son válidos).

## Capacidades

- Generación de ficheros binarios ELF64 ejecutables: el modelo produce binarios con una tasa de validez del 95,38% en el conjunto de evaluación.
- Razonamiento intermedio a nivel de byte ("inline-byte CoT"): genera cadenas de pensamiento que incluyen bytes literales y puede copiarlos de forma exacta (parse estricto del 93,46%).
- Escritura de código y procedimientos: tareas de tipo "procedural" y "codex" dentro del benchmark Halo.
- Razonamiento matemático básico: en una prueba de 100 ítems de GSM8K obtiene 0,9 (partiendo de 0,97 en la inicialización, por lo que hay una ligera degradación).
- Capacidades heredadas del modelo base Gemma 4 (conversación, instrucciones), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y multi-step reasoning: no documentado más allá del CoT de bytes.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo de razonamiento con etiquetas think implícito en el formato CoT, y emisión de bytes crudos.

## Casos de uso

- Generación automática de binarios pequeños: el modelo puede producir ejecutables ELF64 válidos para tareas concretas (por ejemplo, utilidades de línea de comandos mínimas) dentro de un pipeline de compilación asistida, aprovechando su tasa de validez del 95%.
- Investigación en representación de bytes: sirve como banco de pruebas para estudiar cómo un LLM aprende a manipular bytes y a razonar sobre ellos, gracias al vocabulario extendido y al formato CoT verificable.
- Generación de payloads de prueba en seguridad: útil para crear binarios de test controlados en entornos de análisis de malware o fuzzing, siempre en laboratorio aislado.
- Evaluación de técnicas de SFT sobre modelos MoE: el checkpoint permite reproducir el experimento Stage 2c y comparar con la línea base RL de un solo turno.
- Enseñanza de formatos binarios: como herramienta didáctica para explicar la estructura ELF64, ya que el CoT intermedio muestra los bytes paso a paso.
- Prototipado de "byte-level reasoning" en agentes: integrar el modelo en un agente que necesite emitir secuencias binarias exactas (protocolos, cabeceras) y validar la copia bit a bit antes de ejecutar.

## Benchmarks y rendimiento

Evaluación sobre 260 tareas retenidas (64% fuera de distribución), checkpoint `ep2_checkpoint-1744`:

| Métrica | Stage 2c SFT | Línea base RL (Step 3, un turno) |
|---|---:|---:|
| Pass@1 global | 0,0846 (22/260) | 0,0462 |
| Pass@1 procedural (ID / OOD) | 0,22 (1,0 / 0,1136) | 0,1200 |
| Pass@1 codex (ID / OOD) | 0,0 (0,0 / 0,0) | 0,0000 |
| Tasa de ELF64 válido | 0,9538 | 0,8150 |
| Tasa de ejecución limpia | 0,2077 | 0,1350 |
| Fracción media de tests superados | 0,1435 | 0,0660 |
| Objetivo RL medio | 0,2251 | 0,1461 |
| Tasa de truncamiento (max_tokens=5120) | 0,0077 | — |
| CoT parse estricto / copia exacta | 0,9346 / 1,0 | — |
| GSM8K (100 ítems) | 0,9 (inicial 0,97) | — |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51,6 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB.
- En cuantización de 8 bits: alrededor de 26 GB, viable en una RTX 4090 (24 GB) solo con ajustes agresivos o en dos GPU.
- En cuantización de 4 bits: alrededor de 13-15 GB, cabe en GPU de consumo como RTX 4090 o RTX 3090.
- GPU recomendadas: A100 80GB o H100 para BF16 sin cuantizar; RTX 4090/3090 para cuantizaciones de 4-8 bits.
- Opciones de despliegue: no documentadas en la model card; al ser safetensors de un modelo Gemma 4, en principio compatible con vLLM, TGI o llama.cpp si se generan los GGUF correspondientes (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 ELF64 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| sgiannopoulos/gemma4-26b-byte258-stage2c-sft | 25,8B | no disponible | 0,0846 | Apache 2.0 | Hugging Face |
| Línea base RL Step 3 (referencia del autor) | no disponible | no disponible | 0,0462 | no disponible | no disponible |
| gxenos/gemma4-26b-byte258-stage2a (base) | 25,8B (estimado) | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it (base original) | 25,8B | no disponible | no disponible | Gemma (no Apache 2.0) | Hugging Face |

No se dispone de comparativas con otros modelos de generación de binarios en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: Pass@1 global del 8,46% y 0% en tareas de tipo codex; no es un modelo fiable para generar binarios en producción sin validación posterior.
- Fuerte caída fuera de distribución: el Pass@1 procedural pasa de 1,0 en distribución a 0,1136 en OOD.
- Degradación en matemáticas: GSM8K baja de 0,97 a 0,9 respecto a la inicialización, lo que sugiere cierto olvido catastrófico parcial.
- Riesgo de alucinación y de binarios no ejecutables: aunque la tasa de ELF64 válido es alta (95,38%), solo el 20,77% se ejecuta limpiamente.
- Restricciones de licencia: Apache 2.0 sobre el checkpoint, pero el modelo base original es Gemma de Google, cuyos términos pueden aplicar en cascada; conviene revisar la licencia del modelo base antes de uso comercial.
- Idiomas y contexto: no documentados, por lo que no se puede garantizar soporte multilingüe ni ventanas largas.
- Sesgos: no documentados.
- Uso en producción: desaconsejado sin sandboxing estricto, dado que genera y ejecuta binarios; requiere aislamiento y validación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sgiannopoulos/gemma4-26b-byte258-stage2c-sft
- Modelo base (Stage 2a): https://huggingface.co/gxenos/gemma4-26b-byte258-stage2a
- Dataset de SFT: https://huggingface.co/datasets/sgiannopoulos/halo-binary-stage2c-inline-sft
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta Halo 1.3.0: no disponible
- Paper o blog del proyecto: no disponible
