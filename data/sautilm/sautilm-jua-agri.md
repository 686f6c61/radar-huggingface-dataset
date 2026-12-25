# sautilm/SautiLM-Jua-Agri

## Resumen

SautiLM-Jua-Agri es un modelo de generacion de texto de 270 millones de parametros desarrollado por SautiLM Research (Bunia, Ituri, Republica Democratica del Congo) y empaquetado con LiteRT-LM para ejecucion 100 % offline en dispositivos Android de gama baja. Es un fine-tuning del modelo base unsloth/gemma-3-270m-it orientado al dominio agropecuario, con soporte declarado de frances, ingles y suajili, y forma parte de una arquitectura de niveles (Jua para movil de 270M, Kuu para 1B/4B, Radi como nivel flash planificado).

El modelo se distribuye como un artefacto LiteRT-LM de 283,48 MB cuantizado en INT8 con activaciones en FP32 (dynamic_wi8_afp32) y apunta a terminales con Android 8.0+ (API 26+), al menos 2 GB de RAM y CPU ARM Cortex-A53/A55. Su relevancia radica en el enfoque de despliegue: inferencia local sin conexion en entornos con conectividad limitada, con un modelo pequeno y un conjunto de entrenamiento muy reducido (341 ejemplos verificados).

Conviene tomarlo como un componente especializado y acoplado a guardas deterministas, no como un asistente generalista: el propio autor documenta que, a 270M de parametros, los pesos parametricos rinden un 15,0 % en evaluacion semantica de dominio y un 5,56 % en bbadha_eval_v1 (47,78 % con RAG hibrido), y que en produccion se empareja obligatoriamente con motores lexicos y verificadores deterministicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Gemma3ForCausalLM, 18 capas, hidden_size=640, cache_length=2048) |
| Parametros totales | 270M (modelo base: gemma-3-270m-it) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (cache_length) |
| Tipos de cuantizacion | dynamic_wi8_afp32 (pesos INT8, activaciones FP32) |
| Idiomas soportados | Frances (fr), ingles (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (artefacto .litertlm de 283,48 MB); repo con safetensors |
| Tamano del repositorio | 0,9 GB |
| Biblioteca de despliegue | litert-lm (`litert-torch`) |
| Hardware objetivo | Android 8.0+ (API 26+), >= 2 GB RAM, ARM Cortex-A53/A55 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 270M instruct, un transformer causal denso con 18 capas y dimension oculta de 640, adaptado para decodificacion autoregresiva con cache de 2048 tokens. El fine-tuning se realizo con LoRA de rango 16 y alpha 32 durante 108 pasos, partiendo de unsloth/gemma-3-270m-it, y la exportacion movil se hizo con `litert-torch` aplicando la cuantizacion `dynamic_wi8_afp32`. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

El entrenamiento se declara «zero-leakage» sobre 341 ejemplos verificados, con aislamiento estricto de dominio (0 % de filtracion desde el lexico Bbadha). Las cifras reportadas son loss de entrenamiento 1,8209 y mejor validacion 2,4001. Se indica un «Runtime Verification» de 4/8 (6/8 en el base de 0 pasos, frente a 8/8 del modelo seleccionado). No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, que quedan como no disponibles.

## Capacidades

- Generacion de texto en el dominio agropecuario, con fine-tuning especifico sobre 341 ejemplos verificados.
- Capacidades heredadas del base Gemma 3 270M IT: instrucciones basicas y respuesta a prompts conversacionales.
- Soporte multilingue declarado en frances, ingles y suajili.
- Inferencia 100 % offline en el dispositivo, sin llamadas de red, mediante LiteRT-LM.
- Ejecucion en CPU ARM de gama baja (Cortex-A53/A55) con cuantizacion INT8.
- Integrable en una cadena de RAG hibrido y motores lexicos deterministas (el autor reporta 47,78 % en bbadha_eval_v1 con RAG hibrido frente a 5,56 % con pesos crudos).
- Tool calling, function calling, agentes multi-paso, vision y audio: no disponibles / no documentados.

## Casos de uso

- Asistencia agricola offline en zonas rurales sin cobertura: el modelo responde consultas basicas de cultivo y ganaderia desde el propio movil, sin depender de conectividad, gracias a su tamano de 283,48 MB y ejecucion en CPU ARM.
- Aplicaciones de extension agricola en la RDC y Africa Oriental: integrado en la app `com.musantek.sautilm`, atiende consultas en frances, ingles y suajili dirigidas a productores locales con dispositivos de 2 GB de RAM o menos.
- Clasificacion y enrutado de consultas en un flujo mayor: al ser un modelo de 270M, encaja como capa de respuestas cortas o normalizacion de texto antes de consultar un lexico determinista o una base de conocimiento.
- Soporte a documentacion y glosarios agropecuarios: combinado con RAG hibrido sobre guias de cultivo, puede generar resumenes y hojas informativas a partir de textos recuperados en el dispositivo.
- Prototipado de asistentes multilingues de bajo coste: sirve como banco de pruebas para validar UX y prompts en suajili/frances antes de migrar a SautiLM-Kuu (1B movil o 4B escritorio).
- Educacion y formacion de tecnicos agricolas: genera explicaciones breves y preguntas de refuerzo en castellano no, en frances o suajili, en tabletas sin internet.
- Restriccion de licencia: al regirse por Gemma Terms of Use, su uso comercial queda supeditado a aceptar y cumplir dichos terminos, incluidas las politicas de uso prohibido.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| `domain_eval_v2` (semantica) | 15,0 % con pesos crudos (el autor advierte que la cifra parametrica bruta es baja) |
| `bbadha_eval_v1` (recuperacion de lexico) | 5,56 % en modo parametrico; 47,78 % con RAG hibrido |
| `bbadha_eval_v1` con `BbadhaDeterministicLexiconEngine` | 81,11 % (motor lexico determinista, no el modelo) |
| Runtime verification | 4/8 (base 0 pasos: 6/8; modelo seleccionado: 8/8) |
| Loss de entrenamiento / validacion | 1,8209 / 2,4001 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores provienen de la model card del autor y corresponden a evaluaciones internas de dominio.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto INT8 ocupa 283,48 MB en disco; la model card indica un minimo de 2 GB de RAM en el dispositivo, por lo que en escritorio cabria en tarjetas de 2 GB o menos, aunque el objetivo declarado es movil.
- GPU recomendadas: no aplica en el escenario objetivo; se ejecuta en CPU ARM Cortex-A53/A55. No se documenta soporte de CUDA ni de aceleracion por GPU.
- Capacidad en GPU de consumo: si, con margen amplio en cualquier GPU consumer con 2 GB o mas (RTX 3050 6 GB, RTX 4060 8 GB, RTX 4090 24 GB), aunque no es el perfil de despliegue disenado.
- Opciones de despliegue: LiteRT-LM (`litert-torch`) como ruta oficial en Android; los pesos safetensors del repo permiten otras rutas de inferencia en escritorio, aunque no estan documentadas por el autor y da la opinion de que son no disponibles.
- Latencia y throughput: no disponibles; no se reportan mediciones de tokens/segundo ni de tiempo de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Observaciones |
|---|---|---|---|---|---|
| SautiLM-Jua-Agri | 270M | 2048 | LiteRT-LM INT8 (283,48 MB) | Gemma Terms of Use | Fine-tuning agropecuario, offline en movil, 341 ejemplos de entrenamiento |
| unsloth/gemma-3-270m-it (base) | 270M | 2048 | safetensors / LiteRT | Gemma Terms of Use | Base generalista sin especializacion de dominio; 6/8 en la verificacion del autor |
| Gemma 3 270M IT (Google) | 270M | 2048 | safetensors, GGUF y otros | Gemma Terms of Use | Modelo original; el autor prae la version de unsloth como base |
| SautiLM-Jua-STEM / -Med / -Lex | 270M | 2048 | LiteRT-LM | Gemma Terms of Use | Mismos parametros y arquitectura, distintos dominios de especializacion |
| SautiLM-Kuu | 1B movil / 4B escritorio | no disponible | GGUF (escritorio) | Gemma Terms of Use | Nivel superior de la misma arquitectura; 4B para PC |

No se han publicado cifras comparativas de MMLU, HumanEval o GSM8K para estos modelos en la informacion disponible, por lo que la comparacion de rendimiento se limita a las evaluaciones internas del autor.

## Limitaciones y advertencias

- Tamano muy reducido (270M): el autor advierte explicitamente que los pesos parametricos crudos rinden un 15,0 % en `domain_eval_v2` y un 5,56 % en `bbadha_eval_v1`; no debe usarse como fuente de conocimiento sin apoyo externo.
- Politica de seguridad de nivel obligatoria (`sautilm_sdk.MODEL_TIER_POLICY`): en produccion se exige emparejarlo con `BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard` y `LegalCitationVerifier`; nunca debe usarse para dosificacion pediatrica libre, citas legales sin fundamentar ni recuerdo sin apoyo de diccionario.
- Riesgo alto de alucinacion en consultas fuera del dominio agropecuario o cuando se pide conocimiento factual especifico.
- Cobertura linguistica limitada a frances, ingles y suajili; no se garantiza comportamiento correcto en otros idiomas, incluido el castellano.
- Ventana de contexto corta (2048 tokens), insuficiente para documentos largos sin troceado y RAG.
- Entrenamiento con 341 ejemplos y 108 pasos de LoRA: la especializacion es muy acotada y puede no generalizar a variedades agricolas no representadas.
- Licencia Gemma Terms of Use: restricciones de uso prohibido y obligacion de cumplir dichos terminos en explotacion comercial.
- Dependencia del runtime LiteRT-LM: el artefacto oficial es `.litertlm`; otras rutas de ejecucion no estan validadas por el autor.
- Modelo de codigo de nivel 270M con verificacion de runtime 4/8: conviene ejecutar pruebas propias antes de incorporarlo a cadena de produccion.
- No se documentan sesgos conocidos ni proceso de filtrado de datos mas alla de la afirmacion de aislamiento de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Agri
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Sitio web de SautiLM: https://sautilm.com
- Socio tecnico MusanTek: https://www.musantek.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
