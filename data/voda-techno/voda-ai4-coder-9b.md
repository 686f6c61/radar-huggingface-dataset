# VoDa-Techno/VoDa-AI4-Coder-9b

## Resumen

VoDa-AI4-Coder-9b es un modelo de lenguaje especializado en generación y edición de código, publicado por VoDa-Techno bajo licencia Apache 2.0. Se distribuye principalmente en formato GGUF para su ejecución local mediante Ollama, y está orientado a tareas de programación en Python, JavaScript/TypeScript, Go, Rust, Java, C#, SQL y shell, así como a flujos agénticos con llamada a herramientas (sistema de ficheros, terminal, navegador y búsqueda web). El modelo se presenta con soporte nativo de ruso e inglés, con especial énfasis en respuestas técnicas en ruso sin interpolaciones en inglés.

La información disponible presenta una discrepancia relevante: la model card describe el modelo como un "9b" dentro de una familia que incluye variantes de 4b y 27b, pero el recuento real de parámetros en los pesos safetensors es de 456.010.480 (aproximadamente 0,46 mil millones), muy inferior a los 9 mil millones que sugiere el nombre. Esta ficha recoge ambos datos de forma explícita y advierte sobre la inconsistencia en la sección de limitaciones.

El modelo se posiciona por velocidad más que por razonamiento extenso: según las mediciones del autor, prescinde de las etiquetas think (modo de razonamiento explícito) para reducir latencia, logrando tiempos de respuesta de 2 a 5 segundos frente a los 5 a 90 segundos de modelos comparables en su conjunto de pruebas interno de 17 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura base; se infiere un transformer decoder-only, sin confirmación) |
| Parametros totales | 456.010.480 según safetensors; la model card lo denomina "9b" |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (la model card menciona "contextos largos" sin cifra) |
| Tipos de cuantizacion | GGUF (el repo incluye pesos en formato GGUF; no se detallan los niveles Q4/Q5/Q8) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors según el recuento de parámetros del repo) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna. La model card no especifica si se trata de un transformer denso, un modelo híbrido ni la identidad del modelo base sobre el que se ha realizado el ajuste fino. El autor describe un "deepseek-harness" entre las etiquetas, lo que sugiere el uso de un arnés o plantilla de evaluación inspirado en DeepSeek, pero no se confirma que el modelo derive de la familia DeepSeek.

El ajuste fino se presenta como un "perfil coder" con un system prompt propio, una plantilla de chat específica y parámetros de generación preconfigurados: temperature 0.1, top_p 0.9 y repeat_penalty 1.05. No se indican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla ninguna innovación arquitectónica como decodificación especulativa o atención lineal; la optimización declarada se basa en la supresión del razonamiento explícito (etiquetas think desactivadas) para reducir el número de tokens generados.

## Capacidades

- Generación y edición de código en Python, JavaScript/TypeScript, Go, Rust, Java, C#, SQL y shell.
- Comprensión de estructura de proyecto, no solo de fragmentos aislados, según declara el autor.
- Llamada a herramientas (tool calling / function calling) para ficheros, terminal, navegador y búsqueda web.
- Ejecución de tareas agénticas de varios pasos orientadas a completar la tarea en lugar de describirla.
- Generación de JSON válido en las pruebas internas del autor (1/1 en la tarea de JSON).
- Respuestas técnicas en ruso sin mezcla de inglés, con 5/5 respuestas en ruso en la variante 4b y 4/5 en la 9b según sus mediciones.
- Modo sin razonamiento explícito (etiquetas think desactivadas) para priorizar latencia.
- No se declaran capacidades de visión, audio ni matemáticas avanzadas más allá de las pruebas internas.

## Casos de uso

- Asistente de programación local en el IDE: el modelo puede generar y corregir código en varios lenguajes con una latencia declarada de 2 a 5 segundos, adecuada para autocompletado y refactorización interactiva en un PC de sobremesa.
- Agente de terminal y sistema de ficheros: gracias al soporte de tool calling, puede encadenar lecturas de ficheros, ejecución de comandos y edición de código para resolver tareas de mantenimiento de repositorios.
- Generación de JSON estructurado en pipelines: su validación de JSON en las pruebas del autor lo hace apto para tareas de extracción y formateo de datos dentro de flujos automatizados.
- Atención técnica en ruso: para equipos que documentan y comentan código en ruso, el modelo evita las interpolaciones en inglés que producen otros modelos y mantiene terminología técnica coherente.
- Automatización de tareas de CI/CD: integrado vía Ollama o llama.cpp, puede generar parches y scripts de shell a partir de descripciones, con parámetros de generación deterministas (temperature 0.1) que reducen la variabilidad.
- Prototipado rápido en entornos con hardware limitado: al tener un recuento real de parámetros muy inferior al que sugiere el nombre, puede ejecutarse en GPUs de consumo y en CPU, lo que lo hace útil para pruebas locales sin infraestructura dedicada.
- Soporte multilingüe ru/en en documentación técnica: generación de explicaciones y comentarios de código en ambos idiomas dentro del mismo proyecto.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mediciones internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación tal como aparecen en la model card.

Conjunto "ВоДа ИИ Тест" (17 tareas con autocomprobación, think:false, temperature 0.1):

| Modelo | Programación | Matemáticas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder:9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite:9b | 3/5 | 5/12 | 8/17 |

Mediciones de latencia (6 tareas, mismo hardware, think:false):

| Modelo | Tiempo medio | Código en bloque | Respuesta en ruso | JSON válido |
|---|---|---|---|---|
| base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:9b | 5067 ms | 2/2 | 4/5 | 1/1 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 456 millones de parámetros reales, una cuantización GGUF de 4 bits ocuparía del orden de 0,3 GB de pesos, pero el repositorio pesa 6,6 GB, lo que sugiere que incluye múltiples ficheros GGUF o cuantizaciones de mayor precisión; no se detalla su contenido.
- GPU recomendadas: no especificadas por el autor. Por tamaño real, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores; la model card afirma que funciona "en un PC normal, en servidor y en la nube".
- Cabe en GPU de consumo: sí, según el recuento real de parámetros; no confirmado para la interpretación nominal de "9b".
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp por el formato GGUF, y potencialmente vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput: el autor reporta 5067 ms de media en 6 tareas para la variante 9b y 1523 ms para la 4b, en hardware no especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoDa-AI4-Coder-9b | 456 M reales (denominado 9b) | No disponible | 11/17 en test interno del autor | Apache 2.0 | Hugging Face, Ollama |
| VoDa-AI4-Lite-9b | No disponible | No disponible | 8/17 en test interno del autor | No disponible | Ollama |
| qwen3.8:27b | 27 B (nominal) | No disponible | 11/17 en test interno del autor | No disponible | No disponible |

La comparativa se limita a los modelos incluidos en las mediciones del propio autor. No se dispone de datos que permitan comparar con alternativas estándar de código como CodeLlama, Qwen2.5-Coder o DeepSeek-Coder.

## Limitaciones y advertencias

- Discrepancia crítica entre el nombre ("9b") y el recuento real de parámetros (456 M). Cualquier evaluación de capacidad debe basarse en pruebas propias, no en el tamaño nominal.
- Los benchmarks presentados son internos del autor, con 17 tareas y sin protocolo estándar; no son comparables con MMLU, HumanEval o GSM8K.
- No se documenta la arquitectura base ni el modelo de partida, lo que impide evaluar la procedencia de los datos de entrenamiento y los posibles sesgos heredados.
- Riesgo de alucinación no cuantificado; la supresión del razonamiento explícito puede aumentar los errores en tareas que requieren verificación paso a paso.
- Cobertura lingüística limitada a ruso e inglés; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no especificada, pese a la mención de "contextos largos".
- El repositorio de 6,6 GB para un modelo de 456 M de parámetros sugiere múltiples cuantizaciones o ficheros adicionales no documentados; conviene inspeccionar el contenido antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el modelo base impide descartar obligaciones adicionales heredadas.
- El comando de Ollama de la model card referencia el espacio `beebosofficial/VoDa-AI4-Coder:9b`, distinto del ID de Hugging Face `VoDa-Techno/VoDa-AI4-Coder-9b`; verificar la fuente antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Coder-9b
- Referencia de ejecución en Ollama (según model card): `ollama run beebosofficial/VoDa-AI4-Coder:9b`
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
