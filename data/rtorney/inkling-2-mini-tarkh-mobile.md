# RTorney/Inkling-2-Mini-Tarkh-Mobile

## Resumen

Inkling-2-Mini-Tarkh-Mobile es una cuantización GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario RTorney bajo el marco de trabajo Tarkh `v1.1.0` y su motor de inferencia `quanta_core`. El objetivo es ejecutar un modelo de aproximadamente 26.070 millones de parámetros en smartphones Android de gama alta (ARM64, Snapdragon 8 Gen 3, 12 GB o más de RAM) manteniendo una ventana de contexto de hasta 128K tokens con la caché KV en RAM y sin volcado a disco.

La ficha técnica del autor está orientada a despliegue on-device: incluye variantes cuantizadas muy agresivas (PureQ2, Turbo AllQ2Core, Prism-Max K6) con tamaños de 3,17 a 7,26 GiB, cabezas de decodificación especulativa EAGLE-3 de 27,3 MiB alineadas y un servidor HTTP local en el puerto 8080. El modelo es relevante porque demuestra que un transformer denso de 26B puede caber y generar a velocidades de 20 a 33 tok/s en un Galaxy S24 Ultra, algo impensable con cuantizaciones convencionales.

La licencia es Apache 2.0 y los idiomas declarados son inglés, francés, alemán, español, chino y multilingüe. El repositorio ocupa 87,7 GB y acumula 13.091 descargas, aunque solo 1 like, lo que sugiere interés práctico más que validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Inkling-2-Mini); inferencia mediante `quanta_core` con decodificación especulativa EAGLE-3 |
| Parámetros totales | 26.070.390.272 (26,07B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens (128K) con caché KV Q4_0 residente en RAM |
| Tipos de cuantización | PureQ2 + Q4 (K=4, 48E), AllQ2Core (K=4), Prism-Max K6; caché KV Q4_0; cabezas EAGLE-3 en Q4_0 |
| Idiomas soportados | en, fr, de, es, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes Mobile, Turbo, Prism-Max) + binarios EAGLE-3 `.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 26,07B parámetros. La model card no documenta la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO o etapas de alineación. Tampoco se especifica si emplea atención lineal, SSM o arquitectura híbrida; la información disponible solo describe el proceso de cuantización y el runtime de inferencia.

La innovación técnica de esta publicación no está en el entrenamiento sino en el despliegue: el autor aplica cuantización selectiva por capas (PureQ2 en la mayoría de matrices, Q4 en capas críticas, K=4 expertos activos de 48), una caché KV en Q4_0 que ocupa 1,27 GiB a 128K tokens, y cabezas de decodificación especulativa EAGLE-3 de 27,3 MiB alineadas con cada variante. El motor `quanta_core` usa prefill híbrido Adreno 750 + CPU con instrucciones ARMv8.6 `i8mm` SMMLA y tiling L1D, logrando 41,9 tok/s de prefill con un prompt de 256 tokens en un Galaxy S24 Ultra.

## Capacidades

- Generación de texto conversacional multilingüe (en, fr, de, es, zh).
- Razonamiento y respuesta multi-turno con contexto largo de hasta 128K tokens.
- Decodificación especulativa EAGLE-3 para acelerar la generación (hasta 33,62 tok/s en la variante PureQ2).
- Servidor HTTP local (`--port 8080`) para integración con aplicaciones Android.
- Inferencia on-device sin conexión, con caché KV residente en RAM.
- Compatible con endpoints (`endpoints_compatible` según tags).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistentes conversacionales offline en Android: el modelo corre íntegramente en el teléfono con 128K de contexto, permitiendo conversaciones largas sin enviar datos a la nube y sin depender de conectividad.
- Resumen y análisis de documentos extensos en movilidad: con 131.072 tokens de ventana y caché KV de 1,27 GiB, se pueden procesar contratos, informes o hilos de correo completos en un dispositivo de 12 GB de RAM.
- Traducción y redacción multilingüe en campo: los idiomas declarados (en, fr, de, es, zh) cubren escenarios de viaje, atención a clientes internacionales o documentación técnica sin conexión.
- Prototipado de agentes locales: el servidor HTTP en el puerto 8080 permite que apps Android consuman el modelo mediante API local, útil para demos de asistentes personales o automatización de tareas.
- Investigación en eficiencia de inferencia: las variantes PureQ2, Turbo y Prism-Max permiten estudiar el compromiso entre calidad (KLD 0,483 vs 0,597) y velocidad (26,35 vs 31,93 tok/s) en hardware móvil.
- Despliegue en tablets y dispositivos de 16 GB o más: la variante Prism-Max K6 (7,26 GiB) ofrece mayor fidelidad para tareas de razonamiento que requieren más precisión que las variantes Q2.
- Evaluación de decodificación especulativa: los binarios EAGLE-3 de 27,3 MiB permiten medir el impacto de las cabezas draft en latencia y throughput sobre ARM64.

## Benchmarks y rendimiento

Datos publicados por el autor en Samsung Galaxy S24 Ultra con `quanta_core v1.1.0`:

| Variante | Tamaño | KLD vs profesor | Top-1 ciego | 1 token (`-t 6`) | Con EAGLE-3 | 128K puro (0 spill) |
|---|---:|---:|---:|---:|---:|---:|
| PureQ2-Q4-K4-PV2 | 3,27 GiB | 0,483 | 74,1% | 26,35 tok/s | 22,5 – 33,62 tok/s | 20,34 tok/s |
| Turbo-AllQ2Core-K4-PV2 | 3,17 GiB | 0,597 | 70,9% | 31,93 tok/s | 25,5 – 32,03 tok/s | 22,20 tok/s |
| Prism-Max-K6 | 7,26 GiB | Mayor fidelidad (sin cifra) | No disponible | No disponible | No disponible | No disponible |

Prefill en S24 Ultra: 41,9 tok/s con prompt de 256 tokens. A 131.072 tokens, la caché KV Q4_0 ocupa 1,27 GiB con 0,0 MiB de volcado a disco y 4,8 GiB de RAM libres en un teléfono de 12 GB.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,17 a 3,27 GiB para variantes Q2 en teléfonos de 12 GB; 7,26 GiB para Prism-Max en dispositivos de 16 GB o más.
- Caché KV a 128K: 1,27 GiB adicionales en Q4_0 residente en RAM.
- GPU/dispositivo recomendado: Snapdragon 8 Gen 3 (Adreno 750) con 12 GB o más de RAM; el benchmark de referencia es un Samsung Galaxy S24 Ultra.
- ¿Cabe en GPU de consumo? No aplica: el despliegue objetivo es ARM64 móvil, no GPU de escritorio. No se documenta compatibilidad con RTX 4090, A100 o H100.
- Opciones de despliegue: `quanta_core` / Tarkh `v1.1.0` (APK Android ARM64 y servidor USB-C); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,34 a 33,62 tok/s de generación según variante y uso de EAGLE-3; 41,9 tok/s de prefill con prompt de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Inkling-2-Mini-Tarkh-Mobile | 26,07B | 128K | Apache 2.0 | GGUF en HF | Optimizado para ARM64 móvil con EAGLE-3 |
| Inkling-2-Mini (base) | 26,07B | No disponible | No disponible | HF (`thinkingmachines/Inkling-2-Mini`) | Pesos originales sin cuantizar |
| Qwen4-35B-A3B-Tarkh-Mobile-GGUF | 35B (A3B) | No disponible | No disponible | GGUF en HF (`RTorney/...`) | Alternativa del mismo autor, 57,99 tok/s prefill en S24 Ultra |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones Q2 introducen pérdida de calidad medible: KLD de 0,483 (PureQ2) y 0,597 (Turbo) frente al profesor, con Top-1 ciego de 74,1% y 70,9% respectivamente.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad.
- El rendimiento está medido exclusivamente en un Galaxy S24 Ultra; en otros dispositivos ARM64 los valores pueden diferir sustancialmente.
- La variante Prism-Max no publica métricas de velocidad ni calidad, solo "mayor fidelidad".
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio; no asumir estas capacidades en producción.
- La model card no describe sesgos conocidos ni composición del dataset de entrenamiento del modelo base.
- El repositorio tiene 1 like frente a 13.091 descargas: validación comunitaria muy limitada.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El despliegue requiere el runtime propietario `quanta_core` / Tarkh, no compatible con ecosistemas estándar como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Tarkh: https://github.com/RubenTorney/tarkh
- Última release Tarkh (APK Android): https://github.com/RubenTorney/tarkh/releases/latest
- Modelo hermano Qwen4-35B-A3B-Tarkh-Mobile-GGUF: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Perfil del autor: https://huggingface.co/RTorney
