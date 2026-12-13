# pqc-migration-model/ministral3-pqc-1

## Resumen

ministral3-pqc-1 es un ajuste fino supervisado (SFT) del modelo Mistral Ministral 3 14B Instruct, desarrollado por el equipo pqc-migration-model para la competicion White Circle Halo (track `ft-mistral`). El modelo esta especializado en una tarea muy concreta: recibir un modulo Python que usa el paquete `cryptography` y determinar que codigo de clave publica seria vulnerable a un ordenador cuantico, reescribiendo despues el modulo con primitivas post-cuanticas estandarizadas (ML-KEM/FIPS 203, ML-DSA/FIPS 204 o HPKE hibrido). Si el modulo ya es seguro, el modelo lo indica y no lo modifica.

La relevancia practica del modelo es doble. Por un lado, aborda un problema real de migracion criptografica que afecta a infraestructura de larga vida (TLS, almacenamiento cifrado, firmas de software). Por otro, demuestra que un ajuste fino de bajo coste (LoRA rank 64 sobre un modelo de 14B) puede transformar un modelo generalista en un especialista de dominio con una tasa de exito del 78,6% en un examen de 215 modulos con tests ocultos, frente al 3,3% del modelo base sin entrenar.

El modelo tiene 13.945.031.680 parametros (aproximadamente 14B), arquitectura Mistral 3 multimodal (image-text-to-text) y licencia Apache 2.0. El ajuste se aplico unicamente sobre las proyecciones de atencion y MLP del modelo de lenguaje; la torre de vision quedo intacta. El contexto de entrenamiento llega a 6.144 tokens por fila.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3), multimodal image-text-to-text |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento hasta 6.144 tokens por fila; contexto nativo del base no especificado) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 |
| Tamano del repo | 27,9 GB |
| Libreria | transformers |
| Metodo de ajuste | LoRA rank 64, alpha 128, fusionado en los pesos base |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 14B Instruct, un transformer decoder-only de Mistral AI con capacidad multimodal (image-text-to-text). El ajuste fino se realizo con Halo 1.3.0 mediante SFT con LoRA de rank 64 y alpha 128, aplicado exclusivamente a las proyecciones de atencion y MLP del modelo de lenguaje; la torre de vision no se toco. Se entrenaron 3 epocas con learning rate 1e-4 y schedule coseno, 48 filas por paso, hasta 6.144 tokens por fila, semilla 42, usando FSDP2 sobre 8x H100 en Modal. El adaptador se fusiono en los pesos base, por lo que el repositorio contiene un modelo completo listo para inferencia.

Los datos de entrenamiento son 2.201 filas de chat: 1.871 ejemplos de migracion y 330 filas de chat general provenientes de UltraChat. Los ejemplos de migracion se generaron con `openai/gpt-oss-120b` (Nebius Token Factory), que escribio modulos Python de estilo antiguo a partir de escenarios del equipo y los migro. Solo se conservaron las migraciones cuyo formato era correcto, pasaban una comprobacion estatica y superaban los tests de comportamiento del escenario en un sandbox. Se descartaron respuestas que registraban secretos, reutilizaban nonces o verificaban con `assert`. El SHA-256 del fichero de datos es `9c642fb5d259ec2977e5a2f89114fbe44e6b58c71ac6337d2c14a04e55901f7e`.

## Capacidades

- Analisis de codigo Python que usa el paquete `cryptography`: identifica primitivas de clave publica vulnerables a computacion cuantica.
- Clasificacion de cada hallazgo por rol criptografico: `key_transport`, `key_agreement`, `signature`, `symmetric`, `hash`, `kdf`, `random`.
- Decision binaria explicita (`migrate` o `no_change`) con justificacion estructurada en JSON.
- Reescritura completa del modulo con ML-KEM (FIPS 203), ML-DSA (FIPS 204) o HPKE hibrido, preservando el contrato de interfaz indicado por el usuario.
- Generacion de codigo Python funcional, validado contra tests de comportamiento ocultos en el examen del autor.
- Respuesta estructurada: un bloque JSON con decision y hallazgos, seguido opcionalmente de un bloque Python con el modulo migrado.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste no la entrena ni la evalua.
- Soporte de conversacion multi-turno mediante la plantilla de chat del release, incluida en el repositorio.

## Casos de uso

- Auditoria de criptografia en repositorios: el modelo recibe cada modulo Python que importa `cryptography` y devuelve un JSON con las lineas vulnerables, la primitiva afectada y el reemplazo propuesto, lo que permite priorizar la migracion en un monorepo grande.
- Migracion automatizada a ML-KEM en transporte de claves: para modulos que usan RSA u otro esquema de key transport, el modelo reescribe el codigo con ML-KEM (FIPS 203) manteniendo las funciones publicas indicadas en el contrato de interfaz.
- Migracion de firmas a ML-DSA: en modulos que firman artefactos o mensajes con ECDSA/RSA, el modelo sustituye el esquema por ML-DSA (FIPS 204), util en pipelines de firma de software y paquetes.
- Revision de codigo en CI/CD: integrado como paso de validacion, el modelo puede marcar modulos que necesitan migracion y generar un parche para revision humana antes de fusionar.
- Formacion y concienciacion interna: sirve como asistente que explica, linea a linea, por que una primitiva es vulnerable y cual es el reemplazo estandarizado, con salida estructurada facil de renderizar.
- Prototipado de esquemas hibridos: para equipos que evaluan HPKE hibrido, el modelo genera el modulo migrado que combina primitivas clasicas y post-cuanticas, acelerando la prueba de concepto.
- Verificacion de modulos ya seguros: el modelo detecta modulos que ya usan primitivas adecuadas y responde `no_change`, evitando modificaciones innecesarias (100% de acierto en los 144 modulos seguros del examen).

## Benchmarks y rendimiento

Examen del autor: 215 modulos de 18 escenarios no presentes en entrenamiento, con tests ocultos que ejecutan el codigo nuevo. Cada modelo responde tres veces por modulo (semillas 0, 1 y 2).

| Tasa de exito | Sin entrenar | Este modelo |
|---|---|---|
| Examen completo | 3,3% (21 de 645) | 78,6% (507 de 645) |
| Modulos que requieren migracion | 0% (0 de 501) | 72,5% (363 de 501) |
| Acuerdo de claves | 0% | 85,9% |
| Mixto (cifrar y firmar) | 0% | 80,6% |
| Firma | 0% | 77,4% |
| Transporte de claves | 0% | 59,0% |
| Modulos seguros, sin tocar | 14,6% (21 de 144) | 100% (144 de 144) |

Las tres evaluaciones dieron 167, 170 y 170 aciertos de 215. Repetido desde una copia limpia en la imagen publica de Halo, sin red ni token, la semilla 0 dio 167 de 215 (77,7%) en 19,8 minutos sobre una H100.

Capacidad general, antes y despues del entrenamiento (decodificacion greedy, hasta 3.072 tokens):

| Test | Sin entrenar | Este modelo |
|---|---|---|
| IFEval, prompt-level strict (541 prompts) | 66,2 | 66,9 |
| HumanEval+ (164 problemas) | 84,8 | 76,2 |

El seguimiento de instrucciones se mantiene; la capacidad de codigo general cae 8,6 puntos. No se midieron conocimiento general, matematicas ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 30 GB de memoria GPU en bf16 para inferencia.
- GPU recomendadas: una H100 (usada en la evaluacion publica, 19,8 minutos para 215 modulos con semilla 0), A100 80 GB, o cualquier GPU con al menos 30 GB de VRAM.
- GPU de consumo: no cabe en tarjetas de 24 GB o menos en bf16; requeriria cuantizacion, no publicada por el autor.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`, `dtype=torch.bfloat16`, `device_map="cuda"` y `attn_implementation="sdpa"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 19,8 minutos para 645 respuestas (215 modulos x 3 semillas) en una H100, lo que equivale a aproximadamente 1,8 segundos por respuesta con generacion hasta 6.144 tokens nuevos.
- Nota de seguridad: el comando de evaluacion ejecuta codigo escrito por el modelo; debe correrse solo en un contenedor desechable.

## Comparativa con modelos similares

No se han publicado comparativas con modelos especializados en migracion post-cuantica en la informacion disponible. La unica comparacion directa es contra su modelo base sin entrenar:

| Modelo | Parametros | Examen PQC | IFEval | HumanEval+ | Licencia |
|---|---|---|---|---|---|
| ministral3-pqc-1 | ~14B | 78,6% | 66,9 | 76,2 | apache-2.0 |
| Ministral 3 14B Instruct (base) | ~14B | 3,3% | 66,2 | 84,8 | no disponible en esta ficha |

## Limitaciones y advertencias

- Las sugerencias son para revision, no una garantia de seguridad: pasar los tests del autor no demuestra que la salida funcione con otras implementaciones.
- El modelo solo esta entrenado y evaluado en ingles y para modulos Python que usan el paquete `cryptography`; otros lenguajes, librerias criptograficas o idiomas quedan fuera de su dominio.
- La capacidad de codigo general cae 8,6 puntos en HumanEval+ (de 84,8 a 76,2) tras el ajuste; no debe usarse como modelo de proposito general.
- El rendimiento en transporte de claves es el mas bajo del examen (59,0%), por lo que esa categoria requiere revision humana mas estrecha.
- No se midieron conocimiento general, matematicas ni uso de herramientas; se desconoce su comportamiento en esas areas.
- Riesgo de alucinacion inherente a los modelos generativos: puede proponer APIs inexistentes o reemplazos incorrectos, especialmente fuera de los escenarios de entrenamiento.
- Sesgos: no documentados por el autor; al derivar de un modelo base generalista y de datos sinteticos generados por `openai/gpt-oss-120b`, puede heredar sesgos de ambas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion criptografica del codigo generado.
- El modelo ejecuta codigo en su evaluacion; en produccion debe aislarse y validarse la salida antes de aplicarla a sistemas reales.
- No se publican datos sobre cuantizacion, por lo que el despliegue en hardware de consumo no esta soportado de forma documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pqc-migration-model/ministral3-pqc-1
- Writeup: https://huggingface.co/spaces/pqc-migration-model/pqc-migration-writeup
- Codigo (rama `mistral`, carpeta `pqc/`): https://github.com/RatulShashank/halo/tree/mistral
- Dataset de entrenamiento: https://huggingface.co/datasets/pqc-migration-model/pqc-migration-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio Halo: https://github.com/whitecircle/halo
