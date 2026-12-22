# yearningLab/Vigil-4B

## Resumen

Vigil-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2B) desarrollado por yearningLab, obtenido mediante ajuste fino supervisado sobre Qwen/Qwen3.5-4B. Su propósito es la auditoría automática de cambios SQL en el sistema de gobernanza de bases de datos Yearning v4: evalúa sentencias DDL y DML contra catálogos de políticas, detecta riesgos de rendimiento y bloqueos, y devuelve hallazgos estructurados en JSON con citas de evidencia.

El modelo está entrenado específicamente para el protocolo de auditoría estructurado de Yearning v4 (inyección de catálogo de reglas, hidratación de esquema y estadísticas, bucles acotados de herramientas de solo lectura y validación de esquema JSON), no para conversación libre. Se distribuye en BF16 y en GGUF Q8_0 de 4,48 GB, con licencia Apache 2.0 y soporte declarado de chino e inglés.

Su relevancia radica en que permite ejecutar auditoría SQL privada y offline con un modelo de 4B que, según la model card, alcanza un 92,50 % de precisión end-to-end en un conjunto de 400 casos con Yearning v4, frente al 53,58 % del modelo base y al 88,92 % de DeepSeek-Flash (1214) en la misma prueba.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K en entrenamiento / 32K en servicio |
| Tipos de cuantización | BF16 y GGUF Q8_0 (4,48 GB); no se documentan otras |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Vigil-4B parte de Qwen/Qwen3.5-4B y se ajusta mediante fine-tuning para la tarea de auditoría de cambios SQL. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente indica que el entrenamiento cubre el protocolo estructurado de Yearning v4, con inyección de catálogo de reglas, hidratación de metadatos de esquema y estadísticas, y llamadas acotadas a herramientas de solo lectura.

El elemento técnico más destacable es el modo de razonamiento adaptativo con etiquetas think, entrenado sin límites artificiales de longitud: la mediana observada en el conjunto de generalización es de 305,5 tokens de razonamiento. El modelo genera salidas JSON validadas contra un esquema (con campos como `schema_version`, `outcome`, `findings`, `severity`, `fact_basis`, `evidence_ids` y `suggestion`), lo que permite integrarlo en pipelines deterministas de precheck sin postprocesado frágil.

## Capacidades

- Auditoría multi-regla de alta densidad sobre 50–95 reglas concurrentes, integradas o personalizadas, con una tasa declarada de fuga de identificadores de regla del 0,0 %.
- Conocimiento de políticas y versiones: detecta inversiones de reglas y diferencias entre MySQL 5.7 y 8.0, así como el comportamiento transaccional de `CONCURRENTLY` en PostgreSQL.
- Distinción entre infracciones bloqueantes y avisos no bloqueantes.
- Toma de decisiones basada en evidencia: cita metadatos hidratados o solicita herramientas acotadas de esquema y plan de ejecución en lugar de suponer.
- Generación de texto y razonamiento estructurado con modo think adaptativo.
- Salida JSON conforme a esquema, apta para validación automática.
- Soporte de tool calling acotado a herramientas de solo lectura dentro del bucle orquestado por Yearning.
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan capacidades de visión, audio ni generación de código general fuera del dominio SQL.

## Casos de uso

- Precheck de tickets SQL en Yearning v4: el modelo recibe la sentencia junto con el catálogo de reglas y los metadatos de esquema, y devuelve hallazgos con severidad y sugerencia de corrección antes de que el ticket se ejecute en producción.
- Bloqueo de UPDATE y DELETE sin índice en tablas grandes: con estadísticas de filas e índices hidratadas, identifica escaneos completos y contención de bloqueos, como en el ejemplo de la model card sobre `orders` con ~12M de filas.
- Revisión de migraciones DDL entre versiones de motor: compara reglas aplicables en MySQL 5.7 frente a 8.0 y marca operaciones no compatibles o con bloqueo implícito.
- Auditoría de cambios en PostgreSQL: evalúa el uso de `CONCURRENTLY` y sus restricciones transaccionales antes de aprobar una creación de índice.
- Cumplimiento y gobernanza de bases de datos: genera un registro estructurado y trazable de cada revisión, con identificadores de evidencia, útil para auditorías internas y controles de cambio.
- Despliegue aislado en entornos regulados: la variante GGUF Q8_0 de 4,48 GB permite ejecutar la auditoría en infraestructura sin salida a internet, sin enviar esquemas ni sentencias a APIs externas.
- Integración en CI/CD de cambios de esquema: el modelo actúa como paso de validación previo al pipeline de migraciones, con salida JSON consumible por scripts de aprobación o rechazo.
- Asistencia a revisores humanos: las sugerencias y citas de evidencia permiten que el DBA priorice los hallazgos de severidad alta sin revisar manualmente cada regla.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con el enrutado híbrido de Yearning v4. Vigil-4B y el modelo base se ejecutaron en vLLM BF16 local (RTX PRO 6000 Blackwell de 96 GB); DeepSeek-Flash (1214) se evaluó vía API en la instantánea del 2026-12-14 con esfuerzo de razonamiento alto.

| Modelo | E2E 400 casos | Generalización (200) | Strict Acc | FP en limpios | Blind real (100) | Regresión core (100) | Latencia p50 / p95 |
|---|---|---|---|---|---|---|---|
| Vigil-4B v1.0 (BF16) | 92,50 % (370,0/400) | 87,50 % | 84,25 % | 2,59 % (3/116) | 95,00 % | 100,0 % | 6,81 s / 13,47 s |
| DeepSeek-Flash (1214) | 88,92 % (355,7/400) | 85,00 % | 80,50 % | 3,45 % | 92,00 % | 93,67 % | 14,58 s / 32,28 s |
| Qwen/Qwen3.5-4B (base) | 53,58 % (214,3/400) | 29,00 % | 26,50 % | 77,59 % | 69,00 % | 87,33 % | 115,38 s / 252,75 s |

Notas de la model card: la regresión core invoca el LLM en el 44 % de los tickets, el blind real en el 71 % y la generalización en el 100 %. La paridad de precisión de la cuantización Q8_0 no se ha medido por separado. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8,4 GB solo para pesos, más caché KV y overhead de servicio; el entorno de referencia usa una RTX PRO 6000 Blackwell de 96 GB, pero el modelo cabe en GPU de consumo de 24 GB en BF16 con contexto moderado.
- GGUF Q8_0: pesos de 4,48 GB, apto para GPU de consumo de 8–12 GB y para ejecución parcial o total en CPU.
- GPU recomendadas: RTX 4090 o RTX 3090 para BF16 con contexto largo; RTX 4070/4080 o inferiores para Q8_0; A100, H100 o RTX PRO 6000 para servicio concurrente.
- Despliegue: vLLM en BF16 (entorno empleado en las mediciones), llama.cpp u Ollama para GGUF, y despliegue conjunto con Yearning v4 mediante Docker Compose.
- Latencia observada en el entorno de referencia: p50 de 6,81 s y p95 de 13,47 s por caso en BF16 con vLLM; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | E2E 400 casos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vigil-4B v1.0 | 4,2B | 16K train / 32K serve | 92,50 % | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 53,58 % | no disponible en esta ficha | Hugging Face |
| DeepSeek-Flash (1214) | no disponible | no disponible | 88,92 % | no disponible | API en la nube |

La comparación se limita al dominio de auditoría SQL evaluado por el autor; no hay datos de benchmarks generales que permitan comparar estos modelos fuera de esa tarea.

## Limitaciones y advertencias

- El modelo está entrenado para el protocolo estructurado de Yearning v4 y no para conversación libre; su rendimiento fuera de ese contrato de entrada y salida no está garantizado.
- Solo se declaran chino e inglés; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación en metadatos ausentes: el diseño mitiga este punto exigiendo citas de evidencia o llamadas a herramientas, pero la tasa de falsos positivos en el conjunto de generalización es del 2,59 % (3 de 116 casos limpios).
- La cuantización Q8_0 no tiene evaluación de paridad de precisión publicada; para producción con requisitos estrictos conviene validar con BF16.
- Las cifras de benchmarks proceden del propio autor y no de una evaluación independiente; el conjunto de 400 casos y los conjuntos derivados no están descritos en detalle.
- El modelo base Qwen/Qwen3.5-4B puede arrastrar sesgos de sus datos de entrenamiento; no se documenta un análisis de sesgos específico.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta; el soporte de la comunidad es muy limitado.
- La demo en demo.yearning.io es una maqueta de frontend sin backend de modelo activo, según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yearningLab/Vigil-4B
- Pesos GGUF: https://huggingface.co/yearningLab/Vigil-4B/tree/main/GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Yearning: https://github.com/cookieY/Yearning
- Despliegue con Docker Compose: https://github.com/cookieY/Yearning#a-docker-compose-recommended
- Documentación de Yearning v4: https://v4.yearning.io
- Demo de la interfaz: https://demo.yearning.io/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
