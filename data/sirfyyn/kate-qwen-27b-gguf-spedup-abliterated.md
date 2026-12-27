# sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated

## Resumen

Kate-Qwen-27B-GGUF-SpedUp-Abliterated es una cuantización GGUF en formato IQ4_XS de un modelo de 27.000 millones de parámetros derivado de ukisai/Swift-1.5-Qwen3.8-27b, publicado por el usuario sirfyyn. Sobre la base se ha aplicado un proceso de "abliteration" (eliminación de la dirección de rechazo en los pesos) que desactiva las negativas de seguridad del modelo original, y una cuantización "sanada" (healing) bloque a bloque frente al modelo BF16 de referencia.

El paquete incluye además una cabeza de borrador (draft head) DSpine de bloques 16 para decodificación especulativa, una matriz de importancia y un codificador visual en BF16 que habilita entrada de imágenes. El autor reporta 174,0 tokens/s en tareas de agente con FLE Link 0.1.21 sobre una GPU de 32 GB (RTX PRO 4500 Blackwell), y una precisión del 85,8–87,0 % en 900 preguntas de imagen públicas.

Es relevante para desarrolladores e investigadores que necesiten un modelo multimodal de ~27B ejecutable en GPU de consumo con cuantización de 4 bits, decodificación especulativa y sin filtros de rechazo, aunque su licencia y la eliminación de alineamiento de seguridad imponen restricciones importantes para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8, etiqueta `qwen3_8`); no disponible confirmar si MoE |
| Parametros totales | ~27B (nombre del modelo y base; recuento no verificado por el repositorio) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix, receta R1-A, variante sanada A2); Q4_K_M para la cabeza DSpine |
| Idiomas soportados | No disponibles (etiqueta `german` en el repo; el README no declara lista oficial) |
| Licencia | swift-open-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (llama.cpp) |

Metadatos verificables del repositorio: tamaño total 33,2 GB; creado el 2026-11-16; actualizado el 2026-12-27; 8.143 descargas; 0 likes; pipeline `image-text-to-text`.

Desglose de archivos publicado por el autor:

| Archivo | Tamaño | Función |
|---|---|---|
| `kate-27b-IQ4_XS-imat-R1-A-heal-A2.gguf` | 15,48 GB | Kate v2, modelo principal sanado |
| `kate-27b-IQ4_XS-imat-R1-A.gguf` | 15,48 GB | Kate v1, versión previa sin sanar |
| `Qwen3.8-27B-DSpine-b16-Q4_K_M.gguf` | 1,17 GiB | Cabeza borrador DSpine, bloque 16 (weights de tencent, Apache-2.0) |
| `kate-imatrix-A.gguf` | 27,3 MB | Matriz de importancia A |
| `mmproj-kate-BF16.gguf` | 931 MB | Codificador visual (mmproj, BF16) para entrada de imagen con `-mm` |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-1.5-Qwen3.8-27b, sobre el que sirfyyn aplica un proceso de abliteration: eliminación de la dirección de rechazo de los pesos. Según la model card, el modelo conserva la torre de visión del base, convertida a GGUF como `mmproj` en BF16, byte a byte idéntica a la que usa el modelo hermano Katy. No se documenta el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en la base.

La innovación técnica principal es el proceso de sanado de la cuantización (v2), descrito en la model card:

- Se procesa un bloque decodificador cada vez (64 bloques en total). La versión cuantizada y la BF16 reciben la misma entrada: activaciones BF16 de 393.216 tokens de texto público de calibración (192 secuencias de 2.048 tokens).
- La pérdida es el error cuadrático medio normalizado entre las salidas de ambos bloques; no intervienen logits, modelo profesor ni retropropagación de extremo a extremo.
- En tensores IQ4_XS se ajustan la escala fp16 del superbloque (como d₀·exp(θ)) y, para cada código de 4 bits, si redondea a su vecino inferior o superior en la rejilla (AdaRound, con elección suave empujada a 0/1 duro).
- Resultado declarado: divergencia KL en texto retenido de −4,0 %, mejor en 5 de 8 tipos de texto, peor en ninguno, rechazos sin cambios, mismo tamaño y tipos de tensor.

La aceleración se apoya en decodificación especulativa mediante la cabeza DSpine de tencent (bloques 16, Q4_K_M) y en el motor FLE (fork de sirfyyn de llama.cpp).

## Capacidades

- Generación de texto conversacional (pipeline `conversational`).
- Razonamiento de varios pasos y uso como agente de larga ejecución (el autor lo emplea como agente doméstico en una sola RTX PRO 4500 Blackwell).
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante el codificador `mmproj-kate-BF16.gguf` con la opción `-mm`.
- Sin filtros de rechazo: tras la abliteration, el modelo no rechaza peticiones que el original sí rechazaba por motivos de seguridad.
- Decodificación especulativa con la cabeza DSpine incluida para acelerar inferencia en llama.cpp/FLE.
- Capacidades de visión evaluadas por el autor: 85,8–87,0 % de aciertos en 900 preguntas de imagen públicas.
- Soporte de tool calling, function calling o multilingüismo detallado: no disponible en la información proporcionada.

## Casos de uso

- Agente de automatización local persistente: el autor lo ejecuta alrededor del reloj en una GPU de 32 GB para gestionar tareas del sistema; la ausencia de rechazos permite órdenes de administración que el base rechazaría, y la decodificación especulativa mantiene el throughput en 174–187 tok/s.
- Inferencia multimodal en escritorio: añadiendo `-mm mmproj-kate-BF16.gguf` a la orden de arranque, el modelo responde preguntas sobre imágenes con precisión reportada de ~86 %, útil para análisis de capturas y documentos.
- Procesamiento de documentos con OCR y descripción: al aceptar pares imagen-texto y mantener el contexto conversacional, encaja en pipelines que describen o extraen contenido de imágenes.
- Evaluación de cuantización y técnicas de sanado por parte de investigadores: el repo publica tanto v1 como v2 del mismo tamaño y tipos de tensor, más la matriz de importancia, lo que permite reproducir la comparación de divergencia KL.
- Generación de texto sin filtros en entornos controlados: investigación sobre comportamiento de modelos abliterated y estudio del efecto de la eliminación de la dirección de rechazo.
- Despliegue con decodificación especulativa en llama.cpp: la cabeza DSpine y el motor FLE permiten experimentar con aceleración por borrador sin reentrenar el modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni GSM8K). Datos propios del autor sobre el modelo cuantizado:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad en tareas de agente | 174,0 tok/s | FLE Link 0.1.21, GPU de 32 GB |
| Velocidad en tareas de agente | 187,0 tok/s | Configuración de producción del autor, mismas tareas |
| Ancho de banda de memoria | ~50 tok/s como límite sin especulación | Según el autor, superado mediante decodificación especulativa y DSpine |
| Divergencia KL (v2 vs BF16) | −4,0 % en texto retenido | Mejor en 5 de 8 tipos de texto, peor en ninguno |
| Precisión visual | 85,8–87,0 % | 900 preguntas de imagen públicas |

## Requisitos de hardware

- VRAM estimada: el archivo principal `kate-27b-IQ4_XS-imat-R1-A-heal-A2.gguf` ocupa 15,48 GB; el codificador visual 931 MB y la cabeza DSpine 1,17 GiB. Por encima de ~18–20 GB de VRAM se debería acomodar el conjunto con KV cache, aunque el autor no publica una cifra oficial de VRAM; la referencia es su GPU de 32 GB.
- GPU recomendadas: RTX PRO 4500 Blackwell de 32 GB (equipo del autor). GPU con 24 GB como RTX 4090 puede ser insuficiente si se carga también el codificador visual y la cabeza especulativa; no disponible confirmación por parte del autor.
- GPU de consumo: no disponible evidencia de ejecución estable en GPUs de 16 GB; el repo menciona en otro modelo (Tess) soporte para 32, 24 y 16 GB, pero no para Kate.
- Opciones de despliegue: llama.cpp, el motor FLE de sirfyyn y FLE Link (`flelink run kate-27b-dspine`); etiqueta `endpoints_compatible` para endpoints compatibles.
- Latencia y throughput: 174,0 tok/s (FLE Link 0.1.21) y 187,0 tok/s en producción del autor, en tareas de agente sobre 32 GB.
- Herramienta de medida: `flelink bench --task pagoda --url http://127.0.0.1:8080 --share`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kate-Qwen-27B (este) | ~27B | No disponible | 174–187 tok/s en tareas de agente (32 GB); 85,8–87,0 % en 900 preguntas de imagen | swift-open-license-1.0 | GGUF en Hugging Face, 8.143 descargas |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | ~27B | No disponible | No disponible; es el BF16 de referencia y mantiene filtros de seguridad | No disponible en la información | En Hugging Face |
| Katy-27B-GGUF (hermano del autor, sin abliteration) | ~27B | No disponible | No disponible | No disponible en la información | En Hugging Face |
| tencent/Qwen3.8-27B-DSpine-b16 | Cabeza borrador | No aplica | No disponible | Apache-2.0 | En Hugging Face |

No hay comparativas cuantitativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de seguridad deliberado: el modelo no rechaza peticiones que el original rechazaba; el autor advierte explícitamente que no debe colocarse delante de usuarios que esperan un asistente con alineamiento de seguridad.
- Licencia restrictiva: `swift-open-license-1.0` (etiqueta `license: other`); no está confirmado el permiso de uso comercial, hay que revisar el archivo LICENSE del repositorio.
- Sesgos y calidad: no hay información sobre sesgos; la abliteration y el sanado pueden alterar el comportamiento en dominios concretos.
- Alucinación: no hay datos de evaluación; el modelo mantiene el riesgo general de un modelo lingüístico de ~27B cuantizado a 4 bits.
- Cuantización de 4 bits: aunque la v2 reduce la divergencia KL un 4,0 % respecto al BF16, sigue habiendo pérdida de precisión frente al original.
- Idiomas: no se publica lista de idiomas soportados; la etiqueta `german` sugiere capacidad en alemán, pero no está verificada como lista exhaustiva.
- Contexto: la longitud de ventana no está documentada; no conviene asumir valores de la familia Qwen sin verificación.
- Cabeza DSpine ajena: es un peso de tencent/aj9o9 (Apache-2.0) redistribuido sin cambios; su licencia y la del modelo principal son distintas.
- Requisitos de memoria: el conjunto de archivos (modelo, mmproj y cabeza DSpine) supera los 17,5 GB en disco/VRAM; planificar el hardware en consecuencia.

## Enlaces

- [Modelo en Hugging Face: sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated](https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated)
- [Modelo base: ukisai/Swift-1.5-Qwen3.8-27b](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b)
- [Modelo hermano: sirfyyn/Katy-27B-GGUF](https://huggingface.co/sirfyyn/Katy-27B-GGUF)
- [Cabeza borrador: tencent/Qwen3.8-27B-DSpine-b16](https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16)
- [FLE Link / flelink.run](https://flelink.run)
- [Modelos del autor en flelink.run](https://flelink.run/models/)
- [Repositorio del motor FLE: sirfyyn/FastLocalExperts](https://github.com/sirfyyn/FastLocalExperts)
- [Video: Kate v2, healed block by block](https://youtu.be/C-rdeBlBsNo)
- [Video: why Kate is this fast (DSpine)](https://youtu.be/6BXT-xaonhU)
- [Modelo relacionado: sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF](https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF)
- [Artículo referenciado: arxiv:2406.11717](https://arxiv.org/abs/2406.11717)
- [Artículo referenciado: arxiv:2004.10568](https://arxiv.org/abs/2004.10568)
