# pitcany/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de lenguaje desarrollado por DeepSeek. Este repositorio concreto, publicado por el usuario pitcany, es un espejo (mirror) de las cuantizaciones GGUF producidas por IST-DASLab mediante las técnicas GSQ-RCO, copiadas byte a byte desde los repositorios originales. No se trata de un modelo nuevo ni de una aportación técnica del autor del mirror, sino de una copia de respaldo de los builds de cuantización.

El modelo base es un transformer de gran escala con 196.613.849.600 parámetros totales (aproximadamente 196,6 mil millones), según los datos de safetensors. La arquitectura concreta (si es denso o MoE, número de expertos activos, longitud de contexto) no se detalla en la información proporcionada; el mirror solo describe los ficheros de cuantización y su disposición.

La relevancia de este repositorio es práctica: ofrece builds GGUF de muy baja precisión (IQ2_XXS a 2,00 bpw e IQ2_XS a 2,25 bpw) que permiten ejecutar un modelo de ~197B parámetros en hardware mucho más modesto de lo que requeriría el modelo en BF16. Incluye además un build específico para código (Coder) con selección de 192 de 384 expertos por capa, y un fichero de proyección multimodal (mmproj) en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no especificados) |
| Parametros totales | 196.613.849.600 (~196,6 B) |
| Parametros activos | no disponible (el build Coder usa 192 de 384 expertos por capa, lo que sugiere arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (2,00 bpw), IQ2_XS (2,25 bpw), IQ4_NL (fichero Engram), BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1017 ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el esquema de cuantización: los builds GSQ-RCO emplean cuantización de muy baja precisión, con IQ2_XXS a 2,00 bits por peso e IQ2_XS a 2,25 bpw, e incluyen un fichero Engram separado cuantizado a IQ4_NL.

Un detalle técnico relevante es el diseño de "legacy layout": los builds IQ2_XXS-legacy e IQ2_XS-legacy usan 4 shards de backbone más un fichero Engram independiente, un formato que lee el motor Strata pero que llama.cpp (desde b11870) no soporta directamente. Para adaptarlo al layout actual de llama.cpp se proporciona el script `convert_ds41_upstream.py`, que modifica el fichero Engram in situ y lo convierte en el shard 6 del build Coder. El build Coder, además, reduce el cómputo seleccionando 192 de los 384 expertos por capa, lo que apunta a una arquitectura de mezcla de expertos (MoE).

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base DeepSeek-V4.1-Flash-1017; no se detallan en la información disponible.
- Generación de código: existe un build específico (Coder) orientado a tareas de programación.
- Multimodalidad: el repositorio incluye un fichero de proyección `mmproj-DeepSeek-V4.1-Flash-1017-BF16.gguf`, lo que indica soporte de entrada visual (vision) en el modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue de un modelo de ~197B parámetros en hardware limitado: los builds IQ2_XXS (2,00 bpw) e IQ2_XS (2,25 bpw) reducen drásticamente el peso en disco y memoria, permitiendo ejecutar el modelo en entornos donde el BF16 sería inviable.
- Inferencia con llama.cpp: el build Coder y los builds legacy convertidos pueden cargarse con `llama-server -ngl 99`, integrándose en pipelines locales de generación de texto y código.
- Inferencia con el motor Strata: los builds legacy están pensados para este motor, que lee el layout de 4 shards más Engram separado.
- Asistencia a la programación: el build Coder, con selección de 192 de 384 expertos por capa, está orientado a tareas de generación y completado de código en entornos con recursos acotados.
- Tareas multimodales: el fichero mmproj en BF16 permite combinar el modelo con entrada de imágenes en los motores que soporten proyección multimodal.
- Archivado y respaldo de cuantizaciones: al ser un mirror byte a byte con `SHA256SUMS` verificable, sirve como copia de seguridad de los builds originales de IST-DASLab ante la posible desaparición de los repositorios fuente.
- Investigación sobre cuantización extrema: los builds a 2,00 y 2,25 bpw permiten estudiar la degradación de calidad de un modelo de ~197B parámetros en precisiones muy bajas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el build IQ2_XXS ocupa 249 GB en disco (4 shards de backbone más Engram); el IQ2_XS ocupa 155 GB; el build Coder ocupa 72 GB. La VRAM necesaria para inferencia es del orden del tamaño de los pesos más el espacio para KV cache, no especificado.
- GPU recomendadas: no disponible en la información proporcionada. Por el volumen de los builds (155-249 GB), no caben en GPUs de consumo individuales; requerirían configuraciones multi-GPU o memoria unificada.
- ¿Cabe en GPU de consumo? El build Coder de 72 GB no cabe en ninguna GPU de consumo actual (máximo ~24 GB en RTX 4090); los builds legacy de 155-249 GB tampoco.
- Opciones de despliegue: llama.cpp (b11870 y posteriores, previa conversión del layout legacy), motor Strata (para el layout legacy), llama-server.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (este mirror) | ~196,6 B | no disponible | IQ2_XXS, IQ2_XS, IQ4_NL, BF16 | MIT | GGUF en HF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,00-2,25 bpw (IQ2_XXS, IQ2_XS) implica una pérdida de calidad significativa frente al modelo en BF16; los resultados pueden degradarse en tareas de razonamiento complejo, matemáticas o código.
- El layout legacy (4 shards + Engram separado) no es compatible con llama.cpp b11870 y posteriores sin ejecutar el script de conversión; usar el layout incorrecto con el motor equivocado produce fallos de carga.
- El script `convert_ds41_upstream.py` modifica el fichero Engram in situ; ejecutarlo sobre una carpeta en uso por otro motor (como Strata) la deja inutilizable para ese motor.
- El build IQ2_XS-legacy no incluye su propio fichero Engram: requiere enlazar o copiar el Engram del build IQ2_XXS-legacy.
- El build Coder requiere el Engram convertido (shard 6) enlazado simbólicamente; sin él no carga.
- Este repositorio es un mirror de terceros (pitcany), no el repositorio oficial; conviene verificar la integridad con `SHA256SUMS` y consultar los repositorios originales de IST-DASLab para documentación y soporte.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni restricciones adicionales de uso comercial más allá de la licencia MIT.
- La licencia MIT del modelo base se aplica al contenido; verificar el fichero `LICENSE` incluido.

## Enlaces

- Repositorio mirror: https://huggingface.co/pitcany/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Repositorio original GSQ-RCO: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Repositorio original GSQ-RCO-Coder: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
