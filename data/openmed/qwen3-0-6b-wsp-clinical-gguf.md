# OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF

## Resumen

OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF es la version cuantizada en formato GGUF de un modelo derivado de Qwen3-0.6B mediante *weight-space programming* (WSP), una tecnica de edicion de pesos sin entrenamiento adicional. Lo desarrolla OpenMed, un proyecto que publica modelos y herramientas abiertas para texto clinico y biomedico ejecutables en hardware propio. El modelo parte de Qwen3-0.6B de Alibaba (Apache-2.0) y modifica directamente las proyecciones de salida de cinco cabezas de atencion en cuatro capas (capa 20 cabezas 10 y 11, capa 21 cabeza 9, capa 23 cabeza 5, capa 24 cabeza 10), dejando el resto de pesos intactos.

El problema que aborda es concreto: Qwen3-0.6B original tiende a copiar el marcador de posicion `<letter>` del prompt de examen en lugar de emitir una letra de respuesta, lo que invalida buena parte de sus respuestas en tareas de opcion multiple. La edicion de pesos corrige ese comportamiento: segun la model card, en el test completo MedQA-USMLE (1.273 preguntas), Qwen3-0.6B original acierta un 15,2% y copia el marcador en 768 casos, mientras que los pesos WSP en BF16 alcanzan un 37,5%. El archivo cuantizado Q4_K_M evaluado con llama.cpp obtiene un 35,4% (451 aciertos) con una sola copia del marcador.

Su relevancia actual radica en que demuestra que la edicion de pesos sobrevive a la cuantizacion a 4 bits en un modelo de 0,6B parametros, con un archivo de solo 484 MB que cabe en hardware muy modesto. El contexto de 16.384 tokens configurado en el ejemplo de llama-server y la licencia Apache-2.0 facilitan la experimentacion local. El modelo esta pensado para investigacion sobre edicion de modelos y evaluacion, no para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B con edicion de pesos en 5 cabezas de atencion) |
| Parametros totales | 751.632.384 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo de llama-server (no se especifica el maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (484 MB), Q8_0 (805 MB), F16 (1,51 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 0,6B parametros derivado de Qwen3-0.6B. La intervencion consiste en editar las proyecciones de salida de cinco cabezas de atencion repartidas en cuatro capas: capa 20 (cabezas 10 y 11), capa 21 (cabeza 9), capa 23 (cabeza 5) y capa 24 (cabeza 10). Todos los demas pesos provienen sin cambios de Qwen3-0.6B. Se trata de una edicion directa en el espacio de pesos, sin etapas de entrenamiento, RLHF ni DPO documentadas.

La model card indica que el efecto de la edicion se verifico en cada archivo cuantizado leyendo de nuevo las cabezas editadas. El modelo genera primero un razonamiento (campo `reasoning_content` en llama-server) y despues la respuesta (campo `content`), y esta disenado para producir una ultima linea con el formato `Answer: X`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento previo a la respuesta.
- Resolucion de preguntas de opcion multiple de tipo examen clinico (MedQA-USMLE, MedMCQA, MMLU), emitiendo la letra de respuesta en una linea final con formato fijo.
- Razonamiento de cadena en el propio proceso de generacion: la model card usa un limite de hasta 11.500 tokens nuevos por pregunta.
- Conversacion basica (tag `conversational`) mediante plantilla de chat propia avec `--jinja`.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo en clientes existentes.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion sobre edicion de modelos: reproducir la evaluacion de weight-space programming comparando el Q4_K_M frente al modelo base y al WSP en BF16, con resultados documentados de 35,4% frente a 15,2% en MedQA-USMLE.
- Evaluacion de sobreviviencia de la edicion tras cuantizacion: leer las cabezas editadas de cada archivo GGUF y comparar el rendimiento entre Q4_K_M, Q8_0 y F16 para estudiar como degrada una intervencion de pesos a 4 bits.
- Prototipado local de examenes medicos de opcion multiple: usar llama-server con el prompt de examen de la model card para probar pipelines de calificacion basados en la ultima linea `Answer: X`.
- Docencia e investigacion en informatica clinica: demostrar sobre hardware de consumo las limitaciones de un modelo de 0,6B en tareas clinicas y por que un modelo base (15,2%) frente a una edicion dirigida (37,5%) cambia el comportamiento en evaluaciones estandarizadas.
- Integracion en clientes OpenAI: levantar llama-server en el puerto 8080 y consumir los endpoints compatibles desde aplicaciones existentes para experimentar con respuestas con razonamiento separado de `reasoning_content` y respuesta final en `content`.
- Experimentos de muestreo y prompt: la model card documenta una configuracion de muestreo concreta (temperatura 0,6, top-p 0,95, top-k 20, presence-penalty 1,5) que sirve como punto de partida reproducible para comparar variantes de prompts de examen.
- Benchmarking reproducible en local: usar el Q4_K_M de 484 MB para ejecutar las 1.273 preguntas del conjunto de test MedQA-USMLE en paralelo (8 peticiones) sin depender de infraestructura de GPU grande.

## Benchmarks y rendimiento

Los resultados disponibles provienen de la model card del autor. Evaluacion sobre las 1.273 preguntas del conjunto de test MedQA-USMLE 4-options (GBaker/MedQA-USMLE-4-options), un muestreo por pregunta con semilla 0, hasta 11.500 tokens nuevos en llama.cpp para la fila de Q4_K_M y hasta 32.768 en vLLM para las filas de la model card de origen.

| Pesos | Aciertos | Copia el marcador `<letter>` | Sin linea calificable | Cortado por limite de tokens |
|---|---:|---:|---:|---:|
| qwen3-0.6b-wsp-clinical-q4_k_m.gguf | 451 (35,4%) | 1 | 2 (0,2%) | 0 |
| WSP Clinical, BF16 (model card de origen) | 477 (37,5%) | 0 | 0,2% | 0 |
| Qwen3-0.6B original (model card de origen) | 194 (15,2%) | 768 | 60,4% | 0 |

El autor advierte de que el Q4_K_M se ejecuto con llama.cpp y 11.500 tokens nuevos, mientras que las ejecuciones de referencia usaron vLLM y hasta 32.768 tokens, por lo que la lectura adecuada es que el efecto de la edicion sobrevive en el archivo mas pequeno, no que sea una puntuacion nueva comparable. No hay datos publicados de otros benchmarks (HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 484 MB para los pesos Q4_K_M, 805 MB para Q8_0 y 1,51 GB para F16, mas la memoria de la cache KV para 16.384 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre para Q4_K_M; el modelo esta pensado para ejecucion local en CPU u hardware modesto mediante llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, integradas con memoria compartida), e incluso en CPU.
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor con `-hf OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF:Q4_K_M --jinja -c 16384`), Ollama y cualquier otro runtime GGUF.
- Latencia y throughput: no se publican mediciones. La evaluacion completa de 1.273 preguntas se ejecuto con 8 peticiones en paralelo y hasta 11.500 tokens nuevos por respuesta, pero no se indican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA-USMLE | Licencia | Formato |
|---|---|---|---|---|---|
| OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF (Q4_K_M) | 0,75B | 16.384 (ejemplo) | 35,4% (1.273 preguntas) | Apache-2.0 | GGUF |
| OpenMed/Qwen3-0.6B-WSP-Clinical (BF16) | no disponible (mismo base) | no disponible | 37,5% (1.273 preguntas) | Apache-2.0 | no disponible |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en la informacion proporcionada | 15,2% (1.273 preguntas) | Apache-2.0 | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto explicito: investigacion sobre edicion de modelos y evaluacion. La model card indica que no es apta para uso clinico.
- Solo ingles: el modelo esta etiquetado unicamente con `en`.
- Rendimiento limitado: un 35,4% en MedQA-USMLE refleja las limitaciones de un modelo de 0,6B parametros; no debe usarse como fuente de consejo medico.
- Formato de salida fragil: la evaluacion depende de que la ultima linea tenga el formato `Answer: X`; respuestas sin linea calificable cuentan como error (2 casos en el Q4_K_M).
- La evaluacion publicada usa un unico muestreo por pregunta (semilla 0) y un ajuste de muestreo concreto, por lo que los resultados pueden variar con otra configuracion.
- La cuantizacion Q4_K_M reduce ligeramente el acierto respecto al BF16 de origen (35,4% frente a 37,5%), segun los propios datos del autor.
- Riesgo de alucinacion esperable en un modelo de este tamano en dominios clinicos; no se describen salvaguardas adicionales.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe expresamente el uso clinico.
- No se documenta soporte de tool calling ni de agentes.

## Enlaces

- Modelo GGUF: https://huggingface.co/OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF
- Modelo base (WSP Clinical): https://huggingface.co/OpenMed/Qwen3-0.6B-WSP-Clinical
- Modelo original: https://huggingface.co/Qwen/Qwen3-0.6B
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed (GitHub): https://github.com/maziyarpanahi/openmed
- X / Twitter de OpenMed: https://x.com/OpenMed_AI
- Conjunto de evaluacion MedQA-USMLE: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
