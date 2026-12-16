# SZLHOLDINGS/SZL-Khipu-1.5B-GGUF

## Resumen

SZL-Khipu-1.5B-GGUF es la version cuantizada en formato GGUF del modelo SZL-Khipu-1.5B, un fine-tune de Qwen/Qwen2.5-1.5B-Instruct desarrollado por SZLHOLDINGS. Su proposito es acotado y experimental: el modelo propone un plan de recuperacion en JSON (una accion NAVIGATE o ABSTAIN) sobre un conjunto de identificadores ("handles") que le suministra un controlador externo. No contiene ni autoriza acceso a ningun grafo privado, no ejecuta el plan y no emite recibos firmados de confianza.

El artefacto se publica como cuantizaciones GGUF para su uso en llama.cpp y Ollama, con 1.543.714.304 parametros (1,5B) y una licencia Apache 2.0. El autor lo etiqueta explicitamente como "research" y "proposal-only", con la promocion a produccion bloqueada. La model card reporta un resultado de abstencion de 2/6 en el modelo padre, que la cuantizacion no resuelve.

Su relevancia actual es limitada pero ilustrativa: sirve como ejemplo de modelo pequeno especializado en planificacion de recuperacion con contrato de salida estricto, y como caso de estudio de publicacion con recibos de evidencia firmados (Ed25519 sobre JSON canonico) y verificacion de hashes SHA-256 por fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda de Qwen2.5-1.5B-Instruct); detalles finos no disponibles |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | SZLHOLDINGS/SZL-Khipu-1.5B (fine-tune de Qwen/Qwen2.5-1.5B-Instruct) |
| Tamano del repositorio | 7,8 GB |
| Revision revisada | 7c39154b22ccb5e2151b4dd53e0d36965dfbc920 |

Tamano de cada fichero GGUF (bytes registrados en la model card):

| Fichero | Bytes |
|---|---:|
| SZL-Khipu-1.5B-F16.gguf | 3.093.668.768 |
| SZL-Khipu-1.5B-Q8_0.gguf | 1.646.572.448 |
| SZL-Khipu-1.5B-Q5_K_M.gguf | 1.125.049.760 |
| SZL-Khipu-1.5B-Q4_K_M.gguf | 986.047.904 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen2.5-1.5B-Instruct, por lo que hereda una arquitectura transformer decoder-only de tipo denso con atencion por ventanas y RoPE, propia de la familia Qwen2.5. No se dispone de detalles sobre la longitud de contexto efectiva tras el fine-tune, ni sobre si se aplico decodificacion especulativa, atencion lineal u otras optimizaciones.

Los datos de entrenamiento, el numero de tokens, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada. La model card menciona recibos de entrenamiento y evaluacion firmados por el propietario (firmas Ed25519 sobre JSON canonico, no envoltorios DSSE) y una clave publica declarada en el repositorio; la revision indica que esas firmas validaron contra esa clave, aunque no se repitio la verificacion ni se establecio de forma independiente la identidad del firmante. El resultado de abstencion registrado del modelo padre es 2/6.

La innovacion tecnica destacable no es arquitectonica sino de contrato de salida y trazabilidad: el modelo debe devolver un plan JSON con una unica accion NAVIGATE o ABSTAIN sobre handles candidatos, y la publicacion incluye publication.json con hashes SHA-256 por fichero y una tabla de evidencia con bytes registrados.

## Capacidades

- Generacion de texto en ingles con contrato de salida JSON para planes de recuperacion (NAVIGATE o ABSTAIN).
- Razonamiento acotado sobre un conjunto de handles candidatos suministrados por el controlador.
- Abstencion explicita cuando el contrato no se puede satisfacer (resultado registrado 2/6 en el modelo padre).
- Conversacion multi-turno basica (etiqueta "conversational").
- No dispone de soporte documentado de tool calling ni de function calling generico.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso autonomo.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo de pensamiento extendido.
- No ejecuta el plan propuesto ni emite recibos firmados de confianza: la autorizacion, ejecucion y firma de recibos residen en el controlador.

## Casos de uso

- Planificacion de recuperacion en pipelines de investigacion: dado un prompt con una consulta y una lista de handles candidatos, el modelo propone un plan JSON NAVIGATE o ABSTAIN que el controlador valida antes de ejecutar. Es adecuado porque el contrato de salida es estrecho y verificable de forma independiente.
- Evaluacion de abstencion en sistemas de recuperacion: se usa como banco de pruebas para medir la tasa de abstenccion correcta frente a handles fuera de alcance, con la advertencia de que el resultado registrado es 2/6.
- Generacion de codigo de integracion para llama.cpp u Ollama: el modelo sirve para validar recetas de despliegue con revisiones fijadas y verificacion sha256sum antes de importar en Ollama.
- Prototipado en CPU: con Q4_K_M (986 MB) y Q5_K_M (1,1 GB) se puede ejecutar en portatiles sin GPU para experimentar con el contrato de salida.
- Estudio de trazabilidad y reproducibilidad de artefactos: el repositorio incluye publication.json con hashes y recibos firmados, util como ejemplo de publicacion verificable en investigacion.
- Filtrado previo en entornos controlados: como primer paso de un sistema mayor, el modelo puede clasificar si un handle candidato es navegable o si conviene abstenerse, siempre que el controlador revalide la pertenencia del handle.
- Docencia y formacion: ejemplo de modelo pequeno con contrato de salida estricto para ensenar validacion de salidas y verificacion de hashes en pipelines de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha establecido ninguna evaluacion comparativa de calidad, velocidad o memoria tras la cuantizacion, y que no se hace ranking entre cuantizaciones. El unico dato de evaluacion registrado es el resultado de abstencion del modelo padre: 2/6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamano de fichero, Q4_K_M (986 MB) y Q5_K_M (1,1 GB) caben en GPU consumer de 4-6 GB; Q8_0 (1,65 GB) y F16 (3,09 GB) requieren 4-8 GB segun overhead de contexto. La model card advierte que el tamano de fichero no equivale a memoria pico en tiempo de ejecucion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU consumer moderna (RTX 3060 6 GB o superior) es suficiente para las cuantizaciones bajas.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M y Q5_K_M en tarjetas de 4-6 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli -cnv) y Ollama (ollama create con Modelfile que apunte al fichero Q4_K_M verificado). La model card exige fijar una revision exacta y verificar el hash SHA-256 antes de usar.
- Latencia y throughput estimados: no disponibles. La model card no publica datos de velocidad.
- Nota de la model card: los comandos de despliegue son ilustrativos y no se ejecutaron durante la revision de la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | 1,5B | no disponible | Apache 2.0 | GGUF en HF | Fine-tune de Qwen2.5-1.5B-Instruct; research/proposal-only |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion proporcionada | Apache 2.0 | HF (safetensors, GGUF de terceros) | Modelo base generalista; sin contrato de salida JSON |
| SZL-Khipu-1.5B (modelo padre) | 1,5B | no disponible | Apache 2.0 | HF | Version pre-cuantizada; abstencion registrada 2/6 |

Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Uso solo como propuesta: el controlador conserva la autorizacion, la ejecucion y la firma de recibos de confianza. El modelo no ejecuta el plan ni emite recibos.
- El resultado de abstencion registrado del modelo padre es 2/6, lo que indica una fiabilidad baja en la tarea de abstenerse correctamente; la cuantizacion no resuelve ese bloqueo de publicacion.
- No se ha establecido ninguna evaluacion comparativa de calidad, velocidad o memoria tras la cuantizacion; los tamanos de fichero no equivalen a memoria pico.
- Riesgo de alucinacion en la generacion de handles o planes JSON: la pertenencia de cada handle debe validarse de forma independiente en el controlador.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitacion de idioma: solo ingles.
- Limitacion de contexto: no disponible; no se debe asumir una ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las etiquetas "research" y "proposal-only" y el bloqueo de promocion a produccion son restricciones operativas declaradas por el autor.
- La revision no descargo ni verifico de forma independiente los bytes GGUF; solo comprobo la presencia de ficheros contra el arbol revisado.
- La identidad externa del firmante de los recibos no esta establecida de forma independiente.
- Los comandos de despliegue de la model card son ilustrativos y no se ejecutaron en la revision.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Revision revisada: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/tree/7c39154b22ccb5e2151b4dd53e0d36965dfbc920
- publication.json: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/blob/7c39154b22ccb5e2151b4dd53e0d36965dfbc920/publication.json
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio de build: https://github.com/szl-holdings/szl-forge/tree/main/khipu-gguf
- Evidencia de la model card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-gguf/card/README.md
- Receta de servicio Ollama: https://github.com/szl-holdings/szl-serve
