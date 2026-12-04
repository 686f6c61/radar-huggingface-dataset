# SonamTshering/lakeshore-ticket-sorter

## Resumen

Lakeshore ticket sorter es un modelo de clasificación de texto en inglés desarrollado por SonamTshering como demostración para el laboratorio AIGC 5005 (Lab 09). Se trata de un ajuste fino de `distilbert-base-uncased`, la versión destilada de BERT con 66.956.548 parámetros, que asigna mensajes cortos de un sistema de bicicletas compartidas a una de cuatro colas de soporte: `billing`, `bike_fault`, `station` o `account`.

El modelo resuelve un problema acotado de enrutamiento de tickets: dado un mensaje breve de un usuario, sugiere la cola de atención más probable para que un operador humano la confirme. No está pensado para enrutamiento autónomo, sino como asistente de triaje dentro de un flujo con revisión humana. Su relevancia es fundamentalmente didáctica: ilustra el ciclo completo de ajuste fino de un transformer pequeño sobre un conjunto de datos sintético y la comparación rigurosa frente a una línea base clásica (TF-IDF + regresión logística).

El modelo se entrenó sobre solo 300 filas estratificadas de un conjunto de 1.200 mensajes inventados por script, con una partición fija 60/20/20. Es un artefacto de tamaño reducido (0,3 GB de repositorio), monolingüe (inglés) y con licencia Apache 2.0, lo que permite reutilizarlo libremente con fines educativos o como punto de partida para experimentos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cabe cuantización dinámica int8 vía PyTorch, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-uncased |
| Tarea (pipeline) | text-classification |
| Etiquetas de salida | billing, bike_fault, station, account |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 25 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo DistilBERT: 6 capas, 12 cabezas de atención y dimensión oculta de 768, resultado de destilar BERT-base conservando aproximadamente el 97 % de su rendimiento con un 40 % menos de parámetros. Sobre el encoder se añade una cabeza de clasificación lineal con cuatro salidas, una por cola de soporte. El modelo trabaja con texto en minúsculas (tokenizador `uncased`) y está diseñado para mensajes cortos.

El ajuste fino se realizó en dos configuraciones comparadas: solo cabeza (`head_only`: lr 0,001, 10 épocas, batch 16) y ajuste completo (`full`: lr 5e-05, 5 épocas, batch 16). El modelo publicado corresponde a la variante `ft_full`, entrenada con ajuste completo de pesos. Los datos provienen de 300 filas estratificadas extraídas de la partición de entrenamiento de un split fijo 60/20/20 sobre 1.200 mensajes generados sintéticamente por la función `tickets_data.make_tickets()`. No se documenta uso de RLHF, DPO ni aumentación de datos; tampoco se especifica el número de tokens de entrenamiento más allá del tamaño del conjunto. La innovación técnica es mínima por diseño: se trata de un ejercicio de ajuste fino supervisado estándar con validación cruzada por semillas (3 semillas para la accuracy de validación).

## Capacidades

- Clasificación de texto corto en inglés en cuatro categorías cerradas: `billing`, `bike_fault`, `station` y `account`.
- Enrutamiento sugerido de tickets de soporte para confirmación humana.
- Inferencia rápida y ligera gracias al tamaño reducido del encoder (66,9 M de parámetros).
- Ejecución en CPU sin dificultad para lotes pequeños, lo que facilita su uso en entornos sin GPU.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni generación de texto libre.
- Capacidad multilingüe nula: solo inglés.

## Casos de uso

- Triaje asistido de tickets de soporte: el modelo recibe el texto de un mensaje de usuario y devuelve la cola más probable entre las cuatro, que un operador confirma antes de enrutar. Es adecuado por su latencia baja y su tamaño reducido, aunque la precisión debe validarse sobre datos reales.
- Prototipado rápido de clasificadores de atención al cliente: sirve como punto de partida para equipos que quieran construir un enrutador de tickets y necesiten una referencia funcional con ajuste fino de DistilBERT antes de invertir en datos anotados reales.
- Docencia y demostración de pipelines de NLP: el modelo y su model card documentan el proceso completo (split, baseline TF-IDF, ajuste fino, métricas por semilla), lo que lo hace útil en cursos de machine learning aplicado.
- Comparación de líneas base en experimentos: al incluir resultados de `most_common` y `tfidf_logreg` sobre el mismo conjunto, permite evaluar si un transformer pequeño supera a un clasificador clásico en un dominio concreto (aquí lo hace: 0,904 frente a 0,858 de accuracy en test).
- Filtrado previo en sistemas de bicicletas compartidas: integrado en un backend de soporte, puede preclasificar mensajes entrantes para reducir el tiempo de primera respuesta, siempre con revisión humana posterior.
- Generación de datos de prueba y validación de infraestructura: al ser un modelo pequeño y con licencia permisiva, resulta útil para probar servicios de inferencia (endpoints de Hugging Face, contenedores con Transformers) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los métodos se entrenaron sobre las mismas 300 filas y se evaluaron sobre las mismas filas de validación y test.

| Metodo | Val acc (media, 3 semillas) | Test acc | Test macro F1 |
|---|---|---|---|
| most_common | 0,287 | 0,292 | 0,113 |
| tfidf_logreg | 0,844 | 0,858 | 0,857 |
| ft_full (este modelo) | 0,906 | 0,904 | 0,904 |

El ajuste fino completo supera a la línea base TF-IDF + regresión logística en unos 4,6 puntos de accuracy en test y en unos 4,7 puntos de macro F1. La línea base `most_common` refleja el desequilibrio moderado de clases del conjunto sintético.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,9 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 1 GB.
- En fp16 o int8 dinámico, el modelo ocupa del orden de 130-140 MB o 70 MB respectivamente, aunque el autor no documenta estas cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo funciona sin problema en RTX 3060, RTX 4090, T4, A10, A100 o H100. La GPU no es un requisito real.
- Cabe holgadamente en GPU de consumo e incluso en CPU: un solo núcleo moderno puede procesar mensajes cortos en decenas de milisegundos.
- Opciones de despliegue: Hugging Face Transformers (pipeline `text-classification`), Text Generation Inference no aplica (no es generativo), vLLM no aplica, llama.cpp/Ollama no aplican por formato; sí es viable servirlo con FastAPI + Transformers, TorchServe o un endpoint de inferencia de Hugging Face.
- Latencia y throughput: no publicados por el autor. Por el tamaño del modelo, se espera latencia de milisegundos por mensaje en GPU y de decenas de milisegundos en CPU, con throughput alto en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore ticket sorter (este) | 66,9 M | no disponible | Clasificación de 4 colas de soporte | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base general (encoder) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base general (encoder) | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Clasificación de las mismas 4 colas | no aplica | Código del autor, no publicado como modelo |

La comparación relevante es frente a su modelo base y frente a la línea base clásica incluida en la propia model card. No se dispone de comparaciones con otros clasificadores de tickets publicados, por lo que la evaluación cruzada con alternativas externas no está disponible.

## Limitaciones y advertencias

- Los datos de entrenamiento son inventados por script y repiten un conjunto pequeño de patrones de frase, por lo que las métricas publicadas probablemente sobreestiman el rendimiento sobre clientes reales.
- Aproximadamente uno de cada ocho mensajes no tiene tema, de modo que ningún modelo puede alcanzar el 100 % de accuracy en este conjunto.
- Los mensajes que mezclan dos temas se etiquetan solo con el primer tema, lo que introduce ruido en las etiquetas y limita el techo de rendimiento.
- Solo inglés y entrenado con unos pocos cientos de ejemplos: la generalización a otros idiomas, dominios o estilos de escritura no está garantizada.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificaciones erróneas con alta confianza en mensajes ambiguos o fuera de distribución.
- No debe usarse para enrutamiento autónomo: la propia model card indica que su uso previsto es sugerir una cola para confirmación humana.
- Sesgos conocidos: no documentados por el autor; al ser datos sintéticos, los sesgos reflejan los patrones del generador, no los de una población real.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Es un artefacto de curso (AIGC 5005 Lab 09); no hay evidencia de validación externa ni mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonamTshering/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
