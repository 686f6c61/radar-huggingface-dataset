# ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

Este repositorio contiene una cuantización EXL3 de precisión mixta a 2,8 bits por peso del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, empaquetada específicamente para ejecutarse en un servidor personalizado sobre dos nodos NVIDIA DGX Spark (GB10) con paralelismo tensorial de grado 2 (TP2). El paquete lo publica el usuario ProprietaryLegal (PLI Labs) y no es una cuantización propia: los 45 archivos de pesos provienen sin modificar de Plus-Ten, mientras que seis tensores de las capas Engram (capas 1 y 14) se copian byte a byte de la cuantización de Mia-AiLab. El trabajo de PLI Labs se limita a fusionar ambos conjuntos en un único índice de tensores.

El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek con capacidad de entrada imagen-texto, decodificación especulativa mediante cabezas MTP y capas Engram, y lo que el autor describe como anchos de experto heterogéneos, algunos en medios bits. El paquete ocupa 203,8 GB en el repositorio y está pensado exclusivamente para el motor de inferencia del proyecto "DGX Megaspeed Honeypot". El autor advierte explícitamente de que no es un checkpoint general: Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo.

Su relevancia es acotada pero real para quien trabaje con hardware DGX Spark: demuestra un despliegue TP2 de un MoE de gran tamaño en dos nodos de escritorio con cuantización agresiva y decodificación especulativa, con métricas publicadas de prellenado (5.561 tokens/s con un prompt frío de 128K) y generación de código (98,4 tokens/s, y 179,5 tokens/s agregados con ocho peticiones concurrentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Engram, lector de visión y cabezas MTP para decodificación especulativa (familia DeepSeek V4.1, tipo `deepseek_v41`) |
| Parametros totales | No disponible (el autor del paquete no publica recuento; el aviso de Hugging Face indica que el alcance del recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como valor nominal; se ha medido prellenado con un prompt frío de 128K tokens |
| Tipos de cuantizacion | EXL3, precisión mixta a 2,8 bits por peso, con anchos de experto heterogéneos (algunos en medios bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (52 archivos: 40 capas, 3 MTP, top, visión, Engram, index y config) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos con tres componentes adicionales visibles en el empaquetado: un lector de visión (`model-vision.safetensors`, 1,0 GB), tres módulos MTP (`model-mtp0` a `model-mtp2`, 7,2 GB) que actúan como drafter para decodificación especulativa, y capas Engram en las capas 1 y 14 con proyecciones `k_weight`, `q_weight` y `wkv.weight` (0,6 GB). Cuarenta capas de pesos principales ocupan 193,1 GB. La cuantización EXL3 de Plus-Ten comprime el conjunto a una media de 2,8 bits por peso con granularidad de ancho por experto, lo que requiere un motor capaz de leer descriptores de formato heterogéneos.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta en la información proporcionada qué son exactamente las capas Engram ni cómo se entrenaron. El paquete no ha sido cuantizado ni convertido por su publicador: todos los tensores proceden de Plus-Ten (revisión `3953ff76ef9b44de9ec3006c05ede2810848dfc4`, o la actual `f3c6ccf650b0b1deee83bec7fcfba70b22172e4f`, verificada idéntica por SHA-256) y de Mia-AiLab (revisión `d6b31baf100cc5952ca854a1111f7bbf0bf7545f`), con DeepSeek `1589ebaa` como fuente original según Plus-Ten. Las tablas Engram no están incluidas: el servidor requiere además los archivos 47 y 48 del checkpoint original de DeepSeek (203 GB).

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`chat_template.jinja`) incluida.
- Entrada imagen-texto: pipeline `image-text-to-text` y archivo de pesos de visión dedicado.
- Decodificación especulativa nativa mediante tres módulos MTP del drafter.
- Generación de código, con rendimiento medido de 98,4 tokens/s en SparkModelBench.
- Prellenado de contexto largo: 5.561 tokens/s con un prompt frío de 128K tokens.
- Servicio concurrente: ocho peticiones de código simultáneas alcanzaron 179,5 tokens/s agregados, incluyendo lectura y espera.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes ni modo de razonamiento explícito.

## Casos de uso

- Despliegue de inferencia distribuida en dos DGX Spark: el paquete está construido para el servidor del proyecto DGX Megaspeed Honeypot con TP2 y scripts `scripts/all.sh` que replican el modelo en el segundo nodo mediante `rsync --delete`. Es el caso de uso principal y el único soportado oficialmente.
- Evaluación de cuantización EXL3 a 2,8 bpw: sirve para medir en hardware GB10 la degradación de precisión frente al checkpoint completo, comparando con las mediciones publicadas por Plus-Ten y por el repositorio de GitHub.
- Análisis de documentos extensos con prellenado rápido: los 5.561 tokens/s en un prompt de 128K permiten procesar contratos, informes o bases de código largas en pocos segundos antes de empezar a generar.
- Generación de código en lote con concurrencia: los 179,5 tokens/s agregados con ocho peticiones simultáneas lo hacen adecuado para servir a un pequeño equipo de desarrollo interno en redes locales.
- Procesamiento de capturas y diagramas técnicos: la rama de visión (`model-vision.safetensors`) permite alimentar el modelo con imágenes junto a texto, aunque no hay benchmarks de calidad multimodal publicados.
- Investigación sobre decodificación especulativa con MTP: los tres módulos drafter incluidos permiten estudiar la tasa de aceptación y el factor de aceleración en arquitecturas MoE cuantizadas.
- Banco de pruebas de motores de inferencia alternativos: como el formato requiere lectura por experto con anchos heterogéneos, sirve para validar kernels personalizados o parches de motor (el repositorio incluye los parches aplicados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite a la página de Plus-Ten y a la sección "What it costs in accuracy" del repositorio de GitHub para las mediciones de precisión, que no se detallan aquí.

Las únicas métricas cuantitativas presentes son de rendimiento en SparkModelBench:

| Metrica | Valor | Condiciones |
|---|---|---|
| Prellenado de prompt | 5.561 tokens/s | Prompt frío de 128K tokens |
| Generación de código | 98,4 tokens/s | Petición individual |
| Throughput agregado | 179,5 tokens/s | Ocho peticiones de código concurrentes, incluyendo lectura y espera |
| Precisión de pesos | 2,8 bits por peso | Cuantización EXL3 de precisión mixta |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra publicada. El repositorio ocupa 203,8 GB y el empaquetado está diseñado para repartirse entre dos nodos DGX Spark con TP2, por lo que cada nodo aloja aproximadamente la mitad de los tensores, más los archivos 47 y 48 del checkpoint original de DeepSeek (203 GB adicionales en origen, con tamaño final en disco no especificado).
- GPU recomendadas: únicamente NVIDIA DGX Spark (GB10) en configuración de dos nodos. El autor no documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos sobre ejecución en GPUs consumer; el formato no es cargable por llama.cpp, Ollama ni LM Studio, que son las vías habituales en hardware de consumo.
- Opciones de despliegue: exclusivamente el motor del repositorio DGX-MegaSpeed-Honeypot con los parches incluidos. Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargar este checkpoint según el autor.
- Latencia y throughput: ver la tabla de benchmarks. La descarga puede hacerse con `hf download` o mediante `scripts/download.sh`, que fija la revisión y verifica los 52 archivos contra `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (EXL3 2,8 bpw, 2x DGX Spark TP2) | No disponible | Prellenado medido a 128K | 98,4 tok/s código; 179,5 tok/s con 8 peticiones | MIT | Hugging Face, 203,8 GB, requiere motor propio |
| DeepSeek-V4.1-Flash-1214 (original) | No disponible | No disponible | No disponible en la información | No disponible en la información | Hugging Face, checkpoint de 203 GB más tablas Engram |
| Plus-Ten DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | No disponible | No disponible | Mediciones en su página | No disponible en la información | Hugging Face; omite las proyecciones Engram que este paquete añade |
| Mia-AiLab DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face; fuente de los seis tensores Engram |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes de la misma categoría (tamaño o tarea), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Cuantización agresiva: 2,8 bits por peso implican pérdida de precisión respecto al modelo completo; las mediciones de degradación están fuera de esta información y deben consultarse en Plus-Ten y en el repositorio de GitHub.
- No es un checkpoint general: cada experto tiene un ancho propio, algunos en medios bits, y el índice de tensores es específico de este empaquetado. Transformers, llama.cpp, Ollama, LM Studio y vLLM no lo cargan.
- Dependencia de archivos externos: el servidor necesita los archivos 47 y 48 del checkpoint de DeepSeek (revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`), que no están incluidos en este repositorio.
- Fallo en saludos muy cortos: los pesos 1214 pueden romper una respuesta a un saludo muy breve como "Hi", y estos también. El servidor del autor incluye una protección activada por defecto, pero los archivos por sí solos no la tienen.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de sesgos ni de tasas de alucinación para esta cuantización.
- Idiomas: la información disponible no declara el conjunto de idiomas soportados, por lo que no debe asumirse cobertura multilingüe.
- Restricciones de licencia: la licencia declarada es MIT, pero los pesos derivan de DeepSeek y de dos cuantizaciones de terceros; conviene verificar las condiciones de los modelos base antes de un uso comercial.
- Hardware: el despliegue está probado solo en dos DGX Spark; no hay garantías de funcionamiento en otras configuraciones.
- Operación destructiva: el script de construcción replica archivos en el segundo nodo con `rsync --delete`, por lo que debe usarse un directorio de modelo dedicado para no borrar datos ajenos.
- Integridad: las revisiones citadas incluyen una que ya no está en Hugging Face; el paquete verifica los archivos con `SHA256SUMS`, que debe comprobarse tras la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- GitHub del proyecto DGX Megaspeed Honeypot: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Script de fusión de tensores Engram: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py
- Cuantización de Plus-Ten: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Cuantización de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- PLI Labs: https://proprietarylegal.com/labs.html
- Sitio de ProprietaryLegal: https://proprietarylegal.com
