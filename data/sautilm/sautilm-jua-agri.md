# sautilm/SautiLM-Jua-Agri

## Resumen

SautiLM-Jua-Agri es un ajuste fino (fine-tuning) del modelo Gemma 3 270M IT de Google, desarrollado por el equipo de SautiLM / MusanTek Research en Bunia (Ituri, República Democrática del Congo). Se trata de un modelo de lenguaje de pequeno tamano (270 millones de parametros) orientado a agricultura, disenado para ejecutarse de forma 100% offline en dispositivos moviles Android de gama baja. Forma parte de una arquitectura modular multi-nivel del ecosistema SautiLM, que incluye clasificadores de vision (Nuru, hasta 45 MB), un nivel movil de 270M (Jua) y un nivel superior de 1B/4B (Kuu).

El modelo se distribuye como un artefacto LiteRT-LM cuantizado en INT8 (`dynamic_wi8_afp32`) de 283,48 MB, pensado para hardware con ARM Cortex-A53/A55 y al menos 2 GB de RAM. Su proposito es ofrecer asistencia agricola en frances, ingles y suajili en entornos con conectividad limitada o nula, un escenario comun en Africa Oriental y Central.

Es relevante por su enfoque de "IA soberana" y por su politica explicita de seguridad: el autor reconoce que a 270M los pesos parametricos puros rinden muy por debajo de lo aceptable (15,0% semantico en `domain_eval_v2`) y que el modelo debe desplegarse siempre emparejado con guardas deterministas y RAG hibrido, nunca en modo libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 270M IT, `Gemma3ForCausalLM`, 18 capas, `hidden_size=640`) |
| Parametros totales | 270 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | INT8 dinamico (`dynamic_wi8_afp32`); pesos en safetensors y artefacto LiteRT-LM |
| Idiomas soportados | Frances (fr), ingles (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors; artefacto `.litertlm` (283,48 MB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-270m-it`, un transformer decoder-only de 18 capas con `hidden_size=640` y ventana de contexto de 2048 tokens. Sobre esta base se aplico un ajuste fino con LoRA (`r=16`, `alpha=32`) durante 108 pasos, con un entrenamiento de 341 ejemplos verificados y aislamiento estricto de dominio (el autor declara 0% de filtracion de datos del dominio Bbadha). La perdida final de entrenamiento fue de 1,8209 y la mejor de validacion de 2,4001. La exportacion se realizo con `litert-torch` en cuantizacion INT8 dinamica para despliegue movil.

La innovacion principal no esta en la arquitectura (heredada de Gemma 3) sino en el pipeline de despliegue: un artefacto LiteRT-LM optimizado para Android 8.0+ (API 26+) con CPU ARM Cortex-A53/A55 y 2 GB de RAM minimos. El autor reporta una verificacion de runtime de 4/8 en la base de 0 pasos, que sube a 8/8 tras la seleccion del checkpoint, lo que sugiere un proceso de evaluacion iterativo sobre tareas de dominio.

## Capacidades

- Generacion de texto en frances, ingles y suajili, con foco en el dominio agricola.
- Respuesta a consultas de dominio agrario dentro de un ecosistema con RAG hibrido y guardas deterministas.
- Integracion con motores lexicos deterministas (`BbadhaDeterministicLexiconEngine`) para recuperacion de vocabulario controlado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo es de un solo turno orientado a tareas acotadas.
- Capacidades multilingues limitadas a fr, en y sw.
- Capacidades especiales: modo "thinking", vision o audio no disponibles en esta variante (la vision corresponde a la linea Nuru).

## Casos de uso

- Asistencia agricola offline en zonas rurales: el modelo responde consultas sobre cultivos y practicas agricolas en suajili o frances sin conexion, adecuado por su tamano de 283 MB y su ejecucion en Android de gama baja.
- Aplicacion movil de extension agraria: integrado en la app `com.musantek.sautilm` con RAG hibrido, sirve como capa de generacion sobre una base de conocimiento local, apropiado porque el modelo esta disenado para emparejarse con guardas deterministas.
- Triaje y enrutamiento de consultas: por su baja latencia en CPU ARM, puede clasificar y derivar consultas agricolas hacia el nivel superior (SautiLM-Kuu 1B/4B) cuando la consulta excede su dominio.
- Soporte multilingue en suajili: util para cooperativas y ONG que operan en Africa Oriental y necesitan respuestas en swajili sin infraestructura cloud.
- Educacion y formacion agraria: generacion de explicaciones breves y guiadas sobre tecnicas de cultivo, con contexto de 2048 tokens suficiente para fichas tecnicas cortas.
- Despliegue en entornos con conectividad nula o intermitente: su caracter 100% offline y su licencia Gemma permiten distribuirlo en dispositivos sin depender de APIs externas.
- Prototipado de asistentes de dominio acotado: sirve como base para experimentar con RAG y guardas antes de escalar al nivel Kuu.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| `domain_eval_v2` (pesos parametricos puros) | 15,0% semantico |
| `bbadha_eval_v1` (pesos parametricos puros) | 5,56% |
| `bbadha_eval_v1` (RAG hibrido) | 47,78% |
| `BbadhaDeterministicLexiconEngine` (guardas deterministas) | 81,11% de precision semantica sin hardcoding |
| Verificacion de runtime (base 0 pasos) | 6/8 |
| Verificacion de runtime (checkpoint seleccionado) | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 283 MB de artefacto mas overhead de runtime; el autor indica un minimo de 2 GB de RAM en dispositivo.
- GPU recomendadas: no aplica; el objetivo es CPU ARM Cortex-A53/A55 en Android 8.0+ (API 26+).
- Cabe en GPU de consumo: no es el objetivo del modelo; su despliegue es movil y CPU-only.
- Opciones de despliegue: LiteRT-LM (runtime oficial), con artefacto `.litertlm`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el ecosistema menciona un nivel Radi con latencia < 50 ms, pero no se atribuye a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| SautiLM-Jua-Agri | 270M | 2048 | Gemma Terms of Use | LiteRT-LM movil offline |
| Gemma 3 270M IT (base) | 270M | 2048 | Gemma Terms of Use | Multiples runtimes |
| SautiLM-Kuu (1B/4B) | 1000M / 4000M | no disponible | Gemma Terms of Use | GGUF movil/PC |
| SautiLM-Nuru (vision) | no disponible | no disponible | Gemma Terms of Use | TFLite INT8 <= 45 MB |

La comparativa con modelos de la misma categoria fuera del ecosistema SautiLM no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento parametrico muy bajo: 15,0% semantico en `domain_eval_v2` y 5,56% en `bbadha_eval_v1` sin guardas; el modelo no es fiable en modo libre.
- Requiere emparejamiento obligatorio con guardas deterministas (`BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard`, `LegalCitationVerifier`) y RAG hibrido en produccion.
- Prohibido el uso para dosificacion pediatrica libre, citas legales sin fundamento o recuperacion de diccionario sin asistencia.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion elevado dada la escala del modelo y el reducido conjunto de entrenamiento (341 ejemplos).
- Cobertura limitada a frances, ingles y suajili; sin soporte de otros idiomas.
- Contexto corto (2048 tokens), insuficiente para documentos largos.
- Licencia Gemma Terms of Use: restricciones de uso comercial y de redistribucion segun los terminos de Google; revisar antes de produccion.
- Entrenamiento con 341 ejemplos y aislamiento estricto de dominio: alta especializacion y escasa generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Agri
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
