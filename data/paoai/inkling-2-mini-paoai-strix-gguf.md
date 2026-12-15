# PaoAI/Inkling-2-Mini-PaoAI-STRIX-GGUF

## Resumen

Inkling-2-Mini-PaoAI-STRIX-GGUF es una cuantización comunitaria en formato GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por PaoAI y optimizada específicamente para el acelerador integrado AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151). El modelo base es un MoE híbrido de 26.400 millones de parámetros físicos con 5.400 millones de parámetros activos efectivos, atención híbrida de ventana deslizante más atención global con sesgo relativo, y capacidades de visión (pipeline image-text-to-text). El repositorio ofrece dos niveles de cuantización del tronco (STRIX-NVFP4-1.0 de 17,63 GB y STRIX-Q3-1.0 de 13,58 GB), dos drafters para decodificación especulativa (DFlash2-Q4_K_M y DSpark-Q8_0) y un proyector multimodal mmproj-F16.

La relevancia de esta publicación radica en que habilita contexto de 262.144 tokens (256K) en equipos con 32 GB de memoria unificada sin swap, algo inviable con llama.cpp estándar (timeout a partir de 64K por complejidad O(N²) en el prefill). El autor reporta un motor propio sellado (ghcr.io/guevae2/paoai-engine:2.2.0) con kernels específicos para gfx1151 y decodificación especulativa sin deriva del muestreador. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención de ventana deslizante + atención global con sesgo relativo; multimodal (visión) |
| Parámetros totales | 26,4B (físicos) |
| Parámetros activos | 5,4B (efectivos, bucleado) |
| Longitud de contexto | 262.144 tokens (256K), calificado por el autor |
| Tipos de cuantización | NVFP4 (L0-19 passthrough) + Q8_0/MXFP8 (L20-23) + F32 (loop/conv/norm/sink) en STRIX-NVFP4-1.0; Q3 en STRIX-Q3-1.0; drafters Q4_K_M y Q8_0; mmproj F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 32,7 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 26,4B parámetros físicos con 5,4B activos en configuración de bucle ("looped MoE"), combinando atención de ventana deslizante con atención global de sesgo relativo. Esta combinación busca equilibrar coste computacional y alcance de contexto largo. El componente multimodal se materializa mediante un proyector mmproj-F16.gguf (0,64 GB) que permite entrada image-text-to-text.

La cuantización de PaoAI aplica un esquema asimétrico por capas: NVFP4 nativo en las capas L0-19, Q8_0/MXFP8 en L20-23, y F32 para los módulos de bucle, convolución, normalización y sink. Se acompaña de decodificación especulativa "lossless" mediante dos drafters alternativos (DFlash2-Q4_K_M de 0,30 GB y DSpark-Q8_0 de 0,50 GB), con verificación que el autor reporta como libre de deriva del muestreador (0,000000). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think, según la model card).
- Generación y edición de código (el autor reporta picos de 70,5 t/s en código y 92,7 t/s en edición a temperatura 0).
- Comprensión de imágenes (pipeline image-text-to-text con mmproj-F16).
- Decodificación especulativa con drafters DFlash2 y DSpark para acelerar la generación.
- Contexto largo calificado hasta 262.144 tokens (prueba needle PASS a 256K).
- Soporte de cuantización NVFP4 nativa para gfx1151.
- No se menciona soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Asistencia de código en IDE sobre PC Strix Halo: el modelo mantiene 63,2 t/s en código a 64K y 44,0 t/s a 256K, lo que permite integrarlo en flujos de autocompletado y edición con contexto de repositorio completo sin salir del equipo local.
- Análisis de documentos largos con imágenes: la ventana de 256K junto con el proyector multimodal permite procesar informes extensos con figuras, tablas o capturas en una sola pasada, algo útil para auditoría documental local.
- Edición de código en lote (edit bursts): el autor reporta 92,7 t/s a temperatura 0 en tareas de edición a 8K, adecuado para pipelines de refactorización automática por lotes.
- Despliegue en estación de trabajo única de 32 GB: con STRIX-Q3-1.0 + DFlash2 el conjunto ocupa aproximadamente 19 GiB, permitiendo multitarea (navegador, IDE) en el mismo equipo sin swap.
- Razonamiento con modo think para tareas de planificación: el tier NVFP4 reporta 43,6 t/s en carga "Think" a 8K, útil para agentes locales de planificación de tareas.
- Procesamiento de contexto muy largo en local (needle a 256K PASS): escenarios de recuperación de información en corpus extensos sin depender de APIs externas, con 1.098,6 t/s de prefill y 20,1 t/s de generación.
- Inferencia en contenedor sellado: el motor paoai-engine:2.2.0 permite empaquetar el modelo con kernels gfx1151 específicos para despliegues reproducibles.

## Benchmarks y rendimiento

El autor publica mediciones propias en Strix Halo de 128 GB (gfx1151, 120 W STAPM, GPU-only, -c 262144 -b 2048 -ub 2048, DFlash2 n_max=5, temp=1.0). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Contexto / carga | STRIX-NVFP4-1.0 + DFlash2 (Q8_0 KV) | STRIX-Q3-1.0 + DFlash2 (Q8_0 KV) |
|---|---|---|
| 8K prosa (pp / tg) | 1.901,8 / 42,3 t/s | 1.543,9 / 36,2 t/s |
| 8K código (pp / tg) | 1.655,0 / 41,7 t/s | 1.379,0 / 35,5 t/s |
| 8K edición (pp / tg) | 1.567,6 / 85,3 t/s | 1.281,6 / 86,9 t/s |
| 8K think (pp / tg) | 1.826,3 / 43,6 t/s | 1.492,1 / 45,4 t/s |
| 64K needle (pp / tg) | 1.629,0 / 28,8 t/s | 1.359,2 / 25,0 t/s |
| 256K (pp / tg) | 1.098,6 / 20,1 t/s | 960,8 / 14,1 t/s |
| KLD vs BF16 (Q8 KV / F16 KV) | 0,003119 / 0,002907 | 0,014560 / 0,014709 |
| Same Top-1 (Q8 / F16) | 97,85% / 97,92% | 95,13% / 95,14% |

Comparativa del autor frente a llama.cpp estándar (STRIX-NVFP4-1.0 + DFlash2 vs stock NVFP4):

| Profundidad | Stock llama.cpp (pp / tg) | PaoAI engine-inkling2 (pp / tg) | Aceleración pp | Aceleración tg |
|---|---|---|---|---|
| 8K prosa | 584,7 / 32,7 | 1.901,8 / 42,3 | 3,25× | 1,29× |
| 64K | 183,8 / 13,5 | 1.629,0 / 28,8 | 8,86× | 2,13× |
| 256K | Timeout (>1,1 h) | 1.098,6 / 20,1 | Desbloqueado | Desbloqueado |

Picos a temperatura 0 en NVFP4-1.0 (Q8_0 KV): 70,5 t/s en código 8K, 92,7 t/s en edición 8K, 63,2 t/s en código 64K, 44,0 t/s en código 256K.

## Requisitos de hardware

- Memoria para STRIX-NVFP4-1.0 + DFlash2 + visión + KV Q8_0 a 256K: aproximadamente 23,0 GiB; el autor lo verifica en Strix Halo de 32 GB con MemorySwapMax=0 y swap=0B.
- Memoria para STRIX-Q3-1.0 + DFlash2 + visión + KV Q8_0 a 256K: aproximadamente 19,0 GiB.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). No se mencionan GPU NVIDIA ni Apple Silicon como plataformas validadas.
- Equipos recomendados: Strix Halo de 32, 64 o 128 GB; en 64 GB el autor recomienda NVFP4-1.0 con KV Q8_0 por defecto.
- Opción de NPU: prefill opt-in XDNA2 con ganancia de +1,5-3,9% en pruebas ABBA a 120 W (2.008 pp a 8K, 1.648,5 pp a 64K, +192 MHz de reloj GPU).
- Motor de despliegue: contenedor ghcr.io/guevae2/paoai-engine:2.2.0 (fuente privada). El formato GGUF es compatible con llama.cpp, pero las cifras de contexto 256K y las aceleraciones reportadas dependen del motor propietario.
- Latencia y throughput: ver tabla de benchmarks; el prefill a 256K es de 1.098,6 t/s (NVFP4) y el decode de 20,1 t/s.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de la misma categoría en la información proporcionada. El único punto de referencia publicado es llama.cpp estándar con el mismo modelo cuantizado en NVFP4 (ver tabla de benchmarks), donde el motor de PaoAI reporta 3,25× en prefill a 8K y desbloqueo de 256K. No se han facilitado datos de alternativas como Qwen, Llama o DeepSeek para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; no hay evidencia de rendimiento multilingüe.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo base entrenado sin información pública de alineación, el riesgo de sesgo y alucinación es no evaluable.
- Riesgo de alucinación: no hay benchmarks de fiabilidad factual publicados.
- Dependencia del motor: las prestaciones de 256K y las aceleraciones reportadas requieren el contenedor paoai-engine:2.2.0, cuya fuente es privada; con llama.cpp estándar el contexto largo es inviable según el propio autor.
- Calidad de cuantización: Q3-1.0 presenta KLD de 0,014560 frente a 0,003119 de NVFP4-1.0 y 95,13% de Same Top-1 frente a 97,85%; puede degradar tareas sensibles.
- Licencia: Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero el autor indica que esta cuantización comunitaria no está afiliada a Thinking Machines Lab.
- Hardware: optimizado exclusivamente para gfx1151 (Strix Halo); no hay validación en otras GPU.
- Fecha de creación del repositorio: 2026-12-10, según los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Inkling-2-Mini-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor (contenedor): ghcr.io/guevae2/paoai-engine:2.2.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
