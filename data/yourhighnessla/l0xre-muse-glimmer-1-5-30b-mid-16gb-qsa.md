# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA es una cuantización GGUF de precisión mixta del modelo Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA dentro del proyecto L0xRE-NEXT (versión v0.3.2, revisión V3). Su propósito es reducir el modelo a un perfil de 16 GB de VRAM mediante la técnica propietaria QSA (cuantización selectiva por bloques con STQ ESCHA v2 y head en Q8_0 con Cholesky-GPTQ), manteniendo una paridad de perplejidad muy alta frente al modelo original en BF16.

La ficha técnica declara 8.519.964.173 parámetros en los metadatos del Hub y un tamaño total de repositorio de 48,8 GB, que incluye no solo el modelo objetivo sino también varios borradores de decodificación especulativa DFlash2, el proyector de visión en INT4 y las versiones anteriores V1 y V2 conservadas por compatibilidad. El artefacto principal V3 ocupa 14.942.347.840 bytes (aproximadamente 13,92 GiB de footprint efectivo: 12,89 GiB de trunk+head en GPU y 1,03 GiB de embeddings en CPU).

Su relevancia actual radica en que permite ejecutar un modelo de 30B con ventana de contexto de 512K y capacidad multimodal en GPU de 16 GB (RTX 4090 o similar), algo que con cuantizaciones convencionales de 4 bits queda por encima del umbral de memoria. Incluye además decodificación especulativa DFlash2 con árboles de borrador de cuatro ramas (n_max=7) y verificación explícita anti-bucles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantizacion selectiva L0xRE QSA (STQ ESCHA v2), decodificacion especulativa DFlash2 y proyector de vision opcional; arquitectura base del modelo no detallada |
| Parametros totales | 8.519.964.173 (metadatos del Hub); etiquetado comercial como 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 512K (segun tag `512k-context`) |
| Tipos de cuantizacion | QSA PAIR1-W18/W16 (1/8-bpw STQ ESCHA, media de 3.8856 bpw en el trunk), head Q8_0 Cholesky-GPTQ, borrador DFlash2 INT4-Q4_K (conv_proj en Q8_0), proyector de vision INT4 |
| Idiomas soportados | no disponibles |
| Licencia | other (restricciones no detalladas en la informacion disponible) |
| Formato de pesos | GGUF (runtime propietario L0xRE-NEXT v0.3.2 o superior) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el proceso de entrenamiento del modelo base Muse Glimmer 1.5 30B: numero de tokens, composicion del dataset, uso de RLHF o DPO y detalles del transformer subyacente no estan disponibles en la informacion proporcionada. Lo que si se documenta es el pipeline de cuantizacion de L0xRE-NEXT v0.3.2: el trunk se comprime con la tecnica PAIR1 (pesos W18/W16 a 1/8-bpw con STQ ESCHA, version 2), con una media efectiva de 3.8856 bits por peso; el head de salida se cuantiza en Q8_0 mediante Cholesky-GPTQ; y los embeddings de tokens (`token_embd.weight`, 1,03 GiB) se mantienen en CPU para liberar VRAM.

La inferencia incorpora decodificacion especulativa DFlash2 con un borrador INT4-Q4_K de 1,78 GB y un head compacto de 65 MB, con `n_max=7` y arboles de borrador de cuatro ramas. El proyector de vision INT4 (1,66 GB) se carga bajo demanda. La verificacion incluye pruebas anti-bucles (36/36 limpias en V3), pruebas de aguja en contexto largo (17.472 tokens en modo chat, 17.309 en crudo) y una prueba de humo de vision.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento en contextos largos: la ventana de 512K y las pruebas de needle de mas de 17K tokens sugieren soporte efectivo de recuperacion de informacion en contextos extensos, aunque no hay validacion publica a 512K completos.
- Capacidades multimodales (vision): proyector INT4 cargable bajo demanda; se ha verificado una prueba de humo con la etiqueta "red".
- Decodificacion especulativa autocontenida mediante borrador DFlash2 integrado en el runtime L0xRE-NEXT.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el contexto largo lo hace viable, pero no hay documentacion al respecto.
- Idiomas adicionales: no disponibles.

## Casos de uso

- Analisis de documentos extensos en GPU de 16 GB: el modelo admite 512K de contexto y cabe en una RTX 4090 con el perfil `glimmer-mid` (15.640 MiB en reposo, 15.924 MiB con 17K tokens), lo que permite resumir o consultar contratos, informes o codebases completos sin fragmentar el contexto.
- Asistente conversacional con memoria larga: la verificacion anti-bucles (36/36 limpias) y las pruebas de needle en chat reducen el riesgo de degeneracion en conversaciones multi-turno prolongadas.
- Procesamiento de imagenes con pregunta-respuesta: el proyector de vision INT4 bajo demanda convierte el modelo en un VLM ligero para tareas como extraccion de texto de capturas, clasificacion visual o descripcion de diagramas en un unico servidor de 16 GB.
- Servicio multi-cliente en GPU de 24 GB o superior: el launcher `glimmer-mid` documenta un perfil por defecto con 16 slots fanout-ready, adecuado para servir peticiones concurrentes de baja latencia con decodificacion especulativa.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio incluye recibos de build y de verificacion (`build_receipt_v3_mid.json`, `loop_gate_v3_mid.json`, `SHA256SUMS`) y mantiene V1 y V2 para comparativas reproducibles de KLD, PPL y Top-1.
- Evaluacion de modelos en entornos con VRAM limitada: como referencia de cuantizacion de 3,88 bpw con paridad de perplejidad documentada (KLD 0,00987 en WikiText-2 frente a BF16), sirve para estudiar el compromiso calidad-memoria en modelos de 30B.
- Prototipado de agentes con contexto largo: aunque no se documenta tool calling, la combinacion de contexto de 512K y modo conversacional permite prototipar flujos de analisis multi-documento, siempre con validacion adicional del comportamiento de herramientas.

## Benchmarks y rendimiento

| Metrica | Valor V3 | Valor V2 |
|---|---|---|
| WikiText-2 65K KLD medio vs BF16 | 0,00987 (-9,4%) | 0,01090 |
| WikiText-2 65K Top-1 | 96,09% | 95,93% |
| WikiText-2 65K PPL | 8,3743 | 8,4180 |
| Mixed 65K KLD medio | 0,00842 | no disponible |
| Mixed 65K Top-1 | 97,33% | 97,20% |
| Mixed 65K PPL | 3,9395 | 3,9510 |
| PPL en runtime C++ (32x2048) | 8,3834 (\|ΔPPL\| = 0,0092, top1 = 0,5673) | no disponible |
| Anti-bucle | 36/36 limpias, 0 bucles | no disponible |
| Needle chat 17.472 tokens | PASS (AMBER-7392-KILO) | no disponible |
| Needle crudo 17.309 tokens | PASS | no disponible |
| Vision smoke test | PASS ("red") | no disponible |

Rendimiento en RTX 4090 (A/B V3 vs V2 Mid, `-b 4096 -ub 2048`):

| Carga | V3 pp (tok/s) | V2 pp (tok/s) | Variacion |
|---|---|---|---|
| Essay | 316,2 | 265,7 | +19,0% |
| Code | 331,2 | 258,5 | +28,1% |
| Long (20.208 tokens) | 4.200,4 | 4.255,8 | -1,3% |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: perfil de 16 GB; footprint total de 13,92 GiB (12,89 GiB de trunk+head en GPU y 1,03 GiB de embeddings en CPU). En uso real medido: 16.752 MiB en reposo en RTX 4090 con el perfil por defecto, y 15.640 MiB en reposo / 15.924 MiB con 17K tokens en el perfil `glimmer-mid`.
- GPU recomendadas: RTX 4090 (validada oficialmente, 24 GB) y GPU de 16 GB en general; el launcher `glimmer-mid` esta pensado para "16 GB+", con un perfil de 16 slots fanout-ready para GPU de 24 GB o mas.
- GPU de consumo: si cabe en RTX 4090 y, por especificacion, en tarjetas de 16 GB (RTX 4080/5080, A4000, etc.); no consta soporte en GPU por debajo de 16 GB.
- Despliegue: runtime propietario L0xRE-NEXT v0.3.2 o superior (compilacion C++ propia); se requiere verificar los digests frente a `SHA256SUMS`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Throughput: en prompt processing con RTX 4090, 316,2 tok/s en texto ensayo, 331,2 tok/s en codigo y 4.200,4 tok/s en contexto largo de 20.208 tokens. La latencia de generacion no esta disponible.
- Almacenamiento: el artefacto V3 pesa 14,94 GB; el repositorio completo 48,8 GB por las versiones V1/V2 y borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA (V3) | 8.519.964.173 (metadatos); etiquetado 30B | 512K | GGUF L0xRE (QSA) | other | Hugging Face, runtime L0xRE-NEXT v0.3.2+ |
| L0xRE-Muse-Glimmer-1.5-30B-V2-Mid-QSA | no disponible | 512K (segun tags del mismo proyecto) | GGUF L0xRE | other | En el mismo repo, para runtime v0.3.0-v0.3.1 |
| Muse Glimmer 1.5 30B (original BF16) | etiquetado 30B | no disponible | no disponible | no disponible | no disponible en la informacion dada |

No se dispone de datos de terceros (por ejemplo, otras cuantizaciones Q4_K_M o modelos de 30B de otros autores) en la informacion proporcionada para establecer una comparativa cuantitativa externa.

## Limitaciones y advertencias

- Licencia "other" sin texto legal incluido en la informacion disponible: antes de un uso comercial hay que consultar los terminos completos en el repositorio; no se puede asumir permiso de uso comercial.
- Requiere un runtime propietario (L0xRE-NEXT v0.3.2+): no es directamente utilizable en ecosistemas GGUF estandar como llama.cpp, Ollama o vLLM, lo que limita la portabilidad y complica la auditoria.
- El comportamiento del modelo cuantizado no puede extrapolarse sin pruebas: las metricas publicadas son de perplejidad, KLD y aguja, no de tareas de razonamiento, codigo o matematicas.
- Las pruebas de contexto largo documentadas son de unos 17.000 tokens, no de 512K: el soporte efectivo a 512K no esta verificado en la informacion disponible.
- Riesgo de alucinacion: inherente a los LLM; el modelo documenta verificacion anti-bucle pero no metricas de factualidad.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano u otros idiomas sin evaluacion previa.
- Sesgos: no se documenta analisis de sesgo ni composicion del dataset.
- El repositorio mezcla multiples versiones (V1, V2, V3) y borradores; hay que usar el fichero V3 con el runtime correcto y verificar los SHA256 para evitar cargas erroneas.
- El proyector de vision se carga bajo demanda y se ha validado solo con una prueba de humo; la calidad multimodal real no esta cuantificada.
- Los datos de rendimiento proceden de una unica configuracion (RTX 4090, `-b 4096 -ub 2048`) y no deben generalizarse a otras GPU o configuraciones de batching.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA
- Release notes y descargas del runtime L0xRE-NEXT v0.3.2: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.3.2
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
