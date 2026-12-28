# sautilm/SautiLM-Jua-Ius

## Resumen

SautiLM-Jua-Ius es un ajuste fino (LoRA) del modelo Gemma 3 270M IT de Google, elaborado por SautiLM Research en Bunia (Ituri, Republica Democratica del Congo). Esta disenado como modelo de generacion de texto para dispositivos moviles, con inferencia totalmente offline mediante LiteRT-LM y un bundle de 283,48 MB cuantizado en INT8 (`dynamic_wi8_afp32`). Su dominio objetivo es la legislacion de la Republica Democratica del Congo y el espacio OHADA, dentro de la familia modular SautiLM (SautiLM-Jua, SautiLM-Nuru, SautiLM-Kuu).

El modelo parte de la arquitectura Gemma 3 de 270M de parametros (18 capas, `hidden_size=640`, contexto de cache de 2048 tokens) y fue entrenado sobre 338 ejemplos verificados en 111 pasos de LoRA (`r=16`, `alpha=32`), con una perdida de entrenamiento de 2,0446 y una mejor de validacion de 2,4704. Su relevancia radica en demostrar un flujo de entrenamiento y despliegue de IA en el borde (edge AI) para contextos con conectividad limitada, con soporte declarado de frances, ingles y suajili.

Los propios autores advierten de que, con 270M de parametros, el rendimiento parametrizado puro es limitado (15,0 % semantico en `domain_eval_v2` y 5,56 % en `bbadha_eval_v1`, 47,78 % con RAG hibrido), por lo que en produccion se empareja obligatoriamente con componentes deterministas como `BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard` y `LegalCitationVerifier`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 270M IT, `Gemma3ForCausalLM`, 18 capas, `hidden_size=640`) |
| Parametros totales | 270M (no se detalla el recuento exacto tras el ajuste) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (INT8 para pesos, activaciones FP32) |
| Idiomas soportados | Frances (fr), ingles (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Bundle LiteRT-LM (`sautilm-jua-ius.litertlm`, 283,48 MB); repo con safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 3 de 270M de parametros en su variante instruct (`Gemma3ForCausalLM`), un transformer decoder-only de 18 capas y dimension oculta 640, con una longitud de cache de 2048 tokens. No incorpora mecanismos MoE, atencion lineal ni decodificacion especulativa segun la informacion disponible.

El ajuste se realizo con LoRA (`r=16`, `alpha=32`) durante 111 pasos sobre 338 ejemplos verificados, con aislamiento estricto de dominio (0 % de filtracion de datos de Bbadha). Las metricas reportadas son perdida de entrenamiento de 2,0446 y mejor perdida de validacion de 2,4704. La exportacion se realizo con `litert-torch` en cuantizacion `dynamic_wi8_afp32`. No se detallan en la informacion disponible la composicion completa del dataset, el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en frances, ingles y suajili.
- Ajuste especifico al dominio legal de la Republica Democratica del Congo y del espacio OHADA (tag `drc`, identificador `Ius`).
- Inferencia 100 % offline en dispositivos Android 8.0+ (API 26+) con ARM Cortex-A53/A55 y al menos 2 GB de RAM.
- Ejecucion en el borde mediante LiteRT-LM, sin dependencia de red.
- Integracion prevista con modulos deterministas de salvaguarda (lexico Bbadha, guardas clinicas y verificacion de citas legales).
- Capacidad de funcionar como componente de un ecosistema modular (SautiLM-Jua, SautiLM-Nuru, SautiLM-Kuu, SautiLM-Radi).
- No se declaran capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistencia legal offline en zonas rurales de la RDC: el modelo puede responder consultas basicas sobre normativa congolesa y OHADA en un movil sin conexion, apoyandose en el lexico determinista `BbadhaDeterministicLexiconEngine` para garantizar precision terminologica.
- Verificacion de citas legales en aplicaciones judiciales: combinado con `LegalCitationVerifier`, permite comprobar referencias normativas antes de mostrarlas al usuario, reduciendo el riesgo de citas inventadas en un dominio de 270M.
- Apoyo a la atencion sanitaria en el borde: emparejado con `ClinicalMobileGuard`, sirve como capa de texto en aplicaciones de salud comunitaria, con restricciones explicitas contra dosis pediatricas generadas libremente.
- Traduccion y asistencia multilingue frances-suajili-ingles en entornos de conectividad intermitente, aprovechando los tres idiomas declarados y el bajo consumo de memoria (283,48 MB).
- Clasificacion y enrutado de consultas en aplicaciones de campo: su tamano reducido permite ejecutarlo como primer filtro antes de invocar modulos mayores (SautiLM-Kuu) o servicios en la nube.
- Educacion y formacion en dispositivos economicos: generacion de resumenes y explicaciones breves en frances y suajili para estudiantes con equipos Android de gama baja.
- Prototipado de pipelines edge AI soberanos: sirve como referencia reproducible de flujo LoRA + exportacion LiteRT-LM para equipos que necesiten desplegar modelos en el borde sin infraestructura externa.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Perdida de entrenamiento (111 pasos) | 2,0446 |
| Mejor perdida de validacion | 2,4704 |
| `domain_eval_v2` (semantico, pesos crudos) | 15,0 % |
| `bbadha_eval_v1` (pesos crudos) | 5,56 % |
| `bbadha_eval_v1` (RAG hibrido) | 47,78 % |
| `BbadhaDeterministicLexiconEngine` (precision semantica declarada) | 81,11 % |
| Verificacion de runtime | 5/8 (base 0-step 4/8; seleccionado 4/8) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue objetivo; el bundle LiteRT-LM ocupa 283,48 MB en almacenamiento y requiere al menos 2 GB de RAM en el dispositivo.
- GPU recomendadas: no se especifican GPU de servidor; el objetivo declarado es CPU ARM Cortex-A53/A55 en Android 8.0+ (API 26+).
- Cabe en GPU de consumo: no disponible; el perfil de despliegue es movil/edge, no GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (runtime oficial del bundle), `litert-torch` para exportacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SautiLM-Jua-Ius | 270M | 2048 | Gemma Terms of Use | Ajuste LoRA sobre Gemma 3 270M IT, dominio legal RDC/OHADA, bundle LiteRT-LM INT8 de 283,48 MB |
| Gemma 3 270M IT (base) | 270M | 2048 | Gemma Terms of Use | Modelo base de Google; el ajuste de SautiLM parte de la version de Unsloth |
| SautiLM-Jua-Lex | 270M (tier) | no disponible | Gemma Terms of Use (heredada) | Variante del mismo tier centrada en Bbadha (1150 entradas) |
| SautiLM-Kuu-Ius | 1B / 4B (tier) | no disponible | no disponible | Variante de mayor tamano del ecosistema para escritorio (pre-piloto) |

## Limitaciones y advertencias

- Rendimiento limitado del modelo crudo: 15,0 % en `domain_eval_v2` y 5,56 % en `bbadha_eval_v1` sin RAG; los propios autores proscriben su uso libre sin guardas deterministas.
- Riesgo elevado de alucinacion en citas legales y datos clinicos si no se empareja con `LegalCitationVerifier`, `ClinicalMobileGuard` y `BbadhaDeterministicLexiconEngine`.
- Prohibido explicitamente el uso para dosificacion pediatrica en texto libre o citas legales sin respaldo.
- Contexto de 2048 tokens, insuficiente para documentos legales extensos sin segmentacion previa.
- Entrenamiento con solo 338 ejemplos: cobertura limitada y probable sobreajuste al dominio; mejor perdida de validacion (2,4704) superior a la de entrenamiento (2,0446).
- Soporte idiomatico declarado solo para frances, ingles y suajili; puede degradarse en otras lenguas presentes en la RDC.
- Licencia Gemma Terms of Use: existen obligaciones de uso y restricciones de uso prohibido que deben revisarse antes de despliegue comercial.
- Repositorio con 10 descargas y 0 likes: escasa validacion comunitaria y ausencia de pruebas independientes.
- Despliegue limitado a LiteRT-LM/Android; no hay soporte documentado para servidores GPU ni cuantizaciones GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Ius
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Sitio de SautiLM: https://sautilm.com
- Socio tecnico MusanTek: https://www.musantek.com
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
