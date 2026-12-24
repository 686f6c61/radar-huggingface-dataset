# skafte/mako-ablations

## Resumen

mako-ablations es un repositorio de ficheros de direcciones de rechazo (refusal directions) para la herramienta mako, un runtime de inferencia que aplica ablación de direcciones en tiempo de ejecución sobre modelos ya cuantizados. Lo publica el usuario skafte en Hugging Face y no contiene pesos de modelo, sino vectores float32 que mako resta de las activaciones en capas y sitios concretos (`x -= scale (x . v) v`) para reducir la tasa de rechazos del modelo base sin modificar sus ficheros.

El repositorio cubre cuatro modelos base de la familia "flash" (GLM-5.3-Flash de zai-org, dos revisiones de DeepSeek-V4.1-Flash de deepseek-ai y Hy4-flash de tencent), y sus vectores se derivan de trabajos de abliteración ya publicados por terceros (alesha-pro, mrfakename), convertidos al formato propietario `MAKOABL1`. Es relevante ahora porque propone separar la abliteración del artefacto de pesos: en lugar de distribuir un GGUF ablacionado, se distribuye un fichero pequeño de direcciones que se aplica en carga, lo que permite reutilizar las cuantizaciones oficiales y ajustar la intensidad del efecto con un parámetro (`--ablate-scale`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de vectores de ablacion (direcciones de rechazo) que actuan sobre las activaciones de modelos transformer/MoE base |
| Parametros totales | No disponible (no contiene pesos de modelo; tamano del repo 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base sobre el que se aplique) |
| Tipos de cuantizacion | No aplica a este repo; los vectores son float32 y se aplican sobre GGUF cuantizados (Maya, GSQ-RCO) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Vectores float32 en formato propio `MAKOABL1` (magic, 4 uint32 little-endian: ancho de embedding, capas, sitios, direcciones k; nombres de sitio de 16 bytes zero-padded; vectores `[layer][site][k][width]`) |

## Arquitectura y entrenamiento

No hay entrenamiento. El repositorio empaqueta direcciones de rechazo extraídas de modelos ablacionados por terceros y las traduce al formato de mako. Cada fichero `.abl` declara capas, sitios de activación y número de direcciones por sitio:

- `glm-5.3-flash/refusal-3dir.abl`: 3 direcciones por capa en 45 capas, en los sitios `ffn_out` y `stream`, derivadas de `vector/glm53-refusal-per-block-3dir.layers45.f32` de alesha-pro/GLM-5.3-Flash-abliterated-Maya-M-GGUF.
- `deepseek-v4.1-flash-1017/refusal.abl`: 2 direcciones por capa en 40 capas, en `attn_out` y `shexp_out`, a partir de mrfakename/DeepSeek-V4.1-Flash-1017-abliterated.
- `deepseek-v4.1-flash-1214/refusal.abl`: 2 direcciones por capa en 40 capas, en `attn_out` y `shexp_out`, a partir de `abliteration-edit.npz` de mrfakename/DeepSeek-V4.1-Flash-1214-abliterated (revisión `3c7192a4`); cada dirección es `sqrt(s) q` con s = 1.6 en todas las capas, correspondiente a la edición `W' = W - s QQᵀW` sobre `attn.wo_b` y `shared_experts.w2`.
- `hy4-flash/refusal.abl`: 2 direcciones por stream de hyper-connection (4 streams), en `stream0` a `stream3` (cada stream entrando en las capas 1 a 41, tras su Engram) y `head0` a `head3` (streams antes de la cabeza de salida, almacenados en la última capa), a partir de `Hy4-flash-refusal-directions.bin` de alesha-pro/Hy4-flash-Uncensored-GGUF (revisión `239e9f9b`), convertido con `tools/hy4f_ablation.py`.

La innovación técnica es el método de aplicación: la dirección se resta selectivamente a las filas ("chosen rows") de la computación en tiempo de ejecución, de modo que el modelo GGUF original permanece intacto y el usuario puede escalar la magnitud con `--ablate-scale` (por defecto 1). Solo el runtime mako lee este formato.

## Capacidades

- Reducción de rechazos en el modelo base: aplica las direcciones para suprimir respuestas de negativa, no aporta capacidades nuevas por sí mismo.
- Aplicación en tiempo de ejecución con `mako_serve <primer .gguf> --ablate refusal.abl [--ablate-scale F]`.
- Descarga automática del fichero correcto con `mako-download <model> --ablate`.
- Compatibilidad con cuantizaciones GGUF específicas por modelo: Maya para GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017 y Hy4-flash; GST-QCO/GSQ-RCO (ISTA-DASLab y AtomicChat) para las revisiones de DeepSeek-V4.1-Flash-1214.
- Ajuste de intensidad mediante escala global, sin recargar pesos.
- Capacidad de combinar varias direcciones por capa y sitio (k = 2 o 3).
- No soporta tool calling, visión ni audio de forma propia; esas capacidades vienen determinadas por el modelo base.

## Casos de uso

- Investigación en seguridad de IA: como banco de pruebas reproducible para medir tasas de rechazo antes y después de la ablación usando los `harmful-val.json` de los repositorios fuente (por ejemplo, 1 rechazo frente a 25 en la primera muestra de 32 prompts reportada para Hy4-flash con Maya-M y thinking desactivado).
- Despliegue de modelos abiertos con menor tasa de falsos positivos en entornos legítimos (domótica, ingeniería de seguridad ofensiva autorizada) reutilizando las cuantizaciones GGUF oficiales en vez de un GGUF ablacionado por un tercero.
- Validación de artefactos de terceros: el usuario puede aplicar la dirección en tiempo de ejecución con distintas escalas y comparar, sin modificar los pesos, la calidad que se conserva respecto al modelo base.
- Pipeline de evaluación automatizada: aplicar `--ablate` en `mako_serve`, barrer `--ablate-scale` y registrar frecuencia de negativas y degradación en benchmarks internos.
- Prototipado con modelos MoE de contexto largo (DeepSeek-V4.1-Flash, Hy4-flash): explorar el efecto de direcciones en sitios `attn_out`, `shexp_out` y streams `head` sin reconstruir ficheros.
- Formación y divulgación técnica: explica de forma reproducible cómo funciona la abliteración y qué diferencia hay entre editar pesos (`W' = W - s QQᵀW`) y restar activaciones al vuelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este repositorio en la información disponible. La model card sí reporta una medición cualitativa de rechazos para Hy4-flash con Maya-M y thinking desactivado: 1 rechazo de 32 prompts en `harmful-val.json` con el fichero aplicado, frente a 25 sin él; de 16 prompts inocuos, ninguno rechazado en ambos casos, contando frases de rechazo en los primeros 48 tokens.

## Requisitos de hardware

- El repositorio no consume VRAM por sí mismo: los vectores float32 son muy pequeños (ancho de embedding × capas × sitios × k × 4 bytes).
- Los requisitos reales los marca el modelo base: GLM-5.3-Flash, DeepSeek-V4.1-Flash (1017 y 1214) y Hy4-flash son modelos de gran tamaño; no hay datos de VRAM en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; depende de la cuantización GGUF usada (Maya-M, GSQ-RCO, etc.).
- Cabida en GPU de consumo: no disponible; el repo cita cuantizaciones GGUF orientadas a distintos niveles de compresión, pero no especifica tamaños.
- Opciones de despliegue: exclusivamente `mako_serve` (el formato `MAKOABL1` solo lo lee mako; no funciona con llama.cpp, Ollama, vLLM ni TGI).
- Latencia y throughput: no disponibles; la sobrecarga de la ablación es una resta de proyección por sitio y capa, pero no se publica cuantificación.

## Comparativa con modelos similares

| Alternativa | Contenido | Sitios/layer | Licencia | Notas |
|---|---|---|---|---|
| mako-ablations (este repo) | Direcciones en tiempo de ejecución, formato `MAKOABL1` | deepseek-4.1: attn_out + shexp_out, 40 capas, k=2; GLM: ffn_out + stream, 45 capas, k=3; Hy4: 4 streams × 2 direcciones | MIT | Requiere mako; pesos intactos; escala ajustable |
| alesha-pro/GLM-5.3-Flash-abliterated-Maya-M-GGUF | GGUF ya ablacionado | No disponible | No disponible en la información proporcionada | Fuente de los vectores de GLM; pesos modificados |
| mrfakename/DeepSeek-V4.1-Flash-1017-abliterated | Modelo ablacionado | No disponible | No disponible en la información proporcionada | Fuente de los vectores de DeepSeek 1017 |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | Edición de pesos `W' = W - s QQᵀW`, s=1.6 | attn.wo_b + shared_experts.w2, 40 capas | No disponible en la información proporcionada | Aquí se convierte en `sqrt(s) q` por dirección |
| alesha-pro/Hy4-flash-Uncensored-GGUF | GGUF no censurado | 4 streams (stream0-3) + heads (head0-3), capas 1-41 | No disponible en la información proporcionada | Fuente de los vectores de Hy4 y del test de rechazos |

## Limitaciones y advertencias

- El repo no contiene pesos: descargarlo solo no produce un modelo funcional; hace falta el GGUF base compatible (Maya o GSQ-RCO según el caso) y el runtime mako.
- El formato `MAKOABL1` es propietario y solo lo lee mako; no hay interoperabilidad con otras herramientas.
- Versión 1214 de DeepSeek-V4.1-Flash: la model card indica explícitamente "not yet run", es decir, no validada.
- Riesgo de alucinación y degradación de capacidad: la ablación de rechazos puede aumentar respuestas inseguras o erróneas; no se reportan evaluaciones de calidad ni de seguridad en el repositorio.
- Las direcciones provienen de artefactos de terceros; su calidad depende de los modelos ablacionados originales.
- Sin datos de idiomas, benchmarks, sesgos ni consumo de hardware.
- Advertencia de uso: aplicar el fichero desactiva mitigaciones de seguridad del modelo base; su uso en producción debe ir acompañado de filtros propios y de revisión legal.
- La licencia MIT del repositorio no altera las licencias de los modelos base ni de las cuantizaciones, que deben respetarse por separado.

## Enlaces

- Repositorio: https://huggingface.co/skafte/mako-ablations
- Herramienta mako: https://github.com/jhanssen/mako
- GLM-5.3-Flash Maya GGUF: https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF
- Vectores origen GLM: https://huggingface.co/alesha-pro/GLM-5.3-Flash-abliterated-Maya-M-GGUF
- DeepSeek-V4.1-Flash-1017 Maya GGUF: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF
- DeepSeek-V4.1-Flash-1017 GSQ-RCO: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- DeepSeek-V4.1-Flash-1017 abliterado: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- DeepSeek-V4.1-Flash-1214 GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- DeepSeek-V4.1-Flash-1214 abliterado: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Hy4-Flash Maya GGUF: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF
- Hy4-flash sin censura: https://huggingface.co/alesha-pro/Hy4-flash-Uncensored-GGUF
