# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Overview

## Resumen

Sakura DeepSeek-V4.1-Flash-1017-Overview es un repositorio catálogo publicado por el usuario webmp3 que agrupa ocho paquetes GGUF derivados del modelo DeepSeek-V4.1-Flash-1017 original de DeepSeek. No se trata de un modelo nuevo ni de un reentrenamiento: Sakura copia los ficheros backbone de los autores upstream (peasantsmith/Maya y Unsloth) con identidad SHA-256 idéntica, conserva todos los expertos y todas las filas Engram, y sustituye únicamente las tablas de búsqueda Engram por su versión completa en cuantización Q3_K. El resultado son paquetes más pequeños que los originales, con ahorros de entre 26 y 76 GB según la variante.

La relevancia de este catálogo es logística: permite descargar variantes GGUF de DeepSeek-V4.1-Flash-1017 con tablas Engram completas sin necesidad de almacenar el payload íntegro en cuantizaciones superiores. El repositorio es exclusivamente un índice; los pesos reales residen en ocho repositorios enlazados. El autor advierte explícitamente de que no se ha realizado ninguna prueba de inferencia completa sobre estos paquetes modificados: las verificaciones cubren integridad, layout, direccionamiento y rutas de decodificador aisladas, pero no existen métricas de calidad de generación, perplejidad, velocidad ni encaje en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (backbone DeepSeek-V4.1-Flash-1017 con tablas Engram) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, Q2_K_XL, IQ3_XXS, IQ3_S (backbone); Q3_K para tablas Engram |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors original del upstream: ~510,297 GB) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del backbone más allá de identificarlo como DeepSeek-V4.1-Flash-1017, un modelo de DeepSeek con mecanismo Engram de tablas de búsqueda. Lo que Sakura modifica es exclusivamente ese componente Engram: el payload de búsqueda compartido tiene 768.022.850 filas × 256 valores, con 110 bytes por fila, lo que suma 84.482.513.500 bytes antes de las cabeceras GGUF. Esa tabla se almacena íntegra en Q3_K en todas las variantes. La cuantización Q3_K aplica solo a las tablas, no al backbone, y el autor subraya que Q3_K no implica que el modelo completo sea de 3 bits.

No se realiza poda, reentrenamiento ni nueva cuantización del backbone: los ficheros backbone se copian byte a byte desde Maya o Unsloth con los mismos tamaños y hashes LFS SHA-256. Las diferencias entre variantes Maya y Unsloth son de contrato de cabecera y runtime: Maya dispone de ficheros de tabla separados para las capas 1 y 14, mientras que Unsloth usa una tabla combinada; la reutilización del payload no hace que los ficheros completos sean intercambiables. La verificación realizada en cada paquete incluye tamaños y SHA-256 de los ficheros principales, cabeceras reales de tabla y 192 filas Q3 reales en ambas capas. No hay información sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones técnicas del backbone en la información proporcionada.

## Capacidades

- El catálogo no documenta capacidades funcionales del modelo; estas corresponden al backbone DeepSeek-V4.1-Flash-1017 upstream, no descrito en la información disponible.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo thinking ni etiquetas think.
- No se documenta visión, audio ni otras modalidades (aunque se mencionan ficheros opcionales de vision/projector fuera de los totales).
- Idiomas declarados en metadatos: inglés y chino.
- La única capacidad verificada de los paquetes Sakura es la integridad estructural: direccionamiento correcto de tablas Engram y rutas de decodificador aisladas.

## Casos de uso

- Descarga de variantes GGUF compactas de DeepSeek-V4.1-Flash-1017: un usuario que necesite el backbone con tablas Engram completas puede elegir entre ocho cuantizaciones (desde UD-IQ1_S con 206,867 GB hasta UD-IQ3_S con 346,829 GB) según su presupuesto de disco, evitando el paquete safetensors original de ~510,297 GB.
- Evaluación comparativa de cuantizaciones Engram Q3_K: los paquetes permiten comparar el efecto de mantener tablas Engram en Q3_K frente a otras configuraciones, siempre que el investigador asuma que no hay métricas de calidad publicadas y deba medirlas por su cuenta.
- Reproducción de builds con contratos de runtime fijados: cada variante enlaza una revisión de model card verificada (por ejemplo, `7767a09857026f848981878768844e0ab3319da3` para Maya-XS-IQ1_S) y un runtime concreto (Project Maya v1.1.22 o la rama DeepSeek-4.1 de llama.cpp), lo que permite reproducir exactamente el entorno de ejecución.
- Integración en pipelines de almacenamiento y distribución: al ser un catálogo con hashes y tamaños por variante, encaja en flujos de verificación de integridad antes de desplegar pesos en clústeres.
- Uso en entornos con cuota de almacenamiento restringida: las variantes IQ1_S e IQ2_XXS reducen el tamaño de ficheros principales hasta 199,824 GB y 249,786 GB respectivamente, útiles cuando el almacenamiento es el cuello de botella.
- Referencia para desarrolladores de runtimes GGML/llama.cpp: los contratos de cabecera Maya (tablas separadas capas 1/14) frente a Unsloth (tabla combinada) sirven como casos de prueba para implementaciones de carga de tablas Engram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no existen puntuaciones de calidad de generación, perplejidad, velocidad ni encaje en hardware para estas releases, y que no se ha realizado ninguna prueba de inferencia completa sobre los paquetes modificados.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor advierte que el tamaño en disco no equivale al consumo de memoria.
- GPU recomendadas: no disponible; no se ha realizado prueba de inferencia en GPU.
- Encaje en GPU de consumo: no verificado. El autor señala que la paridad en CPU y la compilación CUDA no constituyen una prueba de inferencia en GPU ni en Windows/AMD.
- Opciones de despliegue: Project Maya (revisión exacta y parche de código indicados en la model card de cada variante; Maya-XS requiere soporte IQ1 del backbone en v1.1.22) y rama fijada de llama.cpp para DeepSeek-4.1 en las variantes Unsloth. Los runtimes estándar arbitrarios no están cualificados.
- Latencia y throughput: no disponible.
- Ejecución pública: solo runners estándar de CPU gratuitos; no hay runner de pago, GPU ni API de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura DeepSeek-V4.1-Flash-1017 (variantes GGUF) | No disponible | No disponible | Sin benchmarks publicados | MIT | 8 paquetes GGUF en HF |
| DeepSeek-V4.1-Flash-1017 original (safetensors) | No disponible | No disponible | No disponible en esta ficha | No disponible | ~510,297 GB en HF |
| Backbones Maya (peasantsmith) | No disponible | No disponible | No disponible en esta ficha | No disponible | GGUF en HF |
| Backbones Unsloth | No disponible | No disponible | No disponible en esta ficha | No disponible | GGUF en HF |

La comparación relevante es de tamaño de paquete: frente al safetensors original (~510,297 GB), las variantes Sakura van de 199,824 GB (Maya-XS-IQ1_S) a 346,829 GB (UD-IQ3_S). Frente a los backbones upstream correspondientes, el ahorro es de 26,113 GB en las variantes IQ1_S/IQ1_M y de hasta 76,802 GB en Maya-XS, Maya-S, IQ3_XXS e IQ3_S. El autor advierte que un paquete más pequeño no es prueba de mejor calidad.

## Limitaciones y advertencias

- No se ha realizado ninguna prueba de inferencia completa sobre los paquetes modificados; no hay evidencia publicada de calidad de generación, perplejidad, velocidad ni encaje en hardware.
- El tamaño en disco no equivale al consumo de memoria durante la inferencia.
- Los runtimes no estándar no están cualificados: Maya exige revisión exacta y parche de código, y Unsloth exige la rama fijada de llama.cpp para DeepSeek-4.1.
- Los ficheros completos de Maya y Unsloth no son intercambiables pese a compartir payload, por diferencias de cabecera y contrato de runtime.
- La cuantización Q3_K aplica solo a las tablas Engram; no debe interpretarse como que el modelo completo es de 3 bits.
- El almacenamiento público en Hugging Face es best-effort y no se asume deduplicación entre repositorios sin coste de cuota.
- No hay información sobre sesgos, riesgo de alucinación, límites de contexto ni restricciones adicionales del backbone; la licencia declarada es MIT, con avisos MIT conservados en los paquetes.
- El repositorio es solo un catálogo: no contiene pesos y no debe usarse como fuente de descarga directa de ficheros principales.

## Enlaces

- Repositorio catálogo: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Overview
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Backbone Maya: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF
- Backbone Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Fuente de tablas Q3_K: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Variante Maya-XS-IQ1_S: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-XS-Engram-Q3_K-GGUF
- Variante UD-IQ1_S: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ1_S-Engram-Q3_K-GGUF
- Variante UD-IQ1_M: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ1_M-Engram-Q3_K-GGUF
- Variante UD-IQ2_XXS: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ2_XXS-Engram-Q3_K-GGUF
- Variante Maya-S-IQ2_XXS: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Variante UD-Q2_K_XL: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-Q2_K_XL-Engram-Q3_K-GGUF
- Variante UD-IQ3_XXS: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_XXS-Engram-Q3_K-GGUF
- Variante UD-IQ3_S: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_S-Engram-Q3_K-GGUF
