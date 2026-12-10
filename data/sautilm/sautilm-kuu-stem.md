# sautilm/SautiLM-Kuu-STEM

## Resumen

SautiLM-Kuu-STEM es un ajuste fino (fine-tuning) del modelo Gemma 3 1B instruct de Google, desarrollado por MusanTek Research para el ecosistema SautiLM. El modelo está pensado como un asistente educativo especializado en disciplinas STEM (ciencia, tecnología, ingeniería y matemáticas) que funcione íntegramente en local, sin conexión a internet, en dispositivos móviles y tabletas Android de gama media. Su relevancia radica en el contexto para el que se diseñó: regiones de África Oriental y la República Democrática del Congo con conectividad limitada, donde un modelo de 1B parámetros cuantizado a INT4 y empaquetado en formato LiteRT-LM permite desplegar asistencia educativa offline en hardware asequible.

El modelo se distribuye como un artefacto `.litertlm` de 549,58 MB, lo que lo sitúa dentro del presupuesto de memoria de un móvil con 4 GB de RAM. Se entrenó sobre un conjunto muy reducido de 1.024 ejemplos verificados con aislamiento estricto de dominio (sin filtración de datos de otros módulos del ecosistema, como el corpus legal Bbadha), mediante LoRA con r=16 y alpha=32 durante 234 pasos. Declara soporte para francés, inglés y suajili, los tres idiomas de trabajo de la región objetivo.

La arquitectura subyacente es la de Gemma 3 1B (`Gemma3ForCausalLM`), un transformer causal de 26 capas con `hidden_size=1152` y una longitud de caché de 2.048 tokens. El modelo es relevante ahora porque ejemplifica una tendencia creciente: ajustes finos de modelos abiertos pequeños, cuantizados agresivamente y empaquetados para inferencia en el propio dispositivo, orientados a nichos concretos y a soberanía tecnológica local, en lugar de depender de APIs en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Gemma 3 1B, `Gemma3ForCausalLM`, 26 capas, `hidden_size=1152`) |
| Parámetros totales | 1B (modelo base Gemma 3 1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`cache_length=2048`) |
| Tipos de cuantización | INT4 dinámica (`dynamic_wi4b32_afp32`) |
| Idiomas soportados | francés (fr), inglés (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors en el repo |
| Tamaño del artefacto | 549,58 MB (repo: 1,7 GB) |
| Pasos de entrenamiento | 234 (LoRA r=16, alpha=32) |
| Pérdida de entrenamiento | 0,5503 (mejor validación: 1,1022) |
| Hardware objetivo | Android 8.0+, ≥ 4 GB de RAM |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-1b-it`, un transformer causal denso de 1B parámetros con 26 capas y dimensión oculta de 1.152. El ajuste fino se realizó con LoRA (r=16, alpha=32) durante 234 pasos sobre 1.024 ejemplos verificados, con aislamiento estricto de dominio para evitar contaminación cruzada con otros módulos del ecosistema SautiLM. La pérdida de entrenamiento final fue de 0,5503 y la mejor de validación de 1,1022, lo que sugiere un conjunto de validación pequeño y una brecha notable entre entrenamiento y validación.

La innovación técnica principal no está en la arquitectura, sino en el pipeline de despliegue: exportación mediante `litert-torch` con cuantización dinámica INT4 (`dynamic_wi4b32_afp32`), empaquetado en un único artefacto LiteRT-LM de 549,58 MB pensado para ejecutarse en Android con Google AI Edge. No se documenta el uso de RLHF o DPO; el ajuste es supervisado sobre el modelo instruct base. La model card menciona una verificación de runtime de 7/10 frente a 5/10 del modelo base sin pasos de ajuste, aunque no se especifica la metodología exacta de esa evaluación.

## Capacidades

- Generación de texto en francés, inglés y suajili, con orientación a contenido STEM.
- Razonamiento y explicación de conceptos de ciencia, tecnología, ingeniería y matemáticas.
- Resolución de problemas aritméticos y algebraicos solo cuando se combina con el solver determinista del SDK (`solve_stem_formula_prompt()` y `solve_calc_tags()`), según advierte el propio autor.
- Inferencia 100% offline en dispositivo, sin dependencia de red.
- Ejecución en Android 8.0 o superior con al menos 4 GB de RAM.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en este artefacto concreto.
- No se documenta modo de razonamiento explícito (etiquetas think) ni decodificación especulativa.

## Casos de uso

- Tutoría STEM offline en aulas sin conectividad: el modelo puede responder dudas de matemáticas y ciencias en francés, inglés o suajili directamente en una tableta Android, sin coste de API ni dependencia de red, lo que encaja con escuelas rurales de África Oriental y la RDC.
- Apoyo al estudio en dispositivos de gama media: al ocupar 549,58 MB en INT4 y requerir solo 4 GB de RAM, puede preinstalarse en móviles asequibles distribuidos a estudiantes, funcionando como libro de consulta interactivo.
- Asistencia a docentes para preparar material: generación de explicaciones, ejemplos y ejercicios de ciencias en los tres idiomas soportados, revisables posteriormente por el profesor.
- Primer filtro de dudas en entornos con ancho de banda intermitente: el modelo resuelve consultas básicas en local y solo recurre a un modelo mayor o a la nube cuando la consulta excede su dominio, reduciendo consumo de datos.
- Integración en aplicaciones educativas Android mediante LiteRT-LM: desarrolladores pueden embeber el artefacto `.litertlm` en apps de aprendizaje sin backend propio, usando la API de Google AI Edge.
- Verificación de cálculos con solver determinista: en flujos donde la exactitud numérica es crítica, el modelo se usa para interpretar el problema y el SDK `sautilm_sdk` resuelve la fórmula, combinando comprensión lingüística con precisión aritmética.
- Demostración de soberanía tecnológica y despliegue local: organizaciones que necesitan que los datos de los usuarios no salgan del dispositivo pueden usar este modelo como componente de un asistente educativo conforme a requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta una verificación de runtime interna de 7/10 (frente a 5/10 del modelo base sin ajuste), sin detallar el conjunto de evaluación ni la métrica exacta, por lo que no es comparable con cifras públicas de otros modelos.

| Métrica reportada | Valor |
|---|---|
| Verificación de runtime (interna) | 7/10 |
| Línea base sin ajuste (0 pasos) | 5/10 |
| Pérdida de entrenamiento | 0,5503 |
| Mejor pérdida de validación | 1,1022 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto INT4 ocupa 549,58 MB; se recomienda al menos 4 GB de RAM en el dispositivo, según el autor.
- GPU recomendadas: no aplica en el caso móvil; el modelo está pensado para CPU/NPU de Android mediante LiteRT-LM. Para escritorio, el ecosistema SautiLM prevé una variante de 4B en GGUF, no incluida en este repo.
- ¿Cabe en GPU de consumo? El modelo base Gemma 3 1B en INT4 cabría en cualquier GPU de consumo con 4 GB o más de VRAM, pero este artefacto concreto está empaquetado para LiteRT-LM en Android, no para CUDA.
- Opciones de despliegue: LiteRT-LM (Google AI Edge) en Android; el repo incluye safetensors, por lo que podría reconvertirse a GGUF o ejecutarse con llama.cpp/Ollama si se realiza la conversión, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles. El autor indica que el modelo aún no se ha perfilado en un dispositivo Android físico; solo se ha verificado en escritorio con LiteRT-LM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| SautiLM-Kuu-STEM | 1B | 2.048 | LiteRT-LM INT4 | Gemma Terms | Ajuste fino especializado en STEM, offline, fr/en/sw |
| Gemma 3 1B IT (base) | 1B | 32.768 (según ficha oficial de Gemma 3 1B) | safetensors, GGUF, LiteRT | Gemma Terms | Modelo generalista; el ajuste reduce contexto efectivo a 2.048 en caché |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors, GGUF | Apache 2.0 | Alternativa generalista con licencia permisiva y mayor contexto |
| Llama 3.2 1B Instruct | 1B | 128.000 | safetensors, GGUF | Llama 3.2 Community | Generalista, multilingüe, con licencia comunitaria |

La comparación directa es limitada: SautiLM-Kuu-STEM es un ajuste de nicho sobre Gemma 3 1B, con contexto reducido a 2.048 tokens en caché y centrado en tres idiomas. Frente a alternativas generalistas como Qwen2.5-1.5B o Llama 3.2 1B, ofrece menor contexto y menor cobertura idiomática, pero está empaquetado específicamente para despliegue offline en Android y alineado con el ecosistema SautiLM. No se dispone de benchmarks que permitan comparar su calidad real frente a estos modelos.

## Limitaciones y advertencias

- El propio autor advierte que, con solo 1B parámetros, el modelo comete errores algebraicos y aritméticos salvo que se combine con el solver determinista del SDK (`solve_stem_formula_prompt()` y `solve_calc_tags()`).
- Entrenado sobre solo 1.024 ejemplos, lo que limita la cobertura y aumenta el riesgo de sobreajuste; la brecha entre pérdida de entrenamiento (0,5503) y validación (1,1022) es notable.
- Contexto efectivo de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo tres idiomas declarados (fr, en, sw); no se documenta rendimiento en otras lenguas, incluido el español.
- No verificado en un dispositivo Android físico; solo se ha probado en escritorio con LiteRT-LM, por lo que el rendimiento real en móvil es incierto.
- Riesgo de alucinación inherente a un modelo de 1B ajustado con pocos datos; no se documentan mitigaciones más allá del solver determinista.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de cumplimiento que deben revisarse antes de producción.
- No se documentan sesgos específicos, pero al derivar de Gemma 3 1B hereda los sesgos del modelo base y de los escasos datos de ajuste.
- El ecosistema SautiLM incluye módulos en fase de pre-piloto (Med, Ius) y otros planificados (Radi); la madurez del conjunto es desigual.
- Descargas muy bajas (14) y ausencia de likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Kuu-STEM
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- LiteRT-LM (Google AI Edge): no disponible en la información proporcionada
- Paper o blog técnico del modelo: no disponible en la información proporcionada
