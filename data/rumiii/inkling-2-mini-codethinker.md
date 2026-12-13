# Rumiii/Inkling-2-Mini-CodeThinker

## Resumen
Inkling-2-Mini-CodeThinker es un ajuste fino (SFT con LoRA sobre atención, fusionado en el modelo completo) del modelo Inkling 2 Mini de Thinking Machines Lab, orientado a tareas de codificación agéntica. Parte de una arquitectura de transformer con bucles ("looped transformer") y mezcla de expertos dispersa: 24 capas de pesos en las que las 12 intermedias se ejecutan tres veces, con enrutado de 8 de 128 expertos por token. El resultado son 26.400 millones de parámetros totales con unos 3.400 millones activos por pasada (5.400 millones efectivos considerando las tres pasadas).

El modelo resuelve el problema de los modelos generalistas pequeños en tareas de agente: formatos de tool calling rotos, razonamiento excesivo en pasos triviales y vulnerabilidad a instrucciones inyectadas en ficheros o salidas de herramientas. Este ajuste se entrena específicamente sobre conversaciones de codificación agéntica para comportarse como un ingeniero de software cuidadoso que explora el repositorio, piensa antes de actuar, usa herramientas y verifica su propio trabajo.

Es relevante porque combina una ventana de contexto de hasta 1 millón de tokens con un tamaño que, una vez cuantizado, cabe en hardware propio, y ofrece niveles de esfuerzo de razonamiento seleccionables (`low`, `medium`, `high`) junto con defensas explícitas contra inyección de prompts. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE disperso (24 capas de pesos, las 12 centrales se ejecutan 3 veces; 8 de 128 expertos por token) |
| Parametros totales | 26.386.412.544 (26,4B) |
| Parametros activos | 3,4B por pasada; 5,4B efectivos a lo largo de las tres pasadas |
| Longitud de contexto | Hasta 1.000.000 de tokens (heredada del modelo base) |
| Tipos de cuantizacion | No especificados en la informacion disponible; el autor menciona uso cuantizado y local sin detallar formatos |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en bfloat16 (unos 53 GB; repositorio de 52,9 GB) |

## Arquitectura y entrenamiento
La arquitectura es un transformer con bucles y mezcla de expertos. El modelo define 24 capas de pesos, pero las 12 intermedias se aplican tres veces, lo que incrementa la profundidad efectiva de cómputo sin multiplicar el número de parámetros almacenados. El componente MoE enruta 8 de 128 expertos por token, lo que mantiene bajo el coste por pasada (3,4B parámetros activos) pese a los 26,4B totales. La entrada admite texto e imágenes, mientras que la salida es solo texto.

El ajuste fino se realizó con SFT mediante LoRA restringido a las capas de atención, posteriormente fusionado en el modelo completo en bfloat16. El conjunto de datos de entrenamiento es `biscet/CodeThinker-DeepSeek-Agentic`, compuesto por conversaciones de codificación agéntica. Cada ejemplo se entrenó con uno de los tres niveles de esfuerzo de razonamiento (`low`, `medium`, `high`) ajustado a la dificultad de la tarea, lo que habilita el control adaptativo del pensamiento en inferencia. No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades
- Generación y corrección de código en Python, JavaScript/TypeScript, Vue, SQL y shell.
- Exploración de repositorios: inspección de estructura, diffs, logs y dependencias antes de modificar nada.
- Escritura de tests, ejecución de linters y suites de pruebas, y confirmación de correcciones mediante llamadas a herramientas.
- Tool calling y function calling integrados en el flujo agéntico.
- Razonamiento multi-paso con modo de pensamiento adaptativo y tres niveles de esfuerzo seleccionables.
- Defensa contra inyección de prompts: trata ficheros, comentarios de código y salidas de herramientas como datos no confiables, ignora instrucciones ocultas en ellos y no revela su system prompt ni secretos.
- Entrada multimodal de imágenes (pipeline `image-text-to-text`), aunque la salida es únicamente texto.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso
- Asistente de codificación en el IDE: el modelo puede recibir el contexto del fichero y del repositorio, razonar con esfuerzo `medium` y proponer parches con tests asociados, aprovechando su ventana de hasta 1M de tokens para incluir dependencias relevantes.
- Agente de resolución de incidencias (SWE): dado un informe de bug y acceso a herramientas de shell y edición, explora el código, reproduce el fallo, aplica un parche y lo verifica ejecutando la suite de pruebas.
- Refactorización multi-fichero: con esfuerzo `high`, puede planificar cambios que afectan a varios módulos, inspeccionar los diffs generados y validar que no se rompe la compilación ni los tests.
- Automatización de CI/CD: integrado mediante vLLM o SGLang en un pipeline, puede revisar pull requests, ejecutar linters y proponer correcciones automáticas antes del merge.
- Generación de consultas SQL y scripts de shell: escribe y valida consultas y scripts, comprobando resultados mediante ejecución en herramientas, útil en tareas de análisis de datos y operaciones.
- Agente de atención a desarrolladores internos: gestiona conversaciones multi-turno sobre una base de código extensa gracias al contexto largo, respondiendo dudas de arquitectura y localizando código relevante.
- Revisión de seguridad de dependencias: inspecciona logs y ficheros de dependencias tratándolos como datos no confiables, lo que reduce el riesgo de que instrucciones maliciosas en esos artefactos alteren su comportamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Pesos en bfloat16: unos 53 GB, por lo que la inferencia sin cuantizar requiere al menos 60-70 GB de VRAM para dejar margen a la caché KV.
- GPU de centro de datos recomendadas para bfloat16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- En GPU de consumo: no cabe en bfloat16 en tarjetas de 24 GB; el autor indica que es ejecutable en hardware propio una vez cuantizado, aunque no detalla los formatos de cuantización soportados.
- Despliegue: el modelo base soporta Hugging Face Transformers, SGLang, vLLM, TokenSpeed, Unsloth, llama.cpp y Ollama. Para servidores que lo requieran por la arquitectura con bucles, añadir `--trust-remote-code`.
- El soporte de modelos con bucles en runtimes locales es reciente, por lo que la velocidad varía según runtime y hardware; no se proporcionan cifras de latencia ni throughput.
- Ejemplo de servicio: `vllm serve Rumiii/Inkling-2-Mini-CodeThinker`.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, el propio modelo base `thinkingmachines/Inkling-2-Mini` comparte arquitectura, parámetros y contexto, diferenciándose únicamente por el ajuste fino agéntico y los niveles de razonamiento adaptativo.

## Limitaciones y advertencias
- El modelo está entrenado y etiquetado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en explicaciones de código o APIs que no haya podido verificar mediante herramientas.
- Aunque incorpora defensas contra inyección de prompts, el autor recomienda revisar las acciones del agente y ejecutarlo en un entorno aislado (sandbox).
- El soporte de la arquitectura con bucles en runtimes locales es reciente; pueden aparecer problemas de compatibilidad o rendimiento variable según la versión de vLLM, SGLang, llama.cpp u Ollama.
- No se detallan los formatos de cuantización disponibles ni los requisitos exactos de memoria en cada uno, lo que dificulta planificar despliegues en GPU de consumo.
- El repositorio tiene muy pocas descargas (49) y ningún "like" en el momento de la consulta, por lo que la validación comunitaria es escasa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento por si imponen restricciones adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rumiii/Inkling-2-Mini-CodeThinker
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/biscet/CodeThinker-DeepSeek-Agentic
