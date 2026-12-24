# Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD

## Resumen

Profundus Native v1 es un contenedor RAD2 nativo del modelo DeepSeek-V4.1-Flash-1214, empaquetado por Noblistic para el motor de inferencia Radiance (C++/HIP) sobre GPU AMD RDNA4 con objetivo `gfx1201`. No se trata de un modelo entrenado desde cero, sino de una distribución optimizada del checkpoint oficial de DeepSeek, orientada a servir el modelo con los pesos tal y como el checkpoint los almacena, sin recuantizar.

El modelo base es un transformer MoE de 763.000 millones de parámetros totales con aproximadamente 32.000 millones activos: 40 capas de atención MLA dispersa, 384 expertos enrutados por capa (top-6 más un experto compartido), una tabla Engram de gran tamaño, un drafter DSpark de tres etapas y una torre de visión nativa. El contenedor ocupa 510.299.095.040 bytes (475,25 GiB) en disco y admite hasta 512.000 tokens de contexto con YaRN×16 ya integrado.

Su relevancia radica en que es una de las pocas distribuciones públicas orientadas específicamente al stack de AMD (ROCm/HIP, RDNA4, MXFP4 y FP8 nativos), con rutas de kernel verificadas para los formatos de peso del checkpoint y con decodificación especulativa mediante el drafter DSpark. La licencia del contenedor es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA dispersa (40 capas), 384 expertos enrutados + 1 compartido, tabla Engram, torre de visión nativa y drafter DSpark de 3 etapas |
| Parametros totales | 763B |
| Parametros activos | ~32B |
| Longitud de contexto | Hasta 512.000 tokens (YaRN×16 integrado); baseline de referencia con `max-model-len: 250000` |
| Tipos de cuantizacion | Nativo del checkpoint: block FP8 E4M3 con escalas E8M0 (bloques 32×32) en tronco denso/atención/expertos compartidos; MXFP4 (fp4_e2m1 con escalas E8M0 grupo-32) en expertos enrutados; BF16/F32 para embeddings, head, normas, router, indexador y compresor; KV cache en FP8 E4M3 |
| Idiomas soportados | No disponible |
| Licencia | MIT (contenedor); motor Radiance Apache-2.0 |
| Formato de pesos | RAD2 (`.rad`), 510.299.095.040 bytes (475,25 GiB); SHA-256 `3e736c8c4e00b3c7b274d2ceae5be65c826db983d61543a62af4d29d2be26af7` |

## Arquitectura y entrenamiento

El modelo base combina atención MLA dispersa en 40 capas con un MoE de 384 expertos enrutados (top-6 más un experto compartido) y un bloque Engram de más de 768 millones de filas por 256 dimensiones, codificado en E4M3 con escalas E8M0 y almacenado en disco en formato local con 188,83 GiB dedicados a la tabla Engram. El contenedor añade un drafter DSpark de tres capas con block size 5, 128 expertos MXFP4 top-3 y Markov de rango 256, acoplado con profundidad 5 y verificación por recorrido, más una torre de visión BF16 de 0,90 GiB que reside en RAM del host.

La conversión a RAD2 se realizó mediante `rad-convert` el 17 de diciembre de 2026 con solo dos reglas de receta: convertir a f32 las dos puertas Engram (`blk.1` y `blk.14`) porque el checkpoint entrega la ganancia como dos factores BF16 cuyo producto es exacto. No se aplicó recuantización IQ1, q6_K ni IQ8R: 33.008 de los 33.010 pesos se conservan tal cual. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

Como innovaciones técnicas destacan la decodificación especulativa con presupuesto adaptativo de profundidad (profundidad 2 para una sola petición y profundidad 1 para 2-8 peticiones), el salto de capas en prefill (`CED_SKIP`, activo por defecto desde v296) que evita las capas 20-39 en los primeros fragmentos de prompts largos, y la residencia y fijación de expertos calientes (`expert-pin-top: 0.3`) que según el autor mejora +1,2 puntos el hit de decodificación general y reduce un 55 % la rotación de expertos.

## Capacidades

- Generación de texto y razonamiento con ventana de hasta 512.000 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión nativa en BF16.
- Razonamiento multiturno y de varios pasos con contexto largo.
- Decodificación especulativa integrada mediante drafter DSpark (profundidad adaptativa 1-2).
- Prefill acelerado con salto de capas (`CED_SKIP`) para prompts extensos.
- Servido en cuantización nativa FP8 y MXFP4 sin pérdida adicional de conversión.
- Gestión de discrepancia de chat template corregida (`safe_text()`), que evita que un literal de etiqueta de imagen en texto plano rompa la conversación.
- Soporte de tool calling, function calling y modo pensamiento (etiquetas think): no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multiturno con historiales muy extensos gracias a su ventana de hasta 512.000 tokens y al salto de capas en prefill, que acelera el procesamiento de prompts largos.
- Análisis documental con imágenes: la torre de visión nativa permite extraer información de capturas, diagramas o documentos escaneados dentro de un pipeline `image-text-to-text`.
- Generación de código en producción: con ~32B parámetros activos por token, el MoE reduce coste de inferencia frente a un modelo denso de 763B y puede integrarse detrás de herramientas de completado siempre que se confirme soporte de tool calling.
- Asistentes técnicos con razonamiento de varios pasos: la combinación de MoE, contexto largo y decodificación especulativa favorece tareas de análisis encadenado donde el cuello de botella es la latencia de los tokens intermedios.
- Implantación en clústeres AMD RDNA4: el contenedor está construido expresamente para `gfx1201` y ROCm, lo que lo hace adecuado para organizaciones que no quieren depender de NVIDIA para servir modelos de este tamaño.
- Experimentación en investigación sobre atención MLA dispersa y arquitecturas MoE de gran escala: los kernels WMMA FP8 y group-32 MXFP4 del motor Radiance están verificados y son reutilizables para evaluar variantes.
- Inferencia con restricciones de memoria local: la tabla Engram puede transmitirse desde NVMe local, lo que permite servir el modelo aunque no quepa íntegramente en memoria de la GPU, a cambio de latencia adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos numéricos de rendimiento son del motor: verificación de kernel dense GEMM WMMA FP8 con 156/156 pruebas y peor `rel_l2` de 1,9e-4, y mejoras de perfilado de expertos (+1,2 puntos de hit de decodificación general, +5,2 puntos tras prefill, -55 % de rotación de expertos) medidas en el equipo del autor.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 475,25 GiB en disco, de los cuales 188,83 GiB corresponden a la tabla Engram, que se transmite desde NVMe local y nunca se cuantiza; el resto de pesos exige decenas de cientos de GiB de memoria de GPU salvo que se reparta con tensor parallelism.
- GPU: objetivo `gfx1201` (AMD RDNA4) con ROCm. La configuración de referencia es TP4, es decir, tensor parallelism sobre cuatro GPU.
- GPU consumer: no cabe en una RTX 4090 ni en tarjetas de 24 GB; las tarjetas RDNA4 de gama alta son el mínimo razonable dentro del stack soportado, y aun así el modelo exige despliegue multi-GPU.
- Opciones de despliegue: motor Radiance (C++/HIP) mediante su imagen de referencia `v300-pr1505-nohq-20261220`, con archivo de configuración validado por `radiance --config <archivo> --check`. vLLM, llama.cpp, Ollama y TGI no figuran como soportados en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta mejoras relativas de perfilado de expertos y la versión del motor (v300, 233 pruebas de host superadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Profundus Native v1 (este) | 763B totales, ~32B activos | 512.000 tokens | RAD2, motor Radiance (ROCm) | MIT | Hugging Face, 0 descargas, 3 likes |
| DeepSeek-V4.1-Flash-1214 (base) | 763B totales, ~32B activos | No disponible en la ficha | Checkpoint original de DeepSeek | MIT | Hugging Face |
| RadianceDeepSeek41 (Pearcenator) | No disponible | No disponible | Motor Radiance | Según repositorio | GitHub |
| Alternativas de otros laboratorios | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia fuerte de hardware AMD RDNA4 (`gfx1201`) y de ROCm; el contenedor no está pensado para GPU NVIDIA ni para stacks CUDA.
- El despliegue exige multi-GPU: la configuración de referencia es TP4 y el tamaño del checkpoint es de 475,25 GiB, por lo que no es viable en una GPU consumer.
- La tabla Engram (188,83 GiB) se transmite desde NVMe local, lo que introduce latencia y requiere un almacenamiento rápido y dedicado.
- La versión del modelo y del motor está vinculada a una imagen de producción concreta (`v300`); cambios de versión pueden alterar banderas, comportamiento del scheduler o del drafter.
- La cuantización MXFP4 en expertos enrutados y FP8 en el tronco denso implican menor precisión numérica que un checkpoint BF16; el autor no publica evaluaciones de degradación de calidad.
- Uso de tool calling, agentes y modos de pensamiento: no confirmado en la información disponible; conviene validarlo antes de diseñar pipelines que dependan de ello.
- Idiomas soportados no especificados: no hay garantía documentada para castellano u otros idiomas distintos del inglés.
- Licencia MIT del contenedor: uso comercial permitido, pero el motor Radiance es Apache-2.0 y debe cumplirse esa licencia por separado.
- Riesgo de alucinación inherente a un modelo de 763B en tareas de contexto muy largo: no hay datos de evaluación publicados que lo cuantifiquen.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta: ecosistema de usuarios reducido, por lo que el soporte comunitario y la validación independiente son limitados.
- El README advierte a agentes de IA sobre no inventar banderas y validar la configuración con `--check`; ese aviso subraya la fragilidad de una configuración incorrecta en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio RadianceDeepSeek41: https://github.com/Pearcenator/RadianceDeepSeek41
- Referencia de PR upstream #1450 (DSpark verification depth budgeting) y #1505 (hardening de motor y scheduler): citadas en la model card sin URL directa disponible.
