# yuliya-yuryeva/minilm-crossencoder-scifact

## Resumen

MiniLM cross-encoder fine-tuned on SciFact es un modelo de reordenamiento (reranking) de pasajes orientado a la verificacion de afirmaciones cientificas. Lo desarrolla la usuaria de Hugging Face yuliya-yuryeva y parte de `cross-encoder/ms-marco-MiniLM-L-6-v2`, un cross-encoder entrenado originalmente para consultas de busqueda web. El ajuste lo especializa en el par (afirmacion cientifica, resumen de articulo) del conjunto SciFact, de modo que asigna una puntuacion de relevancia a cada candidato recuperado en una primera fase.

El modelo resuelve un problema concreto dentro de pipelines RAG y de fact-checking cientifico: la primera etapa de recuperacion (BM25 o un bi-encoder) devuelve decenas de candidatos con ruido, y un cross-encoder que ve la pareja completa puede reordenarlos con mayor precision. Con 22,7 millones de parametros y un repositorio de 0,1 GB, es un modelo muy ligero que cabe en cualquier GPU consumer e incluso puede ejecutarse en navegador mediante las versiones ONNX FP32 e INT8 publicadas por la autora.

Su relevancia actual es la de un componente de bajo coste para mejorar la precision de sistemas de recuperacion en dominios cientificos biomedicos en ingles. La ganancia medida es modesta pero estadisticamente solida: nDCG@10 pasa de 0,686 a 0,712 en el conjunto de test de SciFact (300 afirmaciones, top 50 candidatos reordenados), con un intervalo de confianza bootstrap del 95 % de [+0,015, +0,039].

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MiniLM-L6) con pooler y clasificador de regresion, cross-encoder |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length=256` en el ejemplo de uso) |
| Tipos de cuantizacion | FP32 y INT8 (versiones ONNX publicadas en el Space asociado) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); modelo base Apache-2.0 |
| Formato de pesos | safetensors; ONNX FP32 e INT8 |

## Arquitectura y entrenamiento

La arquitectura es un cross-encoder basado en MiniLM-L6: un encoder transformer de 6 capas que procesa conjuntamente la afirmacion y el pasaje candidato y produce una puntuacion escalar de relevancia mediante un pooler y una cabeza de clasificacion. El modelo base `cross-encoder/ms-marco-MiniLM-L-6-v2` fue entrenado para consultas de busqueda web; el ajuste lo adapta al dominio cientifico.

El entrenamiento congela el modelo base salvo las 2 o 4 capas superiores del encoder, el pooler y el clasificador. Cada afirmacion de entrenamiento se empareja con todos los resumenes relevantes y con negativos duros: resumenes situados en lo alto del ranking de un retriever BM25 + MiniLM que no son relevantes. La autora comparo una perdida pointwise BCE con 1 a 16 negativos frente a una perdida listwise con 8 o 16 negativos, con 2 o 4 capas descongeladas y con o sin descarte de los 3 negativos mejor situados (posibles positivos sin etiquetar). Cada configuracion se ejecuto con 3 semillas y la variante final se eligio sobre el conjunto de desarrollo. El split train/dev/test es fijo: las consultas de dev se recortan del split oficial de train y las de test nunca se usan para entrenar ni para seleccionar la epoca. El entrenamiento se ejecuto en una GPU T4 de Google Colab.

## Capacidades

- Puntuacion de relevancia de pares (afirmacion, pasaje) para reordenamiento de candidatos recuperados.
- Reordenamiento en pipelines de recuperacion de dos etapas (retriever + reranker).
- Verificacion de afirmaciones cientificas en ingles biomedico: distingue resumenes que apoyan o refutan una afirmacion de los que no son relevantes.
- Ejecucion en navegador mediante las versiones ONNX FP32 e INT8 del Space asociado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking).
- No tiene capacidades multimodales (sin vision ni audio).
- Multilingue: no, solo ingles.

## Casos de uso

- Verificacion de afirmaciones cientificas: dado un claim y un conjunto de resumenes candidatos recuperados por BM25, el modelo reordena y permite seleccionar los pasajes de evidencia mas probables para apoyar o refutar la afirmacion. Es su tarea de entrenamiento directa.
- Reordenamiento en pipelines RAG cientificos: como segunda etapa tras un retriever bi-encoder, mejora la precision de los pasajes que se pasan al generador, reduciendo contexto irrelevante y coste de tokens.
- Busqueda de literatura biomedica: reordenar resultados de busquedas sobre PubMed o S2ORC en ingles para priorizar los articulos que responden a una pregunta clinica concreta.
- Fact-checking editorial: filtrado de evidencia para revisiones de afirmaciones sobre salud y nutricion, con una puntuacion de relevancia trazable por pasaje.
- Evaluacion de sistemas de recuperacion: uso como reranker de referencia ligero en experimentos de IR sobre SciFact y otros conjuntos de BeIR en ingles.
- Despliegue en navegador o en el borde: con las versiones ONNX INT8, integrar el reordenamiento en una aplicacion web o en un cliente sin backend GPU, gracias a sus 22,7 millones de parametros.
- Prototipado rapido en entornos con recursos limitados: entrenamiento y ajuste viables en una GPU T4, lo que permite reproducir el pipeline con otros dominios.

## Benchmarks y rendimiento

| Metrica | Base (ms-marco-MiniLM-L-6-v2) | Modelo ajustado |
|---|---|---|
| nDCG@10 en SciFact test (300 claims, top 50 reordenados) | 0,686 | 0,712 |

La ganancia es de +0,027, con intervalo de confianza bootstrap del 95 % de [+0,015, +0,039]. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar; las tablas completas de configuraciones y la comparacion INT8 frente a FP32 estan en `results.md` y `sweep.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 millones de parametros, unos 91 MB de pesos); en INT8, alrededor de 23 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento de referencia se hizo en una T4 de Google Colab.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060 o superiores; tambien puede ejecutarse en CPU con latencia aceptable para reordenar decenas de candidatos.
- Opciones de despliegue: sentence-transformers (CrossEncoder), ONNX Runtime (FP32 e INT8), y el Space de demostracion en navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 SciFact | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuliya-yuryeva/minilm-crossencoder-scifact | 22,7 M | 256 tokens | 0,712 | CC BY-SA 4.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 (base) | 22,7 M | 512 tokens | 0,686 | Apache-2.0 | Hugging Face |
| Otros cross-encoders de reranking para SciFact | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- SciFact es pequeno (unos cientos de afirmaciones de test), por lo que las diferencias entre configuraciones de entrenamiento caen dentro del ruido.
- Solo ha aprendido resumenes biomedicos en ingles. La autora documenta que, ante una afirmacion sobre dropout en redes neuronales, el modelo se limita en gran medida a emparejar palabras clave.
- La calidad del reordenamiento esta limitada por lo que encuentre el retriever de primera etapa: si el pasaje relevante no esta entre los candidatos, el reranker no puede recuperarlo.
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero si puede asignar puntuaciones altas a pasajes que comparten vocabulario sin ser evidencia valida, especialmente fuera del dominio biomedico.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a dar atribucion; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No soporta otros idiomas, tool calling, agentes ni multimodalidad; no es un modelo generativo.
- Para produccion, fijar la version del modelo y validar el umbral de puntuacion en el dominio concreto, dado el tamano reducido del conjunto de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuliya-yuryeva/minilm-crossencoder-scifact
- Demo y versiones ONNX: https://huggingface.co/spaces/yuliya-yuryeva/neural-ranking
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Paper de SciFact (Wadden et al., EMNLP 2020): https://aclanthology.org/2020.emnlp-main.609/
- Paper de BEIR (Thakur et al., NeurIPS 2021): https://arxiv.org/abs/2104.08663
