# TimothDevA/cruxtok

## Resumen

CruxTok (T1) es un tokenizador de texto basado en cuantización vectorial residual (residual VQ) desarrollado por TimothDevA, derivado del trabajo Next-Concept Modeling (NCM) de HazyResearch. No es un modelo generativo, sino un componente de compresión semántica: convierte una ventana de 48 tokens (tokenizador GPT-2) en una jerarquía de hasta 9 niveles de códigos, donde el primer nivel condensa la idea central de la frase en tan solo 4 códigos. La innovación respecto a NCM es sustituir el pooling de ventana fija por learned-query pooling, lo que mejora notablemente la reconstrucción desde el primer nivel.

El modelo resuelve un problema concreto de los tokenizadores residuales jerárquicos: que el primer nivel capture el "gist" o significado global en lugar de fragmentos locales. Con 73,2 millones de parámetros (incluyendo codebooks) y entrenado sobre resúmenes del dataset XSum, CruxTok alcanza una precisión de reconstrucción de texto del 23,5 % con solo 4 códigos (k=1), del 60,1 % con 20 códigos (k=3) y del 98,8 % con los 9 niveles completos, superando a las baselines NCM de presupuesto equivalente.

Es relevante ahora porque la compresión semántica de texto en códigos discretos es una pieza clave en arquitecturas de modelado de conceptos, recuperación y generación eficiente. El repositorio incluye tanto los pesos de CruxTok como las baselines NCM para reproducir la comparación, todo bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de cuantizacion vectorial residual (residual VQ) con learned-query pooling, derivado de Next-Concept Modeling |
| Parametros totales | 73,2 M (incluyendo codebooks) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 48 tokens (tokenizador GPT-2) |
| Tipos de cuantizacion | Pesos en bf16 (t1_seed42, t1_seed2); baselines en fp16/bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | tokenizer.pt (PyTorch), config.yaml, eval.jsonl |

## Arquitectura y entrenamiento

CruxTok es un tokenizador residual VQ con una jerarquia de 9 niveles. Cada nivel añade códigos que refinan la reconstruccion del nivel anterior: el nivel 1 produce 4 códigos que representan el contenido global de la ventana de 48 tokens, y los niveles sucesivos añaden detalle hasta reconstruir el texto con alta fidelidad. La innovacion central es el learned-query pooling, que reemplaza el pooling de ventana fija de NCM: en lugar de agregar la informacion de forma uniforme, aprende consultas que seleccionan la informacion mas relevante para el primer nivel, lo que explica la mejora en la reconstruccion a k=1.

El entrenamiento se realizo sobre resumenes de entrenamiento de XSum durante 30.000 actualizaciones con batch de 256, aproximadamente 16 veces por debajo del presupuesto de entrenamiento del tokenizador NCM original. Se publican dos semillas (42 y 2) tanto para CruxTok como para tres baselines NCM: una de presupuesto equivalente (60,6 M) y una con bloques igualados (73,1 M, 5 bloques de encoder y 3 de decoder). Los recuentos de parametros incluyen los codebooks.

## Capacidades

- Compresion semantica de texto: convierte una ventana de 48 tokens GPT-2 en una jerarquia de codigos discretos.
- Reconstruccion jerarquica: decodificacion desde el primer nivel (4 codigos) hasta los 9 niveles completos.
- Reconstruccion parcial controlada: la API `decode(codes, upto_level=k)` permite elegir cuantos niveles usar.
- Evaluacion integrada: el repositorio incluye utilidades para cargar runs y evaluar reconstruccion semantica (`cruxtok.eval.semantic`).
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un tokenizador.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Compresion de documentos para recuperacion: indexar resumenes o frases de noticias como 4 codigos del primer nivel y usar la similitud de codigos como senal de recuperacion aproximada, reservando los niveles superiores para reranking fino.
- Modelado de conceptos en pipelines de NLP: usar los codigos del nivel 1 como representacion discreta del "gist" de una frase para tareas de clasificacion o agrupamiento sobre corpus en ingles.
- Investigacion en tokenizadores residuales: reproducir la comparacion CruxTok vs NCM con las seis carpetas publicadas y sus evaluaciones held-out (`eval.jsonl`).
- Evaluacion de compresion semantica: medir la fidelidad de reconstruccion a distintos niveles (k=1, k=3, completo) sobre resumenes de XSum como benchmark de referencia.
- Preprocesamiento para modelos de conceptos: alimentar arquitecturas que operan sobre tokens discretos jerarquicos con una representacion compacta de frases.
- Analisis de similitud semantica: aunque el autor advierte que CruxTok no agrupa frases similares en codigos similares (Spearman 0,02-0,03 en STS-B a k=3), los niveles completos preservan el texto con un 98,8 % de precision y pueden usarse para tareas de reconstruccion fiel.
- Docencia y experimentacion: el bajo presupuesto de entrenamiento (30.000 actualizaciones) y el codigo MIT facilitan reproducir el pipeline en una sola GPU.

## Benchmarks y rendimiento

Precision de reconstruccion de texto en XSum (held-out), por modelo y nivel:

| Modelo | Parametros | Semilla | Precision k=1 | Precision k=3 | Precision completa |
|---|---|---|---|---|---|
| CruxTok (T1) | 73,2 M | 42 | 23,5 | 60,1 | 98,8 |
| CruxTok (T1) | 73,2 M | 2 | 24,4 | 60,7 | 98,8 |
| NCM, mismo presupuesto (T0-cap) | 60,6 M | 42 | 23,5 | 47,1 | 95,8 |
| NCM, mismo presupuesto (T0-cap) | 60,6 M | 2 | 23,0 | 46,5 | 95,7 |
| NCM con 5 encoders y 3 decoders | 73,1 M | 42 | 19,3 | 45,6 | 97,8 |
| NCM con 5 encoders y 3 decoders | 73,1 M | 2 | 19,6 | 45,6 | 97,9 |

Resultados en el nivel 1 (1.000 resumenes de test de XSum):

| Modelo | Similitud coseno del embedding con el original | Tasa de victoria del juez LLM (CruxTok) |
|---|---|---|
| T0-cap | 0,359 | 0,700 [0,678; 0,722] |
| T0-cap igualado (semillas 42 / 2) | 0,342 / 0,344 | 0,740 / 0,772 frente a semilla 42; 0,742 / 0,766 frente a semilla 2 |
| CruxTok (semillas 42 / 2) | 0,449 / 0,455 | No aplica (es el modelo evaluado) |

El juez utilizado es GLM-5.3, validado en STS-B con Spearman 0,90, y compara reconstrucciones de nivel 1 en ambos ordenes. En similitud de codigos en STS-B a k=3, la baseline igualada alcanza Spearman 0,28 frente a 0,02-0,03 de CruxTok.

## Requisitos de hardware

- VRAM estimada: muy baja; con 73,2 M de parametros en bf16 el modelo ocupa aproximadamente 150 MB, y en fp32 unos 300 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien funciona en CPU, como muestra el ejemplo de carga con `"cpu"`.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: el paquete propio `cruxtok` (instalacion con `pip install -e .`), carga de pesos con `CruxTok.from_pretrained` y descarga de baselines con `huggingface_hub.snapshot_download`. No se documenta integracion con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Niveles / contexto | Precision k=1 | Precision k=3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CruxTok (T1) | 73,2 M | 9 niveles, ventana de 48 tokens | 23,5-24,4 | 60,1-60,7 | MIT | Hugging Face y GitHub |
| NCM T0-cap (mismo presupuesto) | 60,6 M | 9 niveles, ventana de 48 tokens | 23,0-23,5 | 46,5-47,1 | MIT | Incluido en el mismo repo |
| NCM igualado (5 encoders, 3 decoders) | 73,1 M | 9 niveles, ventana de 48 tokens | 19,3-19,6 | 45,6 | MIT | Incluido en el mismo repo |

No se dispone de comparacion con otros tokenizadores residuales fuera de la familia NCM en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado exclusivamente sobre XSum en ingles.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Ventana fija de 48 tokens GPT-2: textos mas largos deben segmentarse en ventanas.
- Los codigos del primer nivel no preservan la similitud semantica entre frases (Spearman 0,02-0,03 en STS-B a k=3), por lo que no son adecuados como embedding semantico directo.
- Entrenado con un presupuesto reducido (30.000 actualizaciones, ~16 veces menos que NCM), lo que puede limitar la generalizacion fuera del dominio de XSum.
- Riesgo de reconstruccion imperfecta: la precision completa es del 98,8 %, no del 100 %; a k=1 se pierde mas del 75 % del contenido textual.
- El repositorio ocupa 2,0 GB e incluye baselines y registros de evaluacion, no solo los pesos de CruxTok.
- Licencia MIT: permite uso comercial, pero conviene citar el trabajo original de NCM (Kumbong et al.) del que deriva.
- Sin descargas ni likes en el momento de la consulta: proyecto de investigacion reciente, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimothDevA/cruxtok
- Repositorio de codigo: https://github.com/Zilch123/CruxTok
- Next-Concept Modeling (HazyResearch): https://github.com/HazyResearch/ncm
- Paper de NCM (Kumbong et al.): arXiv:2610.14162
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper de CruxTok: enlace arXiv pendiente de publicacion segun la model card (no disponible)
