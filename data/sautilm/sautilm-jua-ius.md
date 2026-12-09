# sautilm/SautiLM-Jua-Ius

## Resumen

SautiLM-Jua-Ius es un ajuste fino (fine-tuning) de tipo LoRA sobre el modelo base Gemma 3 270M IT de Google, desarrollado por MusanTek Research (Bunia, Ituri, República Democrática del Congo) para el ecosistema SautiLM. Se trata de un modelo de generación de texto de 270 millones de parámetros orientado a despliegue 100% offline en dispositivos de gama baja, concretamente Android 8.0+ (API 26+) con al menos 2 GB de RAM y CPU ARM Cortex-A53/A55. Su dominio declarado es el derecho de la RDC y el marco OHADA, dentro de la arquitectura multinivel de SautiLM (Jua para móvil, Kuu para escritorio, Nuru para visión y Radi para enrutamiento ultrarrápido).

El modelo se distribuye como artefacto LiteRT-LM cuantizado en INT8 dinámico (`dynamic_wi8_afp32`) con un tamaño de bundle de 283,48 MB, lo que lo hace viable en terminales sin acelerador dedicado ni conexión a red. La relevancia actual reside en su propuesta de IA soberana y de borde para contextos con conectividad limitada, aunque su escala de parámetros y su volumen de entrenamiento (338 ejemplos verificados) lo sitúan como un componente de un sistema con guardarraíles deterministas, no como un modelo de razonamiento autónomo.

La model card es explícita al respecto: a 270M de parámetros, los pesos paramétricos crudos obtienen un 15,0% de precisión semántica en `domain_eval_v2` y un 5,56% (47,78% con RAG híbrido) en `bbadha_eval_v1`. Por tanto, el modelo está diseñado para operar siempre emparejado con motores deterministas (lexicón, guardas clínicas, verificador de citas legales) en la aplicación `com.musantek.sautilm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 270M IT, `Gemma3ForCausalLM`, 18 capas, `hidden_size=640`) |
| Parametros totales | 270M (modelo base Gemma 3 270M IT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | INT8 dinámico con activaciones FP32 (`dynamic_wi8_afp32`) |
| Idiomas soportados | Francés (fr), inglés (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors en el repo |
| Tamano del bundle | 283,48 MB |
| Tamano del repo | 0,9 GB |
| Hardware objetivo | Android 8.0+ (API 26+), >= 2 GB RAM, CPU ARM Cortex-A53/A55 |
| Libreria | litert-lm |
| Modelo base | unsloth/gemma-3-270m-it |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 270M IT: un transformer decoder-only con 18 capas, dimensión oculta de 640 y ventana de caché de 2048 tokens. Sobre esta base se aplicó un ajuste fino con LoRA de rango 16 y alpha 32, ejecutado durante 111 pasos sobre un conjunto de 338 ejemplos verificados con aislamiento estricto de dominio (0% de filtración del lexicón Bbadha). La pérdida final de entrenamiento fue de 2,0446 y la mejor de validación de 2,4704.

La exportación se realizó mediante `litert-torch` con cuantización INT8 dinámica para pesos y activaciones en FP32, generando el bundle `.litertlm`. No se documenta en la información disponible el uso de RLHF, DPO ni una fase de alineación adicional; el ajuste es puramente supervisado sobre el corpus de dominio. La verificación en tiempo de ejecución reportada es de 5/8 (con 4/8 en la base de 0 pasos y 4/8 en el modelo seleccionado), un dato que conviene interpretar con cautela dado el reducido tamaño del conjunto de evaluación.

## Capacidades

- Generación de texto en francés, inglés y suajili, con foco declarado en terminología jurídica de la RDC y el marco OHADA.
- Respuesta a consultas de dominio legal dentro de un pipeline con verificación de citas (`LegalCitationVerifier`).
- Recuperación asistida por RAG: el modelo alcanza un 47,78% en `bbadha_eval_v1` cuando se combina con recuperación híbrida, frente al 5,56% en modo paramétrico puro.
- Integración en el ecosistema SautiLM como capa de generación del tier móvil (Jua), junto a clasificadores de visión (Nuru) y modelos mayores (Kuu).
- Ejecución completamente offline en dispositivo, sin dependencia de red ni de servicios en la nube.
- Soporte de cuantización INT8 para inferencia en CPU ARM sin acelerador dedicado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistencia jurídica de primer nivel en movilidad: un profesional o ciudadano en la RDC puede consultar terminología y referencias del marco OHADA desde un terminal Android sin conexión, con el modelo generando borradores que después pasa por el verificador de citas legales antes de mostrarse.
- Triage documental en juzgados con conectividad intermitente: el modelo clasifica y resume consultas entrantes en francés o suajili, y el sistema deriva los casos que requieren revisión humana al tier Kuu (1B/4B) o a un especialista.
- Atención al ciudadano en oficinas públicas: respuestas guiadas sobre procedimientos administrativos y legales, siempre con el lexicón determinista Bbadha como fuente de verdad para definiciones y términos normalizados.
- Despliegue en programas de alfabetización jurídica: generación de explicaciones simplificadas en suajili para población rural, con el modelo actuando como redactor sobre contenido previamente recuperado y validado.
- Filtro de preconsulta en aplicaciones móviles de ONG: el modelo reformula y estructura la consulta del usuario antes de enviarla a un sistema RAG o a un operador humano, reduciendo el coste de las consultas que llegan al tier superior.
- Componente de un pipeline híbrido RAG: dado su bajo coste computacional, se usa como generador de borradores en el borde y se complementa con recuperación híbrida para alcanzar el 47,78% de precisión reportado en `bbadha_eval_v1`.
- Prototipado e investigación en IA de borde: sirve como banco de pruebas para evaluar LiteRT-LM, cuantización INT8 dinámica y ajustes LoRA de bajo rango en hardware ARM de gama baja.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son evaluaciones internas del autor, no benchmarks estándar de la comunidad:

| Evaluacion | Modo | Resultado |
|---|---|---|
| `domain_eval_v2` (semantica) | Pesos parametricos crudos | 15,0% |
| `bbadha_eval_v1` | Pesos parametricos crudos | 5,56% |
| `bbadha_eval_v1` | RAG hibrido | 47,78% |
| `bbadha_eval_v1` | `BbadhaDeterministicLexiconEngine` (guardarrail, no el modelo) | 81,11% |
| Verificacion en runtime | Modelo seleccionado | 4/8 (base 0-step: 4/8) |
| Verificacion en runtime | Verificacion global | 5/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle INT8 ocupa 283,48 MB; se recomienda al menos 2 GB de RAM libre en el dispositivo, tal como indica el autor.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU ARM Cortex-A53/A55 en Android 8.0+ (API 26+). No se documenta soporte de GPU dedicada.
- Cabe en dispositivos consumer: sí, en teléfonos Android de gama media/baja con al menos 2 GB de RAM. No se documenta su ejecución en GPU de escritorio (RTX 4090, A100, H100).
- Opciones de despliegue: LiteRT-LM (runtime oficial del bundle `.litertlm`); el repo incluye safetensors, por lo que en teoría sería convertible a otros runtimes, aunque no se documenta el procedimiento ni se garantiza la paridad.
- Latencia y throughput: no disponibles en la información proporcionada. El ecosistema menciona un tier Radi con latencia objetivo inferior a 50 ms, pero ese dato corresponde a un modelo distinto y planificado, no a SautiLM-Jua-Ius.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SautiLM-Jua-Ius | 270M | 2048 | Gemma Terms of Use | Hugging Face (22 descargas) | Ajuste LoRA de dominio legal RDC/OHADA, INT8 LiteRT-LM |
| Gemma 3 270M IT (base) | 270M | 32K (según ficha oficial de Google; el bundle aquí declara 2048) | Gemma Terms of Use | Google / Hugging Face | Modelo generalista; el ajuste de SautiLM reduce el contexto efectivo declarado |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Apache 2.0 | Hugging Face | Alternativa generalista de tamaño similar, licencia más permisiva, sin especialización legal |
| SmolLM2-360M-Instruct | 360M | 8K | Apache 2.0 | Hugging Face | Modelo pequeño generalista, sin soporte nativo de suajili ni dominio legal |

La comparación con los modelos base es orientativa: no se dispone de resultados de benchmarks comunes que permitan establecer una comparación cuantitativa fiable entre SautiLM-Jua-Ius y las alternativas.

## Limitaciones y advertencias

- Escala muy reducida: con 270M de parámetros y 338 ejemplos de entrenamiento, la precisión semántica paramétrica es del 15,0% en `domain_eval_v2` y del 5,56% en `bbadha_eval_v1`; el modelo no es fiable sin recuperación y guardarraíles.
- Riesgo elevado de alucinación en citas legales y terminología especializada. El autor exige emparejarlo con `LegalCitationVerifier` y `BbadhaDeterministicLexiconEngine` en producción.
- Prohibición explícita de uso libre para dosificación pediátrica, citas legales no fundamentadas y recuperación de diccionario sin asistencia; el modelo debe operar dentro de la aplicación `com.musantek.sautilm` con las guardas `ClinicalMobileGuard` y `LegalCitationVerifier`.
- Contexto efectivo limitado a 2048 tokens, lo que restringe conversaciones multi-turno largas y documentos extensos.
- Cobertura lingüística reducida a francés, inglés y suajili; no se documenta soporte de lingala, swahili congoleño ni otras lenguas locales de la RDC.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de un despliegue en producción.
- Verificación en runtime de solo 5/8, con 4/8 en el modelo seleccionado; la evidencia de calidad es escasa y proviene de evaluaciones internas no replicadas por terceros.
- El bundle está atado a LiteRT-LM; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue fuera de Android.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar los sesgos del corpus de 338 ejemplos y del modelo base Gemma 3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Ius
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
