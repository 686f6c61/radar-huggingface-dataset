# ulanvamos/kumru-2b-tr-autocomplete-gguf

## Resumen

TRFlow-Kumru-2B-WSP (GGUF) es una coleccion de cuantizaciones en formato GGUF del modelo turco `vngrs/Kumru-2B-Base`, orientada a la prediccion de siguiente palabra y autocompletado en turco dentro de la aplicacion de escritorio TRFlow (`tr-autocomplete`). Lo publica el usuario `ulanvamos` y combina dos ramas de ajuste: Weight-Space Programming (WSP) y LoRA sobre 116 000 muestras en turco, con variantes adicionales podadas y destiladas.

El modelo base es un transformer de 18 capas y 2,38B de parametros, y esta coleccion ofrece desde `Q8_0` (2,35 GB) hasta versiones 4-bit con matriz de importancia (imatrix) especifica para turco (`Q4_K_M`, `IQ4_XS`), ademas de una variante Mini de 15 capas y 2,03B de parametros. La relevancia practica esta en que permite ejecutar autocompletado turco de forma local con `llama.cpp`, con picos de VRAM desde unos 1 189 MiB.

La publicacion declara una mejora medible frente al modelo base en un conjunto de 100 prompts turcos no vistos: Top-1 del 50,0% frente al 44,0%, MRR de 0,597 frente a 0,524, con una ligera perdida en perplejidad de guarda (25,29 frente a 24,00). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `vngrs/Kumru-2B-Base`), 18 capas en la variante WSP; 15 capas en la variante Mini podada |
| Parametros totales | 2,38B (18L); 2,03B en la variante Mini-15L (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso con `llama-server` configura `-c 512`) |
| Tipos de cuantizacion | `Q8_0`, `Q5_K_M`, `Q4_K_M` (imatrix), `IQ4_XS` (imatrix) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `vngrs/Kumru-2B-Base`, un transformer de 18 capas y 2,38B de parametros. Sobre esa base se publican dos ramas: una de Weight-Space Programming (WSP), que modifica los pesos directamente en el espacio de pesos, y una rama LoRA entrenada con un conjunto de 116 000 muestras en turco. La coleccion GGUF incluye la variante WSP de 18 capas completa y una variante Mini-15L obtenida mediante poda a 15 capas y destilacion.

Las cuantizaciones de 4 bits se generan con imatrix calibrada para turco, lo que segun el autor mejora la retencion de calidad en comparacion con cuantizaciones genericas. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Prediccion de siguiente palabra y autocompletado en turco, tarea principal del modelo.
- Generacion de texto condicional a un prefijo o prompt (pipeline `text-generation`).
- Ramas diferenciadas de ajuste: WSP (pesos reprogramados) y LoRA (ajuste supervisado con 116 000 muestras turcas).
- Ejecucion local mediante `llama.cpp` y compatibilidad con el servidor `llama-server`.
- Integracion con la aplicacion de escritorio TRFlow para descarga y cambio de cuantizacion en un clic.
- Soporte bilingue tr/en declarado en metadatos, con entrenamiento principalmente orientado al turco.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Autocompletado en escritorio: integrado en TRFlow, el modelo sugiere la siguiente palabra o continuacion mientras el usuario escribe en turco, usando la variante `Q4_K_M-imatrix` de 1,36 GB por su equilibrio entre precision y VRAM.
- Sugerencias de texto en teclados o editores: la variante Mini-15L con `IQ4_XS` (1,05 GB, 1 189 MiB de VRAM) permite ejecutar el modelo en equipos de gama baja o portatiles sin GPU dedicada potente.
- Servicio local de completado via API: con `llama-server -m trflow-kumru-2b-wsp-Q4_K_M-imatrix.gguf -ngl 99 -c 512 --port 8080` se expone un endpoint HTTP para que otras aplicaciones de un mismo equipo consulten sugerencias.
- Prototipado de features de escritura asistida: el modelo permite evaluar ideas de producto (autocomplete, correccion de continuacion) en turco sin coste de nube y con datos que no salen del equipo.
- Investigacion sobre compresion y poda: la comparativa entre 18L/2,38B y Mini-15L/2,03B sirve para estudiar el intercambio entre tamano, latencia y calidad de autocompletado.
- Evaluacion de cuantizaciones con imatrix en idiomas morfologicamente ricos: la coleccion ofrece `Q8_0`, `Q5_K_M`, `Q4_K_M` e `IQ4_XS` para medir el impacto de cada precision en una tarea concreta de turco.

## Benchmarks y rendimiento

Datos declarados por el autor sobre 100 prompts turcos no vistos:

| Modelo | Capas / Parametros | Top-1 | Top-3 | Top-5 | MRR | Guard PPL |
|---|---|---|---|---|---|---|
| `Kumru-2B-Base` (baseline) | 18L / 2,38B | 44,0% | 62,0% | 67,0% | 0,524 | 24,00 |
| TRFlow-Kumru-2B WSP | 18L / 2,38B | 50,0% | 69,0% | 75,0% | 0,597 | 25,29 |
| TRFlow-Kumru-Mini-15L WSP (podado + destilado) | 15L / 2,03B | 47,0% | 64,0% | 73,0% | 0,570 | 26,32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada segun la model card: 1 501 MiB para `Q4_K_M-imatrix` y 1 189 MiB para `Mini-15L IQ4_XS`.
- Tamano en disco de los ficheros: 1,36 GB (`Q4_K_M`), 1,22 GB (`IQ4_XS`), 1,05 GB (`Mini-15L IQ4_XS`), 1,58 GB (`Q5_K_M`), 2,35 GB (`Q8_0`).
- Cabe en GPU de consumo: si, las variantes 4-bit caben en tarjetas de 4 GB o superiores; las de 8 bits requieren en torno a 2,5-3 GB. No se especifican modelos concretos de GPU en la informacion disponible.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `-ngl 99` para descargar todas las capas en GPU) y la aplicacion de escritorio TRFlow.
- Latencia y throughput estimados: no disponible.
- Al no tratarse de un MoE, la memoria de inferencia escala con los parametros totales del modelo (2,38B o 2,03B) mas la cache KV segun el contexto configurado (el ejemplo usa 512 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRFlow-Kumru-2B WSP (este) | 2,38B (18L) | No disponible | Top-1 50,0%, MRR 0,597 (100 prompts tr) | Apache-2.0 | GGUF en HF, 1 857 descargas |
| TRFlow-Kumru-Mini-15L WSP | 2,03B (15L) | No disponible | Top-1 47,0%, MRR 0,570 (100 prompts tr) | Apache-2.0 | GGUF en HF |
| `vngrs/Kumru-2B-Base` | 2,38B (18L) | No disponible | Top-1 44,0%, MRR 0,524 (100 prompts tr) | No disponible en la informacion recogida | Base de este modelo |
| TRFlow-Bilge-5B-WSP-GGUF | 5B (segun nombre) | No disponible | No disponible | No disponible en la informacion recogida | GGUF en HF, mismo ecosistema |

No se dispone de datos sobre otros modelos comparables fuera del ecosistema TRFlow; los modelos comparativos listados son los referenciados en la model card.

## Limitaciones y advertencias

- Modelo especializado en autocompletado y siguiente palabra en turco; su calidad fuera de esa tarea no esta documentada.
- El ajuste con 116 000 muestras turcas puede reducir el rendimiento en otras tareas o idiomas; aunque declara ingles, no hay evaluacion en ingles.
- Riesgo de alucinacion en generaciones libres: la model card solo reporta metricas de autocompletado, no de generacion abierta.
- La cuantizacion a 4 bits reduce la calidad frente a `Q8_0`; la model card no cuantifica la perdida por nivel mas alla de la variante Mini-15L.
- El contexto recomendado en el ejemplo (512 tokens) es pequeno para aplicaciones que requieran continuaciones largas; la longitud maxima soportada no se indica.
- La rama LoRA dispone solo de cuantizaciones `Q8_0` y `Q5_K_M`; no hay versiones 4-bit de esa rama en la coleccion.
- Licencia Apache-2.0 para este repositorio; conviene verificar la licencia del modelo base `vngrs/Kumru-2B-Base` antes de uso comercial, ya que no aparece en la informacion disponible.
- El recuento de parametros proviene de la model card y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulanvamos/kumru-2b-tr-autocomplete-gguf
- Modelo base: https://huggingface.co/vngrs/Kumru-2B-Base
- Aplicacion TRFlow (`tr-autocomplete`): https://github.com/ulanvamos/tr-autocomplete
- Modelo 5B del ecosistema TRFlow: https://huggingface.co/ulanvamos/TRFlow-Bilge-5B-WSP-GGUF
- Modelo de embeddings RAG del ecosistema TRFlow: https://huggingface.co/ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF
