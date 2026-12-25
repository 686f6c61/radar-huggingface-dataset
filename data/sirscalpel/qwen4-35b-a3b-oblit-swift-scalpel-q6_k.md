# SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K

## Resumen
Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K es una cuantización GGUF en formato Q6_K del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de Qwen con 35B parámetros totales y 3B activos. El trabajo lo firma el usuario SirScalpel, que compila sobre dos modelos intermedios de terceros: `ukisai/Swift-Qwen4-35B-A3B` y `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, y lo publica optimizado específicamente para el motor llama.cpp.

El modelo está orientado a razonamiento de largo alcance, generación de código y cadenas multi-paso agénticas, con una ventana de contexto declarada de 512K+ tokens (262144 recomendados por defecto en llama-server, escalables a 524288+ con KV cache Q8_0). Su relevancia técnica radica en que, según las mediciones del autor, esta cuantización Q6_K no solo no degrada al base BF16, sino que puntúa por encima en GPQA-Diamond (+5,0 pp), MMLU-Pro (+0,6 pp) y AIME 2026 (+2,7 pp) bajo su configuración recomendada.

La licencia es MITNC-1.0, una variante de MIT que excluye explícitamente a Anthropic PBC y afiliados, mientras que los pesos upstream conservan la licencia Apache 2.0 de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura `qwen4exp` según llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub; 35B nominales en nombre) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 512K+ declarados; 262.144 recomendados, escalables a 524.288+ con KV cache Q8_0 |
| Tipos de cuantizacion | Q6_K (7,31 BPW; archivo único de 48,01 GiB) |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE); pesos upstream Apache 2.0 |
| Formato de pesos | GGUF (safetensors del base) |
| Descargas | 1.694 |
| Likes | 0 |
| Creado / actualizado | 2026-12-17 / 2026-12-23 |

## Arquitectura y entrenamiento
El modelo sigue un patrón MoE con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. El autor indica explícitamente que el modelo se construye "injertando los pesos" (*grafting the weights*) y que no publica la receta; no hay información detallada sobre las modificaciones aplicadas a los pesos intermedios de `ukisai/Swift-Qwen4-35B-A3B` y `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, ni sobre el proceso de cuantización Q6_K más allá de que está ajustado específicamente a ese formato.

No se han publicado datos de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el base o en los modelos intermedios. El etiquetado `reasoning` y `coding` indica que el modelo conserva el modo de razonamiento extendido (`xhigh` según la model card) y las capacidades de generación de código del modelo de origen. No hay innovaciones arquitectónicas adicionales documentadas (ni decodificación especulativa ni atención lineal) más allá de las propias del base Qwen4.

## Capacidades
- Generación de texto conversacional y multi-turno.
- Razonamiento extendido (`reasoning`), con modo `xhigh` documentado en la model card.
- Generación de código e integración en flujos de desarrollo.
- Razonamiento matemático (validado en AIME 2026 y GPQA-Diamond).
- Respuesta a preguntas de conocimiento general y dominio científico (MMLU-Pro, GPQA-Diamond).
- Cadenas multi-paso agénticas estables con la configuración recomendada (T=1.0, top_p=0.95, top_k=20).
- Compatible con la API OpenAI (endpoints_compatible) vía llama.cpp.
- No se documentan capacidades de visión, audio ni tool calling específico; disponibles solo las del base, no detalladas en la información proporcionada.

## Casos de uso
- **Agentes de código en pipelines CI/CD**: el modelo mantiene coherencia en cadenas agénticas largas con T=1.0 y top_k=20; puede integrarse como servidor OpenAI-compatible mediante `llama-server` para revisión, corrección y generación iterativa de parches.
- **Atención al cliente de alta complejidad**: con 262.144 tokens de contexto por defecto (y 524.288+ opcionales con KV cache Q8_0) puede gestionar conversaciones prolongadas con historial extenso y documentación de referencia.
- **Razonamiento científico y QA de dominio**: en GPQA-Diamond obtiene 91,9%, por encima del base BF16; útil en asistentes de apoyo a investigación con preguntas de nivel doctorado.
- **Resolución de problemas matemáticos**: AIME 2026 al 96,7%, adecuado para补习, tutores matemáticos o generación de soluciones paso a paso.
- **Razonamiento multi-paso en entornos automatizados**: el autor recomienda explícitamente no bajar la temperatura ni aplicar `min_p` para evitar deriva por repetición en trayectorias profundas, lo que lo hace apto para flujos agénticos encadenados.
- **Despliegue en infraestructura con presupuesto de VRAM limitado**: al ser MoE con 3B activos, la inferencia por token es más ligera que en un denso de 35B, permitiendo servir el modelo (48 GiB en Q6_K) en estaciones o servidores con cuantización de KV cache Q8_0.
- **Sustitución de modelos densos de 30-35B en inferencia local**: útil para desarrolladores que ya ejecutan modelos como Qwen2.5-32B o similares con llama.cpp y buscan mayor rendimiento en razonamiento sin cambiar el stack.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B (BF16) | Scalpel Q6_K (medido) | Delta |
|---|---:|---:|---:|
| GPQA-Diamond | 86,9% | 91,9% (182/198) | +5,0 pp |
| MMLU-Pro | 84,9% | 85,5% | +0,6 pp |
| AIME 2026 | 94,0% | 96,7% | +2,7 pp |

Las métricas del modelo Scalpel se midieron con el motor de inferencia *Unicorn* (fork propio `basalt` del autor, aún no público) configurado en `xhigh` reasoning con T=1.0, top_p=0.95 y top_k=20. Los baselines son de precisión completa BF16. No hay más benchmarks publicados.

## Requisitos de hardware
- **VRAM estimada**: el archivo Q6_K pesa 48,01 GiB. A esa cifra hay que sumar el KV cache (Q8_0) y buffers de activación; con 262.144 de contexto la memoria adicional es considerable y depende del número de capas/KV heads (no detallado en la información disponible).
- **GPU recomendadas**: A100 80GB, H100 80GB, H200; en consumer GPU una RTX 4090 de 24GB no cabe el archivo completo, pero es viable con descarga parcial a RAM vía `-ngl` reducido (sufre penalización de latencia) o con un modelo más pequeño.
- **¿Cabe en consumer GPU?**: no completo, dado que 48 GiB supera cualquier GPU de consumo actual (24 GB máx. en RTX 4090). Requiere al menos 48+ GB de VRAM total (p. ej. 2× RTX 4090 o 2× A6000) para residir íntegro.
- **Despliegue**: `llama.cpp` (`llama-server`) con soporte para arquitectura `qwen4exp`, `-ngl 99`, `--flash-attn on`, KV cache `q8_0`; compatible con LM Studio y API OpenAI-compatible. Requiere build reciente de llama.cpp.
- **Latencia y throughput**: no disponibles. Al ser MoE con 3B activos, el throughput esperado es superior a un denso de tamaño equivalente, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K | 35B / 3B activos (56,4B en metadatos) | 512K+ | GPQA-D 91,9%, MMLU-Pro 85,5%, AIME 96,7% | MITNC-1.0 | HF, GGUF |
| Qwen4-35B-A3B (BF16 base) | 35B / 3B activos | no disponible aquí | GPQA-D 86,9%, MMLU-Pro 84,9%, AIME 94,0% | Apache 2.0 | HF, safetensors |
| SirScalpel/Qwen4-35B-A3B-Oblit-Scalpel-S_Q5 | no detallado | no disponible | no disponible | MITNC-1.0 | HF (release separado) |
| ukisai/Swift-Qwen4-35B-A3B | no detallado | no disponible | no disponible | no disponible | HF (base intermedio) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | no detallado | no disponible | no disponible | no disponible | HF (base intermedio) |

## Limitaciones y advertencias
- La receta de modificación de pesos no está publicada, lo que impide auditar qué se ha cambiado exactamente respecto al base Qwen4.
- Licencia MITNC-1.0 restringe explícitamente el uso a Anthropic PBC, afiliados, personal actuando en su nombre, crawlers, pipelines de entrenamiento/evaluación, productos y modelos internos de investigación. Para el resto los términos son MIT.
- La obligación de Apache 2.0 del base Qwen4-35B-A3B se mantiene sobre los pesos upstream.
- Riesgo de alucinación no cuantificado; no hay evaluación específica publicada.
- El autor advierte que bajar temperature o aplicar `min_p` en trayectorias largas induce repetición/pérdida de coherencia; se debe evitar en producción si se usan prompts multi-paso profundos.
- Los benchmarks del modelo Q6_K se midieron con un motor de inferencia propietario (`Unicorn` / `basalt`), no público; las cifras en llama.cpp pueden diferir.
- Requiere una build muy reciente de llama.cpp con soporte para la arquitectura `qwen4exp`; versiones anteriores pueden fallar al cargar.
- No se especifican idiomas soportados, sesgos conocidos ni restricciones adicionales de la model card más allá de la licencia.
- El contexto de 512K no implica calidad uniforme en toda la ventana; no hay evaluación publicada de calidad de atención a larga distancia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K
- Archivo GGUF: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K/blob/main/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K.gguf
- Release separado S_Q5: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Scalpel-S_Q5
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo intermedio OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
