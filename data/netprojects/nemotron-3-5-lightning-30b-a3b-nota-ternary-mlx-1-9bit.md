# netprojects/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1.9bit

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1.9bit es un empaquetado (repack) de precisión ternaria de 1.9 bits del modelo ternario de Nota AI, que a su vez deriva de NVIDIA Nemotron 3.5 Lightning 30B-A3B. Lo publica el usuario `netprojects` (NetProjects) para Macs con Apple Silicon, con la librería MLX y el runtime `mlx-ternary-pack`. El problema que resuelve es doble: reduce el peso de descarga de 10,24 GB a 7,86 GB sin recuantizar ningún peso, y acelera la decodificación de 65 tok/s (modo `stock`) a 215-233 tok/s según el modo.

La arquitectura es híbrida Mamba y mezcla de expertos (MoE), con unos 30.000 millones de parámetros totales de los que se activan aproximadamente 3.000 millones por token. Nota AI lo describe como un checkpoint intermedio que conserva alrededor del 89 % del rendimiento medio del modelo completo en siete benchmarks de inglés y coreano (83,8 frente a 93,8). La licencia es OpenMDW-1.1 y los idiomas soportados que declara la card son inglés y coreano.

Es relevante porque demuestra que el empaquetado ternario (5 pesos por byte, 1,875 bits por peso con la escala) permite ejecutar un MoE de 30B en un portátil Apple Silicon con 11,7 GB de pico de memoria de proceso, sin perder calidad respecto al build original, y multiplicar por más de tres la velocidad de decodificación frente al camino 2-bit estándar de MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + mixture-of-experts (MoE), formato MLX; 128 expertos según la card |
| Parametros totales | 30B (etiqueta del modelo, aproximadamente 30.000 millones) |
| Parametros activos | A3B: aproximadamente 3.000 millones de parámetros activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria, 1,875 bits/peso (5 pesos por byte más escala compartida cada 64 pesos); embeddings en 4 bits, cabeza de salida en 8 bits, router y normas sin cuantizar; el build de origen usaba 2 bits con escala y sesgo (2,5 bits/peso) |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX, repositorio de 7,9 GB; 7,86 GB de descarga) |

## Arquitectura y entrenamiento

El modelo base de NVIDIA es un Nemotron 3.5 Lightning 30B-A3B de arquitectura híbrida Mamba y mezcla de expertos: los pesos se distribuyen en 30.000 millones de parámetros y el router activa unos 3.000 millones por token. Nota AI produce la versión ternaria, donde cada peso toma el valor -1, 0 o +1 multiplicado por una escala compartida por cada 64 pesos. Este repositorio no reentrena ni recuantiza: reempaqueta esa versión ternaria en un formato de 5 pesos por byte (1,875 bits por peso, con la escala), manteniendo embeddings (4 bits), cabeza de salida (8 bits), router y normas tal cual. Cada capa empaquetada se verificó valor a valor contra el original con 0 diferencias, de modo que las métricas de calidad del build de Nota AI se aplican sin cambios.

La innovación técnica del repack está en los kernels: el modelo original almacena las escalas en un formato de 16 bits distinto del que usa para calcular, y el MLX estándar convierte las escalas de los 128 expertos en cada paso. Los kernels de `mlx-ternary-pack` leen solo los expertos que usa cada token, lo que explica la mejora de 65 a 215-233 tok/s. El repositorio ofrece tres modos sobre los mismos archivos: `small` (pesos empaquetados en memoria, 11,7 GB, 215 tok/s), `fast` (desempaquetado a 2 bits al cargar con kernels propios, 15,2 GB, 233 tok/s) y `stock` (capas 2-bit nativas de MLX, texto idéntico al original, 16,8 GB, 65 tok/s). Los detalles de entrenamiento del modelo de NVIDIA (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y continuación de prompt.
- Razonamiento y matemáticas según las capacidades inherentes del modelo base; no hay benchmarks específicos en la información disponible.
- Mezcla de expertos con 128 expertos y aproximadamente 3.000 millones de parámetros activos por token.
- Soporte de inglés y coreano.
- Despliegue como servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- Modo `thinking`/etiquetas think: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Verificación de integridad del descarga con checksums de cada archivo y tensor (`mlx-ternary-pack verify`).

## Casos de uso

- Asistente conversacional local en MacBook con Apple Silicon: con 11,7 GB de pico de memoria en modo `small` y 215 tok/s de decodificación, se puede mantener un asistente de chat en un portátil con 24 o 32 GB de RAM unificada, sin GPU dedicada.
- Servidor OpenAI-compatible en red local: `mlx-ternary-pack server --port 8080` expone una API compatible con OpenAI, útil para integrar el modelo en aplicaciones existentes que ya hablan ese protocolo sin cambiar el código de cliente.
- Evaluación y experimentación con cuantización ternaria: investigadores que comparan comportamientos de modelos 2-bit y 1,875-bit pueden usar los modos `small`, `fast` y `stock` sobre los mismos pesos para medir diferencias de memoria, velocidad y texto generado.
- Generación de texto en inglés y coreano: los dos idiomas declarados permiten usarlo en tareas de redacción, resumen o traducción asistida en esas combinaciones, que es el ámbito de evaluación de Nota AI.
- Prototipado de pipelines de inferencia MoE en Apple Silicon: los kernels que leen solo los expertos activos sirven como referencia para medir latencia de prefill y decodificación con distintos chunk sizes (la card indica 512 tokens por bloque en modo `small`).
- Despliegue con requisitos estrictos de huella de disco: 7,86 GB de descarga frente a 10,24 GB del build original permiten distribuir el modelo en entornos con almacenamiento limitado y verificar la integridad con `mlx-ternary-pack verify`.
- Comparación de calidad frente al modelo completo: al conservar aproximadamente el 89 % de la media de siete benchmarks de inglés y coreano (83,8 frente a 93,8), sirve para decidir si el ahorro de memoria y latencia justifica la pérdida de calidad en una tarea concreta.

## Benchmarks y rendimiento

Datos publicados en la model card (MacBook Pro M5 Max, mlx-ternary-pack 0.3.0, MLX 0.33.0, mlx-lm 0.32.2; decodificación greedy de 128 tokens tras un prompt de unos 2.000 tokens, mediana de tres ejecuciones):

| Metrica | Original 2-bit MLX | Repack `small` | Repack `fast` | Repack `stock` |
|---|---|---|---|---|
| Descarga | 10,24 GB | 7,86 GB | 7,86 GB | 7,86 GB |
| Memoria, proceso completo | 16,8 GB | 11,7 GB | 15,2 GB | 16,8 GB |
| Decodificacion | 65 tok/s | 215 tok/s | 233 tok/s | 65 tok/s |
| Prefill de prompt | referencia | ~25 % mas lento | no disponible | referencia |

| Metrica de calidad | Modelo completo | Version ternaria de Nota AI |
|---|---|---|
| Media de 7 benchmarks (ingles y coreano) | 93,8 | 83,8 (~89 %) |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la card de Nota AI remite a su propia tabla.

## Requisitos de hardware

- Memoria: 11,7 GB de pico de proceso completo en modo `small`, 15,2 GB en `fast` y 16,8 GB en `stock`. El build original de 2 bits necesita hasta 1 GB menos porque no desempaqueta nada al cargar.
- Hardware objetivo: Macs con Apple Silicon y MLX; la medición de referencia se hizo en un MacBook Pro M5 Max.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este repositorio, que depende de MLX; requieren el build de NVIDIA o de Nota AI en otro formato.
- Cabe en equipos de consumo Apple Silicon con 16 GB de RAM unificada en modo `small`, y con 24-32 GB para trabajar con contexto y cabecera del sistema con holgura.
- Opciones de despliegue: `mlx-ternary-pack` (comandos `generate`, `chat` y `server` compatible con OpenAI) con Python y `pip install git+https://github.com/internet-projects/mlx-ternary-pack`; o `mlx-lm` 0.32.2 o superior con `--trust-remote-code`, ya que el runtime se incluye como `mlx_ternary_pack_model.py`.
- Latencia y rendimiento: 215 tok/s (`small`) y 233 tok/s (`fast`) en decodificación; el modo `small` lee el prompt aproximadamente un cuarto más despacio que el build original.
- Almacenamiento: 7,9 GB de repositorio, con verificación de checksums disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Cuantizacion | Descarga | Memoria de proceso | Decodificacion | Licencia |
|---|---|---|---|---|---|---|---|
| netprojects/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1.9bit | 30B totales, ~3B activos | Mamba + MoE (MLX) | Ternaria 1,875 bits/peso | 7,86 GB | 11,7 GB (`small`) | 215-233 tok/s | openmdw-1.1 |
| nota-ai/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1014 | 30B totales, ~3B activos | Mamba + MoE (MLX) | 2 bits con escala y sesgo (2,5 bits/peso) | 10,24 GB | 16,8 GB | 65 tok/s | no disponible en la informacion disponible |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales, ~3B activos | Mamba + MoE | BF16 | no disponible | no disponible | no disponible | no disponible en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no hay información sobre sesgos en la documentación disponible.
- Riesgo de alucinación: es un modelo de lenguaje de 30B con cuantización ternaria; los modos `small` y `fast` suman en distinto orden que las capas 2-bit de MLX y pueden elegir una palabra distinta cuando dos están prácticamente empatadas en respuestas largas. El modo `stock` reproduce el texto del original.
- Calidad: el checkpoint ternario conserva aproximadamente el 89 % del rendimiento medio del modelo completo en siete benchmarks de inglés y coreano (83,8 frente a 93,8); no es equivalente al modelo BF16 de NVIDIA.
- Idiomas: solo inglés y coreano; no hay soporte declarado de español.
- Contexto: la longitud máxima de contexto no está disponible en la información proporcionada.
- Licencia: OpenMDW-1.1, con el archivo LICENSE del original incluido; revisar las condiciones de uso comercial antes de producción. No se ha verificado si el build de Nota AI impone restricciones adicionales.
- Dependencia de Apple Silicon: no es ejecutable en GPU NVIDIA o AMD mediante este repositorio; el autor indica no estar afiliado a Nota AI ni a NVIDIA.
- Requiere `--trust-remote-code` con `mlx-lm` o el paquete `mlx-ternary-pack` específico; conviene verificar la descarga con los checksums publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1.9bit
- Modelo base ternario: https://huggingface.co/nota-ai/Nemotron-3.5-Lightning-30B-A3B-Nota-Ternary-MLX-1014 (revisión `85889ce1`)
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio y runtime: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico: https://doi.org/10.5281/zenodo.25680871
- Colección de modelos en formato ternario: https://huggingface.co/collections/netprojects/175-bit-ternary-mlx-6b280f204ebe9eb3b7331397
- Autor del repack: https://netprojects.com
