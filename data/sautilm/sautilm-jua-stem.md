# sautilm/SautiLM-Jua-STEM

## Resumen

SautiLM-Jua-STEM es un modelo de lenguaje de tipo edge, desarrollado por MusanTek Research para el ecosistema SautiLM desde Bunia (Ituri, República Democrática del Congo). Se trata de un ajuste fino supervisado del modelo base `unsloth/gemma-3-270m-it` de Google, orientado a generación de texto en el dominio STEM y empaquetado en formato LiteRT-LM para su ejecución completamente offline en dispositivos Android de gama baja.

El modelo forma parte de una arquitectura modular por niveles: SautiLM-Jua (270M, móvil), SautiLM-Nuru (clasificadores de visión TFLite de hasta 45 MB) y SautiLM-Kuu (1B móvil / 4B escritorio). SautiLM-Jua-STEM es la variante STEM de la familia Jua, pensada para entornos con conectividad limitada o inexistente, como escuelas rurales o despliegues de campo en África Oriental y la RDC.

Con 270 millones de parámetros, una ventana de contexto de 2048 tokens y un artefacto de 283,48 MB cuantizado en INT8 (`dynamic_wi8_afp32`), el modelo está diseñado para ejecutarse en CPU ARM Cortex-A53/A55 con 2 GB de RAM o más. Su relevancia actual radica en su enfoque de "IA soberana" y su estrategia de entrenamiento con aislamiento estricto de dominio, aunque su escala lo limita a tareas asistidas y siempre acompañado de guardarraíles deterministas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), `Gemma3ForCausalLM`, 18 capas, `hidden_size=640` |
| Parametros totales | 270M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | INT8 dinámico (`dynamic_wi8_afp32`) |
| Idiomas soportados | Francés (fr), inglés (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors en el repositorio |
| Tamano del artefacto | 283,48 MB |
| Modelo base | `unsloth/gemma-3-270m-it` |
| Hardware objetivo | Android 8.0+ (API 26+), ≥ 2 GB RAM, CPU ARM Cortex-A53/A55 |
| Datos de entrenamiento | 1024 ejemplos verificados, aislamiento de dominio estricto |
| Metodo de ajuste | LoRA (`r=16`, `alpha=32`), 234 pasos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Google Gemma 3 270M en su variante instruction-tuned, un transformer decoder-only de 18 capas con dimensión oculta de 640 y ventana de contexto de 2048 tokens. Sobre esta base se aplicó un ajuste fino con LoRA (`r=16`, `alpha=32`) durante 234 pasos, con una pérdida de entrenamiento final de 0,6713 y una mejor pérdida de validación de 1,6432. El conjunto de entrenamiento consta de 1024 ejemplos verificados con aislamiento de dominio estricto, es decir, sin filtración de datos de otros dominios del ecosistema (por ejemplo, el léxico Bbadha de la variante Lex).

La exportación se realiza mediante `litert-torch` con cuantización INT8 dinámica (`dynamic_wi8_afp32`), que mantiene las activaciones en punto flotante de 32 bits mientras cuantiza los pesos a 8 bits, optimizando el consumo de memoria en CPU. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La innovación principal es el empaquetado LiteRT-LM para inferencia offline nativa en Android, junto con la política de seguridad por niveles (`MODEL_TIER_POLICY`) que obliga a emparejar el modelo con guardarraíles deterministas en producción.

## Capacidades

- Generación de texto en francés, inglés y suajili, con orientación al dominio STEM.
- Respuesta a instrucciones conversacionales básicas heredadas del modelo base Gemma 3 IT.
- Razonamiento de un solo turno y tareas de formato simple (resúmenes, explicaciones breves, listas).
- Ejecución completamente offline en dispositivo, sin dependencia de red.
- Integración en el SDK `sautilm_sdk` con política de niveles y guardarraíles deterministas.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible de forma nativa documentada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Asistencia educativa offline en aulas rurales: el modelo puede responder preguntas básicas de matemáticas y ciencias en suajili, francés o inglés desde un dispositivo Android sin conexión, aprovechando su tamaño reducido y su ventana de 2048 tokens para mantener el contexto de una conversación corta.
- Tutor de refuerzo en campo: integrado en la aplicación `com.musantek.sautilm`, sirve como capa de explicación para estudiantes en zonas con conectividad intermitente, siempre acompañado de los guardarraíles del SDK para evitar respuestas no verificadas.
- Preprocesamiento de consultas en pipelines de RAG: el modelo puede reformular o clasificar consultas de usuario antes de pasarlas a un motor de recuperación, dado su bajo coste de inferencia en CPU.
- Asistente de vocabulario técnico bilingüe: con el aislamiento de dominio documentado, puede apoyar la consulta de términos STEM entre suajili, francés e inglés, aunque la recuperación de diccionario debe delegarse al motor determinista `BbadhaDeterministicLexiconEngine` para garantizar precisión.
- Despliegue en dispositivos de gama baja para triaje de información: en escenarios de ONG o proyectos de desarrollo, el modelo puede clasificar y resumir textos cortos en campo desde un teléfono Android con 2 GB de RAM.
- Componente de enrutamiento en arquitecturas multi-nivel: dentro del ecosistema SautiLM, puede actuar como clasificador o enrutador inicial que decide si una consulta debe escalarse a SautiLM-Kuu (1B/4B) o resolverse localmente.
- Demostraciones y prototipado de IA soberana: útil para investigadores que quieran evaluar el rendimiento de un modelo Gemma 3 ajustado y cuantizado en hardware móvil sin infraestructura cloud.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son los de la verificación de runtime y las métricas internas del ecosistema SautiLM:

| Evaluacion | Resultado |
|---|---|
| Verificacion de runtime (sobre 10) | 4/10 (base 0-step: 5/10; seleccionado: 6/10) |
| `domain_eval_v2` (semantica parametrica) | 15,0 % |
| `bbadha_eval_v1` (parametrico) | 5,56 % |
| `bbadha_eval_v1` (hibrido con RAG) | 47,78 % |
| `BbadhaDeterministicLexiconEngine` (referencia) | 81,11 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 283,48 MB para los pesos INT8, más overhead de runtime; se recomienda un mínimo de 2 GB de RAM en el dispositivo.
- GPU recomendadas: no aplica; el objetivo es CPU ARM Cortex-A53/A55. No se documenta soporte para GPU de escritorio.
- Cabe en GPU de consumo: no aplica para el artefacto LiteRT-LM; el modelo base en safetensors podría ejecutarse en cualquier GPU con al menos 1-2 GB de VRAM, pero no es el objetivo del despliegue.
- Opciones de despliegue: LiteRT-LM en Android 8.0+ (API 26+) a través del SDK `sautilm_sdk`; el modelo base podría servirse con llama.cpp, Ollama o vLLM si se convierte a los formatos correspondientes, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| SautiLM-Jua-STEM | 270M | 2048 | Gemma Terms | LiteRT-LM INT8 | Edge offline STEM, fr/en/sw |
| Gemma 3 270M IT (base) | 270M | 32K (según documentación de Google) | Gemma Terms | safetensors, GGUF | Modelo general instruction-tuned |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Apache 2.0 | safetensors, GGUF | Modelo general multilingüe |
| SmolLM2-360M-Instruct | 360M | 8K | Apache 2.0 | safetensors, GGUF | Modelo pequeño para edge |

La comparativa se limita a características estructurales; no se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento objetivas frente a estas alternativas.

## Limitaciones y advertencias

- A 270M parámetros, el modelo obtiene un 15,0 % de precisión semántica en `domain_eval_v2` y un 5,56 % en `bbadha_eval_v1` sin RAG, lo que refleja una capacidad paramétrica muy limitada para conocimiento factual.
- La política de seguridad del SDK obliga a emparejar el modelo con guardarraíles deterministas en producción; nunca debe usarse para dosificación pediátrica libre, citas legales sin verificar ni recuperación de diccionario sin asistencia.
- Riesgo elevado de alucinación en consultas fuera del dominio STEM o que requieran conocimiento factual preciso.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a francés, inglés y suajili; no se documenta soporte para lingala, swahili congoleño u otras lenguas locales.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de un despliegue comercial.
- El conjunto de entrenamiento de 1024 ejemplos es muy reducido, lo que puede provocar sobreajuste al dominio y escasa generalización.
- El formato LiteRT-LM limita el despliegue a Android; no se documenta soporte para iOS, Linux embebido ni servidores.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez adversarial en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-STEM
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
