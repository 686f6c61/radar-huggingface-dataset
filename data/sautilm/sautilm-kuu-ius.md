# sautilm/SautiLM-Kuu-Ius

## Resumen

SautiLM-Kuu-Ius es un ajuste fino en LoRA y posterior cuantización GGUF del modelo Gemma 3 4B IT de Google, orientado a consultas legales en la República Democrática del Congo (DRC) y el espacio OHADA. Lo desarrolla SautiLM Research, con sede en Bunia (Ituri, RDC), y forma parte de una familia de modelo modular con varios niveles de despliegue (Jua, Nuru, Kuu y Radi) diseñada para funcionar en modo totalmente offline en estaciones de trabajo de escritorio.

El modelo base es un transformer denso de 4.000 millones de parámetros con una ventana de contexto configurada en 4.096 tokens (`n_ctx=4096`). Se distribuye únicamente como GGUF `Q4_K_M` de 2.382,37 MB, con soporte declarado para francés, inglés y suajili. Su relevancia actual radica en la propuesta de un flujo legal soberano y sin conexión para tribunales y abogados congoleños, aunque el propio autor lo etiqueta como prototipo de investigación pre-piloto.

El ajuste se realizó sobre 338 ejemplos verificados con aislamiento estricto de dominio (0 % de filtración entre corpus), 74 pasos de entrenamiento con LoRA de rango 8, y la evaluación de runtime arrojó 7 aciertos sobre 8 frente a 6 sobre 8 del modelo base sin pasos. Los pesos paramétricos por sí solos fallan 0 de 3 en el benchmark legal held-out `domain_eval_v2`, por lo que el despliegue exige recuperación aumentada sobre una base SQLite de 6.251 pasajes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 4B IT) cuantizado a GGUF `Q4_K_M` mediante llama.cpp |
| Parametros totales | 4B (según el modelo base `unsloth/gemma-3-4b-it`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (`n_ctx=4096`) |
| Tipos de cuantizacion | `Q4_K_M` (4 bits, etiqueta del autor: `Q4_K_M_WORKSTATION`) |
| Idiomas soportados | Francés (fr), inglés (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (`sautilm-kuu-ius-q4_k_m.gguf`, 2.382,37 MB); el repositorio declara etiquetas `gguf` y `safetensors`, pero solo se documenta el artefacto GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Gemma 3 4B IT: un transformer denso de 4.000 millones de parámetros con atención estándar y una ventana de contexto operativa de 4.096 tokens en esta build. El autor no introduce cambios estructurales sobre el modelo base; el valor añadido está en el ajuste de dominio y en el empaquetado para ejecución local.

El entrenamiento consistió en un ajuste fino con LoRA (`r=8`, `alpha=16`) durante 74 pasos sobre 338 ejemplos verificados de dominio legal congoleño y OHADA. La pérdida de entrenamiento final fue de 2,6383 y la mejor de validación de 3,6293. El autor indica aislamiento estricto de dominio durante la preparación de datos (0 % de contaminación cruzada con el corpus Bbadha, usado en otras variantes de la familia). No se documenta uso de RLHF, DPO ni ningún algoritmo de preferencia; tampoco se describe un pipeline de datos adicional ni un conjunto de instrucciones sintéticas.

## Capacidades

- Generación de texto conversacional en francés, inglés y suajili.
- Consultas y explicaciones sobre derecho de la RDC y normativa OHADA, siempre que se apoyen en recuperación externa.
- Cumplimiento de instrucciones básicas heredadas del ajuste IT de Gemma 3.
- Soporte de contexto multilingüe con cambio de idioma dentro de la conversación.
- Integración prevista con herramientas auxiliares definidas por el autor: base de datos SQLite con índices FTS5/FTS4, verificador de citas legales (`LegalCitationVerifier`) y calculadores deterministas de custodia y sucesiones.
- Ejecución completamente offline en hardware de escritorio, sin dependencia de API externa.
- No se documentan capacidades de visión, audio, tool calling nativo, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Asistencia documental en juzgados de la RDC: el modelo puede redactar borradores de escritos y resúmenes de expedientes apoyándose en la búsqueda sobre la base de 6.251 pasajes legales, con verificación obligatoria de las citas generadas antes de entregar el texto al usuario.
- Consulta de normativa OHADA por parte de despachos locales: permite formular preguntas en francés sobre actas uniformes y obtener respuestas con referencias recuperadas del corpus, en un entorno sin conexión que evita filtrar datos del cliente.
- Atención inicial en clínicas o centros legales rurales: al funcionar offline con 2,38 GB de pesos, puede desplegarse en estaciones de trabajo modestas donde la conectividad es intermitente o inexistente.
- Formación y apoyo a estudiantes de derecho: el modelo sirve como tutor de refuerzo para explicar conceptos básicos, siempre que las salidas se contrasten con el verificador de citas para evitar artículos inventados.
- Asistencia en suajili para usuarios de África Oriental: cubre consultas legales básicas en sw dentro del contexto de la cooperación regional con la RDC.
- Investigación sobre ajuste fino de bajo coste: el repositorio documenta el proceso completo (74 pasos LoRA, r=8) y sirve como referencia reproducible para adaptar modelos de 4B a dominios jurídicos con muy pocos ejemplos.
- Prototipado de flujos legales aumentados con RAG: el modelo está pensado como generador de segunda etapa en una arquitectura de recuperación, lo que permite evaluar el impacto de la cuantización `Q4_K_M` en la fidelidad de citas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta las métricas de su propia evaluación interna:

| Evaluación | Resultado |
|---|---|
| Runtime verification (modelo base, 0 pasos) | 6/8 |
| Runtime verification (modelo ajustado, 74 pasos) | 7/8 |
| `domain_eval_v2` (benchmark legal held-out, sin RAG) | 0/3 |
| Pérdida de entrenamiento final | 2,6383 |
| Mejor pérdida de validación | 3,6293 |

## Requisitos de hardware

- Memoria mínima declarada: 8 GB de RAM en estación de trabajo de escritorio.
- VRAM estimada para inferencia: alrededor de 2,5–3 GB adicionales con la cuantización `Q4_K_M`, además de la memoria del sistema operativo y del contexto.
- GPU recomendadas: el autor indica Vulkan o CUDA como configuración recomendada, sin concretar modelos de GPU.
- GPU de consumo: un artefacto de 2,38 GB encaja previsiblemente en tarjetas con 6–8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque el autor no ofrece mediciones por modelo.
- Exclusión explícita: el modelo no está destinado a APKs móviles; la variante móvil es SautiLM-Kuu 1B.
- Despliegue: llama.cpp (formato GGUF), con soporte de backend Vulkan o CUDA; el repositorio usa `library_name: gguf`. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia declarada: 23–28 segundos por turno en GPU con Vulkan. No se publica throughput en tokens por segundo ni latencia para CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SautiLM-Kuu-Ius | 4B | 4.096 tokens | Gemma Terms of Use | GGUF `Q4_K_M` en Hugging Face |
| Google Gemma 3 4B IT | 4B | No disponible en esta ficha | Gemma Terms of Use | Modelo base; pesos oficiales en Hugging Face |
| SautiLM-Kuu (otras variantes: STEM, Med) | 4B | 4.096 tokens según la documentación de la familia | Gemma Terms of Use | GGUF |
| SautiLM-Jua | 270M | No disponible | No disponible | LiteRT-LM para móvil |

La comparación directa con alternativas de ajuste legal no es posible con la información disponible: no se han encontrado modelos de dominio equivalente con métricas públicas comparables en el material proporcionado.

## Limitaciones y advertencias

- Prototipo de investigación pre-piloto: el autor exige verificación por parte de un clínico o abogado antes de cualquier uso real.
- Falla sistemáticamente el benchmark legal held-out `domain_eval_v2` (0/3) sin recuperación; inventa números de artículo y siglas OHADA cuando no está anclado en contexto.
- En producción debe combinarse obligatoriamente con la base SQLite `sautilm_codes_rdc.sqlite` (6.251 pasajes) con FTS5/FTS4, el componente `LegalCitationVerifier` y calculadores deterministas de custodia y sucesiones.
- Riesgo alto de alucinación jurídica: las citas generadas sin verificación posterior no deben publicarse ni usarse en procedimientos.
- El ajuste se realizó con solo 338 ejemplos, lo que limita la cobertura temática y favorece el sobreajuste a los casos del corpus.
- El contexto efectivo está fijado en 4.096 tokens: no admite expedientes largos sin fragmentación previa.
- Cobertura lingüística restringida a francés, inglés y suajili; el autor no menciona acceso a las lenguas nacionales de la RDC.
- Licencia Gemma Terms of Use: el uso comercial exige cumplir con las restricciones de uso prohibido y las condiciones de redistribución de Google.
- Latencia de 23–28 s por turno en GPU Vulkan, poco adecuada para interacción en tiempo real o atención al cliente en directo.
- Excluido de APKs móviles; solo se contempla como estación de trabajo legal de escritorio.

## Enlaces

- Hugging Face: https://huggingface.co/sautilm/SautiLM-Kuu-Ius
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Sitio web de SautiLM: https://sautilm.com
- Socio técnico MusanTek: https://www.musantek.com
