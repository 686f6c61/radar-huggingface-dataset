# vitamin-browser/athelas-26b

## Resumen

Athelas-26B es un adaptador LoRA de rango 32 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts multimodal con 26,4B parámetros totales, 3,4B activos y 5,4B efectivos. Lo desarrolla el proyecto Vitamin-Browser como parte de SourceMedic, una herramienta de recuperación de código fuente a partir de JavaScript empaquetado. El modelo resuelve dos fases concretas: la recuperación de arquitectura de módulos (agrupación, fusión y división de subsistemas con nombres limpios) y la recuperación estructural de identificadores (variables, funciones, clases y propiedades ofuscadas) preservando equivalencia AST exacta para emitir Source Maps v3 verificados.

Su relevancia radica en que ataca un problema poco cubierto por los modelos generalistas: la deobfuscación de JavaScript de producción con verificación de paridad de comportamiento en Chrome headless. El adaptador se distribuye en formato PEFT/safetensors sobre el checkpoint base y también está disponible como sampler alojado en Tinker, lo que permite servirlo sin GPU local. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre Inkling-2-Mini, Mixture-of-Experts multimodal con bucle (looped) |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | 3,4B activos / 5,4B efectivos (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); sampler alojado en Tinker |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA de rango 32 montado sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un Mixture-of-Experts multimodal con bucle (looped) y visión nativa de capturas de pantalla. El adaptador se entrena para dos tareas encadenadas: Phase-1 Module Architect, que reconstruye la estructura de módulos a partir de JavaScript empaquetado mediante fusiones, divisiones y agrupación de subsistemas Stage-A con nombres limpios; y Phase-2 Structural Recovery, que recupera nombres idiomáticos de variables, funciones, clases y propiedades mangleadas manteniendo equivalencia AST exacta para emitir Source Maps v3 verificados.

El entrenamiento se realizó en la plataforma Tinker; el checkpoint público se identifica como `athelas-v17b-v15d-prop-kl-rl-step6`, lo que sugiere una etapa de reinforcement learning con penalización KL sobre la política de propiedades. La model card menciona evaluación con `cluster_mode="auto"` y `effort=0.0` en SourceMedic, sin índice de librerías ni cachés. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo DPO o RLHF adicional más allá de la etapa RL indicada en el nombre del checkpoint.

## Capacidades

- Deobfuscación de JavaScript empaquetado y minificado, con recuperación de nombres de variables, funciones, clases y propiedades mangleadas.
- Recuperación de arquitectura de módulos: fusión, división y agrupación de subsistemas con nombres limpios.
- Emisión de Source Maps v3 verificados con paridad de comportamiento en Chrome headless (32/32 casos en Bench-v2 y 24/24 en el eval `/v1/map`).
- Preservación de equivalencia AST exacta tras el renombrado.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`), con visión nativa de capturas de pantalla heredada del modelo base.
- Soporte multilingüe limitado al inglés.
- Capacidades de agente y razonamiento multi-paso a través de la integración con SourceMedic y el backend Tinker.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Recuperación de código fuente en auditorías de seguridad: el modelo reconstruye nombres y estructura de bundles JavaScript de producción para facilitar la revisión manual de lógica ofuscada, manteniendo equivalencia AST verificada.
- Generación de Source Maps para aplicaciones SPA en producción: integrado en SourceMedic, emite mapas v3 válidos con paridad de runtime comprobada en Chrome headless, útil para depuración de errores en stacks minificados.
- Análisis de cumplimiento y licencias en front-end: al recuperar la estructura de módulos y nombres limpios, permite identificar componentes de terceros embebidos en bundles de Vite, Rollup o Webpack.
- Ingeniería inversa de malware basado en JavaScript: la recuperación de propiedades mangleadas (`terser_mangle_props`, `closure_advanced`) ayuda a leer lógica maliciosa sin ejecutar el código.
- Refactorización asistida de código legado empaquetado: el modelo propone fusiones y divisiones de módulos (22 merges y 77 splits en el eval de Module Architect) para reorganizar subsistemas.
- Pipeline de CI/CD para verificación de builds: el modelo puede ejecutarse como paso de validación que comprueba que el bundle minificado mantiene comportamiento equivalente al código fuente mediante paridad en Chrome headless.
- Depuración de errores en producción con stacks ofuscados: la cobertura de renombrado del 96,40% en el eval de 24 apps permite mapear trazas de error a identificadores legibles.

## Benchmarks y rendimiento

Resultados publicados en la model card (Wave 15 y Wave 17). No se comparan con modelos externos.

| Benchmark | Metrica | Athelas-26B |
|---|---|---|
| Bench-v2 (51 assets, Wave 17) | vF1 estricto | 54,47% |
| Bench-v2 (51 assets, Wave 17) | softF1 | 56,70% |
| Bench-v2 (51 assets, Wave 17) | exact match | 40,77% |
| Bench-v2 (51 assets, Wave 17) | propF1 | 31,43% |
| Bench-v2 (51 assets, Wave 17) | paridad Chrome | 32/32 (100%) |
| Wide Bench (42 assets, Wave 17) | vF1 | 55,47% |
| Wide Bench (42 assets, Wave 17) | softF1 | 60,12% |
| Wide Bench (42 assets, Wave 17) | exact match | 44,80% |
| Wide Bench (42 assets, Wave 17) | propF1 | 44,17% |
| Wide Bench (42 assets, Wave 17) | uPropF1 | 28,40% |
| Module Architect (80 repos no vistos) | reward | 0,4655 |
| Module Architect (80 repos no vistos) | V-Measure | 0,6314 |
| Module Architect (80 repos no vistos) | dirF1 | 0,3818 |
| Module Architect (80 repos no vistos) | planes validos | 85,0% |
| Chrome v0 (24 casos) | F1 | 52,80% |
| Chrome v0 (24 casos) | exact match | 44,49% |
| Chrome v0 (24 casos) | cobertura de renombrado | 96,14% |
| Wave 15 Bench-v2 | vF1 / softF1 / exact | 54,42% / 56,72% / 41,22% |
| Wave 15 Module Architect | reward / V-Measure / Path F1 | 0,4606 / 0,6281 / 0,4497 |
| Wave 15 Wide Bench | vF1 / softF1 / exact | 55,44% / 59,74% / 44,46% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base tiene 26,4B parámetros totales y 3,4B activos; el adaptador LoRA añade una fracción pequeña. Una cuantización de 4 bits del base rondaría los 14-16 GB, pero no se documenta.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño del base, se requerirían GPUs de centro de datos tipo A100/H100 para precisión completa, o GPUs consumer de gama alta con cuantización.
- Opciones de despliegue: Tinker (sampler alojado, sin GPU local, recomendado por el autor) y descarga de pesos LoRA vía `huggingface_hub` para servir con PEFT sobre el base. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con modelos externos en la información disponible. El propio autor compara únicamente con versiones anteriores de Athelas-26B (Wave 13 y Wave 15). Como referencia estructural, el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B totales / 3,4B activos, Apache 2.0) es la alternativa directa, pero carece de las capacidades específicas de deobfuscación y recuperación de Source Maps.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en inglés; el soporte de otros idiomas no está documentado.
- Los resultados de exact match en Bench-v2 (40,77%) y Wide Bench (44,80%) indican que una fracción significativa de identificadores recuperados no coincide exactamente con el original; el renombrado es aproximado, no perfecto.
- El propF1 (31,43% en Bench-v2) es bajo en propiedades mangleadas, especialmente en perfiles de ofuscación agresiva como `closure_advanced` (43,83% en Wave 17).
- La tasa de planes válidos en Module Architect es del 85,0%, lo que implica un 15% de fallos en la recuperación de arquitectura de módulos sobre repos no vistos.
- El adaptador depende del modelo base `thinkingmachines/Inkling-2-Mini`; no es un modelo autónomo y requiere cargar el base más el LoRA.
- El pipeline declarado es `image-text-to-text`, por lo que el uso esperado incluye entradas de imagen (capturas de pantalla); el comportamiento en modo solo texto no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia Apache 2.0 que debe respetarse.
- No se documenta el contexto máximo soportado, lo que dificulta planificar el análisis de bundles grandes.
- El checkpoint de referencia es un sampler alojado en Tinker con identificador concreto; la reproducibilidad local depende de descargar los pesos LoRA y el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SourceMedic: https://github.com/Vitamin-Browser/sourcemedic
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checkpoint Tinker: `tinker://dccf7c44-ba10-540c-bc38-c94627a2d8bd:train:0/sampler_weights/athelas-v17b-v15d-prop-kl-rl-step6`
