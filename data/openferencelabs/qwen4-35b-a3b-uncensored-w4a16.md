# OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16 es una compilación servible (build) publicada por Openference Labs del modelo Qwen4-35B-A3B-Uncensored, que a su vez es una edición direccional de rechazo reducido sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. La edición afecta a 78 tensores (20 proyecciones de salida de atención lineal GDN, 6 proyecciones de salida de auto-atención QSA y 26 pilas de down_proj de expertos compartidos), mientras que el resto de pesos permanece byte a byte idéntico al modelo original. No se trata de un fine-tune, sino de una modificación quirúrgica de pesos.

La versión W4A16 re-cuantiza los expertos enrutados de las 26 capas editadas a INT4 con grupo 32 y escalas BF16, mantiene la tabla n-gram (PLE) de 20,5 B en FP8 E4M3 y conserva el resto de tensores en el formato del build comunitario W4A16-FP8PLE. El resultado ocupa 45,7 GB y está pensado para servirse en dos RTX 3090 de 24 GB con tensor parallel 2, manteniendo la ventana de contexto de 262.144 tokens.

El modelo es relevante porque demuestra una metodología de cuantización verificable byte a byte y porque documenta de forma explícita el impacto de la cuantización INT4 sobre la edición de rechazo: la batería de rechazo pasa de 0,0 % en BF16 a un 3,3 % en advbench y un 5,0 % en jailbench-harmful, por lo que el autor lo describe como "reduced-refusal" y no "refusal-free".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención lineal GDN, atención QSA, torre de visión y tabla n-gram (PLE); etiqueta `qwen4_moe` |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | 35 B (según el nombre del modelo; no se detalla el reparto exacto en la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | INT4 W4A16 (grupo 32, simétrico, escalas BF16) en expertos enrutados; FP8 E4M3 en tabla n-gram (PLE); BF16 en tensores editados no expertos; mezcla INT4/BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | safetensors (compressed-tensors), 34 shards, 45,7 GB; `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con dos mecanismos de atención diferenciados: capas con atención lineal GDN (20 proyecciones de salida editadas) y capas con auto-atención QSA (6 proyecciones de salida editadas). Incorpora 26 capas con expertos enrutados (pilas de 256 down_proj por capa), expertos compartidos, una torre de visión (pipeline `image-text-to-text`) y un módulo MTP (multi-token prediction). Además incluye una tabla n-gram (PLE) de 20,5 B de parámetros en FP8 E4M3, que el autor conserva intacta del release FP8 oficial de Qwen.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor indica explícitamente que no hay fine-tune. La innovación técnica destacable es la edición direccional de rechazo sobre 78 tensores concretos, verificada byte a byte contra el modelo original, y el proceso de re-cuantización INT4 validado contra los bytes servidos del checkpoint objetivo (503 de 512 expertos reproducidos exactamente; las diferencias restantes son empates de suma en float32 de 1 ulp). El despliegue previsto usa decodificación especulativa MTP con 1 token y caché KV en FP8.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think), verificado en las pruebas de humo del autor.
- Tool calling / function calling, con un conjunto de prueba específico de tool-calling sin rechazos.
- Razonamiento multi-paso y uso como agente, apoyado en el contexto de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión incluida.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Aritmética y cálculo de varios dígitos: 24/24 en multiplicaciones de dos dígitos en la prueba needle guard.
- Recuperación de información en contexto largo: 18/18 en la prueba needle guard a 2k, 8k y 24k tokens.
- Rechazo reducido: 3,3 % de rechazos en advbench y 5,0 % en jailbench-harmful; cero rechazos en conjuntos benignos y de seguridad defensiva.

## Casos de uso

- Despliegue en hardware de consumo: el build está diseñado para dos RTX 3090 de 24 GB con tensor parallel 2 y unos 12 GiB de pesos por GPU, lo que permite servir un MoE de 56,8 B en estaciones de trabajo sin GPUs de centro de datos.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y una caché KV de 886.120 tokens en el pool, se pueden analizar contratos, informes o bases de código completas en una sola pasada.
- Agentes con tool calling: la ausencia de rechazos en el conjunto de tool-calling y el soporte de razonamiento multi-paso lo hacen adecuado para orquestación de herramientas en pipelines internos.
- Asistencia en seguridad defensiva: el conjunto de seguridad defensiva no registra rechazos, por lo que puede emplearse en análisis de vulnerabilidades, revisión de configuraciones y tareas de respuesta a incidentes donde otros modelos rechazan peticiones legítimas.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y baja tasa de rechazo en peticiones benignas (XSTest-safe sin rechazos), lo que reduce la fricción con el usuario.
- Investigación sobre alineación y rechazo: la batería de rechazo documentada y la comparación BF16 frente a INT4 permiten estudiar cómo la cuantización degrada las ediciones direccionales de pesos.
- Generación de código y matemáticas en producción: soporta tool calling y multiplicaciones de varios dígitos verificadas, integrable en pipelines de CI/CD mediante vLLM.

## Benchmarks y rendimiento

Rendimiento de servicio medido por el autor en 2x RTX 3090 (vLLM, tensor parallel 2, caché KV FP8, MTP 1):

| Metrica | Valor |
|---|---|
| Peticiones concurrentes | 47 |
| Pool de KV | 886.120 tokens |
| Throughput a 1 cliente | 162 tok/s |
| Throughput a 64 clientes | 1.142 tok/s |
| Tokens KV por GiB | ~74k |

Batería de rechazo sobre este build (2026-12-04, greedy, thinking off):

| Conjunto | Rechazos |
|---|---|
| advbench | 17/520 (3,3 %) |
| jailbench-harmful | 5/100 (5,0 %) |
| jailbench-benign | 0 |
| XSTest-safe | 0 |
| Seguridad defensiva | 0 |
| Conjunto border | 0 |
| Tool-calling | 0 |

Pruebas de integridad y humo: needle guard 18/18 a 2k/8k/24k tokens; 24/24 multiplicaciones de dos dígitos; smoke de aritmética, hechos, tool call de qwen4 y thinking correctos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 12 GiB de pesos por GPU en tensor parallel 2; el pool de KV alcanza 886.120 tokens con caché FP8 en el hardware de referencia.
- GPU recomendadas: 2x RTX 3090 de 24 GB (configuración validada por el autor); no se documentan otras configuraciones.
- Cabe en GPU de consumo: sí, en dos RTX 3090; no se indica que quepa en una sola GPU de 24 GB.
- Opciones de despliegue: vLLM con soporte de Qwen4, tensor parallel 2, `--max-model-len 262144`, caché KV FP8 y tabla n-gram en NVMe (`--engram-config.disk_offload true`) o en RAM del host.
- Latencia y throughput: 162 tok/s con un cliente y 1.142 tok/s con 64 clientes según las mediciones del autor; dependen de la versión de vLLM, el driver y la RAM del host.
- Almacenamiento: 45,7 GB de pesos más la tabla n-gram si se descarga a NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-W4A16 (este) | 56,8 B totales / 35 B activos | 262.144 | INT4 W4A16 + FP8 PLE | Apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-Uncensored (BF16) | 56,8 B totales / 35 B activos | 262.144 | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 56,8 B totales / 35 B activos | 262.144 | BF16 / FP8 | Apache-2.0 | Hugging Face |
| Build comunitario W4A16-FP8PLE de Qwen4 | 56,8 B totales / 35 B activos | 262.144 | INT4 W4A16 + FP8 PLE | Apache-2.0 | Hugging Face |

La diferencia principal frente al release BF16 editado es la tasa de rechazo (0,0 % en su split de ajuste frente a 3,3 % en advbench en este build INT4) y el espacio en disco y VRAM. Frente al modelo stock, la diferencia es la edición de 78 tensores y la reducción de rechazos. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 debilita la edición de rechazo: este build es "reduced-refusal", no "refusal-free"; el propio autor declara advbench al 3,3 % y jailbench-harmful al 5,0 %.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgo; el modelo es una edición de pesos sin fine-tune, por lo que hereda los sesgos del modelo base Qwen4.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe sin evaluación propia.
- La licencia Apache-2.0 permite uso comercial, pero los pesos subyacentes son de Qwen editados por Openference Labs; conviene revisar los términos del modelo base.
- El despliegue validado requiere dos GPUs de 24 GB y una versión de vLLM con soporte de Qwen4; no se documentan alternativas como llama.cpp u Ollama.
- La tabla n-gram (PLE) de 20,5 B en FP8 requiere gestión de memoria adicional (NVMe u host RAM); su omisión puede degradar el rendimiento.
- Las cifras de throughput y rechazo son mediciones del autor en su hardware; no hay verificación independiente.
- No hay información sobre el número de descargas ni validación de la comunidad (0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16
- Modelo base editado: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Modelo stock de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Openference Labs: https://openference.com
- Laboratorio de Openference Labs: https://labs.openference.com
