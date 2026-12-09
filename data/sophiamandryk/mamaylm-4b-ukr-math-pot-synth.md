# sophiamandryk/mamaylm-4b-ukr-math-pot-synth

## Resumen

mamaylm-4b-ukr-math-pot-synth es un ajuste fino mediante QLoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por sophiamandryk en el contexto del curso de IA de la UCU (Homework 4, 2026). El modelo resuelve problemas de matematicas de quinto grado en ucraniano mediante la estrategia program-of-thought: genera un plan breve y un programa Python que almacena el resultado en la variable `answer`, que posteriormente se ejecuta fuera del modelo (uso de herramienta). No calcula la respuesta directamente en texto, sino que delega el calculo en un interprete externo.

El modelo parte de la arquitectura Gemma 3 de Google (multimodal image-text-to-text) con 4.300.079.472 parametros totales, adaptada al ucraniano por INSAIT-Institute. El ajuste LoRA (r=16, alpha=16) se aplico sobre todas las proyecciones de atencion y MLP del modelo de lenguaje, manteniendo congelado el tower de vision, durante 2 epocas con una unica GPU NVIDIA T4 en Kaggle.

Su relevancia es acotada pero especifica: demuestra una receta reproducible de destilacion desde un modelo profesor (Qwen3-4B) hacia un modelo base multilingue mas pequeno, con filtrado estricto de datos sinteticos por ejecucion de codigo y verificacion contra la respuesta gold. El repositorio es de tamano 8,6 GB y la model card no publica aun resultados de validacion (las tres filas de la tabla aparecen como TODO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), con tower de vision congelado durante el ajuste |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max length 1536) |
| Tipos de cuantizacion | base entrenado en 4 bits; no se publican otros formatos |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre MamayLM-Gemma-3-4B-IT-v1.0, que a su vez es un fine-tune en ucraniano de Gemma 3 4B. La adaptacion LoRA tiene rango 16, alpha 16, dropout 0 y se aplica a todas las proyecciones de atencion y MLP del modelo de lenguaje; el tower de vision permanece congelado. El entrenamiento se realizo con Unsloth sobre la base cuantizada en 4 bits, 2 epocas, learning rate 0,0002 con schedule coseno, warmup del 5%, batch efectivo de 16, longitud maxima de 1536 tokens y calculo de la perdida unicamente sobre los tokens del asistente. Todo el proceso cupo en una NVIDIA T4 de Kaggle.

Los datos de entrenamiento son 7.781 conversaciones con tres fuentes: 5.562 sinteticas, 2.218 de profesor y 1 de profesor con pista. Las soluciones del profesor provienen de Qwen3-4B (sin modo thinking) sobre 1.144 problemas del `train.csv` de la competicion, con 4 muestras a temperatura 0,7 por problema; solo se conservaron las que, tras ejecutar el codigo Python, producian la respuesta gold (maximo 2 por problema). Para los problemas sin ninguna muestra correcta se genero una variante con pista (se mostraba la respuesta gold al profesor y se le exigia escribir codigo que la computara, rechazando respuestas hardcodeadas). Los problemas sinteticos fueron redactados por Qwen3-4B a partir de ejemplos de entrenamiento y se aceptaron solo si al menos 3 de 4 programas de Qwen3 coincidian y una cadena de pensamiento independiente del mismo modelo daba la misma respuesta; ademas se eliminaron enunciados identicos a los de validacion o test. No se usaron modelos propietarios ni datos de test.

## Capacidades

- Generacion de texto conversacional en ucraniano, heredada del modelo base IT.
- Razonamiento matematico mediante program-of-thought: produce un plan y un programa Python con el resultado en la variable `answer`.
- Uso de herramienta externa: el codigo generado se ejecuta fuera del modelo para obtener la respuesta numerica.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque el tower de vision no se ajusto y la model card no documenta tareas visuales especificas.
- Resolucion de problemas de enunciado verbal de matematicas de quinto grado (aritmetica, proporciones, problemas con historia).
- No se documenta soporte de function calling generico, agentes multi-paso ni modo thinking en la model card.

## Casos de uso

- Evaluacion academica de recetas de destilacion: sirve como referencia reproducible para comparar destilacion con filtrado por ejecucion de codigo frente a ajuste supervisado clasico en un modelo de 4B.
- Generacion de ejercicios de matematicas en ucraniano: el modelo puede producir planes y programas para problemas de nivel escolar, utiles en plataformas educativas que verifiquen resultados por ejecucion.
- Pipeline de resolucion automatica con sandbox de codigo: integrar el modelo con un ejecutor Python aislado permite obtener respuestas verificables en lugar de texto libre, reduciendo errores aritmeticos.
- Investigacion en program-of-thought multilingue: permite estudiar como se transfiere la capacidad de razonamiento por codigo a un idioma de recursos medios como el ucraniano.
- Prototipado de tutoria matematica: con prompts en ucraniano, el modelo puede descomponer un problema en pasos y mostrar el codigo que lo resuelve, lo que facilita la revision por parte del estudiante.
- Base para nuevos ajustes LoRA: al ser un adaptador pequeno sobre MamayLM-Gemma-3-4B-IT, sirve como punto de partida para tareas de matematicas en otros grados o dominios dentro del mismo idioma.
- Generacion de datos sinteticos verificables: el esquema de aceptacion por ejecucion y consenso entre muestras es reutilizable para crear datasets de matematicas con garantia de correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de precision en validacion (382 filas del `train.csv`, estratificadas por habilidad) con tres configuraciones —base con mejor prompting, este modelo en greedy y este modelo con self-consistency—, pero las tres celdas figuran como TODO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (4,3B parametros), en FP16 requeriria aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y KV cache; en 4 bits, alrededor de 2,5-3 GB para pesos.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA T4 (16 GB), lo que sugiere que la inferencia en 4 bits cabe en GPUs de gama media.
- GPU de consumo: previsiblemente cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 24 GB en cuantizaciones de 4 u 8 bits; no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints_compatible segun los tags; llama.cpp, Ollama o vLLM no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mamaylm-4b-ukr-math-pot-synth | 4,3B | no disponible | LoRA program-of-thought en ucraniano | gemma | Hugging Face (0 descargas) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | ~4,3B | no disponible | Modelo base IT en ucraniano | gemma | Hugging Face |
| Qwen3-4B | ~4B | no disponible | Modelo profesor usado para destilar datos | no disponible en esta ficha | Hugging Face |

La comparacion de rendimiento con alternativas no esta disponible porque la model card no publica metricas propias ni del modelo base en esta tarea.

## Limitaciones y advertencias

- La model card no publica ninguna metrica de validacion: las tres filas de la tabla de precision estan marcadas como TODO, por lo que no hay evidencia cuantitativa del rendimiento del ajuste.
- El modelo esta especializado en problemas de matematicas de quinto grado en ucraniano; fuera de ese dominio o idioma su comportamiento no esta documentado.
- Depende de un ejecutor Python externo: sin sandbox de ejecucion el modelo no produce la respuesta final, solo el codigo. Ejecutar codigo generado requiere aislamiento para evitar riesgos de seguridad.
- Riesgo de alucinacion en el plan o en el codigo: el filtrado de datos reduce pero no elimina programas incorrectos o no ejecutables.
- Sesgos: al entrenarse con problemas sinteticos generados por Qwen3-4B, puede heredar los sesgos de distribucion y estilo de ese modelo profesor.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google para Gemma, que imponen restricciones de uso aceptable y obligaciones de atribucion; conviene revisarlos antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto academico sin validacion externa.
- El ajuste congela el tower de vision, por lo que las capacidades multimodales no se han adaptado a la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sophiamandryk/mamaylm-4b-ukr-math-pot-synth
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Codigo del proyecto: https://github.com/Sophiamandryk/hw4-ukr-math
