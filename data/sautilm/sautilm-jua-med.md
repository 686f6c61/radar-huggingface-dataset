# sautilm/SautiLM-Jua-Med

## Resumen

SautiLM-Jua-Med es un modelo de generacion de texto de dominio medico y sanitario, desarrollado por MusanTek Research para el ecosistema SautiLM desde Bunia (Ituri, Republica Democratica del Congo). Se trata de un ajuste fino supervisado del modelo base `unsloth/gemma-3-270m-it` de Google, orientado a despliegue 100% offline en dispositivos moviles Android de gama baja mediante LiteRT-LM. El modelo forma parte de una arquitectura modular por niveles (Jua 270M, Nuru vision, Kuu 1B/4B y Radi) pensada para contextos con conectividad limitada en Africa Oriental y la RDC.

Con solo 270 millones de parametros y un artefacto de 283,48 MB cuantizado en INT8, el modelo prioriza la huella minima y la ejecucion local frente a la capacidad de razonamiento general. El entrenamiento se realizo sobre 356 ejemplos verificados con aislamiento estricto de dominio (0% de fuga del lexico Bbadha), mediante LoRA con r=16 y alpha=32 durante 114 pasos. Su relevancia actual reside en la propuesta de IA soberana y offline para entornos sanitarios remotos, aunque el propio autor reconoce que el modelo debe desplegarse acompanado de guardas deterministas.

La ventana de contexto es de 2048 tokens (`cache_length=2048`) y el modelo soporta frances, ingles y suajili. La licencia es la Gemma Terms of Use, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `Gemma3ForCausalLM`), 18 capas, `hidden_size=640` |
| Parametros totales | 270M (modelo base `unsloth/gemma-3-270m-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (pesos INT8, activaciones FP32) via `litert-torch` |
| Idiomas soportados | fr, en, sw |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`, 283,48 MB) y safetensors en el repo (0,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 3 de Google en su variante de 270M parametros: un transformer decoder-only con 18 capas y dimension oculta de 640. El ajuste se realizo sobre la version instruction-tuned (`gemma-3-270m-it`) mediante LoRA con rango 16 y alpha 32, durante 114 pasos, alcanzando una perdida de entrenamiento de 2,4791 y una mejor perdida de validacion de 3,1052. El conjunto de entrenamiento consta de 356 ejemplos verificados con aislamiento estricto de dominio, disenado para evitar la contaminacion con el lexico Bbadha (0% de fuga declarada).

La exportacion se realizo con `litert-torch` aplicando cuantizacion dinamica INT8 sobre pesos y FP32 sobre activaciones, generando un bundle `.litertlm` de 283,48 MB optimizado para LiteRT-LM en Android 8.0+ (API 26+) con un minimo de 2 GB de RAM y CPU ARM Cortex-A53/A55. No se documenta el uso de RLHF ni DPO; el proceso es un SFT con LoRA. La verificacion en runtime reporto 4/8 en la evaluacion base y 6/8 en la seleccion final (partiendo de 3/8 en el modelo base sin pasos).

## Capacidades

- Generacion de texto en frances, ingles y suajili, con foco en terminologia sanitaria y medica.
- Respuesta a consultas de dominio medico dentro de un marco de asistencia, no de diagnostico autonomo.
- Ejecucion 100% offline en dispositivo, sin dependencia de red ni de servicios en la nube.
- Integracion prevista con guardas deterministas (`ClinicalMobileGuard`) para evitar dosificacion pediatrica libre.
- Soporte de recuperacion aumentada (RAG) hibrida, segun la evaluacion `bbadha_eval_v1` (47,78% en modo hibrido frente a 5,56% en modo parametrico puro).
- Capacidad multilingue limitada a los tres idiomas declarados; no se documenta soporte de tool calling ni de function calling.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso agentico.

## Casos de uso

- Triaje sanitario comunitario offline: el modelo puede orientar sintomas comunes en suajili o frances en dispositivos Android de gama baja sin conectividad, apoyandose en el guard clinico para derivar casos graves a personal sanitario.
- Formacion de agentes de salud rurales: generacion de explicaciones y recordatorios de protocolos basicos en areas sin cobertura de red, con contexto de 2048 tokens suficiente para fichas breves de paciente.
- Asistencia en consultas de atencion primaria: respuestas de apoyo a profesionales sobre terminologia medica y traduccion entre frances, ingles y suajili en entornos con recursos limitados.
- Despliegue en aplicaciones moviles Android: integracion via LiteRT-LM en la app `com.musantek.sautilm` para funcionalidades de consulta rapida con huella de 283 MB y requisito de 2 GB de RAM.
- Educacion sanitaria multilingue: generacion de material divulgativo breve en los tres idiomas soportados para campanas de salud publica en la RDC y Africa Oriental.
- Filtro y enrutamiento en pipelines de mayor tamano: uso del modelo como primera capa de clasificacion o respuesta rapida antes de derivar a los niveles Kuu (1B/4B) en estaciones de trabajo.
- Investigacion en IA de borde: base para experimentos de ajuste fino con LoRA en dominios acotados y validacion de tecnicas de cuantizacion INT8 para despliegue movil.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son internos del autor:

| Evaluacion | Resultado |
|---|---|
| `domain_eval_v2` (pesos parametricos puros) | 15,0% semantico |
| `bbadha_eval_v1` (parametrico puro) | 5,56% |
| `bbadha_eval_v1` (hibrido con RAG) | 47,78% |
| `bbadha_eval_v1` (motor lexico determinista `BbadhaDeterministicLexiconEngine`) | 81,11% |
| Verificacion runtime (seleccion final) | 6/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 283 MB de artefacto mas overhead de runtime; requisito minimo declarado de 2 GB de RAM en dispositivo.
- GPU recomendadas: no aplica para el objetivo principal; el modelo esta disenado para CPU ARM Cortex-A53/A55 en Android 8.0+ (API 26+).
- Cabe en cualquier movil Android moderno de gama baja con 2 GB de RAM o superior; no requiere GPU dedicada.
- Opciones de despliegue: LiteRT-LM (formato nativo `.litertlm`); el repo incluye safetensors que podrian usarse con otros runtimes, aunque no se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tier Radi planificado apunta a menos de 50 ms, pero corresponde a otro modelo del ecosistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| SautiLM-Jua-Med | 270M | 2048 | fr, en, sw | Gemma Terms of Use | LiteRT-LM, safetensors |
| Gemma 3 270M IT (base) | 270M | no disponible en la informacion | multilingue (amplio) | Gemma Terms of Use | safetensors, GGUF, LiteRT |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun documentacion publica del modelo) | multilingue | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360M | 8K (segun documentacion publica del modelo) | en (principalmente) | Apache 2.0 | safetensors, GGUF |

La comparativa con Qwen2.5-0.5B y SmolLM2-360M se ofrece como referencia de categoria (modelos pequenos para edge), aunque sus datos no provienen de la informacion proporcionada para este modelo y deben verificarse en sus respectivas model cards. SautiLM-Jua-Med se diferencia por su especializacion medica, el soporte de suajili y su empaquetado nativo para LiteRT-LM, pero queda por detras en contexto y, previsiblemente, en capacidad general.

## Limitaciones y advertencias

- El propio autor declara que los pesos parametricos puros rinden muy bajo (15,0% en `domain_eval_v2` y 5,56% en `bbadha_eval_v1`); en produccion debe combinarse obligatoriamente con guardas deterministas.
- Prohibido el uso para dosificacion pediatrica libre, citas legales no fundamentadas o recuperacion de diccionario sin asistencia.
- Riesgo elevado de alucinacion en dominio medico por el reducido tamano del modelo y el conjunto de entrenamiento (356 ejemplos).
- Ventana de contexto limitada a 2048 tokens, insuficiente para historiales clinicos extensos o documentos largos.
- Cobertura linguistica restringida a fr, en y sw; no se documenta rendimiento en otras lenguas de la region.
- Licencia Gemma Terms of Use: impone restricciones al uso comercial y obligaciones de cumplimiento que deben revisarse antes de un despliegue productivo.
- El entrenamiento con solo 356 ejemplos limita la generalizacion; el modelo esta pensado como componente de un sistema con RAG y verificadores, no como asistente autonomo.
- No se documentan evaluaciones de sesgo; el dominio geografico y linguistico acotado puede introducir sesgos en terminologia y practicas sanitarias locales.
- La fecha de creacion del repositorio (2026-11-17) y el estado "pre-pilot" de otros modelos del ecosistema sugieren madurez temprana; conviene validar en el dispositivo objetivo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Med
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
