# sidhrth/BI-1s

## Resumen

BI-1s (Better Intelligence 1 Small) es un modelo de visión y lenguaje (VLM) compacto y orientado a ejecución local, desarrollado por sidhrth para la plataforma Better Intelligence de Have an Idea. Se construye como un fine-tune sobre LiquidAI/LFM2.5-VL-1.6B (revisión `919fde3d022e3f90a4716006f993938ee8c2eb97`), combinando un backbone híbrido LFM2.5 de 1.2B con atención GQA y convoluciones cortas, junto con un torre de visión SigLIP2. El modelo está diseñado para funcionar íntegramente en dispositivos móviles y edge con un presupuesto de memoria de 2 GB de RAM (Peak RSS <= 2.048 MiB).

Su relevancia actual radica en que demuestra que un asistente multimodal texto+visión puede ejecutarse offline en Android con dos runtimes distintos: GGUF vía llama.cpp con proyector multimodal `mmproj`, y LiteRT-LM en un único fichero `.litertlm` cuantizado a INT4. El autor publica mediciones verificadas de memoria y pruebas de visión (OCR, conteo de objetos, identificación de formas, OCR en el cuarto inferior de la imagen), lo que lo convierte en una opción práctica para aplicaciones de asistencia visual sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: backbone híbrido LFM2.5 (short-conv + GQA) + torre de visión SigLIP2 |
| Parametros totales | 1.2B en el backbone LFM2.5 (modelo base LFM2.5-VL-1.6B); el recuento exacto de parámetros del fine-tune no está verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuración verificada en las pruebas del autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (imatrix) para el decodificador, GGUF Q8_0 para el proyector de visión, LiteRT-LM INT4, adaptador PEFT LoRA en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM2.5-VL-1.6B) |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (texto + mmproj), LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-VL-1.6B, que combina un backbone híbrido LFM2.5 de 1.2B (convoluciones cortas y atención con query grouping) con una torre de visión SigLIP2. El fine-tune se realizó en tres etapas documentadas por el autor: una primera etapa de SFT de texto con 8.100 filas curadas (BID v1.0 + filas de identidad) usando QLoRA 4-bit NF4 en BF16, con la torre de visión congelada, 507 pasos y `eval_loss=0.5948`; una segunda etapa multimodal de SFT visión+texto con 1.500 registros, manteniendo la torre de visión en `bfloat16` nativo y obteniendo `train_loss=0.5377` y `eval_loss=0.3454`; y una tercera etapa de pulido de identidad y anclaje con 320 filas mixtas (`train_loss=0.6639`).

Una innovación técnica destacada en el empaquetado LiteRT-LM es la llamada "Fix B": el `pixel_unshuffle` 2x2 se mueve dentro del encoder de visión de LiteRT para evitar que se recorte el cuarto superior de la imagen, garantizando cobertura visual completa del fotograma. El autor verifica esta corrección con una prueba de OCR en el cuarto inferior de la imagen (`"BOTTOM 42"`). No se documentan detalles sobre RLHF o DPO.

## Capacidades

- Generación de texto conversacional con identidad de asistente configurable, con o sin system prompt.
- Comprensión de imágenes: descripción de escenas, identificación de colores dominantes, reconocimiento de formas geométricas, conteo de objetos y OCR (incluido texto en la parte inferior de la imagen gracias a Fix B).
- Razonamiento de texto en modo base, con etiquetas think eliminadas durante el SFT de texto.
- Soporte multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Ejecución offline en dispositivos compatibles tras descargar el modelo.
- Compatibilidad con dos runtimes: llama.cpp (GGUF + `mmproj`) y LiteRT-LM (`.litertlm`).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos del inglés en la información disponible.

## Casos de uso

- Asistencia visual offline en Android: la app Better Intelligence descarga BI-1s y permite conversar sobre imágenes sin conexión, con un pico de memoria medido de 1.213 MiB en GGUF y 1.623 MiB en LiteRT-LM, ambos por debajo de 2 GB de RAM.
- OCR en documentos y etiquetas: el modelo lee texto en cualquier zona de la imagen, incluido el cuarto inferior, lo que sirve para extraer datos de recibos, carteles o etiquetas en dispositivos móviles sin enviar la imagen a la nube.
- Accesibilidad para personas con discapacidad visual: descripción de escenas, identificación de colores y conteo de objetos en tiempo real desde la cámara del teléfono, con inferencia local y sin coste de red.
- Clasificación visual ligera en campo: identificación de formas geométricas y objetos en aplicaciones de inventario, inspección o educación, aprovechando el bajo consumo de memoria.
- Chat de texto en edge: conversaciones multi-turno de hasta 2048 tokens en dispositivos con recursos limitados, usando el fichero GGUF Q4_K_M de 697 MiB o el `.litertlm` INT4 de 1.052 MiB.
- Integración en pipelines de CI o pruebas automatizadas de visión: el autor documenta pruebas verificadas (4/4 texto, 5/5 visión) que pueden reproducirse con `llama-mtmd-cli` o `litert-lm` para validar regresiones en modelos on-device.
- Prototipado de asistentes multimodales embebidos: el adaptador PEFT LoRA en bf16 permite reentrenar o ajustar la identidad del asistente sobre el modelo base sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de entrenamiento y verificaciones funcionales:

| Metrica | Valor |
|---|---|
| Etapa 1 SFT texto: eval_loss | 0.5948 |
| Etapa 1 SFT texto: eval_mean_token_accuracy | 0.8413 |
| Etapa 2 SFT multimodal: train_loss | 0.5377 |
| Etapa 2 SFT multimodal: eval_loss | 0.3454 |
| Etapa 3 pulido identidad: train_loss | 0.6639 |
| Pruebas texto GGUF (llama.cpp) | 4/4 |
| Pruebas visión GGUF (llama.cpp) | 5/5 |
| Pruebas texto LiteRT-LM | 4/4 |
| Pruebas visión LiteRT-LM | 5/5 |
| Peak RSS GGUF (VmHWM) | 1213.43 MiB |
| Peak RSS LiteRT-LM (VmHWM) | 1623.45 MiB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 1.213 MiB (GGUF Q4_K_M + mmproj Q8_0) y 1.623 MiB (LiteRT-LM INT4) en ejecución CPU con contexto de 2048 tokens, ambos dentro de 2 GB de RAM.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU móvil y edge, no se documentan requisitos de GPU dedicada.
- Cabe en GPU de consumo: no se documenta; el diseño apunta a dispositivos móviles Android y equipos con poca RAM, no a tarjetas gráficas de escritorio.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--mmproj` para visión, `llama-completion` para texto), LiteRT-LM >= 0.20.0 (`litert-lm run`), y la app Better Intelligence para Android.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.
- Tamaño de los artefactos: `BI-1s-Q4_K_M.gguf` 697.0 MiB, `mmproj-BI-1s-Q8_0.gguf` 556.1 MiB, `BI-1s-int4.litertlm` 1.052,3 MiB; descarga combinada GGUF 1.253,1 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BI-1s | 1.2B (backbone LFM2.5) | 2048 | Si (SigLIP2) | LFM Open License v1.0 | Hugging Face, app Android |
| LiquidAI/LFM2.5-VL-1.6B | 1.6B | no disponible | Si | LFM Open License v1.0 | Hugging Face |
| Otros VLM on-device de ~1-2B | no disponible | no disponible | Si | variable | Hugging Face |

El modelo base LiquidAI/LFM2.5-VL-1.6B es la referencia directa: BI-1s añade un fine-tune de identidad y conversación, empaquetado GGUF y LiteRT-LM optimizado para 2 GB de RAM y la corrección Fix B de cobertura visual. No se dispone de datos de benchmarks comparativos frente a otros VLM on-device en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no disponibles en la información; no se garantiza un rendimiento multilingüe más allá del inglés documentado en los ejemplos.
- Riesgo de alucinación inherente a modelos de 1.2B, especialmente en OCR de imágenes de baja calidad o escenas complejas.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- La licencia LFM Open License v1.0 es "other" con términos específicos; es necesario revisar el fichero `LICENSE` antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo está optimizado para ejecución en CPU móvil; el rendimiento en GPU no está documentado.
- Las etiquetas think se eliminaron durante el SFT de texto, por lo que el modelo no expone razonamiento explícito en ese formato.
- Dependencia de versiones concretas de runtime: LiteRT-LM >= 0.20.0 y llama.cpp con soporte multimodal `mmproj`.

## Enlaces

- Hugging Face: https://huggingface.co/sidhrth/BI-1s
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- App Better Intelligence en Google Play: https://play.google.com/store/apps/details?id=com.aistudio.betterintelligence.mobile
- Web de Better Intelligence: https://haveanidea.co/
