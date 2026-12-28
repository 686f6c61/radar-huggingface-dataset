# sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-550-best

## Resumen

RUA-Compiler-Qwen3.5-9B-V8-550-best es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B orientado a robótica y, más concretamente, a la compilación de instrucciones en llamadas a herramientas (tool-use) dentro del entorno de simulación RoboTwin. Lo publica el usuario de Hugging Face sniper-qian bajo licencia Apache 2.0, con pipeline declarado "robotics".

El modelo parte de Qwen3.5-9B (9.409.813.744 parámetros según los metadatos del Hub) y se ha entrenado sobre 450 demostraciones internas y 100 demostraciones oficiales de Fast-RUA, con el codificador visual congelado, en precisión BF16 y con tamaño de lote global de 64. El checkpoint destacado ("best", paso 160, época 2 de una ejecución de diez épocas) es el que obtuvo la menor pérdida de tokens de validación (0,45087179), medida sobre 22.377 tokens supervisados en 174 decisiones.

Su relevancia es acotada pero específica: propone una formulación de "compilador" de instrucciones robóticas a llamadas de herramienta evaluable mediante predicción de siguiente llamada, lo que resulta útil para investigadores que trabajan en agentes robóticos con modelos de lenguaje de ~9B. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta resultados de bucle cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B (tipo `qwen3_5` según los tags del Hub), que actúa como política de lenguaje y planificación de llamadas a herramienta; el codificador visual del modelo base se mantiene congelado durante el ajuste, por lo que las capacidades visuales no se especializan en este checkpoint. Los detalles de capas, atención, cabezas y mecanismo de contexto no aparecen en la información disponible.

El entrenamiento se realizó en BF16 con lote global de 64, sobre 450 demostraciones internas y 100 demostraciones oficiales del conjunto Fast-RUA. La card indica diez épocas; el checkpoint publicado corresponde a la época 2 (paso 160) y se eligió por minimizar la pérdida de tokens de validación (0,45087179), calculada sobre 22.377 tokens supervisados repartidos en 174 decisiones extraídas de una demostración completa y 29 prefijos auditados. La métrica de selección es la predicción de la siguiente llamada (next-call prediction); el éxito en bucle cerrado se evalúa por separado y no se reporta en la información disponible. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Compilación de instrucciones de tarea robótica en secuencias de llamadas a herramientas (tool calling) compatibles con el entorno RoboTwin / Fast-RUA.
- Predicción del siguiente paso de llamada a herramienta a partir de prefijos de una demostración auditable.
- Procesamiento multimodal ligado al modelo base Qwen3.5-9B, aunque con el codificador visual congelado (el grado de capacidades visuales tras el ajuste no está documentado).
- Capacidades de conversación, razonamiento y generación de código heredadas del modelo base; no se aportan métricas específicas de estas competencias en este fine-tune.
- Soporte de agentes y razonamiento multi-paso en la medida en que el modelo base lo soporte; la model card no lo cuantifica.
- Idiomas: no disponible explícitamente; se asume el conjunto de idiomas del modelo base, pero no se detalla en la información proporcionada.
- No se documentan modos especiales como "thinking mode", audio u otras modalidades.

## Casos de uso

- Investigación en agentes robóticos de manipulación: usar el modelo como planificador que traduce una instrucción en lenguaje natural en una secuencia de llamadas a herramientas de bajo nivel, evaluando la precisión de la siguiente llamada contra las 174 decisiones de validación descritas (22.377 tokens supervisados).
- Benchmarking de compiladores de instrucciones: comparar este checkpoint frente al Qwen3.5-9B sin ajustar sobre el conjunto Fast-RUA para medir cuánto mejora la predicción de llamadas tras el fine-tune con 550 demostraciones.
- Experimentos de congelación de codificador visual: al haberse congelado el codificador, el modelo sirve como referencia para estudiar si el ajuste puro de la torre de lenguaje basta para tareas de robótica en las que la observación visual es secundaria.
- Integración en entornos de simulación RoboTwin: el modelo puede alimentar la política de alto nivel que decide la siguiente acción/herramienta mientras un controlador de bajo nivel ejecuta el movimiento, aprovechando las etiquetas de herramienta explícitas.
- Evaluación de checkpoints: usar este checkpoint "best" (paso 160, pérdida 0,45087179) junto con el checkpoint final 800 publicado por el autor para analizar la relación entre pérdida de validación y éxito en bucle cerrado.
- Base para fine-tuning adicional en dominios robóticos concretos: al estar bajo Apache 2.0 y publicarse en safetensors, puede reajustarse con datasets propios de instrucciones-llamadas sin restricciones de licencia adicionales.
- Prototipos de generación de código de control robótico: aprovechar las capacidades de Qwen3.5-9B en código para producir scripts de llamada a herramientas y validarlos con la métrica de next-call del propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico reportado es la pérdida de tokens de validación del checkpoint 160 (0,45087179), calculada sobre 22.377 tokens supervisados en 174 decisiones de una demostración y 29 prefijos auditados. No se incluyen resultados de bucle cerrado ni de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-19 GB en BF16 para el modelo completo (9.409.813.744 parámetros × 2 bytes), coherente con un repositorio de 18,8 GB. En cuantizaciones de 8 bits bajaría a ~10 GB y en 4 bits a ~5,5-6 GB, si bien no se publican variantes cuantizadas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para inferencia en BF16 sin restricciones; también válidas GPUs de 24 GB (RTX 4090, A5000, L4 con algo de margen) si se usa cuantización de 8 bits o se reparte carga.
- Cabe en GPU de consumo: sí, en RTX 4090 / RTX 3090 (24 GB) en BF16 justo por margen de memoria, y con holgura en cuantización de 8 o 4 bits; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: al publicarse solo en safetensors con arquitectura `qwen3_5`, los servidores viables son vLLM, TGI y Transformers de Hugging Face; llama.cpp u Ollama requerirían convertir manualmente los pesos a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño de contexto en memoria: depende del contexto real de Qwen3.5-9B, que no se detalla en la información disponible; con 8-16 GB adicionales de VRAM para KV cache se cubren ventanas de decenas de miles de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUA-Compiler-Qwen3.5-9B-V8-550-best | 9,41 B | no disponible | Compilación de instrucciones a tool-use robótico (RoboTwin) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (modelo base) | ~9 B | no disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face, ampliamente descargado |
| RUA-Compiler-Qwen3.5-9B-V8-550 (checkpoint 800) | 9,41 B | no disponible | Mismo ajuste, última época | Apache 2.0 | Hugging Face (tag de revisión publicado por el autor) |
| Compiladores Fast-RUA originales | no disponible | no disponible | Pares instrucción-demostración en RoboTwin usados como datos | no disponible | Repositorio del autor / datos oficiales Fast-RUA |

No se conocen en la información disponible otros modelos comparables de la misma tarea (compiladores de instrucciones a llamadas de herramienta para RoboTwin) que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo se ha entrenado sobre un conjunto muy reducido (550 demostraciones: 450 internas y 100 oficiales de Fast-RUA). La validación se realiza sobre una sola demostración completa y 29 prefijos, lo que limita la generalización y puede sobreajustar a las tareas presentes.
- La métrica de selección es la pérdida de tokens de validación y la precisión de "siguiente llamada"; el éxito en bucle cerrado no se reporta y, según la propia card, se evalúa por separado. No se puede asumir que un buen valor de pérdida se traduzca en ejecución robótica correcta.
- El codificador visual está congelado: tareas que requieran interpretación visual fina pueden degradarse respecto al modelo base. Además, no se especifica si el fine-tune introduce regresiones en las capacidades generales de Qwen3.5-9B.
- Riesgo de alucinación en la selección de herramientas o argumentos no presentes en el entorno; al ser un modelo ajustado para un dominio concreto, es probable que generalice mal fuera de RoboTwin/Fast-RUA.
- El repositorio tiene 0 descargas y 0 likes; no hay terceros que confirmen el comportamiento en producción.
- Idiomas soportados no documentados: si se despliega en producción multilingüe, conviene verificar el comportamiento más allá del conjunto de entrenamiento (probablemente en inglés, dado que el dataset RoboTwin y las demostraciones suelen estar en inglés).
- La licencia Apache 2.0 permite uso comercial, pero es obligatorio conservar el aviso de licencia y el archivo LICENSE del modelo base; conviene revisar también la licencia de Qwen/Qwen3.5-9B y la de los datos Fast-RUA.
- El autor publica varios checkpoints (160 y 800 en el mismo repo V8-550); fijar la revisión exacta (por ejemplo, el commit indicado en la card) para reproducibilidad.
- No se documentan cuantizaciones oficiales; cualquier versión GGUF o de 4/8 bits sería una conversión de terceros no validada por el autor.
- No se detalla la ventana de contexto efectiva del modelo ajustado; en tareas de planificación robótica con historiales largos conviene verificarla empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-550-best
- Checkpoint final 800 (mismo espacio, rama/commit): https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-550/tree/3b9d1800312fefedd04852a583d09f1b1cac544f
- Historial de validación: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-550/blob/3b9d1800312fefedd04852a583d09f1b1cac544f/metrics/validation.csv
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo de checksums: SHA256SUMS (en el repositorio)
- Archivo de licencia: LICENSE (en el repositorio)
