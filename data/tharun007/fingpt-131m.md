# Tharun007/FinGPT-131M

## Resumen

FinGPT-131M (publicado en la model card como TaxGPT-131M) es un modelo de lenguaje decoder-only de aproximadamente 131 millones de parámetros entrenado desde cero por el usuario Tharun007 sobre un corpus de texto regulatorio centrado en GST (impuesto sobre bienes y servicios) y materia fiscal. No es un fine-tuning de GPT-2, sino un entrenamiento propio que reutiliza el tokenizador BPE de GPT-2 con un vocabulario de 50.257 tokens. Su propósito declarado es la experimentación e investigación en modelado de lenguaje sobre texto tributario.

El modelo sigue una arquitectura transformer convencional con 13 capas, dimensión oculta de 768, 12 cabezas de atención, activación GELU, atención causal de producto escalar y weight tying entre la capa de embedding y la de salida. La longitud de contexto es de solo 1024 tokens, lo que lo sitúa muy por debajo de los estándares actuales y limita su uso a fragmentos cortos de texto.

Su relevancia es acotada: se trata de un modelo de nicho, con 21 descargas y 1 like en el momento de la consulta, pensado como ejercicio de entrenamiento sobre un dominio especializado (fiscalidad) más que como herramienta de producción. La licencia MIT facilita su reutilización, pero el propio autor advierte que no debe considerarse una fuente de asesoramiento legal o fiscal autoritativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal, scaled dot-product attention) |
| Parametros totales | 131.497.728 (≈131,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | no disponible (corpus presumiblemente en ingles por el dominio GST; no declarado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 13 capas con hidden size de 768, 12 cabezas de atención (64 dimensiones por cabeza), activación GELU, atención causal de producto escalar estándar y weight tying entre embeddings de entrada y proyección de salida. El vocabulario de 50.257 tokens corresponde al tokenizador BPE de GPT-2, reutilizado sin cambios. No incorpora innovaciones arquitectónicas destacables: es una implementación clásica tipo GPT-2 a escala reducida.

El entrenamiento se realizó desde cero sobre un corpus de texto regulatorio de GST y fiscalidad. La model card reporta el mejor checkpoint en el paso 11.250 con una pérdida de validación de 2,7641. No se especifican el número total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF, DPO o instrucción supervisada. Tampoco se documentan detalles de la configuración de entrenamiento (batch size, learning rate, hardware utilizado).

## Capacidades

- Generación de texto autoregresiva sobre dominio fiscal y regulatorio (GST), limitada a continuaciones de hasta 1024 tokens.
- Modelado de lenguaje base: no se declara un modo de instrucciones ni ajuste conversacional, por lo que su comportamiento esperado es el de un modelo de continuación de texto, no de asistente.
- Capacidad multilingüe: no declarada; el vocabulario GPT-2 está sesgado hacia el inglés.
- Tool calling / function calling: no soportado de forma nativa.
- Razonamiento multi-paso y uso como agente: no soportado de forma fiable a esta escala y sin ajuste específico.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Experimentación académica en modelado de lenguaje de dominio: sirve como baseline pequeño para estudiar cómo se comporta un transformer de 131 M entrenado exclusivamente con texto fiscal, comparando curvas de pérdida y perplejidad frente a modelos de propósito general.
- Generación de borradores de texto administrativo fiscal: puede producir continuaciones de párrafos sobre GST que un revisor humano debe validar; útil para prototipos de plantillas internas, nunca como salida final.
- Etiquetado y clasificación auxiliar por perplejidad: al estar entrenado en el dominio, puede emplearse para puntuar la verosimilitud de fragmentos regulatorios y detectar texto anómalo o fuera de dominio.
- Fine-tuning posterior sobre un corpus propio: sus 131 M de parámetros permiten ajustarlo en una única GPU de consumo para tareas concretas (extracción de entidades fiscales, normalización de referencias normativas) partiendo de un conocimiento previo del dominio.
- Docencia y demostraciones de entrenamiento desde cero: su tamaño reducido y su licencia MIT lo hacen adecuado para talleres donde se muestra el ciclo completo de tokenización, entrenamiento y evaluación.
- Prototipado de autocompletado en herramientas internas de contabilidad: con contexto de 1024 tokens puede sugerir terminaciones de descripciones de asientos o cláusulas breves, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de validación del mejor checkpoint (2,7641 en el paso 11.250); no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de dominio fiscal.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,53 GB solo para pesos (131,5 M × 4 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB.
- VRAM en fp16/bf16: alrededor de 0,26 GB para pesos; cabe holgadamente en cualquier GPU de consumo.
- VRAM en cuantización de 8 bits: aproximadamente 0,13 GB; en 4 bits, unos 0,07 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en todas las gamas actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; conversión a GGUF para llama.cpp u Ollama; vLLM y TGI son compatibles en teoría, aunque para este tamaño el beneficio de un servidor de inferencia dedicado es marginal.
- Latencia y throughput: no disponibles; a 131 M de parámetros y contexto de 1024, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FinGPT-131M (TaxGPT-131M) | 131,5 M | 1024 | MIT | Hugging Face (21 descargas) | Entrenado desde cero en corpus GST/fiscal |
| GPT-2 small | 124 M | 1024 | MIT | Ampliamente disponible | Modelo de propósito general, mismo tokenizador y escala comparable |
| DistilGPT-2 | 82 M | 1024 | Apache 2.0 | Ampliamente disponible | Destilado de GPT-2, orientado a eficiencia |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Ampliamente disponible | Escala superior, con ajuste de instrucciones |

La comparación directa con GPT-2 small es la más pertinente por tamaño y tokenizador; no hay datos de benchmarks que permitan afirmar superioridad o inferioridad en tareas estándar. Frente a TinyLlama, la diferencia de escala (8×) y de contexto es sustancial.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no debe tratarse como fuente de asesoramiento legal o fiscal autoritativo.
- Riesgo elevado de alucinación en un dominio donde los datos deben ser exactos y están sujetos a cambios normativos.
- Contexto muy corto (1024 tokens), insuficiente para documentos regulatorios completos o conversaciones multi-turno largas.
- Idiomas soportados no declarados; el tokenizador GPT-2 y el dominio GST sugieren un sesgo fuerte hacia el inglés.
- No hay ajuste de instrucciones ni de seguridad documentado; puede generar contenido inapropiado o incorrecto sin filtros.
- Sesgos de dominio: el corpus de entrenamiento, no documentado en composición ni tamaño, puede sobrerrepresentar ciertas jurisdicciones o normativas concretas.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y la falta de evaluación hacen desaconsejable su uso en producción sin validación humana.
- El nombre del repositorio (FinGPT-131M) y el de la model card (TaxGPT-131M) no coinciden, lo que puede generar confusión en la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tharun007/FinGPT-131M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
