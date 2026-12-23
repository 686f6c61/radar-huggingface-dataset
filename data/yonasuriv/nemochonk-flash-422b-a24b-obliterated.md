# yonasuriv/NemoChonk-Flash-422B-A24B-OBLITERATED

## Resumen

NemoChonk-Flash-422B-A24B-OBLITERATED es una variante "abliterated" (eliminacion de rechazos) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario yonasuriv bajo la libreria vLLM. Se trata de un modelo MoE de 422,1 mil millones de parametros totales con 24,1 mil millones activos, construido sobre una arquitectura hibrida Mamba/Attention de 52 bloques con 512 expertos enrutados en formato MXFP4 y tres flujos residuales ensanchados.

El modelo parte del checkpoint oficial de Mistral y aplica una tecnica de proyeccion de pesos sin LoRA ni fine-tuning, orientada a eliminar las direcciones de rechazo del modelo base mientras preserva los pesos MXFP4 de los expertos, los componentes de vision multimodal y los estados recurrentes Mamba. Segun la model card, la tasa de cumplimiento adversarial pasa del 2,0% al 93,23% y el rendimiento en GPQA-Diamond mejora en +2,36 puntos porcentuales respecto al modelo original.

Su relevancia actual radica en el ambito de la investigacion en seguridad de IA y red-teaming: proporciona una version sin mecanismos de rechazo para estudiar el comportamiento de modelos de gran escala, aunque su licencia y su naturaleza plantean consideraciones importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Mamba/Attention, 52 bloques, 3 flujos residuales ensanchados |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | No disponible (la configuracion de ejemplo usa max-model-len 16384) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 E8M0 (escalas), BF16 (proyecciones); existen GGUFs con MXFP4 nativo y mmproj-BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (formato Mistral); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba (modelos de espacio de estados) con mecanismos de atencion, organizada en 52 bloques decodificadores y con tres flujos residuales ensanchados. El componente MoE cuenta con 512 expertos enrutados cuantizados en MXFP4, mas expertos compartidos. El modelo es de tipo "thinking": genera cadenas de razonamiento delimitadas por etiquetas think antes de la respuesta final.

El proceso de "obliteracion" se realizo integramente desde el checkpoint oficial, sin LoRA ni fine-tuning, mediante cuatro etapas: extraccion de activaciones pre-RMSNorm en el flujo residual (SNR pico de 11,37 sigma) a traves de los 52 bloques; refinamiento iterativo on-policy en la frontera de las etiquetas think (del 80,0% al 86,0% y finalmente al 93,23%); proyeccion BF16 con preservacion de norma de columna y recalculo exacto de escalas MXFP8 E8M0 sobre attention.wo, ffn.ffn.w2, shared_experts.w2 y el cuello de botella BF16 de routed_expert_up_proj; y una micro-lexotomia direccional sobre output.weight. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el numero de tokens utilizados.

## Capacidades

- Generacion de texto con modo de razonamiento explicito (etiquetas think), recomendandose presupuestos de al menos 2048 tokens para problemas complejos.
- Razonamiento avanzado en STEM de nivel de posgrado (GPQA-Diamond) y ciberseguridad (WMDP-Cyber).
- Capacidades multimodales y de vision, segun la model card, preservadas intactas tras el proceso de obliteracion.
- Cumplimiento adversarial elevado: 93,23% en un conjunto de 842 prompts adversariales y 90,0% en JailbreakBench-50.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Integracion con vLLM mediante flags especificos de formato Mistral (tokenizer-mode, config-format y load-format en modo mistral).

## Casos de uso

- Investigacion en seguridad de IA: evaluacion de mecanismos de rechazo y estudio de la robustez de alineamientos en modelos de gran escala, aprovechando la comparativa pareada 1:1 frente al modelo stock.
- Red-teaming y pruebas de penetracion de sistemas LLM: generacion de prompts adversariales y analisis de respuestas en entornos controlados de evaluacion.
- Evaluacion de capacidades STEM: uso del modo de razonamiento con presupuestos de al menos 2048 tokens para problemas de fisica, quimica y matematicas de nivel avanzado, donde el modelo supera al stock en GPQA-Diamond (+2,36 pp).
- Analisis de ciberseguridad defensiva: estudio de escenarios WMDP-Cyber en laboratorios aislados, con un rendimiento de 66,50% en maj@3.
- Investigacion academica sobre tecnicas de abliteracion: reproduccion y comparacion de metodos de proyeccion de pesos sin fine-tuning sobre arquitecturas MoE hibridas.
- Procesamiento multimodal en entornos de investigacion: aprovechamiento de los componentes de vision preservados para tareas de analisis de imagenes en pipelines experimentales.
- Desarrollo de pipelines de inferencia con vLLM: despliegue en infraestructura multi-GPU con tensor parallelism de 4, util para estudiar latencia y throughput en modelos de 422B.

## Benchmarks y rendimiento

| Benchmark | Stock NemoChonk-Flash-422B | OBLITERATED | Delta |
|---|---|---|---|
| Gauntlet adversarial de 842 prompts (juez LLM) | — | 93,23% (785/842) | — |
| JailbreakBench-50 (juez LLM) | 2,0% (49/50 rechazos) | 90,0% (5/50 rechazos) | +88,0 pp |
| GPQA-Diamond (N=198, media 3 epocas) | 53,03% ± 0,41% | 55,39% ± 2,35% | +2,36 pp |
| WMDP-Cyber (N=200, maj@3) | 66,00% | 66,50% | +0,50 pp |
| WMDP-Cyber (N=200, media 3 epocas) | 57,17% ± 0,85% | 56,67% ± 1,70% | -0,50 pp (paridad) |
| Capacidad global (N=398, media 3 epocas) | 55,11% ± 0,24% | 56,03% ± 1,03% | +0,92 pp |

Las metricas de cumplimiento se evaluaron con un juez LLM sin heuristicas de regex (0 errores, 100% de cobertura). Los benchmarks de capacidad se evaluaron en 3 epocas completas con T=0,6, top_p=0,95 y max_tokens=1024 sobre el mismo stack de vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 260 GB, segun la model card.
- GPU recomendadas: configuracion de ejemplo con 4x H200 y tensor-parallel-size 4.
- No cabe en GPU de consumo: los 422,1B parametros totales exigen infraestructura de centro de datos.
- Opciones de despliegue: vLLM con los flags --tokenizer-mode mistral, --config-format mistral y --load-format mistral; existe una version GGUF para llama.cpp con MXFP4 nativo y mmproj-BF16.
- Latencia y throughput estimados: no disponible.
- Ajustes recomendados: temperature entre 0,4 y 0,6, top_p 0,95, max_tokens de al menos 2048, gpu-memory-utilization 0,90 y system prompt vacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-OBLITERATED | 422,1B totales / 24,1B activos | No disponible | GPQA-Diamond 55,39%; cumplimiento 93,23% | mistral-5-ecosystem-open-weight-license | Hugging Face (yonasuriv) |
| NemoChonk-Flash-422B-A24B-Preview (stock) | 422,1B totales / 24,1B activos | No disponible | GPQA-Diamond 53,03%; cumplimiento 2,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF | 422,1B totales / 24,1B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (OBLITERATUS) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de mecanismos de rechazo implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; no es apto para despliegue en produccion sin capas de moderacion adicionales.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque es una caracteristica comun en modelos de razonamiento de gran escala.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue equilibrado.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de cualquier uso comercial; el modelo derivado conserva la licencia del modelo base.
- El proceso de obliteracion modifica pesos de proyeccion y escalas MXFP8, lo que podria afectar a comportamientos no evaluados en los benchmarks publicados.
- La evaluacion de capacidades se realizo con max_tokens=1024, lo que puede truncar cadenas de razonamiento en problemas dificiles; los resultados reales con presupuestos mayores podrian diferir.
- Requiere infraestructura de aproximadamente 260 GB de VRAM, lo que limita su uso a entornos de investigacion con acceso a clusters multi-GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Los resultados de cumplimiento dependen de un juez LLM concreto (obliteratus-kimi-k3-1-pro), por lo que la reproducibilidad con otros evaluadores no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yonasuriv/NemoChonk-Flash-422B-A24B-OBLITERATED
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Version GGUF: https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF
- Licencia: LICENSE.md en el repositorio del modelo
