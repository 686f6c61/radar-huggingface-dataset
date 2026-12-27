# SZLHOLDINGS/SZL-Khipu-1.5B-GGUF

## Resumen
SZL-Khipu-1.5B-GGUF es la version cuantizada en GGUF de SZL-Khipu-1.5B, un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct publicado por SZLHOLDINGS. El modelo no es un asistente generalista: su proposito declarado es proponer planes de recuperacion en formato JSON (acciones NAVIGATE o ABSTAIN) sobre una lista de handles candidatos que le suministra un controlador externo. No contiene ni autoriza acceso a ningun grafo privado, no ejecuta los planes y no emite recibos firmados.

El artefacto se distribuye como cuatro cuantizaciones GGUF preparadas para llama.cpp y Ollama, con revision exacta y hashes SHA-256 registrados en el repositorio. La model card lo etiqueta explicitamente como investigacion "proposal-only", con promocion a produccion bloqueada: el resultado de abstencion registrado del modelo padre es de 2/6 y la cuantizacion no resuelve ese bloqueo. A fecha de 2026-12-14 el listado autenticado del Hub reportaba 15.445 descargas, cifra que la propia card advierte que no es una metrica viva ni una aprobacion de publicacion.

Con 1.543.714.304 parametros (1,5B) y licencia Apache 2.0, el interes practico del artefacto esta en estudiar la cuantizacion de un modelo pequeno orientado a planificacion de recuperacion sobre handles, no en sustituir a un chatbot. El repo ocupa 7,8 GB y los pesos van desde los 986 MB de Q4_K_M hasta los 3,09 GB de F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen2.5-1.5B-Instruct; arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La model card indica que SZL-Khipu-1.5B es un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct, y que esta publicacion contiene unicamente derivados cuantizados en GGUF. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El modelo padre es un transformer decoder-only de 1,5B parametros; el contexto nativo de Qwen2.5-1.5B no se explicita en la informacion proporcionada.

El repo incluye recibos propios de entrenamiento y evaluacion firmados con Ed25519 sobre JSON canonico (no sobres DSSE) y una clave publica declarada en el repositorio. El registro de publicacion informa de que esas firmas se validaron contra esa clave, pero la revision descrita no repitio la verificacion de firmas ni descargo o hasheo de forma independiente los bytes GGUF. No se establece ningun resultado comparativo de calidad, velocidad ni consumo de memoria posterior a la cuantizacion.

## Capacidades
- Generacion de texto en ingles orientada a un contrato concreto de prompt: una consulta mas handles candidatos en la entrada, y un plan JSON en la salida.
- Emision de planes de recuperacion con acciones NAVIGATE o ABSTAIN sobre handles suministrados por el controlador.
- Modo conversacional via llama.cpp (`llama-cli -cnv`), aunque el contrato documentado es el de propuesta de plan.
- Etiquetas especiales de pieza del artefacto: `research`, `proposal-only`, `retrieval`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling generico, agentes multi-paso, vision, audio, razonamiento matematico ni modo de pensamiento.

## Casos de uso
- Planificacion de recuperacion en entornos controlados: el modelo recibe una consulta y un conjunto acotado de handles y devuelve un JSON con NAVIGATE o ABSTAIN; encaja en pipelines de investigacion donde el controlador valida la pertenencia de cada handle antes de actuar.
- Estudio de abstencion en modelos pequenos: el resultado 2/6 del modelo padre sirve como linea base reproducible para medir como afectan las cuantizaciones Q4_K_M, Q5_K_M, Q8_0 y F16 a la tasa de ABSTAIN correcto.
- Evaluacion de recuperacion sin ejecucion: util en laboratorios que quieren separar la fase de propuesta de la fase de ejecucion, dejando a un orquestador externo la autorizacion y la firma de recibos.
- Banco de pruebas de cuantizacion en llama.cpp: los cuatro ficheros con hashes registrados permiten montar comparativas reproducibles de memoria pico y latencia en CPU y GPU consumer.
- Prototipado local con Ollama: con el Q4_K_M de 986 MB se puede crear un Modelfile apuntando al fichero verificado y probar el contrato de prompt en portatiles sin GPU dedicada.
- Enrutado ligero en demos de laboratorio: dado un conjunto de handles previamente filtrado por el controlador, usar el modelo como proponente de la siguiente consulta dentro de una sesion de busqueda acotada.
- Auditoria de artefactos: el repositorio aporta revisiones fijadas, `publication.json`, hashes SHA-256 y recibos firmados, lo que permite reproducir verificaciones de cadena de custodia en entornos de investigacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha establecido ningun resultado comparativo de calidad, velocidad ni memoria tras la cuantizacion. El unico dato de evaluacion citado es el resultado de abstencion de 2/6 del modelo padre, sin detalle del conjunto de evaluacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como medicion; como referencia de almacenamiento, Q4_K_M ocupa 986.047.904 bytes, Q5_K_M 1.125.049.760, Q8_0 1.646.572.448 y F16 3.093.668.768. La card advierte que el tamano de fichero no equivale a memoria pico de ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU consumer: no confirmado de forma explicita; con Q4_K_M (986 MB de pesos) es razonable esperar que quepa en GPUs consumer de 8 GB o superiores, pero no hay medicion publicada en la informacion disponible.
- Opciones de despliegue: llama.cpp (receta documentada con `hf download` sobre la revision 7c39154b22ccb5e2151b4dd53e0d36965dfbc920 y verificacion con sha256sum) y Ollama (receta con Modelfile y `ollama create`). El repositorio enlaza ademas szl-serve con una receta de CPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | 1,5B | no disponible | Planes de recuperacion sobre handles (proposal-only) | Apache 2.0 | GGUF en Hub, revision fijada |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B (modelo base) | no disponible en la informacion proporcionada | Asistente generalista con soporte de instrucciones | Apache 2.0 | Pesos originales en Hub |
| SZLHOLDINGS/SZL-Khipu-1.5B | 1,5B | no disponible | Modelo padre pre-cuantizacion, mismo contrato | Apache 2.0 (segun el repo derivado) | Pesos completos en Hub |

La comparativa se limita a estos tres artefactos porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias
- Uso exclusivamente de investigacion y propuesta: la card declara "proposal-only" y "promotion blocked"; el controlador conserva la autorizacion, la ejecucion y la firma de recibos.
- El resultado de abstencion del modelo padre es 2/6 y la cuantizacion no elimina ese bloqueo de publicacion.
- No hay evaluacion comparativa de calidad ni de memoria tras la cuantizacion; no se puede asumir equivalencia con el modelo padre.
- El modelo no contiene ni autoriza acceso a ningun grafo privado; cualquier handle devuelto debe validarse de forma independiente en cuanto a pertenencia.
- Riesgo de alucinacion de handles o de planes mal formados: la card pide validar cada salida contra el contrato de prompt y validar la pertenencia de handles por separado.
- Idioma: solo ingles; el uso en castellano no esta soportado por la metadata.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial segun los terminos estandar, pero las etiquetas "research" y "proposal-only" de la ficha del autor restringen el uso previsto del artefacto.
- Las recetas de ejecucion de la card son ilustrativas y no se ejecutaron durante la revision; hay que fijar la revision exacta y comprobar el hash antes de cargar el fichero.
- La verificacion de firmas Ed25519 y el hasheo independiente de los bytes GGUF no se repitieron en la revision descrita; la identidad externa del firmante no esta verificada de forma independiente.
- La cifra de 15.445 descargas procede de una captura del listado autenticado el 2026-12-14 y no es una metrica viva ni un recuento de usuarios unicos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- Revision revisada: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/tree/7c39154b22ccb5e2151b4dd53e0d36965dfbc920
- Registro de publicacion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/blob/7c39154b22ccb5e2151b4dd53e0d36965dfbc920/publication.json
- Modelo base en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Espacio Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio de construccion: https://github.com/szl-holdings/szl-forge/tree/main/khipu-gguf
- Evidencia de la card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-gguf/card/README.md
- Receta de servicio: https://github.com/szl-holdings/szl-serve
