# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.2000.9976

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el conjunto de datos Expert SFT del benchmark WebShop (compra online simulada). Lo publica el usuario `patrickamadeus` como parte de la iniciativa `imagined-experience`, una línea de experimentos de aprendizaje por imitación (IL) con datos de experiencia temprana. El modelo se corresponde con el paso 2.000 de una planificación de 9.976 pasos, es decir, una instantánea a mitad de entrenamiento (0,51 épocas sobre 15.678 filas expertas), no un modelo final.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible que documenta una configuración concreta de SFT con LlamaFactory (lr 1e-5, bf16, AdamW de 8 bits con paginación, longitud máxima 4.096 tokens, semilla 0) y publica métricas de evaluación en WebShop (256 episodios, 15 pasos, temperatura 0,4): éxito 4,3 y puntuación 13,3. El repositorio incluye la configuración exacta de entrenamiento, hashes del conjunto de datos y el commit de git en `resume/`, lo que permite reproducir la ejecución.

La arquitectura subyacente es la del transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros según los metadatos del Hub. No se ha publicado información sobre idiomas soportados, pipeline ni cuantizaciones en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, derivado de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); longitud nativa del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,6 mil millones de parámetros. El ajuste se realizó con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, planificador coseno con un 3 % de calentamiento por etapa, precisión bf16, AdamW de 8 bits con paginación, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo es de 4 filas por paso (bs4).

El conjunto de datos son 15.678 filas expertas del benchmark WebShop (`osunlp/early-experience`, fichero `webshop/expert_sft.jsonl`). El checkpoint corresponde al paso 2.000 de una planificación de 9.976 pasos, lo que equivale a 0,51 épocas sobre esas filas. La ejecución se identifica como `NR_RUN=srrwsillong`, brazo `IL`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. No se mencionan innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni mecanismos híbridos.

## Capacidades

- Generación de texto en el dominio de tareas de compra online simulada (WebShop): selección de productos y acciones de navegación.
- Aprendizaje por imitación a partir de trayectorias expertas (Expert SFT), orientado a la ejecución de tareas multi-paso en el entorno WebShop.
- Hereda las capacidades generales de `Llama-3.2-3B-Instruct` en la medida en que el ajuste no las haya degradado, aunque no se documenta su preservación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base lo soporta, pero no se documenta para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: sí, en el contexto específico de WebShop (episodios de 15 pasos evaluados).
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Investigación en aprendizaje por imitación para agentes web: el checkpoint permite estudiar la curva de aprendizaje a mitad de entrenamiento (paso 2.000 de 9.976) y comparar con checkpoints posteriores de la misma ejecución.
- Reproducción de experimentos: el repositorio incluye configuración, hashes del conjunto de datos y commit de git en `resume/`, lo que facilita replicar la ejecución `srrwsillong` en un entorno de investigación.
- Evaluación de agentes en WebShop: sirve como línea base para medir éxito y puntuación en episodios de 15 pasos con 1.000 productos y objetivos sintéticos, tal como se documenta (éxito 4,3, puntuación 13,3).
- Estudio de ajuste fino completo en modelos de 3B: permite analizar el efecto de un full fine-tune con lr 1e-5 y bf16 sobre un modelo instruct pequeño en una tarea de dominio estrecho.
- Desarrollo de pipelines de agentes de compra simulada: puede integrarse en entornos de evaluación tipo verl-agent para probar estrategias de selección de producto y navegación.
- Análisis de degradación de capacidades generales: útil para medir cuánto pierde un modelo instruct de 3B tras SFT especializado en una única tarea, comparando con el modelo base.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Configuración |
|---|---|---|---|
| WebShop | Tasa de éxito | 4,3 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuación | 13,3 | Misma configuración |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos (el tamaño del repositorio es de 7,2 GB), más memoria para el contexto de hasta 4.096 tokens; se estima un rango de 8 a 10 GB en bf16.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 a 5 GB; en 4 bits, aproximadamente 2,5 a 3,5 GB (estimaciones basadas en el número de parámetros; no se documentan cuantizaciones publicadas).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a escala; para inferencia, cualquier GPU con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 en bf16; en GPUs de 8 GB sería necesario cuantizar.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI (compatibles con safetensors de arquitectura Llama); no se documenta ninguna configuración específica de despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.2000.9976` | 3,6B | 4.096 tokens (entrenamiento) | Éxito 4,3; puntuación 13,3 | llama3.2 | Hugging Face (25 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3,2B | 128K tokens (según documentación oficial de Llama 3.2) | No disponible | llama3.2 | Hugging Face |
| `osunlp/early-experience` (datos y modelos de referencia) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento en WebShop para los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.000 de 9.976 (0,51 épocas), por lo que su rendimiento no representa el del modelo final de la ejecución.
- Rendimiento bajo en WebShop: éxito 4,3 y puntuación 13,3 sobre 256 episodios, lo que indica una capacidad muy limitada para completar tareas de compra en el entorno evaluado.
- Especialización estrecha: el ajuste se realizó únicamente sobre 15.678 filas expertas de WebShop; no se documenta la preservación de capacidades generales del modelo base (razonamiento, código, matemáticas, multilingüismo).
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 3B ajustados en dominios estrechos pueden generar acciones o referencias de producto inexistentes.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; el conjunto de datos de entrenamiento es en inglés (WebShop), lo que probablemente limita el rendimiento en otros idiomas.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia de Llama 3.2 antes de cualquier uso en producción.
- No se documentan cuantizaciones publicadas ni configuraciones de despliegue validadas; el uso en producción requeriría validación adicional.
- El estado del optimizador no se incluye en el repositorio (se mantiene en la máquina de entrenamiento), lo que impide reanudar el entrenamiento directamente desde este checkpoint sin reconstruirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.2000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Conjunto de datos Expert SFT de WebShop: https://huggingface.co/datasets/osunlp/early-experience (fichero `webshop/expert_sft.jsonl`)
- Documentación de Llama 3.2: https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_2/
