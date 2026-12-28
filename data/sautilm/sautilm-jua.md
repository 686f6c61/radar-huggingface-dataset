# sautilm/SautiLM-Jua

## Resumen

SautiLM-Jua es un modelo de generacion de texto de 270 millones de parametros desarrollado por SautiLM Research en Bunia (Ituri, Republica Democratica del Congo) a partir de una adaptacion mediante LoRA del modelo base `unsloth/gemma-3-270m-it`. Esta disenado especificamente para despliegue 100% offline en dispositivos Android de gama baja (API 26+, 2 GB de RAM, CPU ARM Cortex-A53/A55), empaquetado en el formato LiteRT-LM con cuantizacion INT8 (`dynamic_wi8_afp32`) y un artefacto final de 283,48 MB.

El modelo forma parte de una arquitectura modular por niveles de SautiLM (Jua para movil, Nuru para vision, Kuu para moviles y estaciones de trabajo, Radi para enrutamiento ultrarrapido) y cubre tres idiomas: frances, ingles y swahili, con enfasis en terminologia bbadha (variedad linguistica del noreste de la RDC). Su proposito principal es servir de motor de generacion en aplicaciones de dominio especifico (salud, agricultura, derecho OHADA/DRC, finanzas, educacion STEM) en entornos con conectividad limitada o nula.

Es relevante ahora porque representa un caso de soberania tecnica y despliegue en el borde (edge AI) sin conexion, pero su propia documentacion advierte que, con solo 270M de parametros, los pesos parametricos crudos rinden muy bajo en tareas de dominio (15% semantico en `domain_eval_v2`), por lo que en produccion debe combinarse obligatoriamente con componentes deterministas y RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Google Gemma 3 270M IT (`Gemma3ForCausalLM`), transformer de 18 capas, `hidden_size=640`, `cache_length=2048` |
| Parametros totales | 270M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | INT8 (`dynamic_wi8_afp32`); el repositorio ocupa 1,7 GB con pesos en safetensors y formato LiteRT-LM |
| Idiomas soportados | Frances (fr), ingles (en), swahili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors y LiteRT-LM (`sautilm-jua.litertlm`, 283,48 MB) |

## Arquitectura y entrenamiento

El modelo se basa en `Gemma3ForCausalLM` (Gemma 3 270M instruct) con 18 capas y dimension oculta de 640. El ajuste se realizo con LoRA (`r=16`, `alpha=32`) durante 476 pasos sobre 24.981 ejemplos verificados, que incluyen 1.150 entradas del lexico bbadha extraidas de un fichero `bbadha_lexicon.sqlite`. La perdida final de entrenamiento fue 2,3435 y la mejor de validacion 2,1581. La exportacion se hizo con `litert-torch` aplicando cuantizacion movil INT8 de pesos dinamicos con activaciones fp32.

Las entradas del lexico bbadha provienen de la digitalizacion del diccionario de Mertens, F. (2001), *Dictionnaire bbadha-swahili-francais* (Annales, Sciences humaines, vol. 149, Musee royal de l'Afrique centrale, ISBN 90-75894-41-4). El autor indica que el entrenamiento se realizo con "zero-leakage" sobre los ejemplos verificados. No se documentan datos de RLHF, DPO ni composicion detallada del dataset mas alla de ese recuento de ejemplos.

## Capacidades

- Generacion de texto multilingue en frances, ingles y swahili (variante bbadha).
- Especializacion en dominios concretos mediante variantes: STEM, lexico bbadha (`Jua-Lex`), medicina (`Jua-Med`), agricultura (`Jua-Agri`), derecho DRC/OHADA (`Jua-Ius`), finanzas (`Jua-Fin`) y civica (`Jua-Civ`).
- Ejecucion 100% offline en Android (API 26+) via LiteRT-LM.
- Formato preparado para integracion con motores deterministas (lexico bbadha) y guardrails clinicos y legales.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Asistencia lexica bbadha/swahili offline: el modelo se integra en la aplicacion `com.musantek.sautilm` junto al motor `BbadhaDeterministicLexiconEngine` para consulta de vocabulario y traduccion aproximada en zonas sin conectividad.
- Apoyo en atencion sanitaria de primer nivel: la variante `Jua-Med` ofrece explicaciones en texto sobre terminos y orientaciones generales, pero las dosis pediatricas y decisiones clinicas quedan filtradas por `ClinicalMobileGuard`.
- Formacion STEM en escuelas rurales: la variante `Jua-STEM` responde dudas basicas y genera explicaciones en frances/ingles/swahili a partir de un contexto de 2.048 tokens, valida para sesiones breves de tutoria.
- Consulta juridica divulgativa en RDC: la variante `Jua-Ius` apoya la redaccion de resumenes sobre derecho DRC/OHADA, siempre con el `LegalCitationVerifier` filtrando citas no verificadas.
- Formacion agricola en campo: la variante `Jua-Agri` genera respuestas sobre practicas agricolas basicas en swahili, pensada para dispositivos Android de baja gama en zonas rurales de Africa Oriental.
- Generacion de texto general offline en pantallas de bajo consumo: integrado como motor de respuesta en aplicaciones Android sin red y con limites estrictos de memoria (>= 2 GB RAM).
- Base para enrutamiento y clasificaciones breves: contexto de 2.048 tokens suficiente para tareas de clasificacion textual y extraccion sobre entradas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta metricas especificas del autor:

| Evaluacion | Resultado |
|---|---|
| Verificacion de runtime | 10/18 en base (0 pasos) y 11/18 en el checkpoint seleccionado |
| `domain_eval_v2` (pesos crudos) | 15,0% semantico |
| `bbadha_eval_v1` (pesos crudos) | 5,56% (47,78% con RAG hibrido) |
| `bbadha_eval_v1` con `BbadhaDeterministicLexiconEngine` | 81,11% (medido sobre el motor determinista, no sobre el modelo) |

## Requisitos de hardware

- Artefacto LiteRT-LM de 283,48 MB; el repositorio en Hugging Face ocupa 1,7 GB.
- Requisito minimo documentado: Android 8.0+ (API 26+), >= 2 GB RAM, CPU ARM Cortex-A53/A55.
- Es un modelo orientado a CPU movil con cuantizacion INT8 (`dynamic_wi8_afp32`); no se documenta uso de GPU.
- Opciones de despliegue: LiteRT-LM (`sautilm-jua.litertlm`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| SautiLM-Jua | 270M | 2.048 tokens | fr, en, sw | Gemma Terms of Use | LiteRT-LM en Android offline |
| Gemma 3 270M IT (base) | 270M | 2.048 tokens | fr, en, sw y otros (segun model card de Google; no disponible en la informacion) | Gemma Terms of Use | LiteRT-LM, transformers, safetensors |
| SautiLM-Kuu | 1B movil / 4B PC (según la model card) | no disponible | no disponible | no disponible | GGUF en PC, movil segun la model card |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada mas alla de la relacion directa con su modelo base.

## Limitaciones y advertencias

- Limitacion de capacidad por tamano: con 270M de parametros, los pesos crudos rinden 15,0% semantico en `domain_eval_v2`, por lo que el propio autor lo clasifica como nivel estricto 270M dentro de `sautilm_sdk.MODEL_TIER_POLICY`.
- En `bbadha_eval_v1` el modelo crudo logra 5,56% (47,78% con RAG hibrido), lo que exige emparejarlo con `BbadhaDeterministicLexiconEngine` (81,11% medido sobre el motor determinista).
- Prohibicion expresa de usarse para dosificacion pediatrica libre, citas legales no fundamentadas o recuperacion lexica sin guardrails deterministas.
- Riesgo de alucinacion relevante por el reducido numero de parametros y por el acotado conjunto de entrenamiento (24.981 ejemplos verificados).
- Contexto corto (2.048 tokens) que limita conversaciones largas y documentos extensos.
- Restricciones de licencia: Gemma Terms of Use; la model card no documenta permisos adicionales ni condiciones especiales para uso comercial.
- No se documenta soporte de tool calling ni agentes, por lo que no es adecuado para flujos automatizados que requieran invocar herramientas externas.
- La comparativa cuantitativa y las metricas por idioma no estan disponibles, lo que dificulta evaluar el rendimiento real en frances o ingles frente a swahili.
- El modelo es un ajuste comunitario sobre Gemma 3 270M instruct con 476 pasos de LoRA: el autor no publica codigos de entrenamiento ni hiperparametros completos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Web de SautiLM: https://sautilm.com
- Socio tecnico MusanTek: https://www.musantek.com
