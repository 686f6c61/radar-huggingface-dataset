# UnstableLlama/Qwen3.5-9B-Base-exl3-4.00bpw

## Resumen

Qwen3.5-9B-Base-exl3-4.00bpw es una cuantización de 4 bits del modelo base Qwen3.5-9B-Base, publicada por el usuario UnstableLlama mediante la herramienta exllamav3 y el pipeline automatizado ezexl3. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a reducir el espacio en disco y el coste de inferencia manteniendo la fidelidad respecto al original en bf16. El resultado es un repositorio de 7,0 GB que contiene los pesos cuantizados en formato exl3, pensados para ser cargados con la librería ExLlamaV3.

El modelo base pertenece a la familia Qwen3.5 de Alibaba, un transformer denso de aproximadamente 9 mil millones de parámetros nominales. Los pesos safetensors del repositorio cuantizado suman 3.480.931.712 parámetros reales, cifra que refleja la estructura efectiva tras la cuantización mixta aplicada por el autor. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución habituales.

La relevancia de esta ficha radica en que las cuantizaciones exl3 a 4 bpw permiten desplegar un modelo de casi 9B en GPU de consumo con un equilibrio razonable entre calidad y rendimiento. El autor reporta una divergencia KL media de 0,005083 y una perplejidad de 1,4932 medidas contra bf16, lo que sitúa esta revisión muy cerca del modelo original en términos de distribución de salida. Es, por tanto, una opción práctica para quienes necesitan ejecutar Qwen3.5-9B-Base en hardware limitado con ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 3.480.931.712 (pesos reales del repo cuantizado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exl3 a 4,00 bpw (bitrate mixto, self-calibrated) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exl3) |
| Tamano del repo | 7,0 GB |
| Modelo base | Qwen/Qwen3.5-9B-Base |
| Herramienta de cuantizacion | exllamav3 + ezexl3 |
| KLD (vs bf16) | 0,005083 |
| PPL (vs bf16) | 1,4932 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer denso de la familia Qwen3.5. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO; la model card del repositorio cuantizado se limita a describir el proceso de cuantización y las métricas asociadas. Tampoco se especifican innovaciones arquitectónicas concretas del modelo base más allá de su pertenencia a la familia Qwen3.5.

La contribución técnica de este repositorio es la cuantización exl3 a 4,00 bpw con bitrate mixto y calibración automática (self-calibrated). El autor generó el repositorio con ezexl3, un pipeline que automatiza la producción de cuantizaciones exl3 a partir de un modelo base. Las métricas KLD y PPL se midieron con qbench sobre texto muestreado del propio modelo, de modo que son comparables entre las distintas revisiones del mismo autor (4,00 bpw, 6,00 bpw y bf16) pero no con cifras de wikitext publicadas por terceros. La revisión de 6,00 bpw alcanza KLD 0,000658 y PPL 1,4849, mientras que bf16 registra PPL 1,4855; la revisión de 4,00 bpw queda en KLD 0,005083 y PPL 1,4932, un deterioro moderado a cambio de reducir el peso de 17,98 GiB a 6,48 GiB.

## Capacidades

- Generación de texto autoregresiva propia de un modelo base de la familia Qwen3.5, sin ajuste instruct documentado en este repositorio.
- Razonamiento y conocimiento general heredado del modelo base Qwen3.5-9B-Base.
- Capacidad de continuación de texto y modelado de lenguaje, adecuada para tareas de completado y generación libre.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este repositorio cuantizado.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.
- Al ser un modelo base, no incorpora plantilla de chat ni comportamiento instruct por defecto; requiere prompting específico o ajuste posterior.

## Casos de uso

- Generación de texto en local con GPU de consumo: la cuantización a 4,00 bpw reduce el peso a 6,48 GiB, lo que permite cargar el modelo en tarjetas con 8-12 GB de VRAM usando ExLlamaV3, ideal para prototipos y experimentación sin infraestructura dedicada.
- Fine-tuning ligero sobre el modelo base: al conservar la estructura del Qwen3.5-9B-Base, sirve como punto de partida para ajustes con LoRA o QLoRA en dominios específicos, con la ventaja de partir de un checkpoint más manejable en disco.
- Evaluación comparativa de cuantizaciones: las métricas KLD y PPL publicadas permiten usar este repositorio como referencia para medir el impacto de distintas tasas de bits en tareas downstream propias.
- Completado de código y texto técnico: un modelo base de esta familia puede emplearse para autocompletado en editores o pipelines de generación de documentación, siempre que se valide la calidad en el dominio concreto.
- Investigación en eficiencia de inferencia: útil para estudiar el compromiso entre bitrate, latencia y calidad en ExLlamaV3, comparando las revisiones de 4,00 y 6,00 bpw del mismo autor.
- Servicio de generación de texto en entornos con restricciones de memoria: al ocupar 6,48 GiB, encaja en despliegues donde un bf16 de 17,98 GiB no cabría, manteniendo una perplejidad de 1,4932 frente a 1,4855 del original.
- Base para destilación o generación de datos sintéticos: la fidelidad respecto a bf16 (KLD 0,005083) permite usar esta revisión para producir corpus sintéticos a menor coste computacional.

## Benchmarks y rendimiento

| Revision | GiB | KLD | PPL | Metodo |
|---|---|---|---|---|
| 4,00 bpw (este repo) | 6,48 | 0,005083 | 1,4932 | self-calibrated, mixed bitrate |
| 6,00 bpw | 8,09 | 0,000658 | 1,4849 | standard |
| bf16 (original) | 17,98 | — | 1,4855 | original |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras KLD y PPL proceden de qbench sobre texto muestreado del propio modelo y no son comparables con métricas de wikitext de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5-7 GB para cargar los pesos exl3 a 4,00 bpw, más overhead de contexto y caché KV según la longitud de secuencia.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM, siempre que se ajuste la longitud de contexto; en 8 GB el margen es reducido.
- Opciones de despliegue: ExLlamaV3 (formato nativo exl3). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-exl3-4.00bpw (este repo) | 3.480.931.712 (pesos reales) | no disponible | exl3 safetensors | apache-2.0 | Hugging Face |
| Qwen3.5-9B-Base-exl3-6.00bpw | no disponible | no disponible | exl3 safetensors | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base (bf16) | ~9B nominales | no disponible | safetensors bf16 | apache-2.0 | Hugging Face |

La comparación con modelos de otras familias (Llama, Mistral, Gemma) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento en benchmarks estándar que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma nativa ni incorpora plantilla de chat; requiere prompting adecuado o ajuste fino.
- La cuantización a 4,00 bpw introduce una degradación medible: KLD 0,005083 y PPL 1,4932 frente a 1,4855 en bf16. Para tareas sensibles a la fidelidad, valorar la revisión de 6,00 bpw.
- Las métricas KLD y PPL se calcularon sobre texto muestreado del propio modelo, por lo que no son extrapolables a otros dominios ni comparables con cifras de wikitext.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad en esta información.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base original.
- Compatibilidad limitada a ExLlamaV3: no se documenta soporte para otros runtimes, lo que puede complicar la integración en pipelines existentes.
- Repositorio con 23 descargas y 0 likes en el momento de la consulta: comunidad reducida, sin validación independiente de las métricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Qwen3.5-9B-Base-exl3-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Revisión 6,00 bpw: https://huggingface.co/UnstableLlama/Qwen3.5-9B-Base-exl3-6.00bpw
- Herramienta exllamav3: https://github.com/turboderp-org/exllamav3
- Pipeline ezexl3: https://github.com/UnstableLlama/ezexl3
