# sautilm/SautiLM-Jua-Lex

## Resumen

SautiLM-Jua-Lex es un ajuste fino (fine-tuning) del modelo Google Gemma 3 270M IT, desarrollado por SautiLM Research en Bunia, Ituri (República Democrática del Congo), orientado a IA en el borde (edge-AI) 100 % offline para dispositivos Android de gama baja. El modelo se especializa en el lexico bbadha (lengua del grupo linguistica bbadha en la RDC) con 1 150 entradas digitizadas, empaquetado como bundle LiteRT-LM de 283,48 MB con cuantizacion INT8 dinamica (`dynamic_wi8_afp32`).

Con 270 millones de parametros, 18 capas, `hidden_size=640` y una longitud de cache de 2 048 tokens, cubre los idiomas frances, ingles y swahili, y se presenta como un componente dentro de una arquitectura modular de SautiLM (Jua, Nuru, Kuu, Radi) destinada a entornos con conectividad nula o intermitente. El entrenamiento se realizo con LoRA (`r=16, alpha=32`) sobre 22 600 ejemplos verificados durante 261 pasos, con una perdida de entrenamiento de 1,5486 y una mejor perdida de validacion de 1,7824.

Su relevancia ahora radica en dos factores: por un lado, demuestra un patron de despliegue en dispositivos con ARM Cortex-A53/A55 y 2 GB de RAM sin conexion; por otro, la propia model card documenta rendimientos muy bajos en evaluaciones parametricas (15,0 % semantico en `domain_eval_v2` y 5,56 % en `bbadha_eval_v1`), lo que obliga a combinarlo con guardas deterministas en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Gemma 3 270M IT, `Gemma3ForCausalLM`, 18 capas, `hidden_size=640`) |
| Parametros totales | 270 millones (283,48 MB en bundle LiteRT-LM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2 048 tokens (cache_length) |
| Tipos de cuantizacion | INT8 dinamico (`dynamic_wi8_afp32`) |
| Idiomas soportados | Frances, ingles, swahili |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`sautilm-jua-lex.litertlm`), safetensors en el repositorio |

## Arquitectura y entrenamiento

Se trata de un ajuste fino del modelo base `unsloth/gemma-3-270m-it`, un transformer causal denso de la familia Gemma 3 con 18 capas y dimension oculta de 640. El ajuste se realizo con LoRA (`r=16, alpha=32`) durante 261 pasos de entrenamiento sobre 22 600 ejemplos verificados, que incluyen las 1 150 entradas del lexico bbadha procedentes del *Dictionnaire bbadha-swahili-francais* de Mertens (2001), almacenadas en `bbadha_lexicon.sqlite`. La exportacion se llevo a cabo con `litert-torch`, generando un artefacto cuantizado a INT8 con activaciones FP32.

La model card indica un "entrenamiento sin fuga" (zero-leakage) de los datos y una verificacion en tiempo de ejecucion con 6 aciertos sobre 8 tanto en el modelo base (0 pasos) como en el seleccionado. En el plano arquitectonico no se documentan innovaciones propias del ajuste, mas alla del empaquetado LiteRT-LM para inferencia en Android; no se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en contexto corto (2 048 tokens).
- Recuperacion de entradas del lexico bbadha dentro del dominio de ajuste, con resultados limitados (ver benchmarks).
- Capacidad multilingue limitada a frances, ingles y swahili.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio, thinking mode ni decodificacion especulativa.
- Integracion nativa con la libreria LiteRT-LM para inferencia on-device en Android 8.0+ (API 26+).

## Casos de uso

- Consulta offline de lexico bbadha en movil: el modelo puede actuar como asistente de consulta dentro de una app Android sin conectividad, siempre que se combine con un motor determinista de lexico (`BbadhaDeterministicLexiconEngine`), dado el bajo rendimiento parametrico documentado.
- Asistente comunitario en zonas rurales de la RDC: despliegue en dispositivos con 2 GB de RAM para respuestas en frances y swahili en tarea de contexto corto, con guardas de dominio.
- Clasificacion y enrutado de subtareas dentro de la arquitectura SautiLM: al ser el tier movil estandar (270M), sirve como primer escalon en pipelines que derivan a los tier Kuu (1B/4B) cuando la confianza es baja.
- Educacion en STEAM multilingue: uso como componente integrado en las apps SautiLM-Jua-STEM/Med/Agri, respetando la politica de tier que prohibe dosificacion pediatrica libre o citas legales sin verificacion.
- Prototipado de agentes offline con RAG hibrido: la model card reporta 47,78 % de precision hibrida en `bbadha_eval_v1` cuando se combina con recuperacion determinista, lo que lo hace viable en escenarios RAG donde la fuente es local y estructurada.
- Validacion de despliegue edge en investigacion: base para reproducir el pipeline completo (LoRA + `litert-torch` + bundle `.litertlm`) en dispositivos ARM Cortex-A53/A55 y medir latencia, memoria y fiabilidad.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| `domain_eval_v2` (semantico, parametrico) | 15,0 % | Rendimiento bruto del ajuste |
| `bbadha_eval_v1` (parametrico) | 5,56 % | Recuerdo directo del lexico |
| `bbadha_eval_v1` (RAG hibrido) | 47,78 % | Con recuperacion |
| `bbadha_eval_v1` (motor determinista) | 81,11 % | `BbadhaDeterministicLexiconEngine`, zero-hardcoding |
| Runtime verification | 6/8 | Base 0-step: 6/8 -> seleccionado: 6/8 |
| Perdida de entrenamiento | 1,5486 | 261 pasos, LoRA `r=16, alpha=32` |
| Perdida de validacion (mejor) | 1,7824 | -- |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: bundle LiteRT-LM de 283,48 MB en INT8; se recomienda al menos 2 GB de RAM en dispositivo movil.
- GPU recomendadas: no disponible; el objetivo declarado son CPU ARM Cortex-A53/A55 en Android 8.0+ (API 26+).
- Cabe en GPU consumer: si, aunque el uso previsto es CPU movil; para GPU de escritorio se requiere conversion manual a GGUF o similar (no documentado).
- Opciones de despliegue: libreria LiteRT-LM (`litert-torch`) sobre Android; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SautiLM-Jua-Lex | 270M | 2 048 tokens | fr, en, sw | Gemma Terms of Use | LiteRT-LM, safetensors (HF) |
| `unsloth/gemma-3-270m-it` (base) | 270M | no disponible en la informacion | multilingue (Gemma 3) | Gemma Terms of Use | HF, safetensors |
| SautiLM-Jua-Ius (tier hermano) | 270M | no disponible | no disponible | Gemma Terms of Use | HF (ecosistema SautiLM) |
| SautiLM-Nuru-* (vision) | no disponible (<=45 MB TFLite) | no disponible | no disponible | Gemma Terms of Use | HF (ecosistema SautiLM) |

No se dispone de otros modelos comparables publicados con datos de benchmark en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, aunque proviene de Gemma 3 270M IT y de un lexico academico frances-bbadha-swahili con alcance geografico limitado.
- Riesgo de alucinacion alto en el dominio: la model card advierte explicitamente que el rendimiento parametrico es muy bajo (15,0 % en `domain_eval_v2`, 5,56 % en `bbadha_eval_v1`).
- Politica obligatoria de tier (`sautilm_sdk.MODEL_TIER_POLICY`): prohibido su uso en dosificacion pediatrica libre, citas legales sin verificacion o recuerdo libre de diccionario; debe emparejarse con `BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard` y `LegalCitationVerifier`.
- Contexto corto (2 048 tokens) que limita conversaciones multi-turno extensas y documentos largos.
- Cobertura idiomatica restringida a fr, en y sw; el bbadha solo esta soportado indirectamente a traves del lexico ajustado.
- Licencia Gemma Terms of Use: revisar restricciones de uso comercial y de redistribucion antes de produccion.
- Repositorio con muy pocas descargas (9) y cero likes en la fecha de la ficha; madurez y soporte limitados.
- No se documentan cuantizaciones alternativas (GGUF, AWQ, GPTQ) ni despliegues fuera de LiteRT-LM; portabilidad limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Lex
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Sitio web de SautiLM: https://sautilm.com
- Socio tecnico MusanTek: https://www.musantek.com
- Referencia bibliografica del lexico: Mertens, F. (2001). *Dictionnaire bbadha-swahili-francais*. Annales, Sciences humaines, vol. 149. Tervuren: Musee royal de l'Afrique centrale. ISBN 90-75894-41-4.
