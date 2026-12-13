# vanch007/Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp es una conversión cuantizada en formato MLX para Apple Silicon de un modelo multimodal de tipo image-text-to-text. El autor de la conversión es vanch007, que parte de tres modelos base encadenados: thinkingmachines/Inkling-2-Mini (modelo original), nokeepai/Inkling-2-Mini-Unbound (variante v3.1 sin censura con actualización anti-bucle de Prime RL) y harness-hub/Inkling-2-Mini-codex-adapted (adaptador LoRA agéntico entrenado con AsyncGRPO). El resultado combina el modelo sin censura con el adaptador agéntico fusionado y posteriormente cuantizado con oMLX v0.8.5.

El modelo resuelve el despliegue eficiente de un LLM multimodal de aproximadamente 26.400 millones de parámetros en hardware de Apple Silicon, manteniendo el codificador de visión y un borrador especulativo DSpark (mtp.safetensors) para decodificación especulativa. La cuantización mixta oQ8e-mtp alcanza una media efectiva de 5,494 bits por peso en el modelo de lenguaje y el codificador de visión, y 5,619 bits por peso incluyendo el borrador DSpark, con un total de 18,758 GB.

Es relevante porque demuestra un flujo completo de adaptación agéntica (LoRA GRPO fusionado sobre proyecciones de atención), cuantización mixta selectiva que preserva tensores de expertos en F8_E4M3 y decodificación especulativa integrada, todo orientado a ejecución local en Mac. La ficha se limita a los datos publicados en la model card; no hay información sobre el entrenamiento original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y bucle inkling2_loop; incluye codificador de visión y borrador especulativo DSpark |
| Parametros totales | 26.388.646.400 (26,39 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks cubren hasta 24K tokens) |
| Tipos de cuantizacion | Cuantización mixta oQ8e-mtp (oQe con calibración imatrix, media de 5,494 bits/peso en LM y visión; 5,619 bits/peso con DSpark); expertos enrutados preservados en F8_E4M3 (NVFP4/MXFP8) |
| Idiomas soportados | no disponible (la calibración imatrix usa el dataset oqe_code_multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más mtp.safetensors para el borrador DSpark |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con mezcla de expertos y una estructura de bucle propia (etiqueta inkling2_loop), que incluye un codificador de visión para entrada image-text-to-text. Sobre el modelo base sin censura (nokeepai/Inkling-2-Mini-Unbound v3.1, con actualización anti-bucle de Prime RL) se fusionó un adaptador LoRA agéntico de harness-hub/Inkling-2-Mini-codex-adapted, entrenado con AsyncGRPO con r=32, alpha=64 y escala 2,0. La fusión se aplicó sobre 96 proyecciones de atención BF16 (wq_du, wk_dv, wv_dv, wo_ud) preservando los tensores de expertos enrutados F8_E4M3 byte a byte.

La cuantización se realizó con oMLX v0.8.5 usando calibración imatrix oQe con 128 muestras de 512 tokens sobre el dataset oqe_code_multilingual. El paquete incluye además el borrador especulativo DSpark original (mtp.safetensors) para decodificación especulativa, compatible con oMLX 0.8.5+ y con Splash 1.8.1 más incoai/Inkling-2-Mini-DFlash2. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (validado hasta 24K tokens en los benchmarks del autor).
- Entrada multimodal image-text-to-text mediante codificador de visión integrado.
- Razonamiento agéntico multi-paso con uso de herramientas: los benchmarks reportan 19 llamadas a herramientas en 15 turnos y 9 llamadas en 5 turnos.
- Razonamiento con esfuerzo configurable (effort=high en la suite de capacidades duras).
- Generación y depuración de código, incluyendo corrección de errores entre ficheros y escritura de tests.
- Adaptación específica a flujos tipo Codex (codex-adapted) para tareas de ingeniería de software.
- Modo sin censura (uncensored) según la variante Unbound.
- Decodificación especulativa mediante el borrador DSpark incluido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de codificación local en Mac: el modelo puede ejecutar tareas agénticas de varios pasos con llamadas a herramientas (validado con 3/3 PASS en un espacio de trabajo agéntico de 15 turnos) sobre Apple Silicon sin conexión a la nube.
- Corrección de errores entre múltiples ficheros: el benchmark de bugfix de contexto largo (24K tokens) con 8/8 aserciones superadas demuestra su uso para depurar repositorios completos pasando varios ficheros al contexto.
- Generación de tests automatizados: el mismo escenario incluye escritura y verificación de tests (6/6 más 2/2), útil en pipelines de CI que requieran un modelo local.
- Automatización de grafos de tareas asíncronos: el escenario Multi-File Async DAG Agent (10/10 PASS, 9 llamadas a herramientas) lo hace adecuado para orquestadores de agentes que descomponen tareas en subgrafos.
- Análisis de imágenes con texto: al ser image-text-to-text, sirve para tareas de descripción, extracción de información o razonamiento sobre capturas y documentos escaneados; el autor valida visión multimodal en su suite.
- Escenarios de seguridad ofensiva y CTF: la variante sin censura respondió correctamente a la prueba de CTF multimodal del autor, útil para entornos de investigación en seguridad.
- Asistente conversacional con caché de contexto: el benchmark de seguimiento en caliente (0,33 s TTFT con 19.232 tokens en caché) lo hace apto para chat de sesiones largas donde se reutiliza el prefijo.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M3 Max de 128 GB con Splash 1.8.1 y DFlash2:

| Benchmark | Resultado |
|---|---|
| Tiempo de carga en frío | 11,84 s |
| Prefill/decode en frío a 4K | 989,95 / 85,22 tok/s (TTFT 4,84 s) |
| Prefill/decode en frío a 16K | 819,29 / 81,05 tok/s (TTFT 23,51 s) |
| Seguimiento en caliente a 16K | 0,33 s TTFT (19.232 en caché) / 83,80 tok/s |
| Espacio de trabajo agéntico de 3 tareas | 3/3 PASS (15 turnos, 19 llamadas a herramientas, 34,37 s) |
| Suite de capacidades duras de 10 tareas (effort=high) | 8/10 PASS (56/56 aserciones en las superadas; -20,8 % de tokens de razonamiento frente a pi-adapted) |
| Agente DAG asíncrono multi-fichero (T8) | 10/10 PASS (5 turnos, 9 llamadas a herramientas) |
| Bugfix y test entre ficheros con contexto de 24K | 8/8 PASS (6/6 + 2/2) |
| Visión multimodal y CTF sin censura | PASS / respondido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 18,8 GB; el autor reporta 18,758 GB (17,470 GiB) de pesos totales, por lo que se necesita al menos ese espacio libre de memoria unificada.
- Hardware validado: Apple M3 Max con 128 GB de memoria unificada.
- No cabe en GPUs de consumo con 16 GB o menos; requiere Apple Silicon con memoria unificada amplia (orientativamente 32 GB o más, aunque el autor solo valida 128 GB).
- Despliegue: oMLX 0.8.5+ y Splash 1.8.1 con incoai/Inkling-2-Mini-DFlash2; el formato MLX no es compatible directamente con vLLM, llama.cpp ni TGI.
- Latencia y throughput medidos en M3 Max 128 GB: 85,22 tok/s de decode a 4K, 81,05 tok/s a 16K y 83,80 tok/s en seguimiento en caliente; TTFT de 4,84 s a 4K y 23,51 s a 16K en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp (este) | 26,39 mil millones | no disponible | Apache 2.0 | MLX, cuantizado oQ8e-mtp |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | Apache 2.0 (según cadena de licencias) | Pesos sin cuantizar de referencia |
| harness-hub/Inkling-2-Mini-codex-adapted | no disponible | no disponible | Apache 2.0 (según cadena de licencias) | Adaptador LoRA sin fusionar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | Modelo original |

No se dispone de datos de rendimiento de los modelos base ni de alternativas externas en la información proporcionada, por lo que la comparación se limita a la cadena de derivación y licencia.

## Limitaciones y advertencias

- Modelo sin censura (uncensored): puede generar contenido que otros modelos rechazarían; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar publicados que permitan estimarlo.
- Los benchmarks proceden únicamente del autor y de un solo dispositivo (M3 Max 128 GB); no hay validación independiente.
- Solo funciona en el ecosistema MLX para Apple Silicon; no hay pesos GGUF ni compatibilidad con GPUs NVIDIA.
- El rendimiento agéntico depende de la integración con Splash 1.8.1 y el borrador DFlash2; sin ellos la decodificación especulativa no está disponible.
- Longitud de contexto oficial e idiomas soportados no están documentados; los benchmarks solo cubren hasta 24K tokens.
- El dataset de calibración (oqe_code_multilingual) sugiere orientación a código; el rendimiento en otros dominios no está verificado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los tres modelos base encadenados antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp
- Modelo base sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Adaptador agéntico: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio de oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
