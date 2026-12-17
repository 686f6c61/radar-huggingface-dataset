# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una exportación cuantizada de meta-llama/Llama-3.1-8B-Instruct preparada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitectura Tensix, en concreto Blackhole). El modelo emplea formatos de punto flotante por bloques (block-floating-point) propietarios de Tenstorrent, `bfloat8_b` y `bfloat4_b`, empaquetados en *tiles* que encajan directamente con la disposición de memoria de los núcleos Tensix, de modo que el runtime `tensix-runner` puede cargarlos sin reordenaciones costosas.

El problema que resuelve es la brecha entre los modelos Llama 3.1 de 8B parámetros y el hardware de Tenstorrent: aunque el modelo base es estándar, su despliegue eficiente en NPUs Tensix requiere pesos empaquetados y cuantizados en formatos compatibles con `tt-metal`/`ttnn`. Xylolabs publica dos variantes (`bfp4-packed` y `bfp8-packed`) con métricas de divergencia KL frente al modelo en `bf16` y benchmarks de rendimiento y consumo en Blackhole p300c.

Es relevante para desarrolladores que evalúan alternativas a GPU para inferencia de LLM en producción, porque demuestra un pipeline completo de cuantización y empaquetado para un hardware emergente, con datos medidos de rendimiento (hasta 114 tok/s en TP4 con `bfp4-packed`) y consumo energético (1,3 a 2,0 J/token).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con GQA, RoPE y atención con ventana deslizante en capas alternas; pesos empaquetados en tiles Tensix con formatos block-floating-point |
| Parámetros totales | 8B (según el modelo base Llama-3.1-8B-Instruct; no se indica recuento verificado en la ficha) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredado del modelo base Llama 3.1; no se especifica en la ficha de la exportación) |
| Tipos de cuantización | `bfloat8_b` (block-floating-point de 8 bits), `bfloat4_b` (block-floating-point de 4 bits) y `bf16` para capas no cuantizadas; dos carpetas: `bfp8-packed` (atención y MLP en `bfloat8_b`, resto `bf16`) y `bfp4-packed` (gate/up del MLP en `bfloat4_b`, atención, down del MLP y LM head en `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (los declarados en la ficha; el modelo base soporta oficialmente 8 idiomas) |
| Licencia | Llama 3.1 Community License y Acceptable Use Policy |
| Formato de pesos | `safetensors` empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); se pueden desempaquetar a `bf16` para Transformers con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La exportación no reentrena el modelo: parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8B parámetros con atención de consultas agrupadas (GQA), codificación posicional rotatoria (RoPE) y ventana de contexto de 128 000 tokens. Sobre ese modelo base, Xylolabs aplica una cuantización con GPTQ (el repositorio de herramientas se llama `tensix-bfp-gptq`) que produce pesos en formatos block-floating-point propios de Tenstorrent: `bfloat8_b` y `bfloat4_b`. Estos formatos agrupan valores en bloques que comparten un exponente, lo que reduce el rango dinámico necesario por elemento y encaja con la aritmética de los núcleos Tensix.

Los pesos se empaquetan en *tiles* Tensix para que el runtime `tensix-runner` (versión `e4361257` o posterior) los cargue directamente en memoria sin transformaciones. La cuantización se evalúa con divergencia KL frente al modelo en `bf16` sobre 16 056 posiciones de inglés y coreano (WikiText-2 y Wikipedia en coreano): `bfp8-packed` obtiene una KL media de 0,00085 y `bfp4-packed` de 0,02282, lo que cuantifica la pérdida de fidelidad de la variante de 4 bits. No se proporcionan datos sobre el proceso de entrenamiento original de Llama 3.1 (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), heredadas del modelo base Llama 3.1 Instruct.
- Razonamiento, matemáticas y generación de código, con ajuste por instrucciones del modelo base.
- Soporte de tool calling / function calling y uso como agente, según las capacidades de Llama 3.1 Instruct.
- Conversaciones multi-turno con contexto largo (hasta 128 000 tokens en el modelo base).
- Inferencia en NPUs Tensix de Tenstorrent mediante `tensix-runner`, con soporte de paralelismo tensorial (TP2 y TP4) en Blackhole.
- No incluye visión, audio ni modo de razonamiento extendido (etiquetas think); el modelo base es solo texto.

## Casos de uso

- Inferencia de bajo consumo en borde: desplegar Llama 3.1 8B en un TT-QuietBox 2 con Blackhole p300c a 91 W y 60,67 tok/s (un chip, `bfp4-packed`) para asistentes locales con restricciones de energía.
- Servicio de chat multi-turno con contexto largo: aprovechar la ventana de 128 000 tokens del modelo base para atención al cliente o análisis de documentos extensos, con la variante `bfp8-packed` cuando la fidelidad frente a `bf16` sea prioritaria (KL 0,00085).
- Generación de código asistida en entornos con NPU: integrar `tensix-runner` en pipelines de desarrollo para autocompletado y revisión de código, usando tool calling para invocar linters o tests.
- Procesamiento por lotes de textos multilingües: clasificación, resumen y extracción de información en los ocho idiomas soportados, con paralelismo TP2/TP4 para aumentar el throughput (hasta 114,31 tok/s en TP4 con `bfp4-packed`).
- Investigación en cuantización: usar las dos variantes y las métricas KL publicadas como referencia para estudiar el impacto de `bfloat4_b` frente a `bfloat8_b` en tareas downstream.
- Evaluación de hardware alternativo a GPU: comparar energía por token (1,325 J/token en un chip con `bfp4-packed` frente a 2,019 J/token en TP4) para dimensionar clústeres de inferencia.
- Prototipado con Transformers: desempaquetar a `bf16` con `tensix_bfp.packed unpack` y ejecutar el modelo en GPU o CPU para validar prompts antes de pasar a Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3 689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3 630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8 335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3 153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3 848 | 77,30 | 66,96 | 150,6 | 1,710 |

Fidelidad frente a `bf16` (KL media sobre 16 056 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atención, MLP down y LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/NPU: no aplica VRAM de GPU; los pesos ocupan 7,163 GB (`bfp4-packed`) o 9,535 GB (`bfp8-packed`) en memoria Tensix. El tamaño total del repositorio es de 15,6 GB porque incluye ambas carpetas.
- Hardware objetivo: NPUs Tenstorrent Tensix, con benchmarks en Blackhole p300c (TT-QuietBox 2). No se proporcionan datos para Wormhole.
- Configuraciones: 1 chip, 2 chips (TP2) y 4 chips (TP4) para `bfp4-packed`; 1 y 2 chips para `bfp8-packed`.
- Consumo: 88,7 a 91,2 W con un chip; 148,3 a 150,6 W en TP2; 245,8 W en TP4 (frente a un TDP de 180 W por dispositivo).
- Despliegue: `tensix-runner` (`e4361257` o posterior) para ejecución en Tensix; `tensix_bfp.packed unpack` para obtener `bf16` y usar con Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el prefill (pp512) va de 3 153 a 8 335 tok/s y la decodificación (tg128) de 49,31 a 114,31 tok/s según carpeta y número de chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 | 8B | 128 000 (base) | Block-FP empaquetado en tiles Tensix; NPU Tenstorrent | Llama 3.1 Community | Hugging Face (146 descargas, 1 like) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128 000 | `bf16`; GPU/CPU | Llama 3.1 Community | Hugging Face (oficial) |
| Exportaciones GGUF/AWQ/GPTQ de Llama-3.1-8B-Instruct | 8B | 128 000 | Cuantización estándar (4-8 bits); GPU/CPU | Llama 3.1 Community | Múltiples repositorios comunitarios |

La ventaja diferencial de esta exportación es el soporte nativo para NPUs Tensix con métricas de fidelidad y rendimiento publicadas; frente al modelo oficial en `bf16` pierde algo de precisión (KL 0,00085 en `bfp8` y 0,02282 en `bfp4`) pero reduce el tamaño de pesos de ~16 GB a 7,2-9,5 GB. No se dispone de comparativas de rendimiento con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix y el runtime `tensix-runner` `e4361257` o posterior; no se ejecuta directamente en GPU sin desempaquetar a `bf16`.
- La variante `bfp4-packed` introduce una divergencia KL media de 0,02282 frente a `bf16`, unas 27 veces mayor que `bfp8-packed` (0,00085); puede degradar tareas sensibles a la precisión.
- Los benchmarks se limitan a Blackhole p300c con batch 1 y decodificación simple; no hay datos de batch mayor, Wormhole ni cargas de trabajo con tool calling.
- El modelo base Llama 3.1 puede alucinar y presenta sesgos heredados del entrenamiento; la cuantización puede amplificarlos.
- Licencia Llama 3.1 Community: restricciones de uso comercial para empresas con más de 700 millones de usuarios mensuales y obligaciones de atribución ("Built with Llama") y de denominación.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La ficha declara ocho idiomas, pero la evaluación KL solo cubre inglés y coreano; no hay validación publicada en español, hindi, tailandés ni el resto.
- El repositorio pesa 15,6 GB al incluir ambas carpetas; conviene descargar solo la variante necesaria con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y empaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
- Licencia Llama 3.1: `LICENSE` en el repositorio del modelo
- Política de uso aceptable: `USE_POLICY.md` en el repositorio del modelo
