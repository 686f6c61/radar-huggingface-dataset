# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un checkpoint de ajuste fino de 2.600 millones de parámetros derivado de LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow y asociado en sus metadatos al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. El objetivo declarado es el ajuste por instrucciones en el dominio de ciberseguridad en inglés, con un enfoque orientado a la investigación y a la comparación cualitativa frente al modelo base sin modificar.

El repositorio distribuye los pesos en dos formatos: safetensors para Transformers y exportaciones GGUF locales en F16, Q8_0 y Q4_K_M para llama.cpp y Ollama. La arquitectura declarada en las etiquetas es lfm2, correspondiente a la familia LFM2 de LiquidAI, y la licencia es Apache-2.0. El repositorio ocupa 11,8 GB, lo que refleja la convivencia de los pesos completos con las cuantizaciones GGUF.

Es relevante ahora como ejemplo de versión especializada de un modelo pequeño de despliegue local, pero el propio autor advierte que se trata de una publicación de investigación sin resultados de benchmarks, sin comparativa frente al base y sin evaluación de seguridad, por lo que su mejora en capacidad de ciberseguridad no está establecida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia LFM2 (según etiqueta `lfm2`); detalles de bloques no disponibles |
| Parametros totales | 2,6 B (según el nombre del modelo y su base LiquidAI/LFM2.5-2.6B); recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bitsandbytes (bloque de cuantización en la configuración, 4 bits); GGUF F16, Q8_0 y Q4_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Las etiquetas del repositorio indican `lfm2`, que corresponde a la familia LFM2 de LiquidAI, y el modelo deriva de LiquidAI/LFM2.5-2.6B, con 2,6 B de parámetros. El pipeline es `text-generation` y el formato de pesos principal es safetensors, con exportaciones GGUF adicionales en F16, Q8_0 y Q4_K_M generadas para ejecución local.

El proceso de ajuste se asocia en los metadatos al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, y la etiqueta `unsloth` sugiere que el fine-tuning se realizó con ese framework, aunque la model card no lo confirma explícitamente. No se documentan en los archivos públicos revisados el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, los hiperparámetros completos ni los criterios de selección de checkpoint. Tampoco se documentan comprobaciones de contaminación ni el preprocesado aplicado.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat incluida en el repositorio.
- Ajuste por instrucciones orientado al dominio de ciberseguridad, según el dataset asociado en los metadatos.
- Soporte de cuantización a 4 bits mediante bitsandbytes en Transformers, y cuantizaciones GGUF para despliegue local.
- Compatible con endpoints de inferencia (`endpoints_compatible` en las etiquetas).
- Capacidad de razonamiento, código, matemáticas, tool calling, agentes y multimodalidad: no disponible (no documentado en la información proporcionada).
- Capacidades multilingües: limitadas al inglés declarado (`en`).
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de visión o audio.

## Casos de uso

- Investigación sobre respuestas de modelos pequeños a instrucciones de ciberseguridad: el modelo sirve como objeto de estudio para comparar el comportamiento del checkpoint ajustado frente al base LiquidAI/LFM2.5-2.6B en prompts del dominio, tal como propone el autor.
- Evaluación cualitativa local de formatos: permite comparar la salida del checkpoint safetensors con las cuantizaciones GGUF F16, Q8_0 y Q4_K_M en un mismo prompt para medir la degradación por cuantización.
- Desarrollo de arneses de evaluación y runtimes de inferencia: el repositorio incluye ejemplos de uso con Transformers, llama.cpp con `--jinja` y Ollama, lo que facilita integrarlo en pipelines de pruebas reproducibles.
- Prototipado de asistentes de formación en seguridad: para generar explicaciones de conceptos como defensa en profundidad en inglés, con revisión humana obligatoria antes de cualquier uso operativo.
- Experimentos de ajuste fino y destilación: como punto de partida para quien quiera reproducir o extender el ajuste con instrucciones de ciberseguridad usando el mismo dataset.
- Despliegue local en entornos aislados: las cuantizaciones GGUF Q4_K_M permiten ejecutar el modelo en estaciones de trabajo para pruebas de generación de texto sin exponer datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no publica resultados de benchmark, comparativas con el base ni evaluaciones de seguridad, y enumera la evidencia que faltaría para respaldar una afirmación de mejora (split de test reservado, baseline del modelo base sin cambios, benchmarks con nombre, arnés reproducible y evaluación de seguridad y alucinación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el recuento de parámetros no está verificado y no se deben inferir tamaños de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; las etiquetas incluyen ejecución mediante bitsandbytes en 4 bits y exportaciones GGUF (Q4_K_M, Q8_0, F16), opciones habituales para hardware limitado, pero sin datos de modelos de GPU concretos.
- Opciones de despliegue: Transformers con `device_map="auto"`, llama.cpp (`llama-cli -hf ... --jinja`) y Ollama (`ollama run hf.co/...`); el autor recomienda fijar y probar las versiones exactas de Transformers, Accelerate, bitsandbytes y el entorno de dispositivo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de evaluacion |
|---|---|---|---|---|
| reaperdoesntknow/LFM2.5-2.6B-CyberSec | 2,6 B | No disponible | Apache-2.0 | Sin benchmarks ni comparativa publicada |
| LiquidAI/LFM2.5-2.6B (base) | 2,6 B | No disponible | No disponible en la información | Modelo base sin cambios; referencia directa del ajuste |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

El único comparable identificable en la información es el modelo base LiquidAI/LFM2.5-2.6B, del que este checkpoint deriva. No se dispone de datos de rendimiento de ninguno de los dos que permitan comparar su capacidad en ciberseguridad.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o dañinas.
- El material de ciberseguridad es intrínsecamente de doble uso; no debe ejecutarse ningún comando generado sin revisión y aislamiento.
- No debe usarse como única base para respuesta a incidentes, divulgación de vulnerabilidades, control de acceso u otras decisiones consecuentes.
- No se documentan en los archivos públicos el preprocesado, las comprobaciones de contaminación, los hiperparámetros completos de entrenamiento ni los criterios de selección del checkpoint.
- Las versiones cuantizadas pueden comportarse de forma distinta al checkpoint de Transformers.
- No hay benchmarks, comparativa con el modelo base ni evaluación de seguridad, de alucinación o de uso indebido, por lo que la mejora en ciberseguridad no está establecida.
- El repositorio convive con ambos formatos en 11,8 GB; el usuario debe elegir explícitamente la ruta que corresponda a su runtime.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y avisos, pero la condición de investigación y la falta de evaluación hacen desaconsejable su uso en producción sin validación previa.
- Soporte de idioma limitado al inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset asociado: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección de modelos de ciberseguridad CIx: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
