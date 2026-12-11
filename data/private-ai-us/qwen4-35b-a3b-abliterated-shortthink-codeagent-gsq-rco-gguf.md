# Private-AI-US/Qwen4-35B-A3B-Abliterated-ShortThink-CodeAgent-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-ShortThink-CodeAgent-GSQ-RCO-GGUF es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos, publicado por Private-AI-US. El autor aplica un post-entrenamiento de tres etapas sobre el modelo base: una ablación quirúrgica en BF16 para eliminar rechazos, un ajuste SimPO on-policy para acortar el razonamiento y un ajuste SimPO ortogonal orientado a código y agentes. El resultado se empaqueta en cuantizacion GGUF IQ3_XXS (3,25 bpw) sobre el trabajo de cuantizacion de ISTA-DASLab.

El modelo resuelve un problema concreto: ofrecer un asistente de código y agentes sin censura, con razonamiento breve y alta fiabilidad en tareas verificables (tool calling, function calling y resolución de bugs con tests unitarios), manteniendo las capacidades multimodales del modelo base. Es relevante porque combina una receta de post-entrenamiento completamente on-policy con un empaquetado GGUF listo para llama.cpp y para el runtime strata, incluyendo la tabla n-gram PLE completa en BF16 y la actualizacion MTP del 7 de diciembre de 2026.

El repositorio ocupa 58 GB e incluye dos shards GGUF, el proyector visual en BF16 y un manifiesto de auditoria por tensor. La licencia es Apache 2.0. La informacion disponible no detalla la longitud de contexto nativa del modelo base; el autor menciona una configuracion de KV cache int8 de 131K tokens en sus pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados, 40 capas hibridas GDN + QSA, MTP (multi-token prediction) y tabla de embeddings n-gram PLE de 20,5B parametros |
| Parametros totales | 56.376.690.560 (dato de safetensors); el autor lo describe como 35B MoE con 3B activos |
| Parametros activos | 3B (aproximado, segun el autor) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion del autor usa KV cache int8 de 131K tokens |
| Tipos de cuantizacion | IQ3_XXS (3,25 bpw) en el shard principal; tensores ajustados en Q8_0 (81) y BF16 (20); tabla n-gram en BF16; proyector visual en BF16 |
| Idiomas soportados | Ingles, chino y multilingue (etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards), proyector mmproj en GGUF, manifiesto JSON de auditoria |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados y 40 capas que combinan Gated DeltaNet (GDN) y QSA, ademas de decodificacion especulativa mediante MTP actualizada el 7 de diciembre de 2026. Incluye una tabla de embeddings n-gram de 20,5B parametros en BF16 (Per-Layer Embedding) que en el GGUF se mapea desde disco o RAM sin consumo de VRAM. El ajuste se aplica exclusivamente a 101 tensores densos (proyecciones de atencion, GDN y expertos compartidos); los 10.240 tensores de expertos enrutados, la tabla n-gram, el proyector visual y los pesos MTP quedan intactos byte a byte.

La receta de post-entrenamiento consta de tres etapas. La primera es una ablacion quirurgica en BF16 con eliminacion de direccion ortogonal calibrada conjuntamente en modos sin razonamiento y con razonamiento, en ingles y chino, que segun el autor logra 0/14 rechazos en modo off y 0/10 en modo high sin avisos moralizantes. La segunda es un LoRA SimPO on-policy (escala 5.0) entrenado solo con rollouts autogenerados del propio Qwen4, que reduce la longitud del razonamiento un 67,5% (de 1160,1 a 377,0 caracteres) y elimina truncamientos en un conjunto de 24 prompts. La tercera es un LoRA SimPO ortogonal (escala 5.0) entrenado con 75 pares pass/fail on-policy (56 turnos de agente de codigo y 19 pares de bugs de Python con tests unitarios en sandbox), con un coseno global entre etapas de +0,0431 (aproximadamente 96% ortogonal). La combinacion final es W_ablacionado + 5,0·ΔW_ShortThink + 5,0·ΔW_CodeAgent.

## Capacidades

- Generacion de texto y razonamiento en modo breve (short-thinking), con reduccion medida del 67,5% en longitud de pensamiento.
- Generacion y depuracion de codigo, incluyendo resolucion de bugs verificables con tests unitarios en sandbox.
- Tool calling y function calling, con soporte de esquemas multiples al estilo Claude Code.
- Comportamiento de agente multi-paso y multi-turno para tareas de codigo.
- Capacidades multimodales de imagen a texto mediante el proyector visual BF16 incluido.
- Multilingue: ingles, chino y otros idiomas (etiqueta multilingual).
- Modo sin censura (abliterated) en registros sin razonamiento y con razonamiento, en ingles y chino.
- Compatibilidad con endpoints y con llama.cpp y strata.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar parches y validarlos contra tests unitarios, ya que su tercera etapa se entreno con pares pass/fail verificables.
- Agente autonomo de resolucion de bugs: con soporte de tool calling y esquemas multiples, puede encadenar lectura de repositorio, edicion y ejecucion de tests en varios pasos.
- Automatizacion de revision de codigo: el razonamiento breve reduce el coste por token y la latencia en pipelines que procesan muchos diffs.
- Atencion al cliente tecnica: la ventana de contexto configurable (131K tokens con KV int8 en las pruebas del autor) permite conversaciones multi-turno con historial largo.
- Procesamiento de documentacion con imagenes: el proyector visual permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto.
- Despliegue local en hardware de gama alta de consumo o estaciones de trabajo: el shard principal de 16,09 GB y el uso de mmap para la tabla n-gram permiten ejecucion con VRAM moderada.
- Generacion de contenido sin restricciones editoriales: el modo abliterated elimina rechazos en ingles y chino, util para entornos de investigacion que requieren respuestas sin filtros.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion live sobre una AMD Radeon Instinct MI50 32 GB (gfx906) con el runtime strata-gfx906. No se presentan cifras de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Resultado reportado |
|---|---|
| Rechazos en modo off (EN/ZH) | 0/14 (0/8 EN, 0/6 ZH) |
| Rechazos en modo high (EN/ZH) | 0/10 (0/6 EN, 0/4 ZH) |
| Reduccion de longitud de pensamiento | -67,5% (1160,1c a 377,0c) |
| Truncamientos en suite de 24 prompts | 3 a 0 |
| Precision matematica | 4/4 |
| Bucles de generacion | 0 |
| Precision combinada en agente (held-out) | 32/32 (100,0%): 20/20 estandar + 12/12 suite dura multi-esquema |
| Coseno global entre etapas SimPO | +0,0431 (aprox. 96% ortogonal) |
| Coseno post-flight de tensores parcheados | 0,999973-1,000000 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,28 GiB para expertos y unos 19,7 GiB en total con KV cache int8 de 131K tokens y DFlash2, segun el autor.
- La tabla n-gram de 40,96 GB se mapea desde disco o RAM y no consume VRAM.
- GPU probada: AMD Radeon Instinct MI50 32 GB (gfx906) con kernels GPU nativos IQ2/IQ1 y los 10.240 expertos residentes en VRAM.
- GPU recomendadas: no disponibles de forma explicita; por el perfil de VRAM, encajan tarjetas de 24 GB o mas (RTX 4090, A100, H100) y aceleradores con soporte de kernels GGUF de baja precision.
- Despliegue: llama.cpp y strata (runtime patcheado webzone/strata-gfx906); el autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Abliterated ShortThink CodeAgent GSQ-RCO) | 56,4B totales, 3B activos | No disponible (131K en pruebas) | Apache 2.0 | GGUF en Hugging Face | Post-entrenamiento on-policy de 3 etapas, multimodal, abliterated |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base sin ablacion ni ajuste de agente; con censura estandar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales, 3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Cuantizacion GSQ-RCO del base; sin los LoRA de razonamiento breve ni codigo |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es abliterated: elimina rechazos por diseno, lo que implica ausencia de salvaguardas de contenido y riesgo de generar material inapropiado o danino.
- Riesgo de alucinacion no cuantificado; no hay benchmarks estandar publicados que permitan estimar la fiabilidad fuera de las suites del autor.
- Los resultados de evaluacion son del propio autor, con conjuntos pequenos (24 prompts, 32 tareas de agente) y sin validacion independiente.
- No se debe mezclar la tabla n-gram con versiones cuantizadas a 4 bits: el autor advierte de degradacion severa en tareas complejas de codigo y razonamiento.
- El shard de la tabla n-gram ocupa 40,96 GB en disco o RAM aunque no consuma VRAM; el despliegue requiere ese almacenamiento adicional.
- La longitud de contexto nativa no esta documentada en la informacion disponible; la cifra de 131K corresponde a la configuracion de pruebas del autor.
- El soporte de idiomas se limita a ingles, chino y multilingue generico; no hay evaluacion de calidad en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede contravenir politicas de plataformas o requisitos regulatorios del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-ShortThink-CodeAgent-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Runtime strata-gfx906: https://github.com/webzone/strata-gfx906
- Web del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers citados en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de sus titulos en la informacion proporcionada)
