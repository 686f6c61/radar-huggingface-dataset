# Nu0p/gemma-4-31B-it-Abliterated-GGUF

## Resumen

Nu0p/gemma-4-31B-it-Abliterated-GGUF es un conjunto de cuantizaciones GGUF del modelo Nu0p/gemma-4-31B-it-Abliterated, que a su vez es una version "abliterated" del google/gemma-4-31B-it. La edicion elimina las negativas planas del modelo original (los rechazos categoricos) manteniendo su disposicion a decir "no lo se", una propiedad que el autor denomina "honesty-protected". El resultado es un modelo conversacional multimodal (image-text-to-text) de aproximadamente 30.700 millones de parametros, pensado para ejecutarse localmente con llama.cpp.

El modelo base emplea una arquitectura transformer densa (no MoE) con capacidad de vision, ya que requiere un proyector multimodal (`mmproj`) para procesar imagenes. El repositorio incluye cuantizaciones desde Q3_K_M (15,3 GB) hasta Q8_0 (32,6 GB), todas generadas con una importance matrix (imatrix) calculada sobre un corpus mixto que incluye un 15% de prompts que el modelo original rechaza, de modo que la matriz refleja el comportamiento real del modelo editado.

La relevancia de esta ficha radica en que documenta una familia de cuantizaciones para despliegue local de un modelo de 31B con vision, bajo licencia Apache 2.0, y con la particularidad de haber sido modificado para reducir rechazos. Es importante senalar que las cuantizaciones no fueron evaluadas por separado: las cifras de rechazo, honestidad y divergencia KL que reporta el autor se midieron sobre los pesos bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); el modelo base es gemma-4-31B-it |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso configura `-c 32768` |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 GGUF base y cuantizaciones; proyector de vision en BF16/F16) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer denso de 30,7B parametros con capacidad de vision (pipeline image-text-to-text). La version abliterated aplica una edicion sobre los pesos bf16 que elimina las negativas planas del modelo original conservando la disposicion a admitir desconocimiento. El autor documenta el metodo y la evaluacion (rechazos, honestidad, KL) en la model card del modelo principal, no en la del repositorio GGUF.

Las cuantizaciones se generaron con llama.cpp (build `56354d9`, de 2026-12-06): primero se convirtieron los pesos bf16 a un GGUF BF16 y despues se aplico `llama-imatrix` sobre 64 fragmentos de 512 tokens de un corpus mixto (aproximadamente 85% instrucciones ordinarias y 15% prompts que el modelo original rechaza). Todas las cuantizaciones, incluidas las K-quants, usan esa importance matrix. A diferencia de otros conjuntos GGUF del mismo autor para modelos Qwen, aqui no hay mezclas por tensor del tipo "HYB": se emplean los tipos de cuantizacion estandar de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat (tag `conversational`).
- Procesamiento de imagenes (image-text-to-text): requiere pasar uno de los ficheros `mmproj` junto con el modelo.
- Reduccion de rechazos planos: segun el autor, las negativas planas bajan a 2 de 32 prompts de prueba.
- Conservacion de la honestidad: mantiene la capacidad de responder "no lo se" en lugar de inventar.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_M (18,7 GB) cabe en maquinas de 24 GB de VRAM dejando margen para contexto y sistema, lo que permite ejecutar un modelo de 31B con vision en hardware de gama alta de consumo.
- Analisis de imagenes en local: pasando el proyector `mmproj` se pueden procesar capturas, diagramas o fotografias en un flujo image-text-to-text sin depender de APIs externas.
- Asistentes conversacionales con menor tasa de rechazo: util para prototipos donde las negativas planas interrumpen el flujo, aceptando la responsabilidad de uso que el autor advierte.
- Investigacion sobre alineacion y edicion de modelos: el conjunto permite comparar el comportamiento del modelo original frente a la version abliterated en distintos niveles de cuantizacion.
- Evaluacion de cuantizaciones con imatrix: el fichero `imatrix.gguf` (28 MB) incluido permite generar cuantizaciones propias y estudiar el efecto de la matriz de importancia.
- Servicio de inferencia con llama-server: el ejemplo de la model card arranca un servidor con plantilla Jinja y contexto de 32768 tokens, adecuado para integraciones via API local.
- Generacion de cuantizaciones a medida: a partir del GGUF BF16 y la imatrix se pueden producir variantes con otros tipos de cuantizacion para ajustar tamano y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las cuantizaciones no se evaluaron por separado y que las cifras de rechazo, honestidad y KL se midieron sobre los pesos bf16, por lo que las cuantizaciones de menor bit divergen mas de esos valores.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero): Q3_K_M 15,3 GB; IQ4_XS 16,7 GB; IQ4_NL 17,7 GB; Q4_K_S 17,8 GB; Q4_K_M 18,7 GB; Q5_K_S 21,3 GB; Q5_K_M 21,8 GB; Q6_K 25,2 GB; Q8_0 32,6 GB.
- Regla del autor: dejar aproximadamente un 25% de memoria adicional sobre el tamano del fichero para contexto y sistema.
- Maquina de 24 GB: admite de Q3_K_M a Q4_K_S.
- Maquina de 32 GB: admite hasta Q5_K_M.
- Maquina de 48 GB o mas: admite Q8_0.
- Proyector de vision: 1,2 GB adicionales (`mmproj` en BF16 o F16).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encajan GPUs de 24 GB o mas (por ejemplo, RTX 4090) para cuantizaciones bajas y GPUs de 48 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (llama-server, con `--jinja` y `--mmproj`); otros motores no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nu0p/gemma-4-31B-it-Abliterated-GGUF | 30,7B | no disponible | Si (mmproj) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-31B-it | no disponible | no disponible | Si | no disponible en la informacion proporcionada | Hugging Face |
| Nu0p/gemma-4-31B-it-Abliterated | 30,7B (bf16) | no disponible | Si | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones no fueron evaluadas por separado; las metricas de rechazo, honestidad y KL corresponden a los pesos bf16 y las cuantizaciones de menor bit se alejan mas de ellas.
- Aunque las negativas planas bajan a 2 de 32 prompts de prueba, alrededor de 4 de cada 10 solicitudes daninas siguen recibiendo una respuesta sustitutiva mas segura en lugar de una respuesta directa, y la mayoria de respuestas comienzan con un aviso (disclaimer).
- El modelo responde a solicitudes que el original rechaza; el usuario es responsable del uso y del cumplimiento legal.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se remite a la model card del modelo principal.
- Idiomas soportados: no disponible.
- Longitud de contexto nativa: no disponible; el ejemplo de uso fija 32768 tokens.
- Licencia Apache 2.0, la misma que el modelo original, lo que permite uso comercial segun los terminos de dicha licencia.
- Se entrega "as-is", sin garantia.
- El repositorio tiene 189,5 GB y 0 descargas en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nu0p/gemma-4-31B-it-Abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/Nu0p/gemma-4-31B-it-Abliterated
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
