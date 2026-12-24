# Polydim-Einsof/einsof2-deepseek-prover-v2-stiefel-gguf

## Resumen

einsof2-deepseek-prover-v2-stiefel-gguf es un repositorio de cuantizaciones GGUF independientes del modelo base `deepseek-ai/DeepSeek-Prover-V2-7B`, un modelo especializado en demostración formal de teoremas matemáticos en Lean 4. Lo publica Polydim-Einsof (POLYDIM-EinsofOS Research Initiative, Ariel García Traba) como distribución "standalone" lista para ejecutarse con `llama.cpp`, Ollama, LM Studio o Text Generation WebUI.

El modelo base pertenece a la familia DeepSeek-Prover V2 y tiene 6.910.365.696 parámetros (~6,9 B) en formato de pesos completos según los metadatos del Hub. Las cuantizaciones publicadas son Q4_K_M (3,93 GiB) y Q8_0 (6,84 GiB), lo que permite inferencia local en GPU de consumo en el caso Q4_K_M.

El autor declara que el repositorio incorpora un núcleo denominado `qlora_2027_core/` y una "integración" basada en variedad de Stiefel con enrutamiento "telepathy routing via PMTP", pero también advierte explícitamente (aviso de verificación del 23 de diciembre de 2026) de que no se han publicado deltas de benchmarks held-out frente al modelo base sin modificar. Por tanto, las mejoras de fine-tuning reivindicadas deben tratarse como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base DeepSeek-Prover-V2-7B); el autor no detalla la arquitectura interna de la variante publicada |
| Parametros totales | 6.910.365.696 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (3,93 GiB) y Q8_0 (6,84 GiB) |
| Idiomas soportados | No disponible (los metadatos no listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | deepseek-ai/DeepSeek-Prover-V2-7B |
| Compatibilidad | llama.cpp, Ollama, LM Studio, Text Generation WebUI |
| Tamaño del repositorio | 11,6 GB |
| Descargas (Hub) | 291 |
| Fecha de creación / actualización | 19-11-2026 / 23-12-2026 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-Prover-V2-7B, un modelo de la familia DeepSeek orientada a demostración de teoremas formales en Lean 4. El repositorio de cuantización no publica detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF, DPO o refuerzo verificado.

La variante de Polydim-Einsof introduce, según la model card, un componente llamado `qlora_2027_core/` y referencias a una integración con "Stiefel manifold" y "PMTP telepathy routing". El autor incluye un archivo `pmtp_config.json` con los campos `repo_type=GGUF_QUANTIZED` y `peft_loadable=false`, lo que indica que el adaptador LoRA no se puede cargar directamente sobre esta cuantización. La model card reconoce expresamente que no hay logs de evaluación reproducibles publicados que respalden los beneficios del ajuste frente al modelo base.

## Capacidades

- Generación de texto conversacional en formato instruction-style, tal como se refleja en el `pipeline_tag: text-generation` y `conversational`.
- Demostración formal de teoremas matemáticos en Lean 4 (capacidad heredada del modelo base DeepSeek-Prover-V2-7B).
- Generación de código matemático y estructurado derivada del dominio Prover.
- Ejecución en entornos locales mediante GGUF (`llama.cpp`, Ollama, LM Studio, Text Generation WebUI).
- Compatibilidad declarada con `endpoints_compatible` en los tags del Hub.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Demostración de lemas en Lean 4 en flujos de trabajo de verificación formal: el modelo puede utilizarse para proponer tácticas y demostraciones parciales que luego se validan con el compilador de Lean, aprovechando su especialización de dominio.
- Asistencia matemática interactiva en notebooks locales: la cuantización Q4_K_M de 3,93 GiB permite cargar el modelo en portátiles con GPU de 8 GB para asistir en la generación y revisión de scripts de demostración.
- Prototipado de pipelines de razonamiento formal sin conexión: al ejecutarse con `llama.cpp` u Ollama, se puede integrar en entornos aislados donde no se permite enviar código matemático a APIs externas.
- Generación de benchmarks internos de Lean: el modelo puede producir conjuntos de problemas y soluciones candidatas para evaluar otros sistemas de demostración, con la advertencia de que las soluciones generadas deben verificarse mecánicamente.
- Educación matemática asistida: uso como generador de borradores de demostraciones para revisión humana en asignaturas de lógica o fundamentos, donde la cuantización Q4_K_M reduce el coste de cómputo frente a modelos de mayor tamaño.
- Investigación sobre cuantizaciones GGUF aplicadas a modelos de dominio matemático: el repositorio publica dos niveles de cuantización (Q4_K_M y Q8_0) sobre el mismo modelo base, lo que permite estudios comparativos de degradación de calidad en tareas de razonamiento formal.
- Integración en prototipos de agentes matemáticos que invocan verificadores externos (Lean, Coq) como herramientas: el modelo genera candidatos y el verificador filtra, con el modelo actuando como generador en un bucle de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor indica explícitamente que los deltas de benchmarks held-out frente al modelo base sin modificar no están publicados y que los beneficios del fine-tuning deben considerarse no verificados. Tampoco se han encontrado resultados de referencia del propio DeepSeek-Prover-V2-7B en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q4_K_M (3,93 GiB): aproximadamente 4,5–5,5 GB de VRAM considerando KV cache y overhead, dependiendo de la longitud de contexto.
  - Q8_0 (6,84 GiB): aproximadamente 7,5–8,5 GB de VRAM en condiciones similares.
- GPU recomendadas: RTX 3090/4090 (24 GB) con holgura para contexto largo; A100 (40/80 GB) y H100 (80 GB) para despliegues de producción o lotes grandes; RTX 4080/4070 Ti (16 GB) suficiente para Q8_0 con contexto moderado.
- ¿Cabe en consumer GPU? Sí. Q4_K_M cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) con contextos cortos; Q8_0 requiere al menos 10–12 GB para operar con margen.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server), Ollama, LM Studio, Text Generation WebUI. El autor proporciona un ejemplo de invocación con `./llama-cli -m model-q4_k_m.gguf -p ... -n 256`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado de verificación |
|---|---|---|---|---|---|
| einsof2-deepseek-prover-v2-stiefel-gguf (Q4_K_M) | ~6,9 B | No disponible | GGUF | Apache-2.0 | Ajuste declarado como no verificado por el autor |
| deepseek-ai/DeepSeek-Prover-V2-7B (base) | ~6,9 B | No disponible | safetensors | Apache-2.0 (según herencia del repo) | Modelo base oficial |
| Otras cuantizaciones GGUF de DeepSeek-Prover-V2-7B | ~6,9 B | No disponible | GGUF | Apache-2.0 | No disponible |

La única comparativa estrictamente verificable en la información disponible es frente al propio modelo base: la variante de Polydim-Einsof comparte arquitectura y parámetros, pero añade cuantizaciones GGUF y un núcleo `qlora_2027_core/` cuyo impacto no está medido en el repositorio.

## Limitaciones y advertencias

- Verificación incompleta del ajuste: la model card reconoce que no hay deltas de benchmarks held-out publicados frente al modelo base; cualquier mejora reivindicada debe considerarse no verificada.
- Compatibilidad de adaptador: `pmtp_config.json` declara `peft_loadable=false`, por lo que los adaptadores LoRA no son cargables directamente sobre estas cuantizaciones GGUF.
- Terminología no estándar: las menciones a "Stiefel manifold", "PMTP telepathy routing" y `qlora_2027_core/` no vienen acompañadas de documentación técnica reproducible en la información disponible, lo que dificulta auditar su efecto real.
- Riesgo de alucinación: al tratarse de un modelo generativo, las demostraciones producidas pueden contener pasos inválidos aunque sintácticamente parezcan correctos; se requiere verificación mecánica con Lean 4 antes de aceptar cualquier prueba.
- Idiomas no especificados: los metadatos del Hub no listan idiomas soportados, por lo que el comportamiento multilingüe no está garantizado más allá del inglés del modelo base.
- Longitud de contexto no documentada: no se puede planificar el uso de ventanas largas sin datos del autor.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y cualquier derivado mantienen obligaciones de atribución. Verificar términos del repositorio base antes de producción.
- Pocas señales de comunidad: 291 descargas y 0 likes, sin issues ni discusión pública, lo que reduce la probabilidad de correcciones comunitarias.
- Naturaleza experimental: la model card incluye múltiples advertencias sobre la falta de verificación, típicas de un proyecto de investigación independiente no consolidado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-deepseek-prover-v2-stiefel-gguf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B
- Repositorio de adaptador mencionado en la model card: `Polydim-Einsof/einsof2-deepseek-prover-v2-stiefel-adapter` (no se proporciona URL directa en la información disponible)
- Paper, blog, demo o repositorio de código adicionales: no disponibles en la información proporcionada
