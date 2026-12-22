# oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF

## Resumen

`oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF` es un modelo borrador (drafter) en formato GGUF diseñado específicamente para acelerar la inferencia de `google/gemma-4-26B-A4B-it` mediante decodificación especulativa en `llama.cpp`. No es un modelo generativo independiente: se ejecuta en paralelo al modelo objetivo, predice hasta 4 tokens futuros y Gemma los valida en un solo paso, conservando únicamente los que coinciden con su propia distribución.

El modelo emplea una arquitectura MTP (multi-token prediction) y añade solo 268 MiB de memoria GPU, por lo que cabe en prácticamente cualquier tarjeta gráfica capaz de ejecutar el modelo base. El autor reporta una aceleración de 1,72x en decodificación (de 163,94 a 281,49 tokens/s) sobre una RTX 4090 con un solo usuario, 80 prompts de IFEval y decodificación greedy.

Su relevancia actual reside en que la decodificación especulativa se ha convertido en la técnica estándar para reducir la latencia en inferencia local de modelos grandes, y este borrador está optimizado y validado exclusivamente para la familia Gemma 4 26B A4B. La licencia es Apache 2.0 y el repo ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTP (multi-token prediction), modelo borrador para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo en tiempo de ejecución; el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | GGUF (archivo `gemma-4-26B-A4B-it-mtp-fresh-astra.gguf`); no se detallan variantes de cuantización del borrador |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador MTP que predice varios tokens por adelantado (hasta 4 con `--spec-draft-n-max 4`). Durante la inferencia, el modelo objetivo Gemma 4 26B A4B verifica en un único paso forward las predicciones del borrador y acepta las que coinciden, lo que reduce el número de pasos de decodificación necesarios y aumenta el throughput. El borrador se ejecuta con `--spec-type draft-mtp` en `llama-server` y requiere `--no-mmproj` para desactivar el proyector multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que los prompts de evaluación proceden de `google/IFEval` y quedaron excluidos de los datos de entrenamiento. El benchmark se realizó con un diseño simétrico de dos bloques emparejados, 80 prompts deterministas, un solo usuario, decodificación greedy y caché KV en `q8_0`, con dos líneas base en frío y una dispersión A/A del 0,09%.

## Capacidades

- Aceleración de la decodificación de `google/gemma-4-26B-A4B-it` mediante predicción especulativa de hasta 4 tokens.
- Compatible con `llama.cpp` y `llama-server` mediante los flags `--spec-type draft-mtp`, `--spec-draft-n-max` y `--spec-draft-p-min`.
- No genera texto de forma autónoma: su función es proponer candidatos que el modelo objetivo valida.
- No soporta tool calling, agentes ni capacidades multimodales por sí mismo; esas capacidades dependen del modelo objetivo.
- Exclusivo para Gemma 4 26B A4B: no funciona con otros modelos.
- Existe una versión equivalente para MLX en macOS (`oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX`).

## Casos de uso

- Inferencia local de un solo usuario en estación de trabajo: con una RTX 4090 y Gemma 4 26B A4B en `UD-Q4_K_M`, el borrador eleva el throughput de 163,94 a 281,49 tokens/s, lo que reduce la latencia percibida en asistentes interactivos.
- Servidores de desarrollo y prototipado con `llama-server`: el flag `--spec-type draft-mtp` se integra en el arranque estándar sin cambios en la lógica de la aplicación, útil para entornos donde la latencia de decodificación es el cuello de botella.
- Evaluación comparativa de técnicas de aceleración: el repositorio documenta un benchmark reproducible con 80 prompts de IFEval, útil como referencia para medir el impacto de la decodificación especulativa en un hardware concreto.
- Despliegue en GPUs con poca memoria libre: al añadir solo 268 MiB, el borrador cabe junto al modelo objetivo en tarjetas donde no habría espacio para un segundo modelo de tamaño considerable.
- Flujos de generación con decodificación greedy y requisitos de reproducibilidad aproximada: adecuado cuando se acepta que los empates cercanos entre tokens puedan alterar ligeramente la redacción respecto a la generación sin borrador.
- Integración en pipelines de `llama.cpp` ya existentes: el borrador se descarga con `hf download` y se sirve con `-md`, sin necesidad de recompilar ni cambiar de runtime.

## Benchmarks y rendimiento

| Metrica | Gemma 4 26B A4B solo | Con MTP drafter | Mejora |
|---|---|---|---|
| Throughput en IFEval (80 prompts, greedy, RTX 4090, 1 usuario) | 163,94 tokens/s | 281,49 tokens/s | 1,72x |
| Throughput en prompts de código (20 prompts) | no disponible | 365,81 tokens/s | no disponible |
| Memoria GPU adicional | 0 | 268 MiB | no aplica |

Condiciones del benchmark: `llama-server`, un solo usuario, decodificación greedy, caché KV en `q8_0`, dos líneas base en frío, dispersión A/A del 0,09% y 0 diferencias en trazas sin borrador. El autor señala que en prompts de código la ventaja sobre el siguiente borrador más rápido era demasiado pequeña para ser concluyente.

## Requisitos de hardware

- Memoria GPU adicional: 268 MiB sobre el modelo objetivo.
- GPU recomendada para las cifras publicadas: RTX 4090.
- Al añadir solo 268 MiB, el borrador cabe en cualquier GPU consumer que ya ejecute Gemma 4 26B A4B en `UD-Q4_K_M`; no se especifican modelos concretos adicionales.
- Despliegue mediante `llama.cpp` / `llama-server` con los flags `--spec-type draft-mtp --spec-draft-n-max 4 --spec-draft-p-min 0 --no-mmproj` y `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on`.
- Throughput medido: 281,49 tokens/s en IFEval y 365,81 tokens/s en código sobre RTX 4090 con un usuario.
- El autor advierte de que la decodificación especulativa suele beneficiar a un solo usuario; para servir a varios usuarios puede ser más rápido usar decodificación por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF | Borrador MTP para Gemma 4 26B A4B | no disponible | no disponible | 281,49 tokens/s (1,72x) en RTX 4090 | apache-2.0 |
| oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX | Borrador MTP para MLX (macOS) | no disponible | no disponible | no disponible | no disponible |
| Otros borradores evaluados por el autor en llama.cpp | Borradores para Gemma 4 26B A4B | no disponible | no disponible | Inferior al MTP en el benchmark del autor | no disponible |
| google/gemma-4-26B-A4B-it | Modelo objetivo (sin borrador) | 26B totales, 4B activos (según nombre) | no disponible | 163,94 tokens/s en RTX 4090 | no disponible |

El autor indica que comparó varios borradores en `llama.cpp` y este fue el más rápido, aunque no publica la tabla completa de resultados en la información disponible.

## Limitaciones y advertencias

- Exclusivo para `google/gemma-4-26B-A4B-it`; no funciona con otros modelos.
- No es un modelo generativo autónomo: requiere el modelo objetivo y `llama.cpp` con soporte de decodificación especulativa.
- La verificación de varios tokens a la vez puede desempatar tokens con probabilidades cercanas, por lo que la redacción de Gemma puede cambiar incluso con decodificación greedy. El autor no midió si la calidad mejora o empeora.
- Si se necesita exactamente el texto que produce Gemma sin borrador, debe omitirse la decodificación especulativa.
- La ventaja sobre otros borradores en prompts de código no fue concluyente.
- En despliegues multiusuario, la decodificación por lotes puede superar en rendimiento a la decodificación especulativa.
- Solo se declara soporte de inglés (`en`).
- No se dispone de datos sobre sesgos, tasas de alucinación ni comportamiento fuera de los benchmarks publicados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Gemma 4 26B A4B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión MLX para macOS: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF/resolve/main/oneiron-release.json
- GGUF del modelo objetivo usado en los ejemplos: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
