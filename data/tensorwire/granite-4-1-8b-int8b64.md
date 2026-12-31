# tensorwire/granite-4.1-8b-int8b64

## Resumen

`tensorwire/granite-4.1-8b-int8b64` es una cuantizacion a 8 bits del modelo base `ibm-granite/granite-4.1-8b` de IBM, realizada por Tensorwire con un formato propio denominado int8b64. No es un checkpoint estandar de transformers ni un GGUF: requiere el motor Tensorwire (version posterior a la 1.0.3) para cargarse como modelo. El repo ocupa 9,82 GB y organiza los pesos en 40 ficheros safetensors, uno por capa, mas un `skeleton.safetensors` con embeddings y cabeza de salida.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion experimental con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (31 de diciembre de 2026). Su interes tecnico reside en el esquema de cuantizacion int8b64 (bloques de 64 pesos con escala FP16) y en las transformaciones aplicadas a los pesos antes de cuantizar, que obligan a un manejo cuidadoso de los multiplicadores del `config.json`.

El modelo subyacente es un transformer denso de 8B parametros (40 capas segun la disposicion de ficheros del repo) orientado a generacion de texto y conversacion, distribuido bajo licencia Apache-2.0. No se dispone de datos sobre longitud de contexto, idiomas soportados ni benchmarks especificos de esta variante cuantizada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-4.1-8b`; 40 capas segun la organizacion de ficheros del repo) |
| Parametros totales | ~8B (denominacion del modelo base; el recuento no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64 (281 tensores, 8,64 GB): enteros con signo de 8 bits en bloques de 64 pesos con una escala FP16 por bloque; F16 (82 tensores, 0,82 GB) para embeddings y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario de Tensorwire (`L00000.safetensors` a `L00039.safetensors`, `skeleton.safetensors`, `chain-freeze.json`, `model.safetensors.index.json`, `MANIFEST.md5`) |

Datos adicionales del repo:

| Campo | Valor |
|---|---|
| Tamano total del repo | 9,82 GB |
| Libreria | tensorwire |
| Pipeline | text-generation |
| Motor requerido | Tensorwire > 1.0.3 |
| Revision del modelo base | `1504002f650e656a0a3789d99574df12e3e94ed0` |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-31 |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `ibm-granite/granite-4.1-8b` de IBM, un transformer denso de la familia Granite 4. La model card del artefacto cuantizado no describe el entrenamiento del modelo original: no se informa del numero de tokens, de la composicion del dataset ni de si hubo fases de RLHF o DPO. Toda esa informacion debe consultarse en la model card de IBM.

La innovacion de esta publicacion es exclusivamente el proceso de cuantizacion. Antes de convertir a int8b64, Tensorwire multiplica ciertos pesos por tres constantes presentes en el `config.json` original: el embedding por `embedding_multiplier` (12), cada matriz `o_proj` y `down_proj` por `residual_multiplier` (0,22) y la cabeza de salida por `1 / logits_scaling` (1/16). Ademas, separa el embedding y la cabeza de salida, que en el original comparten una unica matriz ponderada: aqui el embedding queda en FP16 y la cabeza de salida se cuantiza. Los tensores FP16 son recortados desde BF16, con perdida de bits en valores muy pequenos. En el formato int8b64, cada fila de una matriz de pesos se divide en bloques de 64 pesos; cada peso es un entero con signo de 8 bits multiplicado por la escala FP16 de su bloque, y los enteros de una fila se almacenan antes que sus escalas.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado: text-generation, con `chat_template.jinja` incluido).
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base, no verificadas para esta variante cuantizada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repo figura como no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

Nota: la cuantizacion a 8 bits altera ligeramente los pesos respecto al original, por lo que las respuestas pueden diferir de las del modelo de IBM.

## Casos de uso

- Inferencia on-premise con el motor Tensorwire: el checkpoint estа disenado para cargarse exclusivamente en ese motor, por lo que su escenario natural es un despliegue interno que ya use Tensorwire para reducir la huella de memoria de un modelo de 8B de 16 bits a aproximadamente 9,5 GB de pesos.
- Evaluacion de esquemas de cuantizacion: el formato int8b64 (bloques de 64 pesos con escala FP16) permite comparar, frente al modelo original de IBM, la degradacion de calidad de una cuantizacion de 8 bits por bloques con escalas por grupo.
- Verificacion de integridad de artefactos: el repo incluye `MANIFEST.md5` y `chain-freeze.json` con el formato, origen y forma de cada tensor, lo que facilita auditorias de procedencia y comprobacion con `md5sum -c MANIFEST.md5` en pipelines de MLOps.
- Estudio de separacion de embeddings y cabeza de salida: al dividir la matriz compartida del original en un embedding FP16 y una cabeza cuantizada, sirve como caso practico para analizar el impacto de cuantizar solo la cabeza de salida.
- Prototipado de asistentes conversacionales: el `chat_template.jinja` se conserva sin cambios, por lo que puede emplearse en pruebas de generacion conversacional siempre que el motor Tensorwire este disponible.
- Investigacion sobre reescalado de pesos: las transformaciones con `embedding_multiplier`, `residual_multiplier` y `logits_scaling` aplicadas antes de cuantizar son un ejemplo reproducible de precondicionamiento de pesos para cuantizacion por bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card advierte de que las puntuaciones de benchmark de la tarjeta original de IBM corresponden a los pesos originales en el software del fabricante, no a esta forma cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 9,82 GB en disco (8,64 GB int8b64 + 0,82 GB F16); a ello hay que sumar la cache KV y las activaciones, cuyo tamano depende de la longitud de contexto (no disponible). Como referencia orientativa, se necesitarian del orden de 12-16 GB de VRAM para contexto moderado, cifra no confirmada por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, encajan GPUs con 16 GB o mas (RTX 4080/4090, A10, L4, A100, H100); en GPUs de 8-12 GB el margen es insuficiente o muy justo.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 y RTX 4080 (16-24 GB), siempre que la cache KV no exceda el presupuesto de memoria; no confirmado.
- Opciones de despliegue: exclusivamente el motor Tensorwire en version posterior a la 1.0.3. No es compatible con transformers ni con vLLM, y no es un fichero GGUF, por lo que tampoco puede cargarse en llama.cpp ni en Ollama. Para esos programas debe usarse el repositorio original de IBM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Software de carga |
|---|---|---|---|---|---|
| `tensorwire/granite-4.1-8b-int8b64` | ~8B | No disponible | safetensors, layout Tensorwire (int8b64 + F16) | Apache-2.0 | Tensorwire > 1.0.3 |
| `ibm-granite/granite-4.1-8b` (original) | ~8B | No disponible | safetensors estandar (BF16) | Apache-2.0 | transformers, vLLM |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | ~8B | No disponible | GGUF / safetensors | Apache-2.0 (heredada) | llama.cpp, Ollama, vLLM |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La ventaja del original es la compatibilidad universal; la de las cuantizaciones GGUF, el ecosistema llama.cpp/Ollama; la de esta variante, el ahorro de memoria dentro del motor Tensorwire.

## Limitaciones y advertencias

- Dependencia total de un motor propietario: el layout no carga en transformers ni en vLLM, y Tensorwire 1.0.3 y anteriores no lo soportan. Esto limita gravemente su portabilidad.
- Riesgo de doble aplicacion de multiplicadores: el `config.json` (fichero del fabricante, sin modificar) sigue nombrando `embedding_multiplier`, `residual_multiplier` y `logits_scaling`, pero los pesos ya los incorporan. Un programa que los aplique de nuevo produciria salidas incorrectas. Si debe seguir aplicandose `attention_multiplier`.
- Perdida de precision: los pesos de 8 bits son proximos a los originales pero no identicos; las respuestas pueden diferir. Los tensores FP16 derivados de BF16 pierden bits en valores muy pequenos.
- Sesgos y alucinaciones: no documentados para esta variante; la model card remite a las limitaciones y riesgos del modelo original de IBM, que deben consultarse.
- Idiomas: no se especifica el soporte multilingue del modelo base en esta informacion.
- Licencia: Apache-2.0 heredada, sin restricciones adicionales conocidas para uso comercial; no obstante, Tensorwire modifico los pesos y IBM no ha revisado esta version.
- Madurez del artefacto: publicacion con 0 descargas y 0 likes, subida y actualizada el mismo dia, sin evidencia de uso en produccion.
- Las puntuaciones de benchmark del modelo base no son aplicables a esta cuantizacion.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/granite-4.1-8b-int8b64
- Modelo base (IBM): https://huggingface.co/ibm-granite/granite-4.1-8b
- Revision del modelo base: `1504002f650e656a0a3789d99574df12e3e94ed0`
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
