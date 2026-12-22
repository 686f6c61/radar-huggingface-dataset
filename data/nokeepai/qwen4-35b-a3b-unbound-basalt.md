# nokeepai/Qwen4-35B-A3B-Unbound-Basalt

## Resumen
Qwen4-35B-A3B-Unbound-Basalt es una distribucion cuantizada del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeep labs bajo el identificador nokeepai/Qwen4-35B-A3B-Unbound-Basalt. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, derivado del modelo base Qwen4-35B-A3B-Unbound, que a su vez fue reconstruido por nokeep labs a partir de los pesos BF16 verificados de Qwen/Qwen4-35B-A3B mediante un pipeline propietario de edicion de pesos y alineacion post-entrenamiento.

La particularidad de esta publicacion es que no contiene pesos en BF16, sino cuatro paquetes cuantizados en formatos propietarios de NVIDIA Blackwell (sm_120): NVFP4 y MXFP8, con tablas de embedding por capa (PLE) en precision IQ4_NL o Q8_0. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades de vision, y soporta los idiomas ingles, chino y multilingue. Su relevancia actual radica en que ofrece una via de despliegue de un MoE de 35B en GPUs Blackwell con requisitos de VRAM reducidos (desde 32,02 GiB) y con un perfil declarado de baja tasa de rechazo (uncensored), lo que lo hace interesante para investigacion sobre alineacion y para aplicaciones que requieren respuestas directas sin capas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4-35B-A3B; pipeline image-text-to-text |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 32.768 tokens verificados en runtime (--max-context 32768); no se indica un maximo nativo distinto |
| Tipos de cuantizacion | NVFP4, NVFP4-PLE-Q8_0, MXFP8, MXFP8-PLE-Q8_0; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue; verificacion runtime en EN/DE/RU |
| Licencia | Apache-2.0 + NOTICE |
| Formato de pesos | .basalt (formato propietario de nokeep labs para NVIDIA Blackwell sm_120) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE con 35B parametros totales y 3B activos, lo que permite una inferencia mas rapida que un modelo denso de tamano equivalente. Los expertos enrutados (indices 0-39) se cuantizan directamente a MXFP8 o NVFP4 desde los pesos BF16 verificados de la v2.0. Las tablas de embedding por capa (PLE) admiten IQ4_NL o Q8_0; segun la model card, el upstream de Basalt no soporta PLE en BF16, por lo que MXFP8-PLE-Q8_0 es la version de mayor precision disponible en este formato.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona un pipeline propietario de edicion de pesos y alineacion post-entrenamiento de nokeep labs para reducir rechazos, pero los algoritmos internos no se hacen publicos. Se menciona tambien soporte de decodificacion especulativa nativa DFlash-2 (--spec 16) y vision dinamica (--vision dynamic), asi como modo MTP (multi-token prediction) cuyo rendimiento se declara intacto.

## Capacidades
- Generacion de texto y razonamiento en ingles, chino y multilingue (verificado en EN, DE y RU con prosa limpia y calculo exacto: 17 x 23 = 391).
- Generacion de codigo y ejecucion limpia de Python, con velocidades verificadas de 368,5 tok/s (MXFP8) y 419,3 tok/s (MXFP8-PLE-Q8_0) usando decodificacion especulativa.
- Capacidades de vision: pipeline image-text-to-text y verificacion de OCR (prueba NK-742 PASS en ambos paquetes MXFP8).
- Modo "unbound" o baja tasa de rechazo: la model card indica 3/3 comprobaciones sensibles cumplidas directamente, con 0 rechazos.
- Decodificacion especulativa nativa DFlash-2 (--spec 16) para acelerar la generacion.
- Soporte de contexto de 32.768 tokens en la configuracion verificada.
- No se menciona explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el perfil "unbound" con 0 rechazos en pruebas sensibles lo hace adecuado para estudiar el comportamiento de modelos sin capas de seguridad, siempre con moderacion externa obligatoria.
- Analisis de documentos con vision: al ser un modelo image-text-to-text con OCR verificado, puede extraer texto de imagenes y documentos escaneados en flujos de digitalizacion.
- Generacion de codigo en produccion: la ejecucion limpia de Python y las velocidades de 368-419 tok/s con decodificacion especulativa lo hacen viable para asistentes de codigo en tiempo real sobre GPUs Blackwell.
- Razonamiento matematico directo: la verificacion de calculos exactos (17 x 23 = 391) en varios idiomas permite usarlo en tareas de aritmetica y resolucion de problemas estructurados.
- Atencion multilingue: soporte de ingles, chino y otros idiomas (verificado en aleman y ruso) para aplicaciones de traduccion o atencion al cliente en mercados internacionales.
- Despliegue en entornos con VRAM limitada: el paquete NVFP4 de 32,02 GiB permite servir un MoE de 35B en GPUs Blackwell con menos memoria que la version BF16.
- Evaluacion comparativa de cuantizaciones: los cuatro paquetes (NVFP4, MXFP8 y variantes PLE) permiten medir el impacto de precision en calidad y velocidad en un mismo modelo.
- Generacion de contenido sin filtros en entornos controlados: para aplicaciones internas donde se requiere respuesta directa a prompts sensibles, con moderacion independiente en la aplicacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para esta ficha. La model card remite a la tarjeta del modelo BF16 principal (nokeepai/Qwen4-35B-A3B-Unbound) para los 16 benchmarks emparejados en BF16, las tablas de chat en 10 idiomas y el desglose de unboundBench v3. Los unicos datos de rendimiento presentes son de runtime: 368,5 tok/s en MXFP8 y 419,3 tok/s en MXFP8-PLE-Q8_0 con decodificacion especulativa DFlash-2 (--spec 16) sobre Blackwell sm_120.

## Requisitos de hardware
- VRAM estimada para inferencia: 32,02 GiB (NVFP4 + PLE IQ4_NL), 41,56 GiB (NVFP4 + PLE Q8_0), 46,08 GiB (MXFP8 + PLE IQ4_NL) y 55,62 GiB (MXFP8 + PLE Q8_0).
- GPU recomendadas: NVIDIA Blackwell con compute capability sm_120; los cuatro paquetes estan verificados en runtime sobre sm_120.
- Cabe en GPU consumer: no se confirma en la informacion disponible; los requisitos de 32-55 GiB superan la VRAM de la mayoria de GPUs consumer actuales, aunque el paquete NVFP4 de 32,02 GiB se acerca a GPUs de 32 GB.
- Opciones de despliegue: runtime Basalt (v0.10.0 verificado), con flags --kv int8, --max-context 32768, --spec 16 y --vision dynamic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 368,5 tok/s (MXFP8) y 419,3 tok/s (MXFP8-PLE-Q8_0) con decodificacion especulativa DFlash-2 en sm_120; no se proporcionan datos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt | 35B totales / 3B activos | 32.768 tokens (verificado) | Apache-2.0 + NOTICE | .basalt (NVFP4, MXFP8) | Hugging Face, solo Blackwell sm_120 |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | Apache-2.0 + NOTICE | BF16 | Hugging Face, referencia completa con benchmarks |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo original del que deriva |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias
- La model card advierte explicitamente de que el modelo sigue instrucciones daninas: responde a prompts sensibles o peligrosos sin rechazos por capas de seguridad. Es obligatorio mantener moderacion y controles de aprobacion independientes antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinacion: no se han publicado datos especificos sobre tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 + NOTICE; es libre para servir, redistribuir y construir comercialmente, pero debe retenerse el archivo NOTICE conforme a la seccion 4(d) de Apache-2.0. Para APIs alojadas se aprecia atribucion a "Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)".
- Formato propietario .basalt: solo funciona con el runtime Basalt y GPUs NVIDIA Blackwell sm_120; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- PLE en BF16 no soportado por el upstream de Basalt; la mayor precision disponible es Q8_0.
- El repositorio ocupa 713,1 GB en total (cuatro paquetes .basalt suman 175,28 GiB), lo que exige planificar el almacenamiento.
- Idioma: la model card declara en, zh y multilingue, pero no se detalla la lista completa de idiomas soportados.
- No se menciona soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en produccion sin verificacion.

## Enlaces
- Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep labs: https://nokeep.ai/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checksums SHA-256: SHA256SUMS.txt (en el repositorio de Hugging Face)
