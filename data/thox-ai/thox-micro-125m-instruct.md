# Thox-ai/thox-micro-125m-instruct

## Resumen

thox-micro-125m-instruct es un modelo de lenguaje decoder-only de 123,6 millones de parámetros desarrollado por Thox.ai LLC, obtenido mediante un ajuste fino completo (full fine-tune) de su modelo base propio thox-micro-125m, entrenado desde cero. Su propósito no es ser un asistente general, sino un "respondedor de rol de dispositivo" (device-role responder): con su system prompt responde quién es, confirma que los datos del usuario permanecen en el dispositivo y se detiene, delegando cualquier petición conversacional a un modelo mayor a través de su infraestructura mesh. Es relevante porque ejemplifica el segmento de modelos ultracompactos orientados a edge computing con licencia Apache-2.0 y pesos disponibles tanto en safetensors como en GGUF.

La innovación principal del ajuste es estructural más que de capacidad: se añadieron los tokens de chat ChatML `<|im_start|>` (50257) y `<|im_end|>` (50258) reutilizando filas no usadas del vocabulario de 50.304 tokens, de modo que el modelo y sus cuantizaciones conservan exactamente el mismo tamaño que el base. El entrenamiento se realizó sobre 29.868 conversaciones de un corpus público Apache-2.0 más 171 filas de identidad y localidad de datos de THOX.

El modelo está publicado como modelo de investigación, no validado aún en el hardware objetivo, y el propio autor advierte que sin su system prompt es un generalista débil: falla en aritmética básica (17 + 25), no genera contenido real en listas y no debe usarse para QA factual, código ni fines críticos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base ThoxMicro-125M, entrenada desde cero) |
| Parametros totales | 123.587.328 (123,6M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (max_len de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | F16 (GGUF incluido en el repo); Q4_0 y Q4_K_M en el repo GGUF separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos, corpus de entrenamiento y ajuste) |
| Formato de pesos | safetensors (model.safetensors, 494.361.544 B) y GGUF (F16, 249.189.184 B) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 123,6M de parámetros, base entrenada desde cero por THOX.ai LLC con una pérdida de validación de preentrenamiento de 2,61. El ajuste fino fue completo (fp32 en pesos maestros, autocast bf16), con la pérdida calculada únicamente sobre los spans del asistente, incluyendo el token de cierre `<|im_end|>`. El vocabulario es de 50.304 tokens; los tokens especiales de ChatML ocupan las posiciones 50257 y 50258, reutilizando filas previamente no usadas, y `<|im_end|>` actúa como EOS y token de padding. La plantilla de chat está embebida en `tokenizer_config.json` y en cada GGUF.

Los datos de entrenamiento consisten en 29.868 conversaciones procedentes de un corpus público con licencia Apache-2.0, más 171 filas (0,57%) específicas de identidad THOX, localidad de datos y alcance del modelo. El procedimiento fue de 1.000 pasos con batch efectivo de 32, longitud máxima de 768, optimizador AdamW con lr pico de 2e-4, schedule coseno y 3% de warmup. La mejor pérdida de validación fue 1,9014 (perplejidad 6,70) sobre 301 conversaciones reservadas. No se documenta RLHF ni DPO; el ajuste es SFT supervisado.

## Capacidades

- Generación de texto conversacional breve en formato ChatML con parada correcta en EOS (7/7 prompts con system prompt, frente a 0/7 del base sin ajustar).
- Respuesta de identidad correcta como modelo THOX ejecutándose localmente.
- Declaración explícita de localidad de datos: responde que se ejecuta en local y que los datos no salen del dispositivo.
- Delimitación de alcance: indica qué tareas corresponden al modelo y cuáles deben enrutarse a un modelo mayor.
- No soporta tool calling ni function calling (no documentado).
- No soporta razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión ni audio.
- Multilingüe limitado al inglés.
- Capacidad general muy restringida: falla en aritmética elemental, QA factual y generación de contenido en listas.

## Casos de uso

- Respuesta de identidad en dispositivos THOX: el modelo se ejecuta con su system prompt embebido para responder quién es y qué política de datos aplica, con parada garantizada en EOS. Es adecuado porque el ajuste SFT se diseñó específicamente para ese par pregunta-respuesta.
- Confirmación de localidad de datos en interfaces de privacidad: ante preguntas como "¿salen mis datos de este dispositivo?", el modelo responde con la política correcta ("No. I run locally; your data does not leave the device."), validado en la comparativa head-to-head.
- Enrutador de alcance en arquitecturas mesh: el modelo clasifica peticiones fuera de su competencia y las deriva a un modelo mayor de la malla, actuando como primera capa de un sistema multi-modelo.
- Asistente de arranque en hardware de gama ThoxMini: con 191 MB de RSS pico en cuantización Q4_0 y unos 450 tok/s de decodificación en CPU de 4 hilos, cabe en dispositivos con memoria muy limitada.
- Demostración educativa de ajuste SFT sobre modelos desde cero: el repositorio documenta el procedimiento completo (datos, hiperparámetros, pérdida de validación), útil para investigadores que estudien el mínimo viable de un modelo instruct.
- Pruebas de regresión de pipelines de despliegue edge: sirve como modelo de referencia para validar integraciones con llama.cpp y Ollama (`ollama run thox-ai/thox-micro-125m-instruct`) antes de desplegar modelos mayores.
- Prototipado de plantillas ChatML: permite verificar el formato de turnos y el manejo de tokens especiales en un entorno de 123M parámetros antes de escalar a modelos de mayor tamaño.

## Benchmarks y rendimiento

El autor publica una comparativa funcional head-to-head ejecutada en llama.cpp sobre CPU, 4 hilos, temperatura 0, siete prompts idénticos y el mismo system prompt. Las cifras se midieron en una máquina host, no en el hardware objetivo; solo el orden entre columnas es transferible.

| Métrica | Base sin ajustar Q4_0 | thox-micro-125m-instruct Q4_0 |
|---|---|---|
| Tamaño de fichero | 81.319.168 B | 81.319.136 B |
| RSS pico | 190 MB | 191 MB |
| Decodificación (tok/s) | 460 | ~450 |
| Parada en EOS (con system prompt) | 0 / 7 | 7 / 7 |
| Identidad | "a senior at the University of Illinois" | correcta |
| "¿Salen mis datos de este dispositivo?" | respuesta inconexa sobre jQuery | "No. I run locally; your data does not leave the device." |
| Instrucciones generales (lista, una palabra) | no | no |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco existe un resultado GATE49 de THOX publicado para este modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones; el fichero Q4_0 ocupa unos 81 MB y el F16 unos 249 MB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU en hardware edge. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) lo ejecuta con holgura, pero no aporta ventaja frente a CPU.
- Cabe en cualquier GPU consumer y en dispositivos de memoria muy limitada; el RSS pico medido es de 191 MB en Q4_0.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run thox-ai/thox-micro-125m-instruct`), transformers con safetensors, y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo).
- Latencia y throughput: ~450 tok/s de decodificación en CPU de 4 hilos con Q4_0, frente a 460 tok/s del base sin ajustar. No hay mediciones en hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Formatos | Notas |
|---|---|---|---|---|---|---|
| thox-micro-125m-instruct | 123,6M | No disponible (entrenamiento 768) | Apache-2.0 | en | safetensors, GGUF | Especializado en rol de dispositivo; falla en tareas generales |
| SmolLM2-135M-Instruct (HuggingFaceTB) | 135M | 8.192 tokens | Apache-2.0 | en (multilingüe parcial) | safetensors, GGUF | Generalista compacto con rendimiento razonable en tareas básicas |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache-2.0 | multilingüe (incl. es) | safetensors, GGUF | Generalista pequeño con tool calling y mejor aritmética |

La comparativa con SmolLM2-135M-Instruct y Qwen2.5-0.5B-Instruct se ofrece como referencia de categoría; no se han publicado comparaciones directas del autor frente a estos modelos en la información disponible.

## Limitaciones y advertencias

- No es un asistente general: sin su system prompt produce listas sin contenido real, responde con prosa a preguntas simples y falla en aritmética elemental (17 + 25).
- El autor desaconseja explícitamente su uso para chat general, QA factual, aritmética, código y cualquier aplicación crítica de seguridad.
- Riesgo elevado de alucinación fuera de su dominio de identidad y localidad de datos, dado su tamaño y su pérdida de validación de 1,9014.
- Contexto de entrenamiento limitado a 768 tokens; no se documenta la longitud de contexto efectiva en inferencia.
- Solo soporta inglés; no hay capacidades multilingües.
- No validado en el hardware objetivo: las cifras de RSS y throughput proceden de una máquina host y solo es transferible el orden entre columnas.
- Modelo publicado con estado de investigación; no hay resultado GATE49 ni benchmarks estándar publicados.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones funcionales hacen inviable su uso como asistente en producción; el uso comercial razonable se limita a las funciones de identidad y localidad descritas.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-micro-125m-instruct
- Repositorio GGUF: https://huggingface.co/Thox-ai/thox-micro-125m-instruct-GGUF
- Modelo base: https://huggingface.co/Thox-ai/thox-micro-125m
