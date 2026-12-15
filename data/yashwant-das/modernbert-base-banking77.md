# yashwant-das/modernbert-base-banking77

## Resumen

ModernBERT-base-banking77 es un modelo de clasificación de texto especializado en la detección de intenciones (*intent classification*) para mensajes de clientes de banca en inglés. Lo desarrolla el usuario yashwant-das como proyecto de aprendizaje, y consiste en un ajuste fino (*fine-tuning*) del modelo base answerdotai/ModernBERT-base sobre el conjunto de datos PolyAI/banking77. El modelo recibe un mensaje corto de un cliente y predice a cuál de las 77 intenciones posibles pertenece, como `card_arrival`, `lost_or_stolen_card` o `exchange_rate`.

Con 149,66 millones de parámetros, arquitectura ModernBERT y una ventana de contexto de 8.192 tokens, el modelo logra un 92,1 % de accuracy y un 92,1 % de macro F1 en el conjunto de test de Banking77 (3.080 mensajes), además de un 97,7 % de top-3 accuracy. Su relevancia radica en que ofrece un punto de partida ligero y rápido para sistemas de enrutamiento de consultas en atención al cliente, ejecutable en hardware de consumo, aunque el propio autor advierte de que no ha sido probado con mensajes reales de clientes.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la librería transformers (versión 5 o superior), así como con text-embeddings-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.664.077 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base ModernBERT-base soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un transformer encoder de 149,66 millones de parámetros que introduce mejoras sobre BERT clásico como RoPE (rotary positional embeddings), atención con ventana local y global alternada, y un preprocesamiento más eficiente. Sobre esta base se realizó un ajuste fino supervisado para clasificación de intenciones con 77 clases, utilizando el conjunto Banking77 de PolyAI (9.002 mensajes de entrenamiento y 1.001 de validación).

El entrenamiento se realizó durante 3 épocas, conservando la mejor (época 2), con tamaño de lote 32, tasa de aprendizaje 5e-5, weight decay 0,01 y semilla 42. Se ejecutó en un Apple M4 Max en aproximadamente 3 minutos, con Transformers 5.27.1, PyTorch 2.15.0 y Datasets 5.2.0. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa; se trata de un ajuste fino supervisado estándar para una tarea de clasificación.

## Capacidades

- Clasificación de intenciones en inglés para mensajes de atención al cliente bancaria, con 77 categorías predefinidas.
- Predicción de etiquetas con puntuaciones de confianza (scores), lo que permite aplicar umbrales para derivar consultas ambiguas a revisión humana.
- Soporte de top-k (por ejemplo, top-3) para ofrecer varias intenciones candidatas.
- Integración con el pipeline `text-classification` de transformers y con text-embeddings-inference.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente discriminativo de clasificación.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica un mensaje entrante en una de las 77 intenciones y lo dirige al equipo o flujo adecuado (tarjetas, transferencias, divisas, etc.), aprovechando su bajo coste computacional y su 92,1 % de accuracy en el conjunto de test.
- Sugerencia de temas a agentes humanos: el modelo propone las tres intenciones más probables (97,7 % de top-3 accuracy) para que el agente confirme la categoría, reduciendo el tiempo de triaje.
- Clasificación previa en sistemas de ticketing: integrado en un pipeline que etiqueta automáticamente tickets de soporte bancario antes de asignarlos, con umbral de confianza para derivar casos dudosos.
- Prototipado y aprendizaje: sirve como ejemplo didáctico de ajuste fino de ModernBERT para clasificación de texto, con un coste de entrenamiento de unos 3 minutos en un Apple M4 Max.
- Punto de partida para dominios propios: el modelo puede reentrenarse sobre mensajes reales de una entidad financiera concreta, aprovechando la licencia Apache 2.0 y el formato estándar de transformers.
- Filtrado y moderación de consultas: detectar si un mensaje entrante corresponde a una intención bancaria válida frente a consultas fuera de dominio, usando las puntuaciones de confianza (el autor señala que una consulta fuera de dominio obtiene una puntuación baja, como 0,16).
- Análisis de volumen de consultas: agregar las intenciones predichas sobre grandes lotes de mensajes para generar informes de demanda por tipo de consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test completo de Banking77 (3.080 mensajes):

| Metrica | Antes del entrenamiento | Este modelo |
|---|---|---|
| Accuracy | 1,0 % | 92,1 % |
| Macro F1 | 0,004 | 0,921 |
| Top-3 accuracy | 3,4 % | 97,7 % |

El autor indica que el conjunto de test se usó solo para reportar resultados, que ningún mensaje de test es copia exacta de uno de entrenamiento y que, ignorando mayúsculas y puntuación, 25 de los 3.080 mensajes también aparecen en el conjunto de entrenamiento. Los resultados no están verificados (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 149,66 millones de parámetros y pesos safetensors (repo de 0,6 GB), la inferencia en fp32 requiere aproximadamente 0,6 GB de memoria, y en fp16/bf16 alrededor de 0,3 GB, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor entrenó en un Apple M4 Max, lo que indica que el modelo cabe holgadamente en hardware de consumo.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo, RTX 3060, 4060, 4090) e incluso en CPU.
- Opciones de despliegue: pipeline `text-classification` de transformers (versión 5 o superior), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el entrenamiento completo (3 épocas sobre 9.002 mensajes) tardó unos 3 minutos en un Apple M4 Max.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la informacion disponible. Como referencia estructural, el modelo base ModernBERT-base (answerdotai/ModernBERT-base) tiene 149,66 millones de parámetros, licencia Apache 2.0 y está orientado a tareas de comprensión y clasificación en inglés; este ajuste fino hereda esas características y añade la cabeza de clasificación de 77 clases de Banking77. No se dispone de datos de rendimiento de alternativas como BERT-base o DeBERTa ajustados a Banking77 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo siempre elige una intención bancaria: para mensajes fuera de dominio (por ejemplo, "What's the weather like today?") devuelve una etiqueta como `card_delivery_estimate` con puntuación baja (0,16). Es necesario aplicar umbrales de confianza y derivar casos dudosos a revisión humana.
- Solo inglés y entrenado con mensajes cortos de un único tema; los mensajes largos o con varias preguntas a la vez pueden degradar el rendimiento.
- Confusión entre intenciones similares, como `card_arrival` y `card_delivery_estimate`.
- No debe usarse de forma autónoma para decisiones importantes (bloqueo de tarjetas, gestión de fraude).
- No se ha evaluado el trato desigual a distintos grupos de personas (sesgos no analizados).
- Es un proyecto de aprendizaje no aprobado por ninguna entidad bancaria y no probado con mensajes reales de clientes; debe validarse con datos propios antes de confiar en él.
- Restricciones de licencia: el modelo es Apache 2.0 (uso comercial permitido), pero los datos de entrenamiento Banking77 son CC BY 4.0 y requieren atribución a PolyAI (Casanueva et al., 2020).
- Requiere Transformers 5 o superior; versiones anteriores pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashwant-das/modernbert-base-banking77
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de Banking77 (Casanueva et al., 2020): https://arxiv.org/abs/2003.04807
- Paper de ModernBERT (Warner et al., 2024): https://arxiv.org/abs/2412.13663
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
