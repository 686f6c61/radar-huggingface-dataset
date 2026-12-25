# WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, desarrollado por Alibaba (familia Qwen) y distribuido aquí en una cuantización de terceros. La ficha corresponde a una build concreta de WaveCut: el GGUF Q4_K_S de ISTA-DASLab (4,50 bits por peso) reempaquetado en formato propietario NInfer v3 con el motor modificado NInfer-all.

El interés técnico de esta build es doble: por un lado aplica GSQ-RCO, una metodología de cuantización mixta en la que cada tensor recibe un tipo ggml concreto (Q2_K, Q3_K, IQ4_XS, Q4_K, Q8_0, BF16) bajo un presupuesto de tamaño; por otro conserva intactos los bloques de las 40 capas y la cabeza de salida en bytes, con multiplicación in-place en el motor. Incluye además un borrador DFlash2 y una cabeza MTP ajustada, lo que permite decodificación especulativa en GPU de consumo.

Es relevante porque ofrece calidad cercana al BF16 original (media de 79,91 frente a 79,44 en los cuatro benchmarks publicados por ISTA-DASLab) en un archivo de 20,99 GiB, ejecutable en una RTX 5090. La contrapartida es la dependencia total de un fork concreto del motor: el NInfer estándar rechaza el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados por capa, torre de visión y bloque MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO mixta: Q2_K, Q3_K, IQ4_XS, Q4_K en expertos enrutados; Q8_0 en expertos compartidos y proyecciones QKV/out; BF16 en key/value, indexador y proyecciones a/b; Q6_K en cabeza de salida; BF16 en tabla de tokens. Equivalente a Q4_K_S, 4,50 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF reempaquetado en formato NInfer v3 (librería `ninfer`) |

## Arquitectura y entrenamiento

La arquitectura es una MoE híbrida de 40 capas que combina 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa QSA. Cada capa contiene 256 expertos enrutados de los que se activan ocho, más un experto compartido, lo que da el perfil A3B: 35B totales y unos 3B activos. Se añade una incrustación de n-gramas con hashing, una torre de visión (lo que habilita el pipeline `image-text-to-text`) y un bloque MTP (multi-token prediction) para decodificación especulativa.

El entrenamiento base y el ajuste fino del modelo Qwen4-35B-A3B no se documentan en la información proporcionada; no hay datos de número de tokens, composición del dataset, ni de RLHF/DPO. Esta build concreta es una cuantización post-entrenamiento, no un reentrenamiento: WaveCut parte del GGUF Q4_K_S de ISTA-DASLab, creado con GSQ (cuantización por tensor) y RCO (asignación de tipo ggml por tensor bajo restricción de tamaño), y lo convierte al formato v3 de NInfer-all conservando los bloques de las capas y la cabeza en bytes. La innovación destacable es la decodificación especulativa doble: un borrador DFlash2 y una cabeza MTP cuyas propuestas se toman de las 131.072 filas de la cabeza de salida. Según el autor, la build decodifica un 6 % más lento que UD-IQ4_XS sin borradores y un 4 % más lento con borradores automáticos, y su perplejidad de 40 KB es un 0,5 % más alta.

## Capacidades

- Generación de texto y razonamiento avanzado (medido en AIME25, GPQA-Diamond).
- Generación de código y tareas de ingeniería de software (LiveCodeBench v6, DeepSWE 1.1).
- Comprensión conjunta de imagen y texto: pipeline `image-text-to-text` y torre de visión integrada.
- Decodificación especulativa nativa mediante bloque MTP y borrador DFlash2.
- Modo de esfuerzo configurable (el benchmark se midió con esfuerzo `xhigh`).
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible (aunque DeepSWE 1.1 apunta a tareas de SWE autoregresivas).

## Casos de uso

- Razonamiento matemático asistido: el modelo obtiene 95,67 en AIME25 en cuantización Q4_K_S; se usaría en un asistente de resolución de problemas con generación de pasos intermedios y verificación, aprovechando el modo `xhigh`.
- Evaluación de código en pipelines de CI: con LiveCodeBench v6 en 71,81 y DeepSWE 1.1 en 64,6, puede integrarse como revisor de parches o generador de tests en un harness interno, ejecutándose en una sola RTX 5090.
- Análisis de documentos con imágenes: la torre de visión y el pipeline `image-text-to-text` permiten extraer información de capturas, diagramas o tablas renderizadas junto con el texto, en un flujo de indexación y resumen.
- Asistente técnico de larga conversación con inferencia local: el peso de 20,99 GiB cabe en una RTX 5090 con cuantización mixta, por lo que el caso típico es un copiloto de desarrollo en estación de trabajo con privacidad de datos.
- Decodificación de alto rendimiento con borradores: los bloques MTP y DFlash2 permiten acelerar la generación en el motor NInfer-all, útil en tareas de resumen por lotes donde la latencia importa.
- Investigación sobre cuantización mixta: la build sirve de referencia reproducible para comparar tipos ggml por capa (Q2_K en gate/up de una capa, Q3_K en cuatro, IQ4_XS en 32, Q4_K en tres) frente al BF16 original.
- Despliegue en contenedor CUDA: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite empaquetar el modelo en un servicio interno sin instalar el motor a mano.

## Benchmarks y rendimiento

Datos de ISTA-DASLab sobre los GGUF, con esfuerzo `xhigh` y tabla de n-gramas en BF16. No se ejecutó ningún benchmark de calidad en NInfer. Error estándar de unos 2 puntos en AIME25 y GPQA-Diamond, y una sola semilla en DeepSWE 1.1 (cada tarea vale 0,9 puntos).

| Benchmark | GSQ-RCO Q4_K_S (esta build) | GSQ-RCO Q3_K | GSQ-RCO IQ3_S | Original BF16 |
|---|---:|---:|---:|---:|
| AIME25 | 95,67 | 94,33 | 94,33 | 95,33 |
| GPQA-Diamond | 87,54 | 87,37 | 86,20 | 88,72 |
| LiveCodeBench v6 | 71,81 | 71,62 | 72,19 | 70,86 |
| DeepSWE 1.1 | 64,6 | 63,7 | 61,1 | 62,8 |
| Media de los cuatro | 79,91 | 79,26 | 78,46 | 79,44 |

Rendimiento de decodificación medido por el autor en una RTX 5090 D: esta build es un 6 % más lenta que UD-IQ4_XS sin borradores y un 4 % más lenta con borradores automáticos; su perplejidad de 40 KB es un 0,5 % mayor.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 20,99 GiB; con activaciones y caché KV para contexto medio, se necesita aproximadamente una GPU de 24 GB o más.
- GPU recomendadas: RTX 5090 (referencia de pruebas del autor, con resultado medido), H100, A100 80 GB.
- GPU de consumo: cabe en RTX 5090 de 32 GB; en GPUs de 24 GB (RTX 4090/3090) el margen es ajustado y no está verificado en la información disponible.
- Motores de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), instalado desde sus releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (usa `cuda12.9` en Pascal y Volta). El NInfer estándar rechaza el archivo.
- Decodificación especulativa: bloque MTP y borrador DFlash2 incluidos; la cabeza de propuesta usa 131.072 filas de la cabeza de salida.
- Latencia y throughput: no disponibles como cifras absolutas; solo se conocen las comparaciones relativas del apartado anterior.
- Fecha de compatibilidad: conversión hecha y comprobada con las fuentes del 2026-12-16 (commit `2c20ee728d`).

## Comparativa con modelos similares

| Modelo | Tamano en disco | AIME25 | GPQA-Diamond | LiveCodeBench v6 | DeepSWE 1.1 | Media | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| GSQ-RCO Q4_K_S (esta build) | 20,99 GiB | 95,67 | 87,54 | 71,81 | 64,6 | 79,91 | Apache 2.0 |
| GSQ-RCO Q3_K (mismo autor, NInfer-all) | 16,98 GiB | 94,33 | 87,37 | 71,62 | 63,7 | 79,26 | Apache 2.0 |
| GSQ-RCO IQ3_S (mismo autor, NInfer-all) | no disponible | 94,33 | 86,20 | 72,19 | 61,1 | 78,46 | Apache 2.0 |
| UD-IQ4_XS (Unsloth, NInfer-all) | 20,15 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Original BF16 | no disponible | 95,33 | 88,72 | 70,86 | 62,8 | 79,44 | Apache 2.0 |

Notas: la diferencia de esta build frente a Q3_K (+0,65 puntos) está dentro del ruido de los benchmarks; UD-IQ4_XS es de tamaño casi idéntico y resultó más rápido, pero no incluye borrador DFlash2 ni cabeza MTP ajustada.

## Limitaciones y advertencias

- Solo funciona con NInfer-all: el NInfer estándar rechaza el archivo porque la familia `gguf_*` y el formato v3 no existen upstream. Requiere fijar la revisión del motor (commit `2c20ee728d` o posterior) para evitar roturas de formato.
- La conversión se comprobó con las fuentes del 2026-12-16; actualizaciones del fork pueden cambiar la compatibilidad.
- Riesgo de alucinación: no se han publicado mediciones de tasa de alucinación; los benchmarks se midieron con esfuerzo `xhigh`, por lo que el rendimiento en modo por defecto no está caracterizado.
- Error de medida de los benchmarks: unos 2 puntos en AIME25 y GPQA-Diamond, y una sola semilla en DeepSWE 1.1; las diferencias inferiores a esos márgenes no son concluyentes.
- No hay benchmarks de calidad ejecutados en el motor NInfer, solo en los GGUF de ISTA-DASLab.
- La torre de visión se ejecuta con key/value en BF16; no hay medición disponible de calidad multimodal.
- Cabeza de propuesta: 131.072 filas de la cabeza de salida, lo que implica memoria adicional durante la decodificación especulativa.
- El autor solicita financiación para GPU y comenta que paga alquileres de su bolsillo; la sostenibilidad del motor no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del modelo base y de la cuantización original debe verificarse en ISTA-DASLab y Qwen.
- Idiomas soportados y longitudes de contexto no documentados: no asumir cobertura multilingüe ni ventanas largas sin verificarlas.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/2c20ee728d
- Releases del motor: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Build hermana Q3_K: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
- Build hermana IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Build UD-IQ4_XS (Unsloth): https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Contacto del autor: https://selit.ski/#contact
- Papers citados en las etiquetas (arXiv:2604.18556): no disponible en la información proporcionada
- Papers citados en las etiquetas (arXiv:2605.00649): no disponible en la información proporcionada
