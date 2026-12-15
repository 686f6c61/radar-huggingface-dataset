# Valen-Team/Valen-Decision-1.5-2B-GGUF

## Resumen

Valen-Decision-1.5-2B-GGUF es la conversión a formato GGUF del modelo Valen-Decision-1.5-2B, desarrollado por Valen-Team y basado en Qwen/Qwen3.5-2B. No es un modelo generativo al uso: está especializado en tareas de decisión y clasificación sobre entradas multimodales (texto e imagen), devolviendo salidas tipadas como elecciones (`choice`), puntuaciones (`score`), valores booleanos (`noul`) y cajas delimitadoras (`bbox`) en una única pasada hacia adelante.

El modelo resuelve problemas de clasificación estructurada —rutado de tickets, cribado de imágenes de producto, etiquetado de acciones en vídeo— sin necesidad de generar texto libre, lo que reduce latencia y elimina el riesgo de alucinación en la salida. Incorpora atención bidireccional por bloques y una cabeza de grounding para bbox, innovaciones respecto al modelo base.

Con 1.888.668.781 parámetros y licencia Apache 2.0, es relevante ahora porque ofrece una alternativa ligera y desplegable en CPU para pipelines de decisión que tradicionalmente requerían modelos generativos grandes o clasificadores ad-hoc. El repositorio GGUF incluye runtime propio (Valen custom llama.cpp 0.2.0) con endpoints `/v1/systemone` y `/v1/decisions`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional por bloques y cabeza de grounding bbox (base: Qwen/Qwen3.5-2B) |
| Parámetros totales | 1.888.668.781 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el runtime de ejemplo usa `-c 4096`) |
| Tipos de cuantización | F32 y Q8_0 (texto); vision file en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime custom llama.cpp 0.2.0); también pesos nativos para Transformers y ONNX en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y añade dos modificaciones arquitectónicas clave: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding bbox. Estas permiten que una sola pasada hacia adelante devuelva probabilidades para preguntas de tipo predicado, elección y puntuación, además de una caja delimitadora por cada pregunta bbox. El pipeline declarado es `image-text-to-text` con salida tipada estructurada.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, según indica la model card. El código de entrenamiento sí está liberado en GitHub (Valen-Team/Valen), lo que permite fine-tuning sobre datos propios. No se detalla en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El modelo referencia el paper arXiv:2612.19976.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo `choice`, `score` y `noul`.
- Verificación de requisitos sobre imágenes (cribado de producto, comprobación de atributos visuales).
- Identificación de acciones en vídeo.
- Salida estructurada tipada: probabilidades por candidato y cajas delimitadoras (bbox) con confianza.
- Evaluación de la petición completa en una sola pasada (single forward pass).
- Soporte multimodal texto + imagen mediante archivo de visión separado (`vision-native-limits-F32.gguf`).
- Servido mediante API HTTP con endpoints `/v1/systemone` y `/v1/decisions`.
- No es un modelo generativo de texto libre: no produce respuestas conversacionales abiertas.
- Soporte de tool calling / function calling: no disponible como tal; la salida estructurada cumple una función análoga en pipelines.

## Casos de uso

- Rutado de tickets de soporte: el modelo clasifica el mensaje del cliente en categorías predefinidas con probabilidades por candidato, integrándose en un sistema de asignación automática sin generar texto.
- Cribado de imágenes de producto: se envían imágenes junto con preguntas bbox o choice para verificar que cumplen requisitos (presencia de elementos, encuadre, atributos) antes de publicarlas en catálogo.
- Etiquetado de acciones en vídeo: la cabeza bbox y las preguntas choice permiten detectar y localizar acciones concretas en fotogramas, útil para indexación de archivo audiovisual.
- Moderación de contenido con umbrales de confianza: al devolver probabilidades calibradas, se pueden aplicar políticas de incertidumbre (derivar a revisión humana cuando la probabilidad cae en zona gris).
- Clasificación de sentimiento y urgencia en atención al cliente: preguntas `choice` sobre sentimiento y `score` sobre urgencia en una sola pasada, con latencia baja al no requerir decodificación autoregresiva.
- Pipelines de decisión en CPU sin GPU: el runtime Linux x86-64 con AVX2/FMA/F16C/BMI2 permite desplegar en servidores sin acelerador, adecuado para entornos con restricciones de hardware.
- Fine-tuning sobre datos propios: el código de entrenamiento liberado permite adaptar el modelo a taxonomías de decisión específicas de cada organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona un "Decision Index" como métrica propia, pero no se proporcionan valores numéricos en la información disponible.

Sí se publican datos de fidelidad de la conversión GGUF frente al modelo nativo en FP32 (diferencias máximas absolutas, gate de 0.08 en probabilidad):

| Archivo | Probabilidad | Box | Confianza bbox |
|---|---:|---:|---:|
| F32 | 0.00262 | 0.1011 | 0.0863 |
| Q8_0 | 0.01092 | 0.0992 | 0.0856 |

## Requisitos de hardware

- VRAM/RAM para inferencia: Q8_0 texto ~1.90 GiB; F32 texto ~7.05 GiB; archivo de visión ~1.23 GiB adicional para peticiones de imagen y bbox.
- El runtime oficial de ejemplo es CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2), sin GPU requerida.
- Cabe en cualquier equipo consumer con suficiente RAM (Q8_0 + visión ~3.1 GiB).
- GPU recomendadas: no disponible en la información; el runtime documentado es CPU.
- Opciones de despliegue: runtime Valen custom llama.cpp 0.2.0 (`serve`), pesos nativos con Transformers, ONNX (repos separados), API HTTP gratuita y Space de playground.
- Latencia y throughput: no disponibles; la model card destaca que la petición completa se evalúa en una sola pasada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como alternativas de la misma familia se ofrecen otros tamaños del propio Valen-Decision-1.5 (0.8B, 4B, 9B y 27B), con mayor puntuación en Decision Index a mayor tamaño y mayores requisitos de memoria y cómputo. La comparación con modelos de clasificación o decisión de terceros no está disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni conversaciones abiertas; su uso está restringido a salidas tipadas.
- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Riesgo de alucinación reducido por la salida estructurada, pero las probabilidades pueden estar mal calibradas en dominios fuera de distribución.
- La conversión GGUF introduce diferencias numéricas frente al modelo nativo (hasta ~0.10 en coordenadas de caja), relevante para aplicaciones sensibles a la precisión del bbox.
- El runtime GGUF es un fork custom de llama.cpp (versión 0.2.0) con endpoints propios; no es compatible directamente con llama.cpp estándar, Ollama o vLLM según la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las notas de licencia del modelo base Qwen/Qwen3.5-2B y de los datos de entrenamiento no públicos.
- El repositorio ocupa 15.4 GB por incluir múltiples archivos (F32, Q8_0, visión, manifiestos).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-GGUF
- Modelo nativo 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Modelo ONNX 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Otros tamaños: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B, https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B, https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B, https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guía GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/ (API basics, local inference, ticket routing, product screening, video tagging)
- Paper: arXiv:2612.19976
