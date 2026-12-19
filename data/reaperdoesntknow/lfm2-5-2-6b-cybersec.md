# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow. Se trata de un checkpoint orientado a generación de texto en inglés, especializado en instrucciones de ciberseguridad, entrenado sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. El repositorio se distribuye en dos formatos: pesos Transformers/Safetensors y exportaciones GGUF (F16, Q8_0 y Q4_K_M), lo que facilita tanto la investigación con la librería Transformers como la inferencia local con llama.cpp u Ollama.

El modelo hereda la arquitectura LFM2 (familia LiquidAI) del checkpoint base, con aproximadamente 2,6 mil millones de parámetros según la nomenclatura del propio identificador del modelo. El repositorio ocupa 11,8 GB e incluye un bloque de cuantización bitsandbytes en su configuración. La licencia es Apache-2.0 y el único idioma declarado es el inglés.

Su relevancia radica en ser un ejemplo de ajuste fino pequeño y ligero para un dominio sensible (ciberseguridad), con despliegue local sencillo. No obstante, el propio autor advierte de que es una release de investigación sin benchmarks publicados, sin evaluación de seguridad ni comparativa contra el modelo base, por lo que su utilidad debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI, heredada del modelo base) |
| Parametros totales | ~2,6B (según nomenclatura del identificador; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); 4-bit bitsandbytes en configuración Transformers |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-2.6B, un checkpoint de la familia LFM2 de LiquidAI, orientada a modelos compactos para generación de texto. El ajuste fino se realizó sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, un conjunto de instrucciones de ciberseguridad, y el repositorio incluye la etiqueta `unsloth`, lo que sugiere el uso de esa herramienta para el entrenamiento. El formato de conversación se gestiona mediante una plantilla de chat incluida en el repositorio.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo técnicas de alineación como RLHF o DPO. Tampoco se detallan hiperparámetros de entrenamiento, criterios de selección de checkpoint ni comprobaciones de contaminación. La configuración revisada incluye un bloque de cuantización bitsandbytes, por lo que se recomienda fijar y probar las versiones exactas de Transformers, Accelerate y bitsandbytes en el entorno de despliegue.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat.
- Respuesta a instrucciones de ciberseguridad (explicaciones, conceptos, procedimientos), según el dataset de ajuste.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Exportaciones GGUF listas para llama.cpp y Ollama.

## Casos de uso

- Investigación sobre respuestas de modelos pequeños a prompts de ciberseguridad: el modelo permite estudiar cualitativamente cómo un checkpoint de ~2,6B responde a instrucciones del dominio, comparándolo con el modelo base sin ajustar.
- Pruebas locales de formato e inferencia: al incluir GGUF (F16, Q8_0, Q4_K_M) y pesos Transformers, sirve para validar pipelines de inferencia y comparar cuantizaciones en un mismo entorno.
- Desarrollo de harness de evaluación: el modelo puede usarse como sujeto de pruebas en arneses de evaluación reproducibles (semillas, prompts, hashes de revisión).
- Asistente educativo introductorio en ciberseguridad: para explicar conceptos como defensa en profundidad o buenas prácticas, siempre con revisión humana y sin ejecutar comandos generados.
- Comparación de cuantizaciones: evaluar diferencias de comportamiento entre el checkpoint Transformers y las builds GGUF en tareas de instrucción.
- Prototipado de chatbots locales de bajo consumo: al ser un modelo pequeño, permite desplegar demos en hardware modesto para experimentación interna.
- Generación de borradores de documentación técnica de seguridad: como apoyo para redactar explicaciones, sujeto a revisión y verificación por un experto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el repositorio no publica resultados de benchmarks, comparativas con baseline ni evaluaciones de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa para un modelo de ~2,6B, la cuantización Q4_K_M suele requerir del orden de 2-3 GB de VRAM, Q8_0 en torno a 3-4 GB y F16 alrededor de 5-6 GB; estos valores son estimaciones generales y no están confirmados en la información disponible.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060/4060/4090, pero no hay datos confirmados.
- Cabe en consumer GPU: previsiblemente sí con cuantizaciones Q4_K_M y Q8_0, aunque no está verificado.
- Opciones de despliegue: Transformers (con bitsandbytes), llama.cpp (`llama-cli -hf ... --jinja`) y Ollama (`ollama run hf.co/...:Q4_K_M`). vLLM y TGI no están documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-CyberSec | ~2,6B | no disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) | Fine-tune de ciberseguridad, sin benchmarks |
| LiquidAI/LFM2.5-2.6B (base) | ~2,6B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sin ajuste de dominio |
| Otros modelos pequeños de ciberseguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas equivalentes de ciberseguridad.

## Limitaciones y advertencias

- El modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o dañinas.
- El material de ciberseguridad es intrínsecamente de doble uso; existe riesgo de uso indebido.
- No hay evaluación de seguridad, de alucinación ni de sesgos publicada.
- No se documentan preprocesamiento, comprobaciones de contaminación, hiperparámetros completos ni criterios de selección de checkpoint.
- Las builds cuantizadas pueden comportarse de forma distinta al checkpoint Transformers.
- No ejecutar comandos generados sin revisión y aislamiento.
- No usar el modelo como única base para respuesta a incidentes, divulgación de vulnerabilidades, control de accesos u otras decisiones consecuentes.
- Idioma limitado al inglés; el rendimiento en castellano no está garantizado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni evaluación de idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Colección CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
