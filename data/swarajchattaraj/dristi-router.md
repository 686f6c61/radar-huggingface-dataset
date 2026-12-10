# swarajchattaraj/DRISTI-Router

## Resumen

DRISTI-Router (también denominado DRISTI V1 "Speed Demon") es un modelo de clasificación de texto basado en DistilBERT, desarrollado por el usuario swarajchattaraj. Su función no es generar texto, sino actuar como enrutador de bajas latencias dentro de una arquitectura compuesta ("Compound AI"): recibe una consulta del usuario y decide, en aproximadamente 45 ms, si puede resolverla localmente o si debe delegarla a un modelo mayor. El objetivo declarado es evitar enviar consultas triviales a APIs caras como GPT-4, reduciendo coste y latencia.

El modelo forma parte de un sistema en cascada de dos motores: V1 (este DistilBERT, vía rápida) y V2 (un modelo basado en DeBERTa, vía pesada de respaldo). Cuando V1 no alcanza un umbral de confianza o detecta que la consulta está fuera de distribución, el framework DRISTI deriva la petición a V2. Según la model card, V1 gestiona en torno al 80 % de las consultas rutinarias.

Es relevante ahora como ejemplo de patrón de enrutamiento ligero en pipelines de IA: un clasificador pequeño y desplegable en hardware modesto que permite optimizar el coste de sistemas multi-modelo. No obstante, la información pública es muy limitada (19 descargas, sin paper ni datos de entrenamiento detallados) y el modelo está pensado para usarse a través del framework propietario del autor más que de forma autónoma con pipelines estándar de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en DistilBERT (destilación de BERT, 6 capas) |
| Parámetros totales | no disponible (DistilBERT base tiene ~66 M, pero no se confirma en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); el repo incluye `dristi_model.py` como referencia |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La model card identifica el modelo como DistilBERT, un transformer encoder de 6 capas obtenido por destilación de BERT, orientado a clasificación de secuencias. En este caso la salida se interpreta como una decisión de enrutamiento con una puntuación de confianza asociada, que el framework DRISTI compara con un umbral para decidir si cascada a V2 o detecta consultas fuera de distribución.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset, si hubo ajuste fino supervisado, RLHF/DPO ni técnicas de alineación. Tampoco se documentan innovaciones arquitectónicas propias más allá del uso de un encoder destilado para minimizar latencia. El mecanismo diferencial (cascada dual con detección de out-of-distribution y gestión de memoria de dos motores) reside en el framework DRISTI, no en los pesos del modelo.

## Capacidades

- Clasificación de texto orientada a enrutamiento de consultas (selección de vía rápida frente a vía pesada).
- Estimación de confianza para decidir si se activa la cascada hacia el modelo V2.
- Detección matemática de consultas fuera de distribución ("gibberish") según la model card.
- Inferencia de muy baja latencia (~45,60 ms) y alto throughput (~21,93 QPS) en una GPU de portátil.
- Ejecución local sin coste por token.
- Soporte exclusivo de inglés.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modelo recibe cada petición y decide si se resuelve con un modelo pequeño local o se delega a un LLM mayor, reduciendo el coste de API en cargas con muchas consultas triviales.
- Puerta de entrada de bajo coste en atención al cliente: clasifica la intención o dificultad de los mensajes entrantes en milisegundos y solo escala a un modelo grande los casos complejos.
- Prefiltrado en pipelines de moderación o triaje: descarta o marca consultas rutinarias antes de invocar clasificadores o generadores más caros.
- Despliegue en hardware de borde o portátil: con ~45 ms y 21,93 QPS en una RTX 3050 de 4 GB, es viable en entornos con recursos limitados para tareas de clasificación en tiempo real.
- Detección de consultas anómalas o fuera de distribución: el umbral de confianza permite identificar entradas que no encajan en el dominio esperado y derivarlas a revisión o a un modelo más robusto.
- Optimización de costes en prototipos de agentes: sirve como primer filtro en arquitecturas de cascada antes de invocar herramientas o modelos generativos, reduciendo el número de llamadas externas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una NVIDIA RTX 3050 Laptop GPU (4 GB VRAM) a través del router DRISTI:

| Métrica | V1 vía rápida (este modelo) | V2 vía pesada | LLM grandes (p. ej. GPT-4) |
|---|---|---|---|
| Latencia | 45,60 ms | 698,57 ms | ~1.500,00 ms |
| Throughput | 21,93 QPS | 1,43 QPS | < 1 QPS |
| Coste por 1k consultas | Gratis (local) | Gratis (local) | ~20,00 USD (API) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, exactitud de clasificación, F1, etc.) en la información disponible. Los datos anteriores miden latencia, throughput y coste, no precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo ocupa 0,3 GB en el repositorio, por lo que cabe holgadamente en GPUs de 4 GB o menos. La cifra exacta de VRAM en ejecución no está disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3050, RTX 3060, RTX 4060, RTX 4090) o incluso CPU para cargas moderadas; los benchmarks del autor se hicieron en una RTX 3050 Laptop de 4 GB.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs actuales.
- Opciones de despliegue: el autor recomienda el framework oficial DRISTI (`python -m inference.dual_engine`, con FastAPI) y descargar los pesos como `dristi_v041_best.pt` en `checkpoints/`. El repo incluye `dristi_model.py` para cargadores avanzados de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~45,60 ms y ~21,93 QPS en RTX 3050 Laptop según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| DRISTI-Router (V1) | DistilBERT encoder | no disponible (~66 M si es DistilBERT base) | no disponible | MIT | Enrutamiento en cascada, inglés |
| DistilBERT base (Hugging Face) | DistilBERT encoder | ~66 M | 512 tokens | Apache 2.0 | Clasificación general, multilingüe en su variante |
| Modelos de enrutamiento tipo RouteLLM | Varios (clasificadores/LLM pequeños) | variable | variable | variable | Enrutamiento coste-calidad entre modelos |

No se dispone de datos públicos de calidad (exactitud, F1) de DRISTI-Router que permitan una comparación rigurosa con alternativas. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Información pública muy escasa: sin paper, sin detalles de dataset de entrenamiento, sin métricas de calidad ni validación independiente.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Es un clasificador, no un generador: no debe usarse para tareas de generación, razonamiento ni código.
- Dependencia del framework DRISTI para el uso previsto (cascada dual); cargarlo con pipelines estándar de Hugging Face puede no reproducir el comportamiento documentado.
- Riesgo de errores de enrutamiento: una clasificación incorrecta puede enviar consultas complejas a la vía rápida o triviales a la vía pesada, afectando a calidad o coste.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí el riesgo de falsos positivos/negativos en la decisión de enrutamiento.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del repositorio DRISTI y de los pesos distribuidos por separado.
- Sin garantías de mantenimiento: 19 descargas, 0 likes y actualización reciente; la madurez del proyecto es baja.
- Los benchmarks de latencia y throughput provienen de una única configuración de hardware (RTX 3050 Laptop) y no son necesariamente extrapolables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swarajchattaraj/DRISTI-Router
- Repositorio oficial DRISTI: https://github.com/SWARAJCHATTARAJ/DRISTI
- Paper, blog o demo: no disponible en la información proporcionada.
