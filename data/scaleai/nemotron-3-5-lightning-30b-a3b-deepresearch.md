# ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch

## Resumen

Nemotron-3.5-Lightning-30B-A3B-DeepResearch es un modelo agente especializado en investigación profunda (deep research) desarrollado por Scale AI mediante post-entrenamiento sobre el modelo base de NVIDIA NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. Su funcionamiento se basa en un bucle agéntico: recibe una pregunta, ejecuta búsquedas web, lee páginas y ejecuta código Python, y finalmente sintetiza una respuesta. Está diseñado para resolver preguntas complejas de razonamiento, consulta y múltiples saltos que requieren recopilar y verificar información de fuentes externas.

Arquitectura híbrida Mamba-Transformer con mezcla de expertos (MoE): 30B parámetros totales con aproximadamente 3B activos por token, lo que permite un coste de inferencia contenido para su tamaño. Soporta una longitud de contexto de 131.072 tokens, pensada para acumular historial de herramientas y resultados de búsqueda a lo largo de muchas iteraciones del bucle agéntico.

El modelo es relevante porque demuestra que un MoE de 30B con post-entrenamiento específico (SFT, fusión de pesos y RL con un juez que evalúa respuestas) puede alcanzar resultados competitivos en benchmarks de investigación agéntica como HLE, GAIA, BrowseComp y DeepSearchQA, superando notablemente a su base. Se distribuye con licencia OpenMDW-1.1 y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer con mezcla de expertos (MoE) |
| Parametros totales | 31.577.940.288 (~31.6B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | safetensors (transformers) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Herramientas | search (búsqueda web), visit (lectura de páginas), python_interpreter |
| Muestreo recomendado | temperature 1.0, top_p 0.95, hasta 32.768 tokens de salida por turno |
| Predicción multi-token (MTP) | Cabeza MTP no entrenada ni incluida (num_nextn_predict_layers = 0); no usar decodificación especulativa MTP |
| Tamaño del repo | 63,2 GB |
| Descargas / likes | 368 / 4 |

## Arquitectura y entrenamiento

El modelo hereda del base una arquitectura híbrida que combina capas Mamba (modelo de espacio de estados) con capas Transformer en un esquema de mezcla de expertos. Con 31.6B parámetros totales y unos 3B activos por token, mantiene una huella de cómputo por token propia de un modelo de 3B, lo que facilita su despliegue en GPUs de gama alta pero asequibles en pares. El contexto de 131.072 tokens es clave para el bucle agéntico: acumula historial de búsquedas, páginas leídas y ejecuciones de Python.

El post-entrenamiento se realizó en tres fases. Primero, un ajuste supervisado (SFT) sobre trayectorias multi-turno de investigación profunda que incluyen reinicios de contexto (156 pasos). Segundo, una fusión lineal de pesos entre el modelo ajustado y el base con proporción 0.7/0.3. Tercero, aprendizaje por refuerzo con NeMo RL y el entorno NeMo Gym de investigación profunda: 30 pasos sobre 800 prompts (razonamiento, consulta y preguntas multi-salto), con un modelo juez que califica cada respuesta final, learning rate de 5e-6, contexto de 131.072 tokens y hasta 400 turnos sin reinicio de contexto durante el entrenamiento. La cabeza de predicción multi-token del base no se entrenó ni se incluye en este checkpoint.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a preguntas complejas.
- Investigación agéntica en bucle con tres herramientas: búsqueda web, lectura de páginas y ejecución de Python.
- Soporte de tool calling / function calling en el formato del bucle de RL del autor.
- Razonamiento multi-salto (multi-hop) para preguntas que requieren combinar varias fuentes.
- Ejecución de código Python dentro del bucle para cálculos y verificación.
- Capacidad de mantener conversaciones multi-turno con historial de herramientas de hasta 131.072 tokens.
- Gestión de reinicios de contexto para sesiones largas (recorte a system prompt, pregunta y últimas 3 rondas de herramientas).
- Capacidades multilingües limitadas al inglés.
- No incluye visión, audio ni modo de pensamiento separado más allá del bucle agéntico.

## Casos de uso

- Investigación de mercado automatizada: el modelo puede buscar fuentes públicas, leer informes y ejecutar Python para agregar cifras, sintetizando un informe con citas; su contexto de 131.072 tokens permite acumular decenas de páginas consultadas en una sola sesión.
- Verificación de hechos (fact-checking): dado un conjunto de afirmaciones, el agente busca cada una, visita fuentes primarias y contrasta resultados, usando el intérprete de Python para comparar datos numéricos.
- Asistencia a analistas financieros: consulta de informes trimestrales, lectura de notas de prensa y cálculo de métricas derivadas mediante Python, con trazabilidad de las fuentes visitadas.
- Automatización de due diligence técnica: recopilación de documentación de librerías, papers y repositorios para responder preguntas de viabilidad de adopción de una tecnología.
- Generación de respuestas de soporte técnico de nivel avanzado: el modelo puede buscar en documentación oficial, leer páginas y ejecutar fragmentos de código para reproducir errores antes de responder.
- Construcción de pipelines de investigación para periodismo de datos: búsqueda de fuentes, extracción de cifras y cálculo de agregados con Python, manteniendo el historial completo en contexto.
- Evaluación comparativa de productos o papers: el agente localiza especificaciones, las lee y produce tablas comparativas, apoyándose en el intérprete para normalizar unidades.
- Integración en plataformas de agentes (por ejemplo, vLLM + bucle propio) como motor de investigación bajo demanda para asistentes corporativos en inglés.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 3 ejecuciones, avg@3, sobre el conjunto completo de preguntas):

| Modelo | HLE | GAIA | BrowseComp | DeepSearchQA |
|---|---|---|---|---|
| Nemotron 3.5 Lightning (base) | 25.8 | 65.7 | 37.0* | 69.1 |
| Tras SFT y fusión | 32.5 | 72.5 | 38.8 | 73.0 |
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch (tras RL) | 37.2 | 80.6 | 46.4 | 76.0 |

Notas: HLE, GAIA y BrowseComp se miden en exactitud; DeepSearchQA en Mean-F1. Tamaños de conjunto: HLE text-only (2.158), GAIA text-only validation (103), BrowseComp (1.266) y DeepSearchQA (900). El dato de BrowseComp del modelo base (*) es la cifra publicada por NVIDIA, no medida por Scale. La fila de este modelo usa las reglas de gestión de errores de herramientas de su entrenamiento RL (reintento de búsquedas fallidas y protección contra llamadas duplicadas); las filas base y SFT se ejecutaron sin ellas. Los jueces originales (o3-mini, gpt-4.1, gemini-2.5-flash) han sido sustituidos por jueces de reemplazo con los mismos prompts, con diferencias de hasta 1 punto en HLE, GAIA y DeepSearchQA y 1,7 puntos al alza en BrowseComp. La model card de NVIDIA indica que los datos de entrenamiento del base incluyen preguntas derivadas de HLE de Scale, por lo que las puntuaciones HLE deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada en BF16: unos 63 GB de pesos, más KV cache y estados de Mamba; se recomienda al menos 2 GPUs de 80 GB para servir con contexto completo.
- Configuración probada por el autor: vLLM 0.27.1 sobre 2× H100 (driver NVIDIA 580, CUDA 13.0, Python 3.12) con tensor-parallel-size 2 y max-model-len 131072.
- Dependencias críticas: fijar cuda-python, cuda-bindings, nvidia-cuda-crt, nvidia-cuda-cccl y nvidia-cuda-nvcc en la rama 13.0 (evita el error "CUDA compiler and CUDA toolkit headers are incompatible"), e instalar flashinfer-jit-cache 0.6.16.post3+cu130 para obtener el kernel de muestreo precompilado.
- GPU recomendadas: H100 80 GB (2 unidades), A100 80 GB (2 unidades) como mínimo práctico; no cabe en GPUs de consumo (RTX 4090 24 GB) en BF16.
- Opciones de despliegue: vLLM (probado por el autor); llama.cpp/Ollama no están documentados en la información disponible.
- Cuantizaciones GGUF/AWQ/GPTQ: no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HLE | GAIA | BrowseComp | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch | 31.6B totales / ~3B activos | 131.072 | 37.2 | 80.6 | 46.4 | OpenMDW-1.1 | Hugging Face |
| Nemotron 3.5 Lightning (base) | 31.6B totales / ~3B activos | 131.072 | 25.8 | 65.7 | 37.0* | OpenMDW-1.1 | Hugging Face |
| Modelos de investigación profunda de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables de otros autores (por ejemplo, agentes de investigación de OpenAI, Google o Anthropic) medidos con el mismo protocolo, por lo que la comparativa externa se limita a la comparación interna base/SFT/RL.

## Limitaciones y advertencias

- Idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Alucinación: como todo modelo generativo, puede inventar hechos o citas; el bucle agéntico mitiga pero no elimina el riesgo, y conviene verificar las fuentes visitadas.
- Contaminación de benchmarks: la model card de NVIDIA indica que los datos del base incluyen preguntas derivadas de HLE de Scale; las puntuaciones HLE deben leerse con cautela.
- Reglas de evaluación favorables: la fila del modelo usa reglas de reintento y anti-duplicado de su RL, mientras que base y SFT no; la comparación no es estrictamente homogénea.
- Jueces sustituidos: los jueces originales han sido retirados o redirigidos; las puntuaciones actuales proceden de jueces de reemplazo con posibles desviaciones de hasta 1,7 puntos.
- MTP no disponible: la cabeza de predicción multi-token no está entrenada ni incluida; no usar decodificación especulativa MTP.
- Dependencia de herramientas: el modelo está entrenado para operar en un bucle con search, visit y python_interpreter; fuera de ese bucle su rendimiento puede degradarse.
- Licencia OpenMDW-1.1: es una licencia "other"; conviene revisar el texto completo (LICENSE) antes de uso comercial.
- Contexto y reinicios: en producción con prompts largos es necesario implementar la política de reinicio de contexto (system prompt, pregunta y últimas 3 rondas) para no exceder los 131.072 tokens.
- Requisitos de despliegue estrictos: CUDA 13.0 y flashinfer-jit-cache son necesarios en la configuración probada; otras combinaciones no están validadas.
- Trazabilidad de evaluación: el código de evaluación se publicará como scaleapi/nemotron-post-training-deep-research; hasta entonces no es posible reproducir exactamente las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper "Post-Training Nemotron for Deep Research": https://labs.scale.com/papers/post-training-nemotron-for-deep-research
- Código de evaluación (pendiente de publicación): https://github.com/scaleapi/nemotron-post-training-deep-research
- Ejemplo de bucle agéntico: examples/agent.py (incluido en el repositorio del modelo)
- Licencia: LICENSE (OpenMDW-1.1) en el repositorio del modelo
