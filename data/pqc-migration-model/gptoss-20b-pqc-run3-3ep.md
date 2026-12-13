# pqc-migration-model/gptoss-20b-pqc-run3-3ep

## Resumen

gptoss-20b-pqc-run3-3ep es un ajuste fino (SFT) del modelo abierto openai/gpt-oss-20b, desarrollado por el equipo pqc-migration-model para la competicion White Circle Halo (pista `ft-gpt-oss`). Su tarea es muy concreta: recibir un modulo Python que usa el paquete `cryptography`, identificar el codigo de clave publica que un ordenador cuantico romperia y reescribir el modulo con primitivas post-cuanticas (ML-KEM/FIPS 203, ML-DSA/FIPS 204 o HPKE hibrido). Si el modulo ya es seguro, lo indica y no lo toca.

El modelo hereda la arquitectura MoE de gpt-oss-20b (aproximadamente 21.000 millones de parametros totales, de los cuales unos 3.600 millones son activos por token, segun la arquitectura del modelo base) y se distribuye en bf16 con safetensors, ocupando unos 43,6 GB en el repositorio. El ajuste se realizo con la herramienta Halo 1.3.0 sobre 2.201 filas de chat generadas con gpt-oss-120b y validadas con comprobaciones estaticas y tests de comportamiento en sandbox.

La relevancia es doble: por un lado, demuestra un flujo de migracion criptografica automatizada con metricas medibles (73,0% de aprobados en un examen de 215 modulos frente al 12,7% del modelo sin entrenar); por otro, es un caso de estudio de los compromisos del ajuste fino especializado, ya que pierde buena parte de su capacidad general (IFEval cae de 74,3 a 40,9). El propio autor recomienda su modelo hermano ministral3-pqc-1 como entrada principal del equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada (el modelo base gpt-oss-20b activa ~3,6 mil millones por token) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 131.072 tokens) |
| Tipos de cuantizacion | no disponible; los pesos publicados estan en bf16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, ~42 GB) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer con mezcla de expertos (MoE) y atencion con sesgo de banda deslizante alternada en el modelo original. El ajuste fino no modifica la arquitectura: se aplica SFT con Halo 1.3.0 (adaptadores LoRA segun la receta descrita, con el resto de detalles truncados en la model card) y se guardan los pesos fusionados en bf16. El repositorio incluye la plantilla de chat de entrenamiento (`gpt-oss-multiturn.jinja`), cuyo prompt de generacion abre un canal de razonamiento vacio seguido del canal final, de modo que la respuesta sale directamente como contestacion sin cadena de pensamiento visible. Se recomienda cargar con `attn_implementation="eager"` y desactivar `output_router_logits` en generacion.

Los datos de entrenamiento son 2.201 filas de chat: 1.871 ejemplos de migracion y 330 filas de chat general extraidas de UltraChat. Los ejemplos de migracion los genero openai/gpt-oss-120b (via Nebius Token Factory): producia modulos Python con criptografia clasica a partir de los escenarios del equipo y su version migrada. Solo se conservaba una migracion si el formato era correcto, pasaba una comprobacion estatica y superaba los tests de comportamiento del escenario en un sandbox. Se descartaron respuestas que registraban secretos en logs, reutilizaban nonces o validaban con `assert`. El fichero de datos tiene SHA-256 `9c642fb5d259ec2977e5a2f89114fbe44e6b58c71ac6337d2c14a04e55901f7e`. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo Python especializada en migracion criptografica post-cuantica: reescritura de modulos que usan `cryptography` hacia ML-KEM (FIPS 203), ML-DSA (FIPS 204) o HPKE hibrido.
- Clasificacion binaria de necesidad de migracion (`migrate` / `no_change`) con hallazgos estructurados en JSON (linea, primitiva, rol, vulnerabilidad cuantica, reemplazo).
- Identificacion de roles criptograficos: `key_transport`, `key_agreement`, `signature`, `symmetric`, `hash`, `kdf`, `random`.
- Respeto de contratos de interfaz: mantiene las funciones publicas indicadas en el prompt.
- Generacion de modulos completos en un unico bloque de codigo Python tras el bloque JSON de diagnostico.
- Capacidad residual de chat general (330 filas de UltraChat en el entrenamiento), aunque muy degradada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Multilingue: solo ingles.

## Casos de uso

- Auditoria de criptografia en bases de codigo Python: se pasa cada modulo que importa `cryptography` y el modelo devuelve un JSON con las lineas vulnerables a un criptoanalisis cuantico, util para priorizar un plan de migracion.
- Migracion automatizada en pull requests: integrado en CI, el modelo puede reescribir modulos con RSA/ECDH/ECDSA hacia ML-KEM/ML-DSA y abrir un PR con el cambio; el examen reporta 80,8% de acierto en acuerdo de claves y 80,4% en firmas.
- Cumplimiento normativo: generar evidencia estructurada (JSON de hallazgos) de que un modulo usa primitivas aprobadas por FIPS 203/204, para auditorias internas de preparacion post-cuantica.
- Deteccion de falsos positivos: con 100% en el examen sobre modulos ya seguros (144 de 144 sin tocar), sirve para descartar modulos que no requieren cambios y evitar migraciones innecesarias.
- Formacion y revision de codigo: como asistente que explica por que una primitiva concreta es vulnerable y propone la sustitucion, en entornos de revision de seguridad.
- Prototipado de HPKE hibrido: generar implementaciones de referencia de transporte de claves hibrido clasico/post-cuantico a partir de modulos existentes, aunque esta categoria es la mas debil (41,0% en el examen).

## Benchmarks y rendimiento

Examen propio del equipo: 215 modulos de 18 escenarios no presentes en entrenamiento, cada uno con tests ocultos que ejecutan el codigo nuevo, tres semillas por modulo (645 evaluaciones). El modelo sin entrenar se ejecuto via OpenRouter con esfuerzo de razonamiento bajo; este modelo, en una H100.

| Metrica | Sin entrenar | Sin entrenar + referencia API en prompt | Este modelo |
|---|---|---|---|
| Examen completo | 12,7% (82/645) | 56,3% (363/645) | 73,0% (471/645) |
| Modulos que requieren migracion | 0% | 44,1% | 65,3% (327/501) |
| Acuerdo de claves | 0% | 35,9% | 80,8% |
| Firma | 0% | 66,7% | 80,4% |
| Mixto (cifrar y firmar) | 0% | 34,7% | 75,0% |
| Transporte de claves | 0% | 30,6% | 41,0% |
| Modulos seguros sin tocar | 56,9% | 98,6% | 100% (144/144) |

Las tres semillas dieron 160, 154 y 157 aciertos de 215. Repeticion limpia en el contenedor publico de Halo, sin red ni token, semilla 0: 156 de 215 (72,6%) en 42,6 minutos en una H100. Sin el reintento automatico del scorer (hasta dos intentos ante codigo que no parsea o usa nombres indefinidos), el resultado baja al 70,2%.

Capacidad general antes y despues del ajuste (decodificacion greedy, hasta 3.072 tokens):

| Test | Sin entrenar (esfuerzo bajo) | Este modelo |
|---|---|---|
| IFEval, prompt-level strict (541 prompts) | 74,3 | 40,9 |
| HumanEval+ (164 problemas) | 84,8 | 75,0 |

## Requisitos de hardware

- Pesos en bf16 de aproximadamente 42 GB; el autor recomienda una GPU de 80 GB (H100, A100 80 GB) para cargar el modelo completo con `device_map="cuda"`.
- No cabe en GPU de consumo de 24 GB en bf16; requeriria cuantizacion (no publicada en el repositorio) para intentarlo en RTX 4090.
- Despliegue: transformers con `attn_implementation="eager"`; no se documentan recetas para vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia: el examen completo (645 evaluaciones con reintentos) tarda 42,6 minutos en una H100 para la semilla 0, lo que da una referencia aproximada de unos 4 segundos por modulo generado.
- El scorer oficial (`pqc/eval/score.py`) ejecuta codigo generado por el modelo; debe lanzarse solo en un contenedor desechable (`--disposable-container`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gptoss-20b-pqc-run3-3ep | ~20,9 mil millones (MoE) | no disponible | 73,0% en el examen PQC; IFEval 40,9 | Apache 2.0 | Hugging Face, 4 descargas |
| ministral3-pqc-1 (mismo equipo) | no disponible | no disponible | Superior en el examen y conserva instrucciones, segun el autor | no disponible en la informacion | Hugging Face |
| openai/gpt-oss-20b (base) | ~20,9 mil millones (MoE) | no disponible | 12,7% en el examen; IFEval 74,3 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en migracion post-cuantica en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida severa de capacidad general: IFEval cae de 74,3 a 40,9, por lo que no es adecuado como asistente generico ni para seguir instrucciones fuera de su tarea.
- El propio autor reconoce que el modelo pierde el seguimiento de instrucciones y recomienda ministral3-pqc-1 como entrada principal del equipo.
- Punto debil en transporte de claves: solo 41,0% en el examen, muy por debajo del resto de categorias.
- Solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en APIs criptograficas: puede generar codigo que parsea pero es incorrecto; de ahi que el scorer oficial reintente cuando hay nombres indefinidos o errores de sintaxis.
- El codigo generado ejecuta operaciones criptograficas reales; debe revisarse antes de produccion y ejecutarse solo en entornos aislados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b puede tener terminos adicionales que conviene revisar.
- Datos de entrenamiento sinteticos generados por gpt-oss-120b: los sesgos y errores de ese generador pueden propagarse al modelo ajustado.
- Contexto maximo no documentado en la model card; el prompt de ejemplo usa hasta 6.144 tokens nuevos de generacion, lo que sugiere modulos de tamano moderado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pqc-migration-model/gptoss-20b-pqc-run3-3ep
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo hermano del equipo: https://huggingface.co/pqc-migration-model/ministral3-pqc-1
- Writeup: https://huggingface.co/spaces/pqc-migration-model/pqc-gptoss-writeup
- Codigo (rama gpt-oss, carpeta pqc/): https://github.com/RatulShashank/halo/tree/gpt-oss
- Repositorio Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/pqc-migration-model/pqc-migration-data (fichero `built2/train_v2.jsonl`)
