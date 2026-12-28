# WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all

## Resumen
Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all es una cuantización en precisión mixta del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario WaveCut. Se distribuye como un único archivo de 21,4 GB en formato propietario `.ninfer` y está pensada exclusivamente para el runtime NInfer-all, una implementación de inferencia con soporte de decodificación especulativa (MTP y DFlash2), torre de visión y tabla de n-gramas externa. El modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto.

La ficha técnica es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 35B en una GPU de consumo: según el autor, cabe en una RTX 4090 de 24 GB con 131.072 tokens de contexto, imágenes y drafts, dejando la torre de visión en RAM y aproximadamente 0,5 GiB libres en la tarjeta. La cuantización aplica 4,5 bits de media a los expertos enrutados (rango de 2,5 a 5 bits según importancia) y 5 bits al resto de matrices.

El punto crítico es la portabilidad: el formato `.ninfer` y la dependencia de NInfer-all (releases posteriores al 27 de diciembre de 2026.17) limitan el uso a ese ecosistema; no se ha publicado conversión a GGUF ni soporte en llama.cpp, vLLM u Ollama. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Qwen4-35B-A3B; incluye torre de visión y cabeza MTP |
| Parametros totales | 35.000 millones (35B, según el nombre del modelo base) |
| Parametros activos | 3.000 millones (3B, según el nombre del modelo base) |
| Longitud de contexto | 131.072 tokens en RTX 4090 de 24 GB con imágenes y drafts; 262.144 tokens sin imágenes con `--kv-dtype int8` |
| Tipos de cuantizacion | OrbitQuant STQ (trellis-coded): 4,5 bits de media en expertos enrutados (2,5 a 5 bits según importancia) y 5 bits en el resto de matrices; KV cache en int8 opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); peso único de 19,92 GiB (21,4 GB en total) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, multimodial (entrada de texto, imagen y vídeo) y con un módulo MTP (multi-token prediction) para decodificación especulativa. Esta versión añade el draft model DFlash2 y una tabla de n-gramas externa de 38,15 GiB en BF16, que el servidor lee a 4 KiB por token desde disco o, con `--ngram-residency ram`, mantiene residente en memoria si se disponen de 41 GB de RAM.

La cuantización OrbitQuant STQ fue calibrada sobre la versión BF16 de Qwen y usa el formato de pesos trellis-coded del proyecto sushi. Según el autor, el texto del modelo ocupa 20,2 GB sin la tabla de n-gramas y su fidelidad respecto al BF16 es comparable a Unsloth UD-Q4_K_M (23,1 GB): divergencia KL de 0,0331 frente a 0,0334, coincidencia de primera opción del 94,96 % frente al 95,04 % y aumento de pérdida de 0,0105 nats frente a 0,0096. No se detallan el volumen de tokens de entrenamiento del modelo base ni composición del dataset original, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multilingüe (idiomas concretos no disponibles).
- Comprensión multimodal: entrada de texto, imágenes y vídeo (pipeline `image-text-to-text`).
- Decodificación especulativa con MTP y draft model DFlash2, integrada en el runtime NInfer-all.
- Soporte de cuantización mixta por bloques de expertos para reducir huella de memoria.
- Uso de tabla de n-gramas externa para acelerar la generación (lectura desde disco o RAM).
- Gestión de KV cache en int8 (`--kv-dtype int8`) para ampliar el contexto efectivo.
- Control de residencia de expertos: descarga a host memory con `--expert-residency host` en GPUs con poca VRAM.
- No se documentan capacidades de tool calling, agentes o modo de razonamiento explícito en la información disponible.

## Casos de uso
- Inferencia multimodal en estación de trabajo con una sola RTX 4090: el modelo cabe en 24 GB con 131.072 tokens de contexto, imágenes y drafts, lo que permite desplegar un asistente visual local sin depender de la nube.
- Análisis de vídeo y documentos largos: la ventana de 262.144 tokens (sin imágenes, con KV int8) permite procesar transcripciones o informes extensos en una pasada, útil para resumen y extracción de entidades.
- Prototipado de asistentes visuales para investigación: la combinación de torre de visión y decodificación especulativa reduce la latencia percibida frente a un modelo denso equivalente de 35B en el mismo hardware.
- Evaluación comparativa de cuantizaciones MoE: el autor publica métricas de fidelidad (KL, primera opción, pérdida) frente a BF16 y a UD-Q4_K_M, lo que permite usar este checkpoint como referencia en estudios de compresión.
- Generación de código y asistencia técnica en local: al usar el modelo base Qwen4-35B-A3B como destino, el checkpoint puede servir en entornos de desarrollo con requisitos de privacidad, siempre que se acepte la dependencia de NInfer-all.
- Pruebas de decodificación especulativa con MTP y DFlash2: el paquete incluye la cabeza MTP y el draft model, por lo que es adecuado para medir ganancias de throughput en pipelines con tabla de n-gramas.
- Despliegue en contenedor con GPU compartida: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite levantar el servidor `ninfer-serve` con una sola línea de Docker.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de fidelidad de la cuantización frente al BF16 y a Unsloth UD-Q4_K_M, resumidas en la tabla siguiente:

| Metrica | OrbitQuant STQ 4,5 bits | Unsloth UD-Q4_K_M |
|---|---|---|
| Tamano del texto (sin tabla n-gramas) | 20,2 GB | 23,1 GB |
| Divergencia KL | 0,0331 | 0,0334 |
| Acierto de primera opcion | 94,96 % | 95,04 % |
| Incremento de perdida | 0,0105 nats | 0,0096 nats |

Además, el autor indica que la versión de 3 bits es 6 GB más pequeña pero con el doble de error.

## Requisitos de hardware
- VRAM estimada: 19,92 GiB de pesos en GPU; en RTX 4090 de 24 GB, la torre de visión queda en RAM y sobran aproximadamente 0,5 GiB, con 131.072 tokens de contexto, imágenes y drafts.
- GPU recomendadas: RTX 4090 de 24 GB como referencia mínima del autor; H100, A100 o GPUs con más VRAM permiten mantener la torre de visión y mayor contexto en memoria. La imagen de Docker tiene build para Pascal y Volta (CUDA 12.9) y para arquitecturas más recientes (CUDA 13.4).
- Cabe en GPU de consume: sí, en una RTX 4090 de 24 GB según las mediciones del autor. Si la tarjeta también mueve pantalla, se recomienda reducir el contexto.
- Opciones de despliegue: NInfer-all (releases de Linux y Windows, o Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` / `cuda12.9`). No hay soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Memoria auxiliar: la tabla de n-gramas de 38,15 GiB puede residir en disco (4 KiB por token) o en RAM (41 GB) con `--ngram-residency ram`. En GPUs con menos VRAM, `--expert-residency host` descarga los expertos a RAM y mantiene en la GPU los más usados.
- Latencia y throughput: no disponibles; el autor menciona beneficios de la decodificación especulativa con MTP y DFlash2 pero sin cifras publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all | 35B totales, 3B activos | 131.072 en RTX 4090; 262.144 sin imágenes con KV int8 | KL 0,0331 frente a BF16 | Apache 2.0 | Solo en formato `.ninfer` y runtime NInfer-all |
| WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all | 35B totales, 3B activos | No disponible | El doble de error de cuantización según el autor | Apache 2.0 | Formato `.ninfer` y runtime NInfer-all |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | No disponible | Referencia original | Apache 2.0 | Pesos estándar en Hugging Face |
| Cuantización GGUF tipo Unsloth UD-Q4_K_M | 35B totales, 3B activos | No disponible | KL 0,0334 y 95,04 % de primera opción | Apache 2.0 | Formato GGUF, compatible con llama.cpp |
| N-gram table BF16 (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all`) | No aplica (recurso auxiliar) | No disponible | Requerida por el runtime | Apache 2.0 | 38,15 GiB, formato `.ninfer` |

## Limitaciones y advertencias
- Dependencia obligatoria de NInfer-all: el peso `.ninfer` solo se carga con el runtime del mismo autor, versión posterior al 2026-12-27.17 o compilando la rama master. No existe soporte en llama.cpp, vLLM, Ollama ni TGI.
- Riesgo de huella en GPU: aunque el autor reporta 0,5 GiB libres en una RTX 4090, esa cifra asume una GPU dedicada a inferencia; si la tarjeta también alimenta un display, hay que reducir contexto.
- La tabla de n-gramas es un requisito adicional de 38,15 GiB; sin ella el servidor no funciona correctamente, y su uso desde disco añade 4 KiB de lectura por token.
- Cuantización de baja precisión (4,5 bits en expertos): puede degradar tareas sensibles a precisión numérica (matemáticas, razonamiento encadenado) aunque la fidelidad reportada sea cercana a la del BF16.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de seguridad del modelo base en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano u otras lenguas distintas de las entrenadas por Qwen4-35B-A3B.
- Sesgos conocidos: no disponibles.
- Uso comercial: licencia Apache 2.0 a nivel de repositorio, pero conviene verificar que la licencia del modelo base Qwen4-35B-A3B (Apache 2.0 declarada en el propio repositorio) no imponga restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: uso en producción poco contrastado por la comunidad.
- El proyecto autor pide patrocinio para financiar las GPUs de pruebas, lo que sugiere que la validación continua depende de recursos limitados.

## Enlaces
- Repositorio del modelo: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all
- Peso `.ninfer` (19,92 GiB): https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all/blob/main/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-ninferall-v4.ninfer
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión 3 bits: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de Qwen4-35B-A3B en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html
- Mediciones OrbitQuant STQ: https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#orbitquant-stq
- Formato STQ (proyecto sushi): https://github.com/beamivalice/sushi
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Contacto para patrocinio: https://selit.ski/#contact
