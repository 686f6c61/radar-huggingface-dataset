# pranil00/ONIX-Qwen2.5-Coder-7B-GGUF

## Resumen

ONIX-Qwen2.5-Coder-7B-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-Coder-7B, publicado por el usuario pranil00 bajo la etiqueta de comunidad "ONIX". El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only de 7.615.616.512 parámetros orientado a generación de código, razonamiento y tareas conversacionales. Esta versión concreta aplica una cuantización Q4_K_M generada, según la model card, sobre hardware Apple Silicon con Metal.

El interés de esta publicación es puramente práctico: ofrece pesos GGUF de 4,36 GB listos para ejecutarse en llama.cpp y Ollama, lo que permite desplegar un modelo de código de 7B en hardware de consumo sin necesidad de GPU de datacenter. La cuantización Q4_K_M reduce el peso desde los aproximadamente 15 GB del modelo original en fp16 hasta menos de 5 GB, manteniendo una calidad razonable para tareas de generación de código.

Se trata de una publicación de comunidad sin tracción (0 descargas, 0 likes en el momento de la consulta) y sin benchmarks propios publicados. Cualquier evaluación de rendimiento debe remitirse a los resultados del modelo base Qwen2.5-Coder-7B, no a esta cuantización concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B soporta 32.768 tokens nativos, ampliables; dato no confirmado para esta cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 4,7 GB (pesos Q4_K_M: 4,36 GB) |
| Modelo base | Qwen/Qwen2.5-Coder-7B |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-Coder-7B: un transformer decoder-only denso de 7.615 millones de parámetros, con atención causal estándar y sin componentes MoE ni SSM. La model card de esta cuantización no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron fases de RLHF o DPO; esos datos pertenecen a la documentación del modelo original de Alibaba Qwen, no a esta publicación.

La innovación técnica de esta ficha es exclusivamente el proceso de cuantización: conversión de tensores a GGUF con esquema Q4_K_M, verificada según el autor mediante llama.cpp y generada en Apple Silicon con Metal. No hay modificaciones arquitectónicas, fine-tuning ni merge; es una conversión de pesos con pérdida de precisión controlada.

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre código: explicación, refactorización, detección de errores y generación de tests.
- Generación de texto conversacional (pipeline declarado: text-generation, tag conversational).
- Relleno de código (code completion) en editores e IDE mediante integración con llama.cpp u Ollama.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta cuantización; el modelo base lo soporta, pero no se confirma en esta conversión.
- Capacidades de agente multi-paso: no confirmadas en la información proporcionada.
- Capacidades multilingües: no declaradas en la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Autocompletado de código en local: ejecutable con `ollama run pranil00/ONIX-Qwen2.5-Coder-7B-GGUF` en un portátil, sirve como backend de completado para editores sin enviar código a servicios externos, gracias al peso de 4,36 GB que cabe en RAM convencional.
- Asistente de refactorización en estaciones de trabajo sin GPU dedicada: al ser GGUF Q4_K_M, puede correr en CPU con llama.cpp, permitiendo revisar y reescribir módulos completos en entornos con restricciones de hardware.
- Generación de tests unitarios en pipelines de CI: integrable como paso previo a la ejecución de la suite, generando casos de prueba a partir de las firmas de funciones del repositorio.
- Documentación automática de APIs: el modelo puede producir docstrings y documentación técnica a partir del código fuente, ejecutándose en el mismo servidor de integración continua sin dependencia de APIs de terceros.
- Enseñanza y prototipado de código: útil en entornos educativos o de investigación donde se requiere un modelo de código local, reproducible y con licencia Apache 2.0 para su redistribución.
- Procesamiento por lotes de código en servidores modestos: al ocupar menos de 5 GB, permite ejecutar múltiples instancias o convivir con otros servicios en una máquina de 16 GB de RAM.
- Evaluación comparativa de cuantizaciones: sirve como referencia Q4_K_M para medir la degradación frente al modelo base en tareas de código, dentro de estudios de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna otra, y al tratarse de una cuantización Q4_K_M los resultados diferirían de los del modelo base original. Cualquier cifra de rendimiento debe consultarse en la documentación oficial de Qwen2.5-Coder-7B y tratarse como cota superior aproximada.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 4,5-5,5 GB con Q4_K_M, incluyendo overhead de contexto; los pesos solos ocupan 4,36 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070, RTX 4090). También funciona en CPU pura con suficiente RAM.
- GPU de datacenter: A100, H100 y L40S pueden ejecutarlo sobradamente, aunque el modelo está claramente orientado a hardware de consumo.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, text-generation-webui). vLLM y TGI no son la vía natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Coder-7B-GGUF (esta ficha) | 7,6B | no disponible | GGUF Q4_K_M | Apache 2.0 | Cuantizacion de comunidad, 0 descargas |
| Qwen/Qwen2.5-Coder-7B (base) | 7,6B | 32.768 tokens nativos | safetensors | Apache 2.0 | Modelo oficial, con benchmarks publicados |
| Qwen/Qwen2.5-Coder-7B-Instruct-GGUF (oficial) | 7,6B | 32.768 tokens nativos | GGUF (varias cuantizaciones) | Apache 2.0 | Version oficial con multiples esquemas de cuantizacion |
| DeepSeek-Coder-6.7B | 6,7B | 16.384 tokens | safetensors | Licencia propia con restricciones | Alternativa de codigo de tamano similar |

La diferencia clave frente a las cuantizaciones oficiales de Qwen es la variedad de esquemas (Q2 a Q8) y el respaldo del equipo original; esta publicación solo ofrece Q4_K_M y no cuenta con validación comunitaria.

## Limitaciones y advertencias

- Cuantización de comunidad sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la calidad de la conversión.
- Pérdida de precisión inherente a Q4_K_M: degradación esperable en tareas de código complejo y razonamiento matemático frente al modelo en fp16.
- Sin benchmarks propios: no hay evidencia publicada del rendimiento de esta conversión concreta.
- Idiomas no declarados: la model card no especifica cobertura lingüística; el modelo base está orientado principalmente a inglés y chino en código.
- Riesgo de alucinación: como todo modelo generativo, puede inventar APIs, funciones o dependencias inexistentes; requiere verificación del código generado.
- Contexto no confirmado: la model card no declara la longitud de contexto efectiva de esta conversión; conviene asumir la del modelo base y verificar en el runtime.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor de la cuantización no ofrece garantías; conviene citar tanto el modelo base como esta conversión.
- Fecha de creación anómala (2026-12-05): conviene verificar la integridad del repositorio antes de usarlo en producción.
- Sin soporte de tool calling ni agentes confirmado: no asumir estas capacidades sin probarlas en el runtime elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Coder-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Documentación de Qwen2.5-Coder (blog oficial): https://qwenlm.github.io/blog/qwen2.5-coder-family/
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
