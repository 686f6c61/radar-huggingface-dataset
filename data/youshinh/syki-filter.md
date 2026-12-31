# youshinh/syki-filter

## Resumen

syki-filter v1.1 es un modelo de clasificación de tokens (NER) especializado en la detección de información personal identificable (PII) y entidades sensibles en textos en japonés e inglés. Lo desarrolla youshinh como componente del proyecto syki, un sistema de pseudonimización local de datos antes de enviarlos a APIs de LLM en la nube. El modelo se basa en `sbintuitions/modernbert-ja-130m` (MIT) y se ha afinado sobre los conjuntos `nvidia/Nemotron-PII-Japan` y `nvidia/Nemotron-PII`, además de datos propios bilingües de Markdown, código y notas técnicas.

Su relevancia radica en que ofrece detección de entidades dependientes del contexto (`PER`, `ORG`, `LOC`, `ID`) en un único pase de encoder sobre CPU, con un tamaño de 127,42 MiB en ONNX INT8 y una latencia mediana de 55,70 ms para 500 caracteres con 8 hilos. Al no generar texto, permite pseudonimización determinista y reversible de forma 100 % local, delegando los formatos deterministas (correos, teléfonos, claves API) a capas de reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), basado en `sbintuitions/modernbert-ja-130m` |
| Parametros totales | 130 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ONNX (MatMul y Embedding por fila en INT8; cabeza `classifier` en FP32) |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8), 127,42 MiB; repositorio de 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT de 130 millones de parámetros orientado a japonés. Se ha entrenado para clasificación de tokens con cuatro etiquetas: `PER` (nombres de persona no registrados), `ORG` (organizaciones), `LOC` (direcciones concretas de calle o instalaciones) e `ID` (identificadores dependientes del contexto). Los datos de entrenamiento combinan `nvidia/Nemotron-PII-Japan`, `nvidia/Nemotron-PII` (inglés), notas bilingües del dominio syki en Markdown, código y lenguaje coloquial, y negativos técnicos duros.

La cuantización selectiva a INT8 deja la cabeza de clasificación en FP32 para preservar la precisión de las puntuaciones. El modelo está diseñado para funcionar como capa 2 dentro de una arquitectura de filtrado por capas: la capa 1 (expresiones regulares) cubre correos, teléfonos y claves API, y la capa 2 (este modelo) detecta entidades contextuales. No se ha publicado información sobre RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Extracción de spans de PII contextual: nombres de persona (`PER`), organizaciones (`ORG`), direcciones y ubicaciones específicas (`LOC`) e identificadores contextuales (`ID`).
- Procesamiento bilingüe japonés-inglés, incluidos documentos con mezcla de idiomas (code-mixing).
- Funciona sobre notas, correos, tablas Markdown y fragmentos de código.
- Inferencia 100 % local en CPU sin generación de texto, con latencia mediana de 55,70 ms (P95 61,18 ms) para 500 caracteres con 8 hilos.
- Diseñado para integrarse en pipelines de pseudonimización determinista y rehidratación sin pérdida.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de clasificación de tokens, no un modelo generativo.

## Casos de uso

- Pseudonimización antes de llamar a LLM en la nube: el modelo detecta nombres, organizaciones y direcciones en el prompt del usuario y los sustituye por marcadores antes de enviarlo a una API externa, permitiendo rehidratar la respuesta localmente.
- Cumplimiento de privacidad en atención al cliente: análisis de tickets y correos en japonés e inglés para enmascarar PII antes de almacenarlos o enviarlos a sistemas de terceros.
- Anonimización de documentación técnica: procesamiento de notas con tablas Markdown y fragmentos de código, donde los negativos técnicos duros reducen falsos positivos sobre identificadores de SKU o etiquetas de cuantización.
- Filtrado previo a generación de imágenes: detección de nombres y direcciones en prompts antes de enviarlos a APIs de generación de imágenes, evitando fugas de datos personales.
- Auditoría de conjuntos de datos: escaneo masivo de corpus bilingües en CPU para localizar y etiquetar PII antes de publicar datasets.
- Enmascarado en tiempo real en entornos sin GPU: despliegue en portátiles o servidores modestos gracias al formato ONNX INT8 y a la latencia inferior a 100 ms por documento.
- Preprocesado para pipelines de RAG: limpieza de documentos internos antes de indexarlos en un almacén vectorial compartido.

## Benchmarks y rendimiento

Resultados publicados por el autor con umbral `tau = 0,50` sobre el modelo INT8 ONNX de 127,42 MiB:

| Conjunto de evaluacion | Char Leakage Rate | Entity Leakage Rate | Exact F1 | Zero-PII FP Rate |
|---|---|---|---|---|
| Japanese Memos (`ja_memo`, 100 docs) | 0,00 % (cota 0,07 %) | 0,00 % | 99,61 % | 0,00 % |
| Japanese Tech Hard Negatives (`ja_hard_neg`, 300 docs) | 0,00 % (cota 0,04 %) | 0,00 % | 99,18 % | 0,00 % |
| English Memos (`en_memo`, 100 docs) | 0,43 % (cota 0,68 %) | 4,58 % | 93,28 % | 0,00 % |
| English Nemotron Holdout (`en_nemotron`, 300 docs) | 2,71 % (cota 3,02 %) | 3,89 % | 95,68 % | 0,00 % |

Latencia en CPU (500 caracteres, padding dinámico): 8 hilos P50 55,70 ms / P95 61,18 ms; 4 hilos P50 88,05 ms / P95 89,93 ms.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU.
- Tamaño en disco: 127,42 MiB (ONNX INT8); repositorio completo de 0,3 GB.
- CPU: funciona con 4 u 8 hilos; la latencia escala de 88,05 ms a 55,70 ms (P50) al pasar de 4 a 8 hilos.
- GPU: no se han publicado requisitos ni cifras para GPU.
- Despliegue: formato ONNX, integrable con ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos generativos).
- Throughput: no disponible de forma explícita; con ~55 ms por documento de 500 caracteres se pueden procesar del orden de 18 documentos por segundo con 8 hilos.

## Comparativa con modelos similares

El autor publica una comparación sobre un conjunto sintético de 75 documentos (65 con PII y 10 negativos técnicos), evaluando solo el modelo sin capas de reglas:

| Metrica | syki-filter v1.1 | Modelo A mismo tamano | Modelo B mismo tamano |
|---|---|---|---|
| Recall de caracteres `PER` + `LOC` | 100 % | 100 % | 75,4 % |
| Deteccion de `ORG` | 100 % | N/A | N/A |
| Idiomas | JA + EN | JA | JA |
| Latencia por documento (CPU) | ~50 ms | ~50 ms | ~50 ms |

Los modelos comparados no se identifican por nombre en la model card. El autor advierte de que se trata de una prueba sintética fuera de dominio, no un benchmark formal, y que syki-filter delega por diseño los formatos deterministas (correos, teléfonos) a reglas regex, por lo que su recall aislado en esas categorías es 0 %.

## Limitaciones y advertencias

- El recall de correos electrónicos y teléfonos es 0 % de forma deliberada: el modelo no cubre formatos deterministas y depende de capas de reglas adicionales.
- Sin postprocesado, el modelo produce más falsos positivos sobre cadenas técnicas e identificadores fuera de distribución que los modelos comparados; en syki se corrige con recorte de fronteras y una lista de exclusión de 27 términos técnicos y etiquetas de cuantización.
- El rendimiento en inglés es inferior al de japonés: la tasa de fuga de entidades sube al 4,58 % en `en_memo` y al 3,89 % en `en_nemotron`, frente al 0,00 % en los conjuntos japoneses.
- La comparación con modelos del mismo tamaño se basa en un conjunto sintético de 75 documentos, no en un benchmark estándar.
- No se ha publicado información sobre sesgos, longitud máxima de contexto ni comportamiento en idiomas distintos de japonés e inglés.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- Es un modelo de clasificación de tokens, no generativo: no puede usarse para responder preguntas ni generar texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-filter
- README en japonés: https://huggingface.co/youshinh/syki-filter/blob/main/README.ja.md
- Repositorio syki: https://github.com/youshinh/syki
- Repositorio syki-gate: https://github.com/youshinh/syki-gate
- Vídeo de presentación (EN): https://youtu.be/EKQ3n2gvK8s
- Vídeo de presentación (JA): https://youtu.be/Oflt-sd5Lps
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset japonés: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset inglés: https://huggingface.co/datasets/nvidia/Nemotron-PII
