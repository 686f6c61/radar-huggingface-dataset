# RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF es una colección de cuantizaciones GGUF del modelo base `openbmb/MiniCPM5-15B-A2.5B`, publicada por el usuario RTorney bajo el paraguas del proyecto Tarkh. El objetivo es ejecutar un modelo MoE de 15.000 millones de parámetros totales (con unos 2.500 millones activos por token, segun la nomenclatura A2.5B) en teléfonos Android de gama alta con 12 GB de RAM, mediante cuantizaciones agresivas, atención dispersa y bloqueo de memoria no paginable en Vulkan.

La versión alojada en este repositorio corresponde a la rama legacy `v1` (etiquetada como `v1.3.1` en la model card) y se mantiene por compatibilidad hacia atrás. El autor recomienda migrar a la release nativa `.tarkh` Mobile v2, que reduce huella (3,66 GiB en el tier S y 5,65 GiB en el tier L al 96,8% de BF16) e incorpora decodificación especulativa EAGLE-3. La relevancia actual reside en que demuestra que un MoE de 15B puede sostener decodificación a 16K y 32K de contexto en un Galaxy S24 Ultra sin swapping.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base MiniCPM5-15B-A2.5B; detalles internos no disponibles) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B (segun nomenclatura A2.5B del modelo base) |
| Longitud de contexto | No disponible de forma oficial; la model card reporta pruebas a 16K y 32K tokens |
| Tipos de cuantizacion | GGUF híbridas: Hybrid8L-1KChat-v13PV y Hybrid4L-Q4Core-Q2SymExp-PV (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más un safetensors auxiliar de prefetch de 32,5 MiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 160 expertos y aproximadamente 2.500 millones de parámetros activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original.

Las cuantizaciones de Tarkh introducen varias optimizaciones específicas para móvil: poda cero (se conservan los 160/160 expertos), bloques híbridos de mayor precisión en 8 capas críticas (Hybrid-8L) o 4 capas (Hybrid-4L), atención dispersa MSA-2 con caché KV K8V4, y un bloque PerBlockPV con ventana de chat de 1K. La model card reporta una reducción del 31,0% en KLD ciego (de 0,3380 a 0,2332) al pasar de la variante Hybrid-4L a Hybrid-8L, y una mejora de calidad en 5 prompts en vivo de 8,1 a 8,8 sobre 10. También se incluye un prefetcher de expertos de 2 capas en safetensors (32,5 MiB) como complemento opcional.

## Capacidades

- Generación de texto conversacional en modo chat, con pipeline `conversational` declarado en los metadatos.
- Razonamiento y matemáticas: la model card menciona explícitamente "coding, math & 32K quality" como puntos fuertes de la variante Hybrid-8L.
- Generación y depuración de código: se reporta una puntuación de 9,5/10 en depuración de C++ para la variante Hybrid-4L.
- Contexto largo: soporte verificado de hasta 32K tokens con MSA-2 y caché KV K8V4, manteniendo 12,84 tok/s en el Galaxy S24 Ultra.
- Ejecución en dispositivo móvil ARM64 (Android) con aceleración Vulkan y bloqueo de memoria KGSL no paginable.
- Servidor de cómputo accesible por USB-C o Bluetooth, compatible con clientes tipo OpenCode, VS Code o Claude Code.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y agentes: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Asistente de programación en Android: el modelo puede cargarse en un teléfono de 12 GB y usarse como backend de un editor vía servidor USB-C, ofreciendo autocompletado y depuración de C++ con calidad reportada de 9,5/10 en la variante Hybrid-4L.
- Chat local con contexto largo: gracias a los 32K tokens verificados con MSA-2 y K8V4, es adecuado para resumir documentos extensos o mantener conversaciones de muchas vueltas sin salir del dispositivo.
- Inferencia offline en Raspberry Pi 5: la release v2 reporta 25,5 tok/s en Pi 5, lo que permite desplegar asistentes locales en entornos sin conectividad.
- Servidor de cómputo personal por USB-C o Bluetooth: el modo `--server` de `quanta_core` expone una API HTTP en `127.0.0.1:8080` que clientes de escritorio pueden consumir sin necesidad de GPU dedicada.
- Evaluación de cuantizaciones en investigación: las métricas de KLD ciego y calidad en vivo publicadas permiten comparar estrategias de cuantización híbrida en un MoE real.
- Prototipado de agentes móviles: la combinación de MoE con 2,5B activos y 15B totales reduce el coste por token, útil para experimentar con agentes multi-paso en dispositivos con recursos limitados.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en el dispositivo con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del terminal.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a mediciones en vivo en un Samsung Galaxy S24 Ultra con 12 GB de RAM:

| Variante | RAM activa | Poda | KLD ciego | Decode corto (B=1) | Decode 16K / 32K | Calidad 5 prompts |
|---|---:|---:|---:|---:|---:|---:|
| Hybrid8L-1KChat-v13PV | 5,74 GiB (5,88 con `--vk-lock`) | 0% (160E) | 0,2332 | 24,13 tok/s | 15,69 / 12,84 tok/s | 8,8 / 10 |
| Hybrid4L-Q4Core-Q2SymExp-PV | 5,10 GiB | 0% (160E) | 0,3380 | 27,5–29,5 tok/s | 25,5 / 23,9 tok/s | 8,1 / 10 (C++ Debug 9,5/10) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,10 GiB en la variante Hybrid-4L y 5,74 GiB en Hybrid-8L (5,88 GiB con bloqueo Vulkan KGSL).
- Dispositivo de referencia: Samsung Galaxy S24 Ultra con 12 GB de RAM, ejecutando el modelo íntegramente en memoria no paginable (0,0 MiB de swap).
- GPU recomendadas: no se especifican GPU de escritorio; el proyecto está orientado a SoC móviles ARM64 con Vulkan (i8mm y dotprod).
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras; el repo de 11,7 GB contiene múltiples variantes y no un único peso.
- Opciones de despliegue: aplicación Android Tarkh (`Tarkh-v1.3.1-arm64.apk`), CLI `quanta_core` con modo `--server`, y presumiblemente llama.cpp por el formato GGUF (no confirmado en la información).
- Latencia y throughput: 24,13 tok/s en decode corto para Hybrid-8L; 27,5–29,5 tok/s para Hybrid-4L; 15,69 tok/s a 16K y 12,84 tok/s a 32K en Hybrid-8L.
- Release v2 (recomendada por el autor): tier S de 3,66 GiB para teléfonos de 6–8 GB, tier L de 5,65 GiB al 96,8% de BF16, 40,4 tok/s en un teléfono de 12 GB y 25,5 tok/s en Raspberry Pi 5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF (este) | 15B totales / 2,5B activos | Hasta 32K verificado | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-Tarkh-Mobile-GGUF | 35B totales / 3B activos (según nombre) | No disponible | No disponible | GGUF en HF (mismo autor) |
| Inkling-2-Mini (128K) | No disponible | 128K | No disponible | Tarkh Mobile (mismo autor) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | No disponible | Apache 2.0 | Pesos originales en HF |

Los tres primeros comparten el mismo ecosistema Tarkh Mobile; el cuarto es el modelo base sin cuantizar. No se dispone de comparativas con modelos externos al proyecto en la información proporcionada.

## Limitaciones y advertencias

- Repositorio legacy: el autor recomienda explícitamente usar la release v2 nativa (`.tarkh`) por ser más rápida y pequeña; estos GGUF se mantienen solo por compatibilidad.
- Dependencia del runtime Tarkh: las optimizaciones (MSA-2, K8V4, bloqueo KGSL, PerBlockPV) están diseñadas para `quanta_core`; su comportamiento en otros motores GGUF no está garantizado.
- Calidad degradada respecto al modelo base: la cuantización híbrida con Q2 simbólico y bloques de baja precisión implica pérdidas medibles (KLD ciego de 0,2332 en la mejor variante).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de seguridad.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento fuera del inglés o del chino sin validación propia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las dependencias del runtime deben verificarse por separado.
- Hardware muy específico: los benchmarks solo cubren un Galaxy S24 Ultra; el rendimiento en otros SoC puede variar sustancialmente.
- Tool calling y modo agente no documentados: no se debe asumir soporte de function calling sin validación empírica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Release v2 nativa: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-v2
- Repositorio GitHub del proyecto: https://github.com/RubenTorney/tarkh
- Releases de la app Tarkh: https://github.com/RubenTorney/tarkh/releases/latest
- Guía de la aplicación: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor de cómputo USB-C: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Qwen4-35B-A3B-Tarkh-Mobile-GGUF: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Inkling-2-Mini (128K): https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
