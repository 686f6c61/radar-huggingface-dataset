# sahoosk/anlp-assignment3

## Resumen

`sahoosk/anlp-assignment3` es un repositorio de artefactos de investigacion academica publicado en Hugging Face, no un modelo generativo de proposito general. Contiene los pesos y resultados de dos experimentos independientes realizados en el marco de una asignatura de procesamiento de lenguaje natural (ANLP): un descifrador de mensajes cifrados (Parte A) y un clasificador de noticias falsas sobre el dataset UPFD GossipCop (Parte B).

En la Parte A se comparan cuatro arquitecturas de secuencias a pequena escala (transformer, mamba, deltanet e hibrida) entrenadas para descifrar mensajes, con tamanos de entre 6,8 y 8,2 millones de parametros. En la Parte B se evaluan ocho configuraciones de clasificacion de grafos combinando embeddings BERT, spaCy y caracteristicas de perfil con capas GCN, GraphSAGE, GAT y BiGCN sobre el grafo de propagacion de noticias. Los resultados se reportan como media y desviacion tipica sobre cinco semillas.

La relevancia es limitada fuera del contexto docente: no hay model card con descripcion funcional, no se declara licencia, no hay pipeline de inferencia estandar y el repositorio no esta pensado como modelo desplegable. Su interes es el de un banco de pruebas comparativo de arquitecturas (SSM frente a atencion, GNN frente a MLP) con metricas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, Mamba, DeltaNet e hibrida (Parte A); GCN, GraphSAGE, GAT y BiGCN con embeddings BERT/spaCy (Parte B) |
| Parametros totales | 6.858.752 (mamba), 7.527.116 (hibrida), 8.165.888 (transformer), 8.195.480 (deltanet) en Parte A; no disponible para Parte B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de PyTorch, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

La Parte A entrena cuatro decodificadores de secuencia desde cero sobre un corpus de mensajes cifrados, con 1.318 mensajes en el conjunto de test. Se comparan tres familias: atencion clasica (transformer), modelos de espacio de estados (mamba) y mecanismos de attention lineal con regla de actualizacion delta (deltanet), ademas de una variante hibrida que combina componentes. Los tamanos son deliberadamente pequenos (6,8-8,2 M de parametros) para permitir el entrenamiento en recursos limitados y aislar diferencias arquitectonicas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste por RLHF o DPO.

La Parte B aborda deteccion de noticias falsas como clasificacion de grafos sobre UPFD GossipCop. Cada configuracion combina un extractor de caracteristicas de nodo (embeddings BERT, spaCy o perfil de usuario) con un agregador de vecindad (GCN, GraphSAGE, GAT, BiGCN) o un MLP sobre la raiz. Cada ejecucion se repite con cinco semillas y se selecciona el checkpoint con mejor macro F1 de validacion. No se especifican hiperparametros, tasas de aprendizaje ni presupuesto de entrenamiento en la informacion disponible.

## Capacidades

- Descifrado de mensajes cifrados a nivel de caracter y palabra (Parte A), con salida de texto descifrado para los conjuntos de validacion y test.
- Clasificacion binaria de noticias como falsas o veridicas sobre grafos de propagacion (Parte B).
- Extraccion de caracteristicas de nodo mediante BERT, spaCy y atributos de perfil de usuario.
- Agregacion de informacion de vecindad con GCN, GraphSAGE, GAT y BiGCN.
- Reproducibilidad multi-semilla con historiales de entrenamiento, metricas por ejecucion y resumenes agregados.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- No se documentan capacidades multilingues.

## Casos de uso

- Comparacion academica de arquitecturas de secuencia: usar los cuatro checkpoints de la Parte A como referencia para medir el coste y la calidad de mamba, deltanet, transformer e hibrida en una tarea de transformacion secuencia a secuencia de vocabulario pequeno.
- Estudio de attention lineal: analizar las diferencias de F1 y distancia de Levenshtein entre deltanet y transformer para evaluar si la regla delta compensa la perdida de atencion completa en regimenes de pocos parametros.
- Reproduccion de resultados docentes: ejecutar `bash scripts/part1/test_assn.sh --model mamba` para regenerar las metricas publicadas y verificar el pipeline de evaluacion.
- Deteccion de desinformacion sobre grafos sociales: emplear la configuracion GAT + BERT (mejor macro F1, 0,9658) como linea base para experimentos de clasificacion de noticias en UPFD GossipCop.
- Analisis de ablacion de caracteristicas de nodo: comparar GraphSAGE con BERT (0,9274), spaCy (0,9237), contenido (0,9486) y perfil (0,9035) para cuantificar la contribucion de cada fuente de representacion.
- Docencia y formacion: utilizar el repositorio como material practico para ilustrar el flujo completo de entrenamiento, seleccion de checkpoint por validacion y reporte de media y desviacion tipica sobre semillas.
- Prototipado de clasificadores de grafos a pequena escala: reutilizar los scripts de la Parte B como plantilla para tareas de clasificacion de nodos con grafos de propagacion.

## Benchmarks y rendimiento

Parte A (conjunto de test, 1.318 mensajes):

| Modelo | Precision por caracter | Precision por palabra | F1 | Levenshtein medio | Parametros |
|---|---:|---:|---:|---:|---:|
| transformer | 0,0904 | 0,0313 | 0,3589 | 663,5 | 8.165.888 |
| mamba | 0,0923 | 0,0291 | 0,3914 | 644,1 | 6.858.752 |
| deltanet | 0,0915 | 0,0318 | 0,3528 | 665,3 | 8.195.480 |
| hibrida | 0,0913 | 0,0376 | 0,3764 | 650,0 | 7.527.116 |

Parte B (UPFD GossipCop, test, media ± desviacion tipica sobre 5 semillas):

| Configuracion | Precision | Macro F1 |
|---|---:|---:|
| root_mlp_bert | 0,7383 ± 0,0030 | 0,7369 ± 0,0042 |
| gcn_bert | 0,9479 ± 0,0027 | 0,9479 ± 0,0027 |
| graphsage_bert | 0,9274 ± 0,0027 | 0,9274 ± 0,0027 |
| gat_bert | 0,9658 ± 0,0021 | 0,9658 ± 0,0021 |
| bigcn_bert | 0,9327 ± 0,0033 | 0,9327 ± 0,0033 |
| graphsage_profile | 0,9035 ± 0,0049 | 0,9034 ± 0,0050 |
| graphsage_spacy | 0,9237 ± 0,0071 | 0,9237 ± 0,0072 |
| graphsage_content | 0,9486 ± 0,0071 | 0,9485 ± 0,0071 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la Parte A: inferior a 1 GB por modelo en FP32, dado el tamano de 6,8-8,2 M de parametros; inference trivial en cualquier GPU consumer.
- VRAM estimada para la Parte B: depende del encoder BERT subyacente (no especificado en la informacion disponible); con BERT-base en FP16 se situaria en torno a 1-2 GB para inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB (GTX 1650, RTX 3050, RTX 4090) es suficiente para la Parte A; para la Parte B conviene una GPU con 8 GB o mas (RTX 3060, RTX 4090, A10) si se reentrena.
- Cabe en GPU consumer: si, en todas las configuraciones descritas.
- Opciones de despliegue: los pesos son `best.pt` de PyTorch y se cargan con el codigo del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sahoosk/anlp-assignment3 (mamba) | 6.858.752 | no disponible | Descifrado | no disponible | Hugging Face, 0 descargas |
| sahoosk/anlp-assignment3 (gat_bert) | no disponible | no disponible | Deteccion de noticias falsas | no disponible | Hugging Face, 0 descargas |
| Modelos de descifrado de cifrados clasicos (por ejemplo, seq2seq con LSTM) | variable | variable | Descifrado | variable | no disponible |
| GNN de referencia para UPFD (GCN, GAT, BiGCN sobre BERT) | variable | no disponible | Deteccion de noticias falsas | habitualmente MIT o Apache-2.0 | repositorios publicos de investigacion |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no admite prompts arbitrarios ni conversacion; solo ejecuta las tareas para las que fue entrenado.
- Las precisiones por caracter de la Parte A son muy bajas (en torno al 9 %), lo que indica que el descifrado no es funcionalmente util en produccion.
- El repositorio no declara licencia; el uso comercial queda sin autorizacion explicita y requiere contactar con el autor.
- No hay model card funcional ni documentacion de sesgos, datos de entrenamiento o limitaciones conocidas.
- El rendimiento en la Parte B esta medido unicamente sobre UPFD GossipCop; la generalizacion a otros dominios o idiomas no esta evaluada.
- Los resultados de la Parte B se seleccionan por mejor F1 de validacion sobre cinco semillas, lo que puede introducir un sesgo optimista respecto a una unica ejecucion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se especifican los idiomas de los datos de entrenamiento ni la composicion del corpus de mensajes cifrados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las salidas de descifrado pueden ser incorrectas sin senal de confianza calibrada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sahoosk/anlp-assignment3
- Dataset UPFD (referencia de la Parte B): no disponible en la informacion proporcionada
- Paper de UPFD: no disponible en la informacion proporcionada
- Paper de Mamba: no disponible en la informacion proporcionada
- Paper de DeltaNet: no disponible en la informacion proporcionada
- Informe del proyecto (PDF y fuente LaTeX): incluido en la carpeta `report/` del repositorio
