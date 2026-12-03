# sidhrth/BI-1s

## Resumen

BI-1s (Better Intelligence 1 Small) es un modelo compacto multimodal de visión y texto desarrollado por sidhrth (plataforma "Better Intelligence", proyecto "Have an Idea") como un ajuste fino del modelo LiquidAI/LFM2.5-VL-1.6B. Su objetivo es ofrecer un asistente visual y conversacional que funcione íntegramente en local, sin conexión y dentro de un presupuesto de memoria de 2 GB de RAM, orientado a dispositivos móviles y edge computing.

El modelo combina un backbone de lenguaje LFM2.5 híbrido de convolución corta y atención GQA (1.170 millones de parámetros totales según los pesos en safetensors) con una torre de visión SigLIP2, y se distribuye en dos formatos de despliegue verificados: GGUF para llama.cpp con proyector multimodal mmproj, y LiteRT-LM para ejecución nativa en Android y entornos embebidos.

Su relevancia radica en la combinación de multimodalidad, licencia abierta (LFM Open License v1.0) y un perfil de memoria medido y documentado (1213 MiB en GGUF, 1623 MiB en LiteRT-LM con contexto de 2048 tokens), lo que lo sitúa en la categoría de VLM realmente desplegables en hardware de consumo y móvil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido LFM2.5 (convolución corta + GQA) con torre de visión SigLIP2 |
| Parámetros totales | 1.170.340.608 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (verificado en las pruebas publicadas) |
| Tipos de cuantización | Q4_K_M (imatrix) para texto, Q8_0 para mmproj, INT4 para LiteRT-LM, LoRA en bf16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | safetensors, GGUF, LiteRT-LM (.litertlm), adaptador PEFT LoRA (bf16) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-VL-1.6B (revisión 919fde3d022e3f90a4716006f993938ee8c2eb97), que combina un backbone de lenguaje LFM2.5 de tipo híbrido con convolución corta y atención con query grouping (GQA) junto con una torre de visión SigLIP2. Sobre esta base se aplicó un ajuste fino en tres etapas: una primera etapa de SFT de texto con 8.100 filas curadas (BID v1.0 e identidad) usando QLoRA de 4 bits NF4 con cómputo en BF16, torre de visión congelada, 507 pasos, eval_loss de 0,5948 y precisión media por token de 0,8413; una segunda etapa multimodal de visión y texto con 1.500 registros, torre de visión congelada en bfloat16 nativo, train_loss de 0,5377 y eval_loss de 0,3454; y una tercera etapa de pulido de identidad y anclaje con 320 filas mixtas y train_loss de 0,6639.

La innovación técnica destacable es la corrección denominada "Fix B", que mueve la operación 2x2 de pixel_unshuffle dentro del codificador de visión de LiteRT para evitar el recorte del cuarto superior de la imagen, garantizando cobertura visual de fotograma completo (verificada con OCR en el cuarto inferior). El modelo se distribuye además con un decodificador GGUF cuantizado Q4_K_M con imatrix y un proyector multimodal Q8_0.

## Capacidades

- Generación de texto y razonamiento conversacional con identidad de asistente coherente, con o sin prompt de sistema.
- Comprensión de imágenes: descripción, identificación de colores dominantes, OCR centrado y OCR en el cuarto inferior, reconocimiento de formas geométricas y conteo de objetos.
- Procesamiento multimodal imagen-texto en un único flujo (pipeline image-text-to-text).
- Ejecución offline y en dispositivo, sin dependencia de servicios en la nube.
- Soporte de dos runtimes: llama.cpp con mmproj y LiteRT-LM.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido: no disponible (las etiquetas think se eliminaron durante el entrenamiento de la etapa 1).

## Casos de uso

- Asistente visual en móvil sin conexión: el paquete .litertlm INT4 (1052 MiB) permite ejecutar descripción de imágenes y OCR en un dispositivo Android con menos de 2 GB de RAM, útil en entornos sin red.
- Lectura de documentos y tickets en campo: el OCR verificado, incluido el cuarto inferior de la imagen, permite extraer texto de facturas, etiquetas o carteles en aplicaciones de inventario o logística.
- Accesibilidad para personas con discapacidad visual: descripción de escenas y objetos a partir de la cámara del teléfono, con latencia de ejecución local y sin enviar imágenes a terceros.
- Control de calidad visual en línea de producción: identificación de colores dominantes y conteo de objetos en imágenes capturadas por cámaras industriales, desplegado en hardware embebido con llama.cpp.
- Clasificación y verificación de imágenes en aplicaciones de campo: reconocimiento de formas geométricas y comprobación de contenido visual en flujos de inspección con presupuesto de memoria estricto.
- Asistente conversacional embebido: diálogo multi-turno de texto con contexto de 2048 tokens en dispositivos con recursos limitados, integrable mediante la API de LiteRT-LM o llama.cpp.
- Prototipado de VLM en edge: base para experimentos de ajuste fino con LoRA (adaptador bf16 incluido) sobre tareas visuales específicas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo documenta verificaciones funcionales y consumo de memoria:

| Runtime | Pruebas de texto | Pruebas de visión | Peak RSS medido | Dentro de 2 GB |
|---|---:|---:|---:|---|
| GGUF (llama.cpp + mmproj) | 4/4 | 5/5 | 1213,43 MiB | Sí |
| LiteRT-LM (.litertlm INT4) | 4/4 | 5/5 | 1623,45 MiB | Sí |

Las pruebas se realizaron con contexto de 2048 tokens, ejecución en CPU y medición mediante /usr/bin/time -v (VmHWM).

## Requisitos de hardware

- VRAM/RAM estimada: 1213 MiB de Peak RSS en GGUF (Q4_K_M + mmproj Q8_0) y 1623 MiB en LiteRT-LM INT4, ambas con contexto de 2048 tokens.
- GPU recomendadas: no disponible; las mediciones publicadas son en CPU. El tamaño reducido permite inferencia en GPU de consumo, pero no se documentan cifras.
- Cabe en GPU de consumo: sí por tamaño (modelo de ~1,2 B de parámetros y ~1,3 GB en GGUF), aunque no se aportan mediciones en GPU.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli para visión, llama-completion para texto) y LiteRT-LM >= 0.20.0 con caché de pesos en disco.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BI-1s | 1,17 B | 2048 tokens | Imagen + texto | LFM Open License v1.0 | Hugging Face (GGUF, LiteRT-LM, LoRA) |
| LiquidAI/LFM2.5-VL-1.6B | ~1,6 B (según nombre) | No disponible | Imagen + texto | LFM Open License v1.0 | Hugging Face |
| Alternativas de VLM compactos de otros proveedores | No disponible | No disponible | Imagen + texto | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados; el ajuste fino se realizó sobre datasets propios (BID v1.0) sin especificar cobertura lingüística.
- Riesgo de alucinación inherente a modelos de 1,2 B de parámetros; las respuestas visuales deben validarse en aplicaciones críticas.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso, lo que limita su uso como agente.
- Las etiquetas think se eliminaron en el entrenamiento, por lo que no hay modo de razonamiento explícito.
- Licencia LFM Open License v1.0: es necesario revisar el archivo LICENSE para confirmar condiciones de uso comercial, que pueden incluir restricciones.
- El modelo base tiene ~1,6 B de parámetros según su nombre, mientras que los pesos de BI-1s suman 1,17 B; conviene verificar la correspondencia exacta de la arquitectura antes de desplegar.
- Solo se han verificado 4 pruebas de texto y 5 de visión; la cobertura funcional es limitada y no sustituye a una evaluación exhaustiva.
- Las mediciones de memoria son en CPU con contexto de 2048 tokens; contextos mayores o ejecución en GPU no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sidhrth/BI-1s
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio del modelo
- LiteRT-LM: paquete pip litert-lm >= 0.20.0
- llama.cpp: runtime para GGUF y mmproj (llama-mtmd-cli, llama-completion)
