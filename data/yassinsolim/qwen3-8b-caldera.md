# yassinsolim/Qwen3-8B-Caldera

## Resumen

Qwen3-8B-Caldera es una conversión cuantizada a Q8_0 del modelo Qwen/Qwen3-8B empaquetada en el formato propietario `.basalt` para el motor de inferencia Caldera, desarrollado por yassinsolim y orientado a GPUs AMD con ROCm/HIP (RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4, con ROCm 7.x+). El paquete agrupa pesos lineales cuantizados en Q8_0, embeddings en BF16, tokenizador y plantilla de chat en un único archivo de 9,3 GB, pensado para GPUs de consumo con 10-12 GB de VRAM.

El modelo base subyacente es Qwen3-8B de Alibaba Qwen, un transformer denso de 8.000 millones de parámetros bajo licencia Apache-2.0. Esta ficha se centra en la distribución Caldera, que no aporta nuevas capacidades respecto al modelo base: su relevancia radica en facilitar el despliegue de un 8B cuantizado en hardware AMD mediante un servidor compatible con la API de OpenAI. No se dispone de datos de rendimiento ni de evaluaciones específicas de esta conversión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B); empaquetado para el motor Caldera |
| Parametros totales | 8B (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible oficialmente para el paquete; la configuración de ejemplo usa max-context 8192 |
| Tipos de cuantizacion | Q8_0 (pesos lineales); embeddings en BF16 |
| Idiomas soportados | No disponibles en la model card de esta conversión |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (bolsa única de 9,3 GB con pesos Q8_0, embeddings BF16, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El paquete no emplea un entrenamiento propio: es una cuantización Q8_0 del modelo base Qwen/Qwen3-8B realizada para el runtime Caldera. Caldera es un motor de inferencia para ROCm/HIP que soporta las generaciones RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 y expone una API compatible con OpenAI. El formato `.basalt` incrusta los metadatos necesarios (tokenizador, plantilla de chat y pesos) en un solo archivo, de modo que el despliegue no requiere conversión adicional ni dependencias externas de tokenizador.

No se ha publicado información sobre la receta de cuantización (calibración, nivel de precisión efectivo de los embeddings movidos a memoria del sistema), ni sobre el entrenamiento del modelo base más allá de lo publicado para Qwen3-8B. La configuración de ejemplo emplea KV cache en fp16, con lo que la memoria total depende de la longitud de contexto configurada.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-8B (capacidades de Qwen3 no verificadas en esta conversión).
- Cuantización Q8_0 mínima sobre pesos lineales, con pérdida de precisión esperable pero limitada.
- Despliegue mediante servidor Caldera con endpoint `/v1/chat/completions` compatible con OpenAI.
- Plantilla de chat y tokenizador embebidos en el archivo `.basalt`.
- Soporte de GPUs AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 (ROCm 7.x+).
- No se documentan en la model card capacidades de tool calling, agentes, visión, audio ni modo de razonamiento adicional.
- La model card no indica idiomas soportados ni capacidades multilingües específicas.

## Casos de uso

- Servidor local compatible con OpenAI: se puede lanzar `basalt serve --config basalt_config.json` y consumir el modelo mediante peticiones HTTP con el formato de OpenAI, lo que facilita integrarlo en aplicaciones existentes sin cambiar el cliente.
- Despliegue en GPUs de consumo AMD: con un archivo de 9,3 GB cabe en GPUs con 10-12 GB de VRAM (RDNA 2/3/4), lo que permite ejecutar un modelo 8B en estaciones de trabajo con gráficas AMD.
- Pruebas de inferencia en laboratorio o entorno de desarrollo: el paquete sirve para validar el motor Caldera con un modelo de tamaño medio y un formato de cuantización Q8_0.
- Integración en pipelines internos con API HTTP: el endpoint de chat permite conectarlo a scripts o herramientas de automatización que hablen el protocolo de OpenAI.
- Evaluación de cuantización: útil para comparar la calidad de Q8_0 frente al modelo base BF16 en tareas de texto, aunque no se publican métricas al respecto.
- Despliegue en entornos donde no se dispone de acceleradores NVIDIA: Caldera está orientado a ROCm/HIP, por lo que cubre escenarios donde CUDA no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima estimada: 10 GB+ según la model card; los embeddings en BF16 pueden residir en memoria del sistema.
- GPUs soportadas: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior.
- Requiere el menor de 10-12 GB de VRAM disponible, lo que encaja en GPUs de consumo AMD de esas generaciones.
- Despliegue mediante el servidor Caldera (`basalt serve`), con API compatible con OpenAI en el puerto configurado (8080 en el ejemplo).
- Configuración de ejemplo: KV cache fp16, contexto máximo 8192; ampliar el contexto incrementa el consumo de VRAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| yassinsolim/Qwen3-8B-Caldera | 8B | No disponible (ejemplo: 8192) | Apache-2.0 | `.basalt` / Caldera (AMD ROCm/HIP) |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Apache-2.0 | safetensors / frameworks estándar |
| Otras cuantizaciones GGUF de Qwen3-8B | 8B | Depende de la conversión | Apache-2.0 | GGUF / llama.cpp, Ollama |
| Versiones cuantizadas AWQ/GPTQ de Qwen3-8B | 8B | Depende de la conversión | Apache-2.0 | safetensors / vLLM, TGI |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Es una conversión cuantizada Q8_0: puede presentar diferencias de calidad frente al modelo base en BF16, sin métricas publicadas que lo cuantifiquen.
- La model card no documenta idiomas soportados, tool calling, agentes ni capacidades multilingües; no deben asumirse.
- El contexto máximo efectivo depende de la configuración del servidor y de la VRAM disponible; el ejemplo usa 8192 tokens.
- El formato `.basalt` es específico de Caldera: no es portable a vLLM, llama.cpp, Ollama ni TGI sin reconvertir los pesos.
- Requiere ROCm 7.x+ y GPUs AMD RDNA 2 o posteriores; no funciona en NVIDIA ni en GPUs AMD más antiguas.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial con las obligaciones de atribución de esa licencia.
- Como cualquier LLM, existe riesgo de alucinación; no hay evaluaciones específicas de esta conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yassinsolim/Qwen3-8B-Caldera
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Motor Caldera: https://github.com/yassinsolim/caldera
