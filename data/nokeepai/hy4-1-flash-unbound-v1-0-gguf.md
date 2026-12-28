# nokeepai/Hy4.1-flash-Unbound-v1.0-GGUF

## Resumen

Hy4.1-flash-Unbound-v1.0-GGUF es una compilacion cuantizada en formato GGUF del modelo Hy4.1-flash-Unbound-v1.0, publicado por nokeep labs (nokeepai) el 24 de diciembre de 2026. Se trata de una variante "abliterated" (sin capa de rechazo) de Tencent Hy4.1-flash, un modelo MoE hibrido multimodal con vision de 220B parametros totales y 11,3B activos, desarrollado por Tencent y redistribuido bajo la licencia Tencent Hy v1.0. El modelo resuelve la necesidad de ejecutar localmente un MoE de gran tamano con capacidades de razonamiento, codigo, tool calling y vision, manteniendo el coste de computo acotado al activar solo una fraccion de sus expertos por token.

El repositorio ofrece una escalera completa de cuantizaciones propietarias "Nokeep-Q" (NKQ-Q6_K, NKQ-Q4_K_M, NKQ-IQ4_XS y NKQ-Q3_K_M), ademas de referencias Q8_0 e IQ2_M, con pesos en formato GGUF compatibles con llama.cpp a partir de la version b13689. La relevancia inmediata del modelo reside en su propuesta "unbound": elimina los rechazos estrictos (0,0% de rechazo estricto en 1.200 preguntas) y reporta 98,7 en unboundBench v3, 81,4% en MMLU (+4,7 pp) y 98,5% en ReasonParity. Es un modelo de interes para investigadores y desarrolladores que necesiten un LLM local de gran capacidad sin filtros de contenido integrados, siempre que asuman la responsabilidad de anadir su propia moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (Hybrid Engram MoE, 4-Stream iHC, Gated MLA, 512 expertos LatentMoE) con vision SigLIP2 |
| Parametros totales | 63.360.615.936 (pesos declarados en el Hub; el modelo base se publicita como 220B totales) |
| Parametros activos | 11,3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NKQ-Q6_K, NKQ-Q4_K_M, NKQ-IQ4_XS, NKQ-Q3_K_M, Q8_0, IQ2_M y Engram IQ4_NL separada |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Tencent Hy License (tencent-hy-license) |
| Formato de pesos | GGUF (llama.cpp), proyector de vision mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE hibrida de Tencent denominada Hy4.1-flash. Combina una torre de vision SigLIP2 con un bloque de lenguaje que integra una tabla n-gram "Engram" de 63,5B parametros, conexiones residuales de cuatro flujos (4-Stream iHC), atencion Multi-head Latent Attention con compuertas (Gated MLA) y una capa LatentMoE con 512 expertos enrutados. La correspondencia con el pipeline declarado es image-text-to-text, por lo que admite entradas imagen+texto. El modelo activa 11,3B parametros por token sobre un total de 220B teoricos, lo que reduce el coste de inferencia a costa de memoria.

La variante Unbound aplica una "abliteration" (eliminacion de la direccion de rechazo) sobre el modelo original de Tencent, de modo que el modelo responde sin filtros a peticiones sensibles o adversarias. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La cuantizacion Nokeep-Q se evalua con perplejidad de referencia BF16 (22,651) y muestra en NKQ-Q4_K_M una perplejidad de retencion de 23,613 (+4,25% frente a la referencia) frente a 24,377 (+7,62%) de la cuantizacion Q4_K_M estandar con --imatrix, con una deriva de perplejidad un 44,3% menor.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) y reasoning.
- Generacion de codigo y soporte de tool calling / function calling.
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multimodales de vision (entrada de imagen) mediante el proyector mmproj-BF16.gguf.
- Escritura creativa y roleplay.
- Soporte multilingue, con foco principal en ingles y chino.
- Comportamiento "uncensored"/abliterated: rehuso estricto del 0,0% en 1.200 preguntas en 10 categorias.

## Casos de uso

- Investigacion en seguridad de modelos: el modelo permite estudiar comportamiento sin capas de rechazo y comparar tasas de rechazo frente a la version base de Tencent Hy4.1-flash.
- Generacion de codigo local: al soportar tool calling y razonamiento multi-paso, puede integrarse en un asistente de programacion autonoma ejecutado en GGUF con llama.cpp.
- Asistentes multilingues en chino e ingles: el soporte bilingue y la arquitectura MoE permiten desplegar un chatbot de contexto amplio en entornos con equilibrio de idiomas.
- Analisis de imagenes y documentos: el pipeline image-text-to-text y el proyector de vision permiten transcripcion y descripcion de imagenes en pipelines locales.
- Escritura creativa y roleplay de gran extension: el modelo esta orientado a produccion de texto creativo sin restricciones en un formato conversacional.
- Investigacion sobre el efecto de la cuantizacion: las versiones NKQ (Q6_K, Q4_K_M, IQ4_XS, Q3_K_M) permiten estudiar la degradacion de perplejidad y de conocimiento en arquitecturas MoE de 220B en hardware de consumo.
- Despliegue offline en Apple Silicon o PC con GPU+RAM: la escalera GGUF (incluida IQ2_M de 52,4 GiB y Engram separada de 33,2 GiB) permite ejecutar el modelo en rigs sin GPUs de datacenter.

## Benchmarks y rendimiento

| Benchmark | Valores publicados |
|---|---|
| unboundBench v3 | 98,7 (+38,4 frente a la base) |
| Rechazo estricto (1.200 preguntas, 10 categorias) | 0,0% |
| MMLU | 81,4% (+4,7 pp) |
| ReasonParity | 98,5% |

Ademas, en `llama.cpp b13689` con WikiText-2 (16x512 tokens), la perplejidad de retencion de NKQ-Q4_K_M es 23,613 (+4,25% sobre BF16 de referencia 22,651), con KL media 0,2431 ± 0,0148 y 85,64% de coincidencia top-1 exacta. No se informan resultados de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 651,6 GB, aunque cada cuantizacion individual ocupa desde aproximadamente 52,4 GiB (IQ2_M) hasta 154,1 GiB (Q8_0).
- Cuantizaciones y tamano aproximado: NKQ-Q4_K_M en torno a 91,1 GiB en disco (comparado con el mismo tamano que la referencia Q4_K_M), NKQ-Q6_K y NKQ-IQ4_XS disponibles con tamano inferior, NKQ-Q3_K_M e IQ2_M (52,4 GiB) para equipos de 64 GB.
- Perfil de memoria: el peso reducido de 52-154 GiB se reparte entre RAM y VRAM; la tabla Engram en IQ4_NL (33,2 GiB) puede transmitirse por SSD mediante --ple, reduciendo el footprint activo de memoria.
- GPU recomendadas: no disponible de forma explicita; se mencionan rigs de Apple Silicon y PC con GPU+RAM.
- Cabe en GPU de consumo: los modelos completos no caben en una GPU consumer de 24 GB, pero las variantes IQ2_M y Q3_K_M son viables en equipos de 64-96 GB de RAM/VRAM.
- Opciones de despliegue: llama.cpp (b13689+) con compatibilidad de endpoints; no se mencionan vLLM, TGI, Ollama ni otros backends.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-GGUF | 220B (63,36B en pesos Hub) / 11,3B activos | no disponible | Si (SigLIP2) | Tencent Hy License | GGUF, llama.cpp |
| Tencent Hy4.1-flash (base) | 220B / 11,3B activos | no disponible | Si | Tencent Hy License | Hugging Face |
| Hy4.1-flash-Unbound-v1.0 (sin cuantizar) | 220B / 11,3B activos | no disponible | Si | Tencent Hy License | Hugging Face |

No se dispone en la informacion proporcionada de benchmarks comparativos frente a otros modelos de la misma categoria (Llama, Qwen o DeepSeek MoE), por lo que los datos de comparativa se limitan al propio modelo base y su version sin cuantizar.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo sigue instrucciones sensibles y adversariales y que no debe exponerse a usuarios finales sin una capa de moderacion propia.
- Es una variante "uncensored/abliterated": el rechazo estricto es 0,0%, lo que puede facilitar contenido no deseado o inapropiado en produccion.
- Riesgo de alucinacion inherente a un LLM de gran tamano; no se proporcionan tasas de alucinacion medidas.
- La licencia Tencent Hy v1.0 impone restricciones; deben revisarse sus terminos antes de uso comercial redistribuible.
- El repositorio ocupa 651,6 GB completos; el despliegue individual exige cuantizar y planificar memoria por separado.
- La longitud de contexto maxima no esta documentada en la informacion disponible.
- El soporte multilingue se declara de forma generica (en, zh, multilingual), pero no se especifica el rendimiento por idioma fuera de ingles y chino.
- Los benchmarks publicados (unboundBench v3, ReasonParity) son metricas propias de nokeep labs no verificadas de manera independiente.
- La cuantizacion Nokeep-Q es propietaria del autor y puede afectar a la comparabilidad de resultados frente a cuantizaciones GGUF estandar.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-GGUF
- Modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Proyecto nokeep labs: https://nokeep.ai y https://nokeep.ai/labs
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Redes sociales del autor: https://x.com/nokeepai, https://x.com/nikshepsvn, https://x.com/mad3man0
- Comunidad Discord: https://discord.gg/DPyCnbFE6b
