# taylonmcfly/ExistenceCode-Falcon-3.09B-Standard

## Resumen
ExistenceCode-Falcon-3.09B-Standard es un ajuste conversacional en inglés de Falcon H1 3B Instruct, desarrollado por el usuario taylonmcfly. Parte de un checkpoint previo en ruso (ExistenceCode-Falcon-3.09B-Standard-RU) y continúa el entrenamiento con ejemplos en inglés mediante LoRA de rango 12 aplicado a las cuatro últimas capas del decodificador. El objetivo declarado es ofrecer respuestas naturales a preguntas cortas y conversaciones cotidianas con un asistente neutro, sin persona ni roleplay.

El checkpoint completo contiene 3.090.939.287 parámetros e incluye componentes adicionales propios: proyecciones de memoria, un enrutador de diálogo y cabezas de verificación, además de las actualizaciones de bajo rango fusionadas. Requiere un cargador específico (`existence.load_model` y el envoltorio `StandardChat`), ya que los cargadores genéricos de AutoModel omiten esos componentes. Se distribuye también una exportación GGUF Q5_K_M pensada para llama.cpp, que excluye el almacén de memoria, el enrutamiento de evidencia y las cabezas de verificación.

La relevancia actual es limitada pero ilustrativa: es un ejemplo de ajuste ligero sobre una arquitectura híbrida (falcon_h1) con memoria conversacional externa gestionada por código de aplicación, publicado bajo licencia Falcon LLM y con muy poca adopción registrada (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | falcon_h1 (Falcon H1, base tiiuae/Falcon-H1-3B-Instruct) con actualizaciones LoRA fusionadas y componentes auxiliares propios |
| Parametros totales | 3.090.939.287 en el checkpoint completo; 724.992 parámetros objetivo del ajuste LoRA de rango 12 en las cuatro últimas capas |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se indica en la información proporcionada) |
| Tipos de cuantizacion | GGUF Q5_K_M incluido; no se documentan otros formatos de cuantización |
| Idiomas soportados | Inglés (en); el checkpoint base inmediato es la edición en ruso |
| Licencia | Falcon LLM License (etiquetada como `other`, enlace a términos de TII) |
| Formato de pesos | safetensors (checkpoint completo), GGUF (exportación Q5_K_M para llama.cpp) |

## Arquitectura y entrenamiento
El modelo se construye sobre Falcon H1 3B Instruct y mantiene su decodificador de lenguaje, al que se añaden actualizaciones de bajo rango (LoRA de rango 12) en las cuatro últimas capas del decodificador, proyecciones de memoria y un enrutador de diálogo. Los componentes de recuperación y verificación proceden de la versión rusa y el envoltorio en inglés selecciona candidatos de evidencia mediante solapamiento léxico combinado con las proyecciones de memoria compartidas.

El entrenamiento de la edición inglesa utilizó 577 ejemplos filtrados en inglés con 10.706 tokens objetivo y 48 ejemplos de validación, seleccionándose la época 2. En validación, la log-verosimilitud negativa por token pasó de 2,12740 a 2,05547 y la precisión de siguiente token con prefijo de referencia subió del 49,66 % al 50,89 %. El autor advierte explícitamente de que estas métricas no miden el porcentaje de respuestas con sentido. No se documenta uso de RLHF ni DPO.

## Capacidades
- Generación de texto conversacional en inglés orientada a preguntas cortas, experiencias cotidianas y respuestas naturales.
- Diálogo multiturno con historial reciente gestionado por el controlador `StandardChat` y el archivo `chat.py` (modo GGUF vía llama-server o checkpoint completo).
- Memoria explícita a nivel de aplicación: comandos `/ask`, `/note`, `/again` y `/forget` sobre una base de datos local con notas por usuario e hilo.
- Recuperación de evidencia con verificación por igualdad exacta de cadenas para citas literales; el autor indica que, para recuerdo factual en inglés, conviene pasar una clave de registro de confianza de forma explícita.
- Enrutamiento de diálogo y cabezas de verificación integrados en el checkpoint completo (excluidos del GGUF).
- Capacidades de código, matemáticas, visión, audio, tool calling y agentes multistep: no documentadas en la información disponible.

## Casos de uso
- Asistente conversacional local en inglés: el modelo responde preguntas breves y mantiene el hilo reciente gracias al controlador `StandardChat`, que añade historial automático sin necesidad de prompt de persona, lo que simplifica las pruebas de comportamiento neutro.
- Pruebas de investigación sobre memoria de conversación: los comandos `/note`, `/ask` y `/forget` permiten escribir, consultar y desactivar notas con historial de base de datos (tombstones incluidos), útil para estudiar recuperación de memoria con evidencia verificable por igualdad de cadenas.
- Despliegue en CPU o equipos modestos mediante el GGUF Q5_K_M: el autor verificó una comprobación corta de generación en CPU con llama.cpp (revisión 6ea86e8) en Colab, lo que sirve para prototipos sin GPU.
- Base para ajustes en otros idiomas: la receta de LoRA de rango 12 sobre pocas capas y menos de 600 ejemplos sirve como plantilla para adaptar Falcon H1 a dominios o idiomas concretos con coste de cómputo reducido.
- Evaluación de envoltorios de control sobre un decodificador: al separar historial, enrutamiento y verificación del modelo de lenguaje, es útil para estudiar qué parte del comportamiento procede del decodificador y cuál del controlador en aplicaciones.
- Conversaciones multiturno con separación de contextos por usuario: la función `--user` y el manejo de hilos permiten aislar notas entre conversaciones, aplicable a entornos de desarrollo y evaluación donde varios usuarios comparten una misma instalación.

## Benchmarks y rendimiento
El autor publica únicamente métricas de entrenamiento y validación del ajuste LoRA, junto con evaluaciones subjetivas muy pequeñas.

| Metrica | Antes | Despues |
|---|---|---|
| Log-verosimilitud negativa en validación (held-out, tokens) | 2,12740 | 2,05547 |
| Precisión de siguiente token con prefijo de referencia | 49,66 % | 50,89 % |

Además, se reporta que un revisor con IA aceptó 10 de 12 turnos abiertos, incluidos 5 de 6 con diálogo previo, con 0 solicitudes de aclaración esenciales y 1 innecesaria. El autor califica estas pruebas como pequeñas y subjetivas. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible, y no se reclama tasa de éxito ni precisión factual en inglés. La evaluación previa con prompt de hablante no debe tratarse como resultado de asistente neutro.

## Requisitos de hardware
- VRAM para el checkpoint completo: no disponible de forma oficial; no se infiere a partir del recuento de parámetros ni del tamaño del repositorio.
- Se indica que el checkpoint completo se carga en CUDA mediante `load_model(".", device="cuda")`, sin especificar modelo de GPU.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el GGUF Q5_K_M se ejecutó en CPU con llama.cpp en una comprobación corta en Colab.
- Opciones de despliegue: llama-server (llama.cpp) en el puerto local 8080 con el GGUF Q5_K_M, o el cargador propio `existence.load_model` con `standard_chat.StandardChat` para el checkpoint completo. No se documenta compatibilidad con vLLM, TGI, Ollama ni la carga mediante AutoModel (esta última omite los componentes adicionales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExistenceCode-Falcon-3.09B-Standard | 3.090.939.287 (checkpoint completo) | no disponible | NLL en validación 2,05547; sin benchmarks estándar | Falcon LLM License | Hugging Face, safetensors + GGUF Q5_K_M |
| Falcon-H1-3B-Instruct (base) | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | Falcon LLM License | Hugging Face (base oficial de TII) |
| ExistenceCode-Falcon-3.09B-Standard-RU | no disponible | no disponible | no disponible | Falcon LLM License | Hugging Face (checkpoint base inmediato) |

No se dispone de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias
- Datos de evaluación muy escasos: 12 turnos evaluados de forma subjetiva y métricas de token que el propio autor aclara que no miden la calidad de las respuestas.
- Riesgo de alucinación: no se reclama precisión factual en inglés; los componentes de recuperación y verificación heredados se desarrollaron para ruso y el autor recomienda pasar claves de registro explícitas.
- El GGUF Q5_K_M excluye el almacén de memoria, el enrutamiento de evidencia y las cabezas de verificación, por lo que su comportamiento difiere del checkpoint completo; la cuantización puede alterar las respuestas.
- Carga no estándar: los cargadores genéricos de AutoModel omiten los componentes adicionales; es necesario revisar y usar el código Python del repositorio en un entorno aislado.
- La interfaz antigua `GameChat` usa un prompt de hablante y un comportamiento de enrutamiento distintos; sus benchmarks previos no equivalen a resultados de asistente neutro.
- Terminal y base de datos locales sin control de acceso incorporado; no debe exponerse en producción sin añadir autenticación y aislamiento.
- Licencia Falcon LLM: es necesario revisar los términos y condiciones de TII antes de cualquier uso comercial, ya que la licencia no es permisiva estándar.
- Idioma: solo inglés en esta edición; no se documenta cobertura multilingüe.
- Longitud de contexto no documentada, lo que impide garantizar ventanas largas en producción.
- Adopción nula registrada (0 descargas, 0 likes) y creado y actualizado el mismo día, lo que reduce la evidencia externa de estabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Standard
- Colección ExistenceCode Falcon: https://huggingface.co/collections/taylonmcfly/existencecode-falcon-6b36b392e4e58d349414f1f4
- Dataset de entrenamiento: https://huggingface.co/datasets/taylonmcfly/ExistenceCode-Falcon-Dialogues-Standard
- Checkpoint base inmediato (ruso): https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU
- Modelo base oficial: https://huggingface.co/tiiuae/Falcon-H1-3B-Instruct
- Licencia Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Ficheros referenciados en la model card: `./model.safetensors`, `./GGUF/ExistenceCode-Falcon-3.09B-Standard-Q5_K_M.gguf`, `./chat.py`, `./standard_chat.py`, `./open-chat.md`, `./memory-benchmark.md`, `./samples.json`, `./LICENSE` (disponibles en el repositorio del modelo)
