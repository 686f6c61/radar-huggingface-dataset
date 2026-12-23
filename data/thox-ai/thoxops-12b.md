# Thox-ai/ThoxOps-12B

## Resumen

ThoxOps-12B es un adaptador QLoRA de operaciones de dispositivos ("device-ops") desarrollado por Thox-ai sobre el modelo base google/gemma-4-12b-it. Se distribuye como adaptador PEFT (rango 8, alpha 16) entrenado mediante SFT sobre 246 ejemplos de operaciones de dispositivos, con 240 pasos de entrenamiento y una pérdida final de 1,7201. El repositorio incluye además una conversión a GGUF cuantizada en Q4_K_M, fusionada con los pesos del modelo base.

El modelo está orientado a asistencia en tareas de operación de dispositivos dentro del stack de THOX, no a un uso general como asistente público. Su relevancia radica en ser un ejemplo de adaptación de bajo coste (LoRA de rango 8) sobre un modelo de 12B con licencia Gemma, con artefactos listos para despliegue en llama.cpp, aunque con un conjunto de entrenamiento muy reducido y sin evaluación publicada.

La información disponible es limitada: no se detallan hiperparámetros de cuantización del entrenamiento, composición del dataset ni resultados de benchmarks. El adaptador se publica bajo licencia Gemma y solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA/QLoRA sobre google/gemma-4-12b-it) |
| Parámetros totales | 12B (modelo base); adaptador LoRA de rango 8, alpha 16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF); adaptador en precisión de entrenamiento |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT), GGUF (build fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 8 y alpha 16 montado sobre google/gemma-4-12b-it. El entrenamiento se realizó mediante SFT (supervised fine-tuning) sobre 246 ejemplos de operaciones de dispositivos, durante 240 pasos, alcanzando una pérdida final de 1,7201. No se especifica la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO.

El build GGUF se generó fusionando el adaptador (328/328 objetivos LoRA resueltos a nivel de tensor) sobre los pesos de precisión completa de unsloth/gemma-4-12b-it, convirtiendo con convert_hf_to_gguf.py y cuantizando a Q4_K_M. La verificación de dequantización muestra una similitud coseno >= 0,998 en tensores muestreados, pero no se ha completado una ejecución de generación completa debido a límites de memoria del host de conversión (aproximadamente 6 GB), por lo que el build GGUF debe considerarse no verificado para generación.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat basada en etiquetas start_of_turn/end_of_turn de Gemma.
- Asistencia especializada en operaciones de dispositivos (device-ops) dentro del stack de THOX.
- Capacidad de razonamiento y código heredada del modelo base Gemma 4 12B-it (no documentada específicamente en la model card).
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la metadata.
- Modo de pensamiento (thinking): no disponible (no documentado).

## Casos de uso

- Asistencia en operaciones de dispositivos dentro del stack THOX: el adaptador está entrenado específicamente para tareas de device-ops, por lo que se emplearía como componente de un asistente interno que responde consultas sobre configuración, estado y operación de dispositivos.
- Automatización de diagnósticos operativos: con 246 ejemplos de operaciones, el modelo puede generar respuestas guiadas sobre procedimientos de diagnóstico, siempre con verificación humana antes de actuar.
- Integración en pipelines internos con guardrails: la model card indica que no es un asistente público alineado en seguridad, por lo que su uso previsto es detrás de los guardrails de THOX en entornos controlados.
- Prototipado rápido de asistentes de dominio: al ser un adaptador LoRA de rango 8 sobre un modelo de 12B, permite desplegar un asistente especializado con requisitos de almacenamiento reducidos (7,5 GB el repo completo).
- Despliegue en local con llama.cpp: el build GGUF Q4_K_M (7,38 GB) permite ejecutar el modelo en hosts con RAM suficiente mediante llama-cli, útil para entornos sin GPU dedicada.
- Evaluación de técnicas de fine-tuning ligero: sirve como referencia metodológica para adaptar modelos Gemma 4 12B a dominios verticales con QLoRA y publicar artefactos en formatos PEFT y GGUF.
- Generación de documentación operativa: el modelo puede redactar procedimientos y notas técnicas en inglés a partir de prompts sobre operaciones de dispositivos, sujeto a revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay resultados de THOX GATE49 publicados para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El build GGUF Q4_K_M ocupa 7.381.383.104 bytes (aproximadamente 7,4 GB), lo que sugiere un requisito de memoria en torno a 8 GB para carga y generación con llama.cpp.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (12B), cabría esperar ejecución en GPUs con 12-16 GB de VRAM o superiores, pero no hay datos publicados.
- Cabe en GPU de consumo: no confirmado; el build GGUF Q4_K_M podría caber en GPUs de 8-12 GB, pero no se ha verificado una ejecución de generación completa.
- Opciones de despliegue: PEFT + transformers (adaptador sobre el modelo base), llama.cpp (build GGUF Q4_K_M). No hay build publicado en Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOps-12B | 12B (base) + LoRA rango 8 | No disponible | Gemma | PEFT safetensors, GGUF Q4_K_M | Público en HF |
| google/gemma-4-12b-it | 12B | No disponible | Gemma | Safetensors | Público en HF |
| unsloth/gemma-4-12b-it | 12B | No disponible | Gemma | Safetensors | Público en HF |

Las alternativas comparables serían el propio modelo base Gemma 4 12B-it y su variante de unsloth, que comparten arquitectura y licencia; ThoxOps-12B se diferencia únicamente por el adaptador LoRA especializado en device-ops.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (246 ejemplos): el alcance es estrecho y las salidas deben verificarse antes de actuar sobre ellas.
- No es un asistente público alineado en seguridad; requiere despliegue detrás de guardrails de THOX.
- Fuera de alcance: control no supervisado de dispositivos físicos sin paso de confirmación.
- El build GGUF Q4_K_M no está verificado para generación: la conversión se validó a nivel de tensores (coseno >= 0,998), pero no se completó una ejecución de generación por límites de memoria del host.
- No hay build publicado en Ollama; la publicación es una decisión separada.
- Solo soporta inglés según la metadata.
- Licencia Gemma: existen términos y restricciones de uso comercial que deben revisarse en el texto de la licencia antes de desplegar en producción.
- Sin resultados de evaluación publicados (THOX GATE49 no disponible), lo que impide validar el rendimiento frente a alternativas.
- La model card contiene notas de visibilidad que indican que el repositorio es público en Hugging Face Hub, aunque el texto original lo describía como privado o interno; los términos de licencia y límites de uso siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOps-12B
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Pesos de precisión completa usados para el merge: https://huggingface.co/unsloth/gemma-4-12b-it
