# sudhanshu42844/medsparse-oncotrace-dpo-v2

## Resumen

MedSparse OncoTrace DPO v2 es un modelo de lenguaje de investigación de 40,6 millones de parámetros desarrollado por Sudhanshu Shukla en su AI Lab, especializado en preguntas y respuestas sobre literatura oncológica y vacunas contra el cáncer. Se trata de un Mixture-of-Experts disperso de inspiración Mixtral entrenado desde cero, no de pesos oficiales de Mistral o Mixtral, y su propósito es servir como banco de pruebas para arquitecturas MoE eficientes en dominios médicos acotados.

El modelo es la segunda iteración de la familia OncoTrace: parte de un SFT sobre MIRIAD (38,8M de parámetros), se convierte de forma funcional a atención con grouped-query y sliding-window con sinks, incorpora 16 expertos enrutados (top-8) más un experto compartido por capa, y se somete a preentrenamiento continuado sobre 23,9 millones de abstracts de PubMed antes de una fase final de DPO con ajuste completo de parámetros.

Su relevancia actual es metodológica más que práctica: demuestra que es posible escalar la arquitectura de un modelo pequeño preservando el conocimiento adquirido y aplicar DPO con salvaguardas contra el rambling en un modelo de 40M. El autor advierte explícitamente que las puntuaciones en benchmarks médicos están en el nivel del azar y que el modelo no debe usarse para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (inspirado en Mixtral), 4 capas, hidden 384, GQA 6 query / 2 KV heads, atención híbrida sliding-window (512) / global con attention sinks |
| Parametros totales | 40.566.936 (todos entrenados, sin LoRA) |
| Parametros activos | 16 expertos enrutados (top-8) + 1 experto compartido por capa; número exacto de parámetros activos no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos y código) |
| Formato de pesos | safetensors (PyTorch nativo, clase `MixtralLM`, no `AutoModel` de Transformers) |
| Vocabulario | BPE de 30.001 tokens |
| Modelo base | sudhanshu42844/medsparse-healthcare-miriad-sft |
| Dataset de entrenamiento | miriad/miriad-5.8M, MedRAG/pubmed |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso de 4 capas con dimensión oculta 384, atención grouped-query con 6 cabezas de consulta y 2 de clave-valor, y un esquema híbrido de atención que combina ventana deslizante de 512 tokens con atención global y attention sinks. Cada capa incorpora 16 expertos enrutados con top-8 y un experto compartido, siguiendo el patrón de Mixtral pero a una escala mucho menor. El vocabulario BPE es de 30.001 tokens y el contexto máximo de 4.096 tokens. Los pesos se distribuyen como PyTorch nativo en `model.safetensors`, con el código en el paquete `medsparse/`.

El entrenamiento se desarrolló en tres etapas. Primero, un SFT sobre MIRIAD (38,8M de parámetros, versión v1). Después, una conversión funcional que preserva el comportamiento para adoptar GQA, atención híbrida con sinks y los 16 expertos más el compartido. A continuación, preentrenamiento continuado sobre MedRAG/PubMed (23,9 millones de abstracts): 142.513 pasos, 2,10 mil millones de tokens, con las capas oncológicas sobrerrepresentadas y replay de Q&A de MIRIAD cada 5 pasos, lo que redujo la entropía cruzada en validación de 6,57 a 2,80. Finalmente, DPO con ajuste completo de parámetros durante 1 época sobre el currículo de vacunas contra el cáncer de MIRIAD: pares donde la respuesta elegida es la referencia de MIRIAD y la rechazada es una muestra del propio modelo, descartando las rechazadas con F1 superior a 0,5 y las truncadas por longitud, sin penalizar `<eos>` en las rechazadas. La pérdida combina DPO (β 0,3), NLL con peso 1,0 sobre la respuesta elegida y las pérdidas de balanceo de carga del MoE, con LR 1e-6 y 1.840 pasos. La selección de checkpoint se hizo por calidad de respuesta (F1 sobre 200 preguntas retenidas), no por pérdida DPO, quedándose en el paso 1.000. Todo el entrenamiento corrió en una única GPU en la nube.

## Capacidades

- Generación de texto en inglés sobre temas oncológicos y de vacunas contra el cáncer, con formato de prompt específico (`### System:`, `### User:`, `### Assistant:`).
- Respuesta a preguntas educativas de medicina con reconocimiento explícito de incertidumbre, según el system prompt de entrenamiento.
- Razonamiento limitado sobre abstracts de PubMed y Q&A de MIRIAD.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: solo inglés.
- No dispone de modo thinking, visión ni audio.
- Capacidad de generar respuestas que terminan por sí solas (91,5% en evaluación), con control de repetición de 4-gramas (0,194).

## Casos de uso

- Investigación sobre arquitecturas MoE de pequeña escala: el modelo sirve como referencia reproducible para estudiar conversión funcional de attention, enrutamiento de expertos y balanceo de carga en un presupuesto de 40M de parámetros.
- Estudio de DPO en modelos diminutos: la model card documenta con detalle la selección de pares, el filtrado de rechazadas y la selección de checkpoint por F1, lo que lo convierte en un caso práctico para experimentos de alineación a baja escala.
- Generación de borradores educativos sobre oncología: puede producir texto introductorio sobre mecanismos de vacunas o inmunología tumoral, siempre con revisión humana contra la literatura citada.
- Banco de pruebas de pipelines de evaluación médica: sus scripts en `eval/` permiten replicar puntuaciones en MedMCQA, PubMedQA y MMLU medical para comparar metodologías de scoring por log-likelihood.
- Experimentos de preentrenamiento continuado con replay: el esquema de mezclar PubMed con Q&A de MIRIAD cada 5 pasos es reutilizable para estudiar olvido catastrófico en modelos pequeños.
- Docencia y divulgación: ilustra de forma tangible las limitaciones de los modelos de lenguaje en dominios médicos, ya que sus resultados en exámenes están al nivel del azar y por debajo del baseline trivial en PubMedQA.
- Prototipado de interfaces de Q&A médico con `MedicalQAEngine`: permite integrar el modelo en demos locales con `device="auto"` para validar flujos de prompt y formato de salida antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluación zero-shot con decodificación greedy sobre preguntas retenidas de MIRIAD (perplejidad sobre unas 1.000 preguntas, generación sobre 200):

| Modelo | Perplejidad respuesta ref. ↓ | Token F1 ↑ | ROUGE-L ↑ | Termina sola ↑ | 4-gramas repetidos ↓ |
|---|---|---|---|---|---|
| v1 MIRIAD SFT (38,8M) | 11,53 | 0,350 | 0,274 | 100% | 0,132 |
| Preentrenamiento continuado PubMed (inicio DPO) | 9,10 | 0,354 | 0,279 | 93% | 0,226 |
| Este modelo (DPO v2) | 9,28 | 0,353 | 0,275 | 91,5% | 0,194 |

Benchmarks de exámenes médicos (scoring por log-likelihood de opciones):

| Benchmark | Este modelo | Inicio DPO | v1 | Referencia |
|---|---|---|---|---|
| MedMCQA validación (4.160) | 28,1% | 28,0% | 27,6% | 25% azar |
| MedMCQA subconjunto oncología (208) | 27,4% | 29,8% | 23,6% | 25% azar |
| PubMedQA etiquetado (1.000) | 33,8% | 33,7% | 39,5% | 55,2% siempre-"sí" |
| MMLU medical, 6 asignaturas (1.089) | 26,7% | 26,8% | 26,6% | 25% azar |

El autor señala explícitamente que estas puntuaciones están en el nivel del azar y que en PubMedQA el modelo queda por debajo del baseline trivial de responder siempre "sí".

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB, por lo que la inferencia en precisión nativa (probablemente fp32 o bf16) cabe holgadamente en cualquier GPU consumer; el peso en fp32 rondaría los 162 MB y en bf16 unos 81 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 queda muy sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer, incluidas integradas modernas con memoria compartida suficiente.
- Opciones de despliegue: el modelo no es un `AutoModel` de Transformers, por lo que no es directamente compatible con vLLM, TGI u Ollama sin adaptación; el autor proporciona el paquete `medsparse/` con `MedicalQAEngine.from_directory(".", device="auto")` y un script `load_model.py`. No se documenta soporte de llama.cpp ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSparse OncoTrace DPO v2 | 40,6M | 4.096 | MoE disperso, GQA, sliding-window | Apache-2.0 | Hugging Face, PyTorch nativo |
| MedSparse Healthcare MIRIAD SFT (v1) | 38,8M | No disponible | Transformer denso (versión previa) | Apache-2.0 | Hugging Face |
| Alternativas médicas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Solo para investigación; no constituye consejo médico. No debe usarse para diagnóstico, tratamiento, triaje, dosificación ni ninguna decisión clínica.
- Errores factuales en texto fluido: el modelo describe las vacunas de neoantígenos como dirigidas a antígenos asociados a tumores, cuando los neoantígenos son productos específicos de mutaciones somáticas. Versiones anteriores invirtieron efectos reportados en la literatura.
- Respuestas genéricas y repetitivas en ocasiones, típico de un modelo de este tamaño; el DPO v2 redujo la repetición de 4-gramas un 14% pero no eliminó el problema.
- Solo inglés, entrenado con abstracts de investigación y Q&A, no con guías clínicas ni historiales de pacientes.
- Puntuaciones en benchmarks médicos al nivel del azar e inferiores al baseline trivial en PubMedQA; no debe citarse para Q&A médico de estilo examen.
- Licencia Apache-2.0 permite uso comercial de pesos y código, pero las advertencias de investigación y no uso clínico siguen aplicando.
- No es compatible directamente con `AutoModel` de Transformers, lo que limita su integración en ecosistemas estándar de despliegue.
- El contexto de 4.096 tokens limita la cantidad de literatura que puede procesar por consulta.
- Sesgos conocidos: no documentados explícitamente en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/medsparse-oncotrace-dpo-v2
- Modelo base (SFT MIRIAD): https://huggingface.co/sudhanshu42844/medsparse-healthcare-miriad-sft
- Dataset MIRIAD: https://huggingface.co/datasets/miriad/miriad-5.8M
- Dataset MedRAG/PubMed: https://huggingface.co/datasets/MedRAG/pubmed
- AI Lab de Sudhanshu Shukla: https://su394611-del.github.io
