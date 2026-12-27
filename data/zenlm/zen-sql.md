# zenlm/zen-sql

## Resumen

Zen SQL (`zenlm/zen-sql`) es un preset de dominio de 8.190.735.360 parámetros publicado por zenlm, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation, orientado a la redacción de consultas SQL ancladas a un esquema (*schema-grounded*) dentro del ecosistema Zen LM. Se distribuye como repositorio de la librería `transformers` con pesos en `safetensors` y pipeline `text-generation`, con licencia Apache-2.0 y soporte declarado únicamente para inglés.

El punto crítico para evaluarlo es que **no es un modelo entrenado de forma independiente**: pertenece a un grupo de siete repositorios de pesos compartidos (`zen-pro`, `zen-finance`, `zen-legal`, `zen-medical`, `zen-multilingual`, `zen-sql`, `zen-translate`) que reutilizan los mismos pesos base de 8B. Es decir, la especialización en SQL proviene de la configuración del preset y del prompt, no de un ajuste específico verificado por el autor. El tag `qwen3` en Hugging Face sugiere una base de la familia Qwen3, aunque la model card no lo confirma explícitamente.

Su relevancia actual es doble: por un lado, cubre un caso de uso muy demandado (generación de SQL sobre esquemas reales en herramientas de análisis y agentes de datos); por otro, conviene tratarlo como lo que es, un empaquetado de pesos compartidos con 137 descargas y 0 likes, y validar empíricamente cualquier afirmación de calidad antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; los tags de Hugging Face indican `qwen3` y `transformers` (transformer causal para generación de texto) |
| Parámetros totales | 8.190.735.360 (8B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; los pesos se publican en `safetensors` y son compatibles con cuantización posterior (GGUF/AWQ/GPTQ) mediante herramientas externas, no documentadas por el autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (tamaño del repositorio: 16,4 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento. Lo único verificable es que se trata de un modelo de generación de texto de 8.190.735.360 parámetros, cargable con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`, y que los tags de la ficha en Hugging Face apuntan a la familia Qwen3. No se especifican número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni técnicas de optimización como decodificación especulativa o atención lineal.

El aspecto técnico más relevante y, a la vez, la principal advertencia es el mecanismo de **preset de dominio con pesos compartidos**: los siete repositorios del grupo comparten los mismos pesos base de 8B y no son siete modelos especialistas entrenados por separado. En la práctica, esto implica que el comportamiento en tareas SQL depende de la instrucción y del contexto de esquema que se le proporcione, no de un ajuste fino específico. La propia model card recomienda evaluar siempre el SQL generado contra una base de datos de pruebas de solo lectura.

## Capacidades

- Generación de texto en inglés con foco declarado en redacción de consultas SQL ancladas a esquema.
- Generación y completado de código SQL a partir de una descripción en lenguaje natural y un esquema de base de datos.
- Casos de uso de base de datos: consultas de lectura, filtros, agregaciones y uniones sobre tablas definidas en el contexto.
- Capacidad general de generación de texto y código heredada de los pesos base de 8B (no documentada específicamente por el autor).
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la ficha; el resto de idiomas no está declarado.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- **Asistente de consultas para analistas de negocio**: el modelo recibe el esquema de las tablas (columnas, tipos, claves) en el prompt y traduce preguntas en inglés a SQL. Es adecuado porque el preset está explícitamente orientado a SQL anclado a esquema, que es el formato en el que trabajan las herramientas de BI self-service.
- **Autocompletado y generación de SQL en IDE o cuaderno de datos**: integrado en un entorno tipo Jupyter o un editor con el esquema cargado en el contexto, sirve para escribir consultas exploratorias rápidas sin salir del flujo de trabajo.
- **Generación de migraciones y consultas de solo lectura en pipelines de datos**: puede proponer consultas de extracción o transformación que luego se revisan antes de ejecutarse; la model card insiste en validarlas contra una base de datos de prueba de solo lectura.
- **Capa de traducción lenguaje natural a consultas en asistentes internos de datos**: dentro de un chatbot interno, recibe la pregunta del usuario y el esquema y devuelve una consulta que se ejecuta contra un almacén analítico, con revisión humana o validación sintáctica previa.
- **Generación de ejemplos y documentación de consultas**: útil para producir consultas de muestra sobre un esquema dado y documentar patrones de acceso, siempre con revisión manual.
- **Prototipado de agentes de datos**: al ser un preset de ingeniería con pesos de 8B y licencia permisiva, permite montar un prototipo local de agente que traduzca preguntas a SQL antes de comprometerse con un modelo comercial o uno de mayor tamaño.
- **Evaluación comparativa de presets de dominio**: para equipos que quieran medir el efecto real de los presets de pesos compartidos frente a modelos ajustados específicamente, sirve como pieza de control en experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, Spider, BIRD ni ninguna otra métrica de evaluación de SQL.

## Requisitos de hardware

- **VRAM estimada para inferencia** (8,19B parámetros):
  - FP16/BF16: en torno a 16-17 GB de VRAM, más el espacio para la caché KV, que depende de la longitud de contexto (no disponible).
  - Cuantización a 8 bits: aproximadamente 9-10 GB.
  - Cuantización a 4 bits: aproximadamente 5-6 GB.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o A6000 para ejecución en precisión completa; una RTX 4090 (24 GB) permite cargar los pesos en FP16 con margen ajustado según la longitud de contexto.
- **Consumer GPU**: sí, cabe en RTX 3090/4090 (24 GB) en FP16 y en GPU de 8-12 GB si se cuantiza a 4 u 8 bits. Nótese que el repositorio ocupa 16,4 GB en disco, lo que hace inviable cargarlo en precisión completa en tarjetas de menos de 16 GB sin cuantizar.
- **Opciones de despliegue**: `transformers` con `device_map="auto"` (documentado en la model card), `text-generation-inference` (el tag `text-generation-inference` está presente en la ficha), y, de forma indirecta, `vLLM`, `llama.cpp` u `Ollama` siempre que se convierta a los formatos correspondientes o se carguen los `safetensors`; el autor no documenta procedimientos para estas herramientas.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

La información disponible no permite construir una comparativa fiable con números: el autor no publica benchmarks ni datos de entrenamiento, y el modelo reutiliza pesos base de 8B compartidos con otros seis repositorios del mismo grupo. Los candidatos razonables de comparación serían otros modelos de 8B orientados a SQL anclado a esquema, pero no se dispone de sus fichas en esta información, por lo que no se incluyen datos de terceros.

| Criterio | zenlm/zen-sql | Resto de presets del grupo (`zen-pro`, `zen-finance`, `zen-legal`, `zen-medical`, `zen-multilingual`, `zen-translate`) |
|---|---|---|
| Parámetros | 8.190.735.360 | Los mismos pesos base de 8B |
| Contexto | No disponible | No disponible |
| Especialización declarada | SQL anclado a esquema | Otras tareas de dominio |
| Licencia | Apache-2.0 | Apache-2.0 |
| Entrenamiento independiente | No (pesos compartidos) | No (pesos compartidos) |
| Evaluación publicada | No disponible | No disponible |

Para alternativas fuera del grupo, indíquese «no disponible» en esta información.

## Limitaciones y advertencias

- **No es un especialista entrenado**: los siete repositorios del grupo comparten los mismos pesos base de 8B, de modo que el comportamiento en SQL depende del prompt y del esquema aportado, no de un ajuste específico. Cualquier expectativa de un modelo afinado en SQL no verificada en una evaluación propia es infundada.
- **Riesgo de SQL incorrecto y de alucinación de esquema**: como todo modelo generativo de código, puede inventar tablas o columnas, elegir tipos incorrectos o producir consultas semánticamente erróneas. La model card recomienda validar siempre contra una base de datos de pruebas de solo lectura; conviene añadir validación sintáctica y revisión humana antes de ejecutar en producción.
- **Solo inglés**: la ficha declara únicamente `en`; las preguntas en castellano u otros idiomas no están soportadas oficialmente.
- **Contexto no documentado**: no se indica la longitud máxima de contexto, dato relevante porque las tareas de SQL anclado a esquema consumen muchos tokens al incluir DDL y muestras de datos.
- **Sesgos**: no hay información publicada sobre sesgos del modelo ni sobre la composición de los datos de entrenamiento, por lo que no pueden descartarse sesgos heredados de los pesos base.
- **Licencia Apache-2.0**: permite uso comercial y modificación con obligaciones de atribución y aviso de cambios; deben respetarse el `LICENSE` y el `NOTICE` del repositorio.
- **Adopción muy baja**: 137 descargas y 0 likes en el momento de la consulta; no existe evidencia comunitaria publicada de calidad en producción.
- **Embalaje de 16,4 GB**: el repositorio completo pesa 16,4 GB, lo que condiciona los requisitos de disco y de VRAM para cargarlo sin cuantizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenlm/zen-sql
- Sitio del proyecto Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog del proyecto: https://blog.zenlm.io
- Página de papers: https://papers.zenlm.io
- Colección Zen SQL en Hugging Face: https://huggingface.co/collections/zenlm/zen-sql-database-queries
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil de la CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador (Zach Kelling): https://www.linkedin.com/in/zeekay/
