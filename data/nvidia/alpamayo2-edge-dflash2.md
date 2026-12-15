# nvidia/Alpamayo2-Edge-DFlash2

## Resumen

Alpamayo2-Edge-DFlash2 es un modelo borrador (*draft model*) de decodificación especulativa desarrollado por NVIDIA para acelerar la inferencia de `nvidia/Alpamayo2-Edge`, un modelo visión-lenguaje orientado a conducción autónoma y robótica. No es un modelo autónomo: genera bloques de tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de la cadena de razonamiento ("chain of causation") que Alpamayo 2 Edge produce antes de que su experto de acción prediga la trayectoria.

Técnicamente implementa DFlash 2, una arquitectura de *block-diffusion drafter* de cinco capas estilo Qwen3 con 447 millones de parámetros en BF16, que propone bloques de 16 tokens (15 borrador + 1 del objetivo) en una sola pasada. La decodificación es sin pérdida: con verificación voraz, el razonamiento coincide con la salida voraz del modelo objetivo y las trayectorias solo difieren por pequeñas diferencias numéricas.

Su relevancia radica en que permite ejecutar modelos de razonamiento para vehículos autónomos dentro de los límites de cómputo y latencia de hardware embebido, en particular NVIDIA DRIVE AGX Thor y Jetson Thor, donde cada milisegundo de latencia en la cadena de razonamiento es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DFlash2 de 5 capas (estilo Qwen3) con block-diffusion y selector de candidatos |
| Parametros totales | 447 millones (447.325.440 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (`max_position_embeddings`); el contexto usable depende del modelo objetivo y del runtime |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (librería transformers) |

Detalles arquitectónicos adicionales: 5 capas Qwen3 con dimensión oculta 2048, 16 cabezas de atención y 8 cabezas KV, dimensión de cabeza 128 y MLP de 9216. Tamaño de bloque 16. Token de máscara con id 999 (`<SPECIAL_999>`). Selector de candidatos con top-k 16 y rango 256. Token de parada del razonamiento: `<|traj_future_start|>` (id 135084). Las incrustaciones de tokens y la cabeza LM se comparten con el modelo objetivo y no se incluyen en el repositorio (0,9 GB).

## Arquitectura y entrenamiento

DFlash 2 es un borrador de difusión por bloques: predice un bloque completo de tokens en una única pasada, conserva los mejores candidatos en cada posición y un selector ligero traza una ruta a través de ellos. El borrador consume las representaciones ocultas de las capas 1, 7, 13, 19 y 25 (de 28) del modelo objetivo Alpamayo 2 Edge, junto con las incrustaciones de tokens, para condicionar sus propuestas. Durante el borrado se enmascaran los tokens de trayectoria, de modo que el borrador solo acelera el texto de razonamiento y no la generación de waypoints.

El modelo objetivo verifica cada bloque y confirma el prefijo aceptado; la caché KV verificada condiciona después al experto de acción, que produce 64 waypoints a intervalos de 0,1 segundos hasta 6,4 segundos. La implementación de referencia es `DFlash2DraftModel` en SpecForge (commit `bc5d845`). No se han publicado en la información disponible detalles sobre el conjunto de datos de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO; la sección de conjuntos de datos de la model card aparece vacía.

## Capacidades

- Borrador de decodificación especulativa para el modelo objetivo `nvidia/Alpamayo2-Edge` (revisión `aaaa32c`): propone hasta 15 tokens por ronda tras el ancla seleccionada por el objetivo.
- Decodificación sin pérdida con verificación voraz: el razonamiento coincide con la salida voraz del objetivo y las trayectorias solo cambian por diferencias numéricas menores.
- Aceleración específica de la cadena de razonamiento previa a la predicción de trayectoria; los tokens de trayectoria se enmascaran durante el borrado.
- Salida en forma de incrustaciones (tensores 1D) que el objetivo verifica y convierte en tokens confirmados.
- Integración con el pipeline de entrada de Alpamayo 2 Edge: resolución de cámara 1920 × 1080 RGB antes del redimensionado, tokenizador y plantilla de chat del checkpoint objetivo, y preprocesado mediante `prepare_model_inputs`.
- Soporte de streaming de tokens confirmados tras cada ronda de verificación en runtimes de servicio.
- No es un modelo de propósito general: no genera texto de forma autónoma, no tiene capacidades multilingües documentadas ni soporte de tool calling o agentes.

## Casos de uso

- Aceleración de inferencia en vehículo embebido: desplegado junto a Alpamayo 2 Edge en NVIDIA DRIVE AGX Thor o Jetson Thor, el borrador reduce el número de pasadas del modelo objetivo necesarias para emitir la cadena de razonamiento, lo que ayuda a cumplir los límites de latencia y cómputo a bordo.
- Planificación de trayectorias en conducción autónoma: al acelerar el razonamiento previo, el experto de acción recibe antes la caché KV verificada y puede emitir los 64 waypoints (0,1 s de intervalo, hasta 6,4 s) con menor latencia total.
- Servicio de inferencia con streaming: un runtime de servicio puede emitir tokens confirmados tras cada ronda de verificación, de modo que un sistema de monitorización o registro consume el razonamiento parcial sin esperar a la cadena completa.
- Evaluación comparativa de decodificación especulativa: el modelo sirve como referencia reproducible para medir la ganancia de DFlash 2 frente a decodificación voraz estándar sobre el mismo objetivo, dado que la salida es equivalente con verificación voraz.
- Investigación en borradores de difusión por bloques: con 5 capas y 447 M de parámetros, es un caso de estudio compacto para experimentar con selectores de candidatos (top-k 16, rango 256) y tamaños de bloque de 16 tokens.
- Integración en pipelines de robótica: el pipeline declarado es `robotics`, por lo que puede incorporarse a pilas de percepción-razón-acción que ya usen Alpamayo 2 Edge como planificador de alto nivel.
- Pruebas de regresión de latencia en CI: al ser un componente separado y pequeño (0,9 GB), puede incluirse en baterías automatizadas que verifiquen que las actualizaciones del objetivo o del runtime no degradan el rendimiento de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de evaluación ("see Evaluation") y una referencia sobre ejecución de modelos de razonamiento para vehículos autónomos dentro de límites de cómputo y latencia a bordo, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de aceptación de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador pesa 447 M de parámetros en BF16, aproximadamente 0,9 GB de pesos; debe sumarse la memoria del modelo objetivo Alpamayo2-Edge, que no se detalla en la información disponible.
- GPU recomendadas: NVIDIA Blackwell, NVIDIA Hopper, NVIDIA Jetson Thor y NVIDIA DRIVE AGX Thor, según la model card.
- Cabe en GPU de consumo: no disponible; la model card solo declara compatibilidad con las microarquitecturas anteriores y sistema operativo Linux.
- Opciones de despliegue: Transformers, TensorRT-Edge-LLM y `alpamayo2_edge_cpp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La ganancia depende del objetivo, del runtime y de la tasa de aceptación de bloques, que no se documenta.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio ecosistema DFlash incluye el proyecto `z-lab/dflash` y la implementación `DFlash2DraftModel` de SpecForge, pero no se dispone de cifras de parámetros, contexto o rendimiento de otros borradores para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alpamayo2-Edge-DFlash2 | 447 M | 131.072 | OpenMDW-1.1 | Hugging Face (nvidia) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo independiente: requiere `nvidia/Alpamayo2-Edge` (revisión `aaaa32c`) y su tokenizador y procesador; sin el objetivo no produce texto utilizable.
- La salida son incrustaciones que el objetivo debe verificar; cualquier uso fuera de ese esquema de verificación invalida la garantía de decodificación sin pérdida.
- El contexto usable está limitado tanto por `max_position_embeddings` (131.072) como por el modelo objetivo y el runtime de inferencia.
- Solo acelera el razonamiento textual: los tokens de trayectoria se enmascaran durante el borrado, por lo que no hay ganancia en la generación de waypoints.
- La model card no documenta idiomas soportados, sesgos, tasas de alucinación ni datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia OpenMDW-1.1: deben revisarse sus términos antes de un uso comercial; la model card indica que los pesos del borrador usan la misma licencia que los de Alpamayo 2 Edge.
- Hardware restringido: solo se declaran compatibilidad con Blackwell, Hopper, Jetson Thor y DRIVE AGX Thor, y sistema operativo Linux; no hay soporte documentado para CPU ni para GPU de consumo.
- La model card recomienda pruebas adicionales específicas del caso de uso siguiendo la metodología en V antes de desplegar en sistemas de seguridad crítica.
- El repositorio tiene un uso muy bajo (24 descargas, 2 likes en el momento de la consulta) y la sección de evaluación de la model card está incompleta, por lo que la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Alpamayo2-Edge-DFlash2
- Modelo objetivo: https://huggingface.co/nvidia/Alpamayo2-Edge
- Revisión del objetivo: https://huggingface.co/nvidia/Alpamayo2-Edge/tree/aaaa32c66af38a40aaeabb55effb44858c15e79d
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio DFlash: https://github.com/z-lab/dflash
- SpecForge: https://github.com/sgl-project/SpecForge
- Blog de NVIDIA sobre modelos de razonamiento para vehículos autónomos: https://developer.nvidia.com/blog/running-av-reasoning-models-within-onboard-compute-and-latency-limits/
- Repositorio Alpamayo 2 Edge: https://github.com/NVlabs/alpamayo2-edge
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
