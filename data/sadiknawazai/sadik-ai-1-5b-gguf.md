# SadikNawazAI/sadik-ai-1.5b-gguf

## Resumen

SadikAI 1.5B es un empaquetado en formato GGUF del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado originalmente por Alibaba Cloud (equipo Qwen) y redistribuido por Sadik Nawaz (SadikNawazAI) bajo licencia Apache-2.0. No se trata de un modelo entrenado por Sadik Nawaz: los pesos son una cuantizacion Q4_K_M sin modificaciones del checkpoint original de Qwen, y el autor lo declara explicitamente en la model card. El repositorio incluye el GGUF, un Modelfile para Ollama, la licencia y un fichero de sumas de verificacion.

El modelo resuelve el problema de desplegar un asistente de codigo de 1.500 millones de parametros en hardware modesto: el fichero Q4_K_M ocupa 940 MiB y se carga en aproximadamente 1,2 GB de RAM en CPU, lo que permite ejecutarlo en equipos sin GPU dedicada. La arquitectura es un transformer denso decoder-only de la familia Qwen2, con una longitud de contexto nativa de 32.768 tokens.

Su relevancia actual es la de servir como sustituto de gama baja en la linea de producto SadikAI (sucediendo a SadikAI Medium, un modelo propio de 7,9 millones de parametros) y como opcion practica para entornos locales con llama.cpp, Ollama o LM Studio. La atribucion es transparente: el autor no reclama autoria sobre los pesos y recomienda revisar el codigo generado antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, decoder-only) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 4.096 tokens usados en la prueba de velocidad |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repositorio) |
| Idiomas soportados | ingles y codigo (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-Coder-1.5B-Instruct original: un transformer denso decoder-only de la familia Qwen2, con atencion multi-cabeza estandar y sin mecanismos de mezcla de expertos. El repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base de Qwen, que no se incluye en la informacion proporcionada.

La unica transformacion aplicada por SadikNawazAI es la cuantizacion a Q4_K_M con llama.cpp. No hay fine-tuning, destilacion, poda ni modificacion de pesos, tal como declara el autor. El repositorio incluye un Modelfile con la plantilla de chat de Qwen para su importacion en Ollama y un fichero de checksums con el SHA-256 del GGUF. La innovacion tecnica destacable es, por tanto, la del modelo base (no descrita en esta informacion) y la del propio pipeline de cuantizacion, que reduce el checkpoint a 940 MiB manteniendo la plantilla de chat.

## Capacidades

- Generacion de texto y codigo en ingles, con soporte de la plantilla de chat instruct de Qwen.
- Razonamiento basico y respuesta a instrucciones conversacionales multi-turno.
- Generacion de funciones y fragmentos de codigo en lenguajes habituales (el ejemplo de la model card usa Python).
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y koboldcpp.
- Compatibilidad con la API de endpoints de Hugging Face y con el tag `endpoints_compatible`.
- Capacidades multilingues limitadas: la model card solo declara ingles y codigo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores sin GPU: el GGUF Q4_K_M se carga en unos 1,2 GB de RAM y responde a peticiones de generacion de funciones y explicaciones, por lo que puede ejecutarse en un portatil con CPU moderna usando Ollama o llama.cpp.
- Autocompletado y generacion de snippets en el editor: la plantilla de chat de Qwen y el formato GGUF permiten integrarlo en LM Studio o en un servidor llama.cpp local para sugerencias de codigo en tiempo real.
- Chat de soporte tecnico de bajo coste: con 32.768 tokens de contexto nativo puede mantener conversaciones multi-turno con historial de codigo y errores, aunque la prueba de velocidad se realizo con 4.096 tokens.
- Prototipado rapido de pipelines de IA: al ser compatible con la API de endpoints de Hugging Face, sirve para validar integraciones antes de migrar a un modelo mayor.
- Educacion y aprendizaje de programacion: el modelo puede explicar fragmentos de codigo y proponer ejemplos, con la advertencia de que el codigo generado debe revisarse.
- Despliegue en entornos con recursos restringidos: el tamano de 940 MiB y la licencia Apache-2.0 permiten redistribuirlo dentro de productos o imagenes de contenedor sin coste de licencia.
- Pruebas de humo de infraestructura de inferencia: util para verificar que un servidor llama.cpp, Ollama o un runtime compatible con GGUF funciona correctamente antes de cargar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una medicion de velocidad en una unica prueba de CPU:

| Metrica | Valor |
|---|---|
| Hardware | Intel Core i5-6500T (4 nucleos), 16 GB RAM, sin GPU |
| Runtime | Ollama 0.40.16, solo CPU, Q4_K_M |
| Contexto usado | 4.096 tokens |
| Velocidad | 6,9 tokens/s en una respuesta de codigo de 120 tokens |
| Carga en frio | 4,6 s |
| RAM cargada | aproximadamente 1,2 GB |

El autor advierte que es una medicion puntual y no una garantia; se esperan velocidades mayores en Apple Silicon, CPU x86 modernas o cualquier GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU consume aproximadamente 1,2 GB de RAM con Q4_K_M.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM puede alojar el modelo cuantizado.
- Cabe en GPU consumer: si, en tarjetas con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050 o superiores), aunque no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/SadikNawazAI/sadik-ai-1.5b-gguf:Q4_K_M`), LM Studio, Jan y koboldcpp.
- Latencia y throughput: 6,9 tokens/s y 4,6 s de carga en frio en la prueba de CPU citada; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SadikAI 1.5B (este) | 1,5B | 32.768 tokens | Q4_K_M (GGUF) | Apache-2.0 | Hugging Face, Ollama, LM Studio |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens | safetensors y otras | Apache-2.0 | Hugging Face |
| SadikAI Medium | 7,9M | no disponible | no disponible | no disponible | sadik.totalh.net |

La comparativa con otros modelos de la misma categoria (por ejemplo, alternativas de 1 a 2 mil millones de parametros orientadas a codigo) no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-Coder-1.5B-Instruct es la referencia directa, ya que este repositorio es una copia cuantizada del mismo.

## Limitaciones y advertencias

- Los pesos no han sido entrenados por Sadik Nawaz; el termino "sucesor" describe la linea de producto, no el origen de los pesos.
- El chat alojado en sadik.totalh.net funciona en un host CPU gratuito, por lo que las respuestas pueden ser lentas y la primera peticion tras un arranque en frio puede tardar alrededor de un minuto.
- El codigo generado puede ser incorrecto, inseguro o estar desactualizado; debe revisarse antes de usarlo en produccion.
- No incluye capa de moderacion ni filtro de contenido adicional: es el modelo instruct base.
- Soporte idiomatico limitado a ingles y codigo; el castellano no esta declarado.
- Riesgo de alucinacion inherente a un modelo de 1,5B, especialmente en razonamiento complejo y matematicas.
- La licencia Apache-2.0 permite uso comercial y redistribucion, pero exige mantener la atribucion a Alibaba Cloud y el aviso de licencia; si se modifican los pesos, debe indicarse en la model card propia.
- Qwen y Qwen2.5-Coder son marcas de sus propietarios; este repositorio no esta afiliado ni respaldado por Alibaba Cloud.
- Solo se distribuye la cuantizacion Q4_K_M; no hay otras variantes en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Descarga directa del GGUF: https://huggingface.co/SadikNawazAI/sadik-ai-1.5b-gguf/resolve/main/sadik-ai-1.5b-Q4_K_M.gguf
- Sitio web: https://sadik.totalh.net
- Pagina de descarga: https://sadik.totalh.net/pages/sadik-ai-1-5b.html
- SadikAI Medium (primera generacion): https://sadik.totalh.net/pages/ai.html
