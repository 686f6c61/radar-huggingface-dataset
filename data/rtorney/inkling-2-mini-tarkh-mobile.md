# RTorney/Inkling-2-Mini-Tarkh-Mobile

## Resumen
Inkling-2-Mini-Tarkh-Mobile es una distribución cuantizada en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por RTorney dentro del ecosistema Tarkh / quanta_core. Su objetivo es ejecutar un modelo de aproximadamente 26.000 millones de parámetros en dispositivos con recursos limitados: smartphones Android con 6-16 GB de RAM, Raspberry Pi 5, Apple Silicon y GPUs de escritorio, manteniendo una ventana de contexto de hasta 128K tokens sin spill a disco.

La relevancia de esta ficha reside en el trabajo de compresión agresiva y en las técnicas de aceleración incorporadas: cuantización Q2/Q4 con mezcla de expertos podada (48E sobre 128E), cabezas de decodificación especulativa EAGLE-3 y LoRA de auto-especulación (self-speculative), además de compatibilidad con endpoints. El modelo base es de tipo MoE (según la nomenclatura de expertos de la model card), con licencia Apache 2.0 y soporte multilingüe declarado (en, fr, de, es, zh).

La ficha describe las variantes publicadas (v3-Turbo, v3-Mobile y Prism-Max), sus métricas de rendimiento medidas en hardware concreto y las limitaciones prácticas para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según nomenclatura de expertos (48E/128E) de la model card |
| Parametros totales | 26.070.390.272 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (131.072) con KV cache Q4_0 residente en RAM |
| Tipos de cuantizacion | Q2 (PureQ2, AllQ2Core), Q4_0 (KV cache y cabezas EAGLE-3), Q8_0 (pack LoRA self-spec), imatrix |
| Idiomas soportados | en, fr, de, es, zh (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes .gguf), cabezas .bin y packs .pack |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repo | 87,7 GB |
| Fecha de creacion | 2026-11-30 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) según la terminología de la model card (128 expertos en la variante completa, 48 en las variantes podadas). RTorney no entrena desde cero: parte de los pesos oficiales de thinkingmachines/Inkling-2-Mini y aplica un pipeline de cuantización y poda de expertos. Las variantes v3-Turbo y v3-Mobile reducen a 48 expertos con K=4 (62,5 % de poda), mientras que Prism-Max conserva los 128 expertos con K=6 (0 % de poda).

La innovación técnica destacable es la decodificación especulativa: cabezas EAGLE-3 + Hot-16k de 27,3 MiB emparejadas con cada variante, y packs LoRA de auto-especulación (1-pass, sin duplicación) convertidos desde tarat122/inkling-selfspec-p1-draft, con tasas de aceptación del 89,5 % en matemáticas y 92,6 % en código (100 % bit-exact, 83,5 % en S24 Ultra). También se documenta un bloqueo de RAM no swappable vía Vulkan KGSL (`--vk-lock`) y rollback bit-exacto de KV en ventana deslizante (SWA). No se dispone de información sobre el número de tokens de entrenamiento ni sobre el dataset del modelo base.

## Capacidades
- Generación de texto conversacional multilingüe (en, fr, de, es, zh).
- Razonamiento y matemáticas: la model card reporta tasas de aceptación de auto-especulación del 89,5 % en tareas de matemáticas.
- Generación de código: 92,6 % de aceptación en tareas de código con el pack self-spec.
- Decodificación especulativa con cabezas EAGLE-3 y LoRA self-spec (opt-in con `--self-spec-lora`).
- Servidor HTTP compatible con endpoints (`--server --host --port`).
- Soporte de contexto largo de 128K con KV cache Q4_0 residente en RAM (0 MiB de spill).
- Capacidades de agente y multi-step reasoning: no confirmadas explícitamente en la información disponible.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso
- Asistente conversacional en smartphone Android: desplegar la variante v3-Mobile (3,27 GiB) en un dispositivo de 8-12 GB de RAM permite conversaciones multi-turno con contexto de hasta 128K tokens sin salir del dispositivo, con 16,2-37,1 tok/s según longitud de contexto.
- Inferencia en Raspberry Pi 5 (16 GB): la variante Prism-Max (7,26 GiB, 0 % poda) cabe en Pi 5 con 16 GB y ofrece la mejor calidad relativa (KLD 0,098, Top-1 89,6 %), adecuada para prototipos y estaciones de desarrollo de bajo consumo.
- Servidor local de endpoints: arrancar `quanta_core --server` en un portátil o mini-PC ARM64 expone una API HTTP compatible con endpoints para integrar el modelo en herramientas de desarrollo sin depender de la nube.
- Aceleración de generación en GPU: usar las cabezas EAGLE-3 o el pack LoRA self-spec en backends GPU, donde la model card reporta aceleraciones de 1,8-2,0×, útil para reducir latencia en tareas de código y matemáticas.
- Evaluación de cuantización agresiva: investigadores pueden comparar v3-Turbo (Q2, KLD 0,597) frente a Prism-Max (K=6, KLD 0,098) para medir la degradación por poda de expertos en un modelo MoE de 26 B.
- Despliegue en Apple Silicon y GPUs de escritorio: la variante Prism-Max en un RTX 3090 alcanza 1.207 tok/s en prefill (pp426) y 61,7 tok/s en generación (tg128), adecuada para entornos de escritorio con requisitos de calidad alta.
- Investigación de decodificación especulativa: los packs self-spec (16,6-31,3 MiB) permiten reproducir experimentos de auto-especulación con rollback bit-exacto en hardware móvil.

## Benchmarks y rendimiento

| Variante | Tamano | KLD ciego 100ch / Top-1 | S24 Ultra 4K (B=1 / EAGLE-3 / pp256) | S24 Ultra 64K / 128K | RTX 3090 (pp426 / tg128) |
|---|---|---|---|---|---|
| v3-Turbo-48E-AllQ2Core-K4 | 3,17 GiB | 0,597 / 70,9 % | 28,5 / 22,8 / 36,1 tok/s | 16,4 / 19,3 tok/s (5,18 GiB libres) | 1.411 / 69,9 tok/s |
| v3-Mobile-48E-PureQ2-Q4-K4 | 3,27 GiB | 0,483 / 74,1 % | 24,3 / 20,2 / 37,1 tok/s | 14,4 / 16,2 tok/s (4,97 GiB libres) | 1.411 / 67,8 tok/s |
| Prism-Max-K6 | 7,26 GiB | 0,098 / 89,6 % (K=8: 0,081 / 90,5 %) | excede el límite de 12 GB Android | solo 16 GB+ | 1.207 / 61,7 tok/s |

Datos adicionales: el pack self-spec LoRA alcanza 89,5 % (136/152) de aceptación en matemáticas y 92,6 % (125/135) en código, con 83,5 % en S24 Ultra. A 131.072 tokens, la KV cache Q4_0 ocupa 1.269,5 MiB con 0,0 MiB de spill y deja 4,97-5,18 GiB libres en un Galaxy S24 Ultra de 12 GB (carga en frío de 0,22-0,32 s, majflt = 0). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: v3-Turbo 3,17 GiB, v3-Mobile 3,27 GiB, Prism-Max 7,26 GiB de pesos; a 128K de contexto, sumar 1.269,5 MiB de KV cache Q4_0.
- Smartphones: 6-12 GB de RAM para v3-Turbo (máxima velocidad y 128K), 8-12 GB para v3-Mobile (mejor calidad compacta); 16 GB+ para Prism-Max.
- Raspberry Pi 5: solo Prism-Max con 16 GB de RAM.
- GPU de escritorio: RTX 3090 verificada (pp426 / tg128); otras GPUs no verificadas en la información disponible.
- Cabe en GPU consumer: sí, las variantes de 3,17-3,27 GiB caben en GPUs con 8 GB o más; Prism-Max requiere 8 GB+ de VRAM libre.
- Opciones de despliegue: quanta_core / Tarkh v1.3.1 (APK Android de 19,7 MB, binario ARM64, servidor HTTP con endpoints compatibles); vLLM, llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: S24 Ultra a 4K: 28,5 tok/s (Turbo) y 24,3 tok/s (Mobile) en B=1; a 128K: 19,3 y 16,2 tok/s respectivamente; RTX 3090: 69,9 y 67,8 tok/s en tg128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Tarkh-Mobile (esta ficha) | 26,07 B (MoE) | 128K | Apache 2.0 | GGUF en HF + app Tarkh | Optimizado para ARM64/Android con cuantización Q2/Q4 y self-spec |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF | 15 B (A2.5B activos) | no disponible | no disponible | GGUF en HF (mismo hub Tarkh) | Alternativa del mismo autor, 0 % pruned |
| Qwen4-35B-A3B-Tarkh-Mobile-GGUF | 35 B (A3B activos) | no disponible | no disponible | GGUF en HF (mismo hub Tarkh) | Alternativa del mismo autor, mayor tamaño |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Pesos originales en HF | Modelo sin cuantizar del que deriva esta ficha |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las variantes podadas (48E, K=4) degradan la calidad respecto al modelo completo: KLD de 0,483-0,597 frente a 0,098 de Prism-Max; la poda del 62,5 % de expertos puede afectar a tareas de razonamiento complejo.
- Las cifras de rendimiento están medidas en hardware concreto (Galaxy S24 Ultra, RTX 3090, Raspberry Pi 5); no son extrapolables a otros dispositivos sin verificación.
- La auto-especulación LoRA está desactivada por defecto en móviles con CPU (opt-in) porque el lm_head completo de 247 MiB por draft y el fanout MoE de 4-5× penalizan en CPUs limitadas por ancho de banda.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la calidad solo se documenta vía KLD y tasas de aceptación de especulación.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base thinkingmachines/Inkling-2-Mini, no evaluados aquí.
- Licencia Apache 2.0 permite uso comercial, pero las cabezas EAGLE-3 y los packs self-spec derivan de terceros (tarat122/inkling-selfspec-p1-draft) y deben verificarse sus términos por separado.
- El repo ocupa 87,7 GB; la descarga completa no es viable en muchos entornos móviles y conviene descargar solo la variante necesaria.
- La app Tarkh v1.3.1 está orientada a Android y ARM64; el soporte en otras plataformas depende del binario quanta_core, no verificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Tarkh: https://github.com/RubenTorney/tarkh
- Releases de Tarkh (APK v1.3.1): https://github.com/RubenTorney/tarkh/releases/latest
- Guía de configuración de la app: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor de cómputo USB-C/Bluetooth: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Variante MiniCPM5-15B-A2.5B: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Variante Qwen4-35B-A3B: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Draft LoRA self-spec: https://huggingface.co/tarat122/inkling-selfspec-p1-draft
- Writeup de self-spec: https://huggingface.co/spaces/tarat122/inkling-selfspec
