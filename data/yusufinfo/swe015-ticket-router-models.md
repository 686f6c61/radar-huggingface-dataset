# yusufinfo/swe015-ticket-router-models

## Resumen

SWE015-ticket-router-models es un repositorio de pesos entrenados para un sistema de enrutamiento de tickets de soporte al cliente (clasificación de intención) desarrollado por el usuario yusufinfo como trabajo de curso (caso de uso 2 del proyecto SWE015). El repositorio no contiene un único modelo, sino cinco variantes que cubren el espectro de complejidad: una línea base de tf-idf con regresión logística, una red feedforward con embeddings fastText, un profesor basado en bert-base-multilingual-cased, un estudiante destilado a partir de distilbert-base-multilingual-cased, y las exportaciones a ONNX con cuantización dinámica INT8 de profesor y estudiante.

El objetivo es clasificar mensajes de clientes en intenciones para enrutarlos al departamento adecuado, con umbrales de confianza calibrados sobre el conjunto de validación que permiten derivar a revisión humana los casos ambiguos. El modelo se entrena sobre CLINC150 (variante plus) más 300 mensajes propios de electrodomésticos en turco e inglés y 170 mensajes adicionales solo de entrenamiento, lo que lo hace especialmente relevante para despliegues multilingües turco-inglés en atención al cliente.

La relevancia práctica radica en la combinación de destilación de conocimiento y cuantización INT8 para ONNX Runtime: la variante que usa la aplicación es un distilbert multilingüe cuantizado, pensado para ejecutarse en CPU sin GPU, con latencia baja y un tamaño de repositorio de 3,4 GB que incluye todas las variantes. Es un ejemplo didáctico y funcional de pipeline completo de clasificación de texto en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiples variantes: tf-idf + regresión logística (baseline); fastText averaged embeddings + red feedforward en PyTorch (ffn); bert-base-multilingual-cased fine-tuned (teacher); distilbert-base-multilingual-cased destilado (student); exportaciones ONNX INT8 dinámico de teacher y student |
| Parametros totales | no disponible (depende de la variante; bert-base-multilingual-cased ~178M, distilbert-base-multilingual-cased ~135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámico (ONNX Runtime) para las variantes student_int8 y teacher_int8 |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | joblib (baseline), PyTorch (ffn), safetensors/PyTorch (teacher y student), ONNX (student_int8 y teacher_int8) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco aproximaciones al mismo problema de clasificación de intención. La línea base usa representación tf-idf con regresión logística mediante scikit-learn y se serializa en joblib. La variante ffn emplea embeddings promediados de fastText alimentando una red feedforward en PyTorch entrenada con SGD. El profesor es un bert-base-multilingual-cased ajustado para clasificación de intención, y el estudiante es un distilbert-base-multilingual-cased obtenido por destilación de conocimiento desde el profesor. Finalmente, profesor y estudiante se exportan a ONNX con cuantización dinámica INT8 para inferencia en ONNX Runtime.

Los datos de entrenamiento combinan CLINC150 en su variante plus, 300 mensajes de electrodomésticos en turco e inglés y 170 mensajes adicionales solo de entrenamiento, según se detalla en el directorio `data/custom/` del repositorio de GitHub. Cada carpeta de modelo incluye un fichero `thresholds.json` con dos umbrales de confianza seleccionados sobre el conjunto de validación, lo que sugiere una estrategia de abstención o derivación a revisión humana. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable por otra parte en un clasificador de intención.

## Capacidades

- Clasificación de intención de mensajes de soporte al cliente en turco e inglés.
- Enrutamiento automático de tickets a departamentos o colas mediante etiquetas de intención.
- Gestión de umbrales de confianza para abstención o derivación a revisión humana (ficheros `thresholds.json`).
- Inferencia en CPU mediante ONNX Runtime con cuantización INT8 dinámica.
- Comparación entre variantes ligeras (tf-idf, fastText) y transformers destilados para elegir el equilibrio coste/precisión.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Enrutamiento de tickets en mesas de ayuda: la variante student_int8 clasifica el mensaje entrante en una intención y lo asigna a la cola correspondiente, con umbrales que derivan a revisión humana los casos de baja confianza.
- Triaje multilingüe turco-inglés: el modelo cubre ambos idiomas de forma nativa, adecuado para equipos de soporte que atienden a clientes en Turquía y en mercados anglófonos.
- Clasificación en tiempo real sin GPU: al exportarse a ONNX INT8, puede servirse en contenedores CPU ligeros dentro del backend de ticketing, reduciendo coste de infraestructura.
- Filtrado y priorización previa a agentes humanos: las intenciones detectadas permiten etiquetar automáticamente los tickets y priorizar incidencias de electrodomésticos según categoría.
- Prototipado y evaluación de pipelines: las cinco variantes permiten comparar coste y precisión entre tf-idf, fastText, BERT y DistilBERT destilado antes de comprometerse con una arquitectura en producción.
- Docencia y reproducción de experimentos: el repositorio sirve como ejemplo completo de destilación, cuantización y despliegue con umbrales calibrados para asignaturas de ingeniería del software.
- Enrutamiento en aplicaciones de electrodomésticos: los 300 mensajes específicos de electrodomésticos en turco e inglés permiten adaptar el clasificador a dominios de atención técnica posventa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al directorio `results/` del repositorio de GitHub para consultar los resultados, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica para las variantes ONNX INT8, que están pensadas para ejecución en CPU; para teacher y student sin cuantizar se requeriría una GPU con al menos 2-4 GB de VRAM, aunque no se especifica en la información disponible.
- GPU recomendadas: no disponible. Cualquier GPU consumer reciente (RTX 3060 o superior) sería suficiente para las variantes transformer sin cuantizar; las variantes INT8 no requieren GPU.
- Cabe en GPU consumer: sí, las variantes transformer sin cuantizar caben en GPUs consumer de gama media; las variantes INT8 están diseñadas para CPU.
- Opciones de despliegue: ONNX Runtime (variantes student_int8 y teacher_int8), PyTorch (teacher, student, ffn), scikit-learn con joblib (baseline). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SWE015 ticket router (este repo) | no disponible (5 variantes) | no disponible | no disponible | joblib, PyTorch, safetensors, ONNX | Clasificador de intención turco/inglés con umbrales calibrados |
| bert-base-multilingual-cased | ~178M | 512 tokens | Apache 2.0 | safetensors, PyTorch | Modelo base del profesor; multilingüe general |
| distilbert-base-multilingual-cased | ~135M | 512 tokens | Apache 2.0 | safetensors, PyTorch | Modelo base del estudiante; más rápido y ligero |
| fastText (clasificación supervisada) | no disponible | no aplica | MIT | binario propio | Alternativa ligera para clasificación de texto |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un trabajo de curso (course homework), no un modelo validado en producción; su robustez fuera del dominio de electrodomésticos y CLINC150 no está demostrada.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Los idiomas soportados son únicamente turco e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- El conjunto de datos propio es muy reducido (300 mensajes más 170 de entrenamiento), lo que puede provocar sobreajuste al dominio de electrodomésticos.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de robustez frente a entradas adversariales.
- Los umbrales de confianza están calibrados sobre un conjunto de validación concreto; pueden requerir recalibración en otro dominio o distribución de tráfico.
- Al ser un clasificador de intención, no genera texto ni mantiene conversaciones multi-turno; su uso está limitado a etiquetado de mensajes.
- El tamaño del repositorio (3,4 GB) incluye todas las variantes, lo que puede ralentizar la descarga inicial en la aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/yusufinfo/swe015-ticket-router-models
- Repositorio GitHub del proyecto: https://github.com/yusufgunesp/swe015-ticket-router
