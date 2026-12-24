# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Overview

## Resumen

Sakura DeepSeek-V4.1-Flash-1017 Overview es un repositorio catálogo publicado por el usuario webmp3 que agrupa ocho paquetes GGUF derivados de DeepSeek-V4.1-Flash (build 1017 y 1214), orientados a reducir el tamaño en disco de las tablas de lookup del módulo Engram manteniendo intacto el backbone del modelo original. En lugar de reentrenar o podar, Sakura copia los ficheros de backbone de terceros acreditados (peasantsmith Maya y Unsloth) con identidades LFS SHA-256 idénticas y sustituye únicamente las tablas Engram por una versión completa cuantizada en Q3_K.

La propuesta es relevante para evaluación técnica porque demuestra un enfoque de compresión selectiva de capas de memoria: el payload compartido de lookup son 768.022.850 filas × 256 valores a 110 bytes por fila, es decir, 84.482.513.500 bytes antes de cabeceras GGUF. El repositorio es solo el catálogo; los pesos se descargan de las variantes enlazadas (Maya-XS-IQ1_S, UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, Maya-S-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS y UD-IQ3_S).

Punto crítico: el autor advierte explícitamente de que no se ha realizado ninguna prueba de inferencia completa sobre estos paquetes modificados. Las verificaciones cubren integridad, layout, direccionamiento y rutas aisladas de decodificador; no hay puntuaciones de calidad de generación, perplejidad, velocidad ni encaje en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4.1-Flash con modulo Engram (tablas de lookup) cuantizadas en Q3_K; arquitectura interna detallada no disponible |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_K_XL, IQ3_XXS, IQ3_S en el backbone; tablas Engram siempre en Q3_K |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (5 a 8 ficheros principales segun variante) |

## Arquitectura y entrenamiento

No hay información sobre entrenamiento: Sakura no entrena ni afina pesos. El procedimiento consiste en reutilizar los backbones ya cuantizados de Maya (peasantsmith) y Unsloth procedentes de DeepSeek-V4.1-Flash-1017 y 1214, conservando cada fila de experto y de Engram, y reemplazar las tablas de lookup por datos completos en Q3_K. Q3_K se aplica exclusivamente a las tablas, no al backbone. No se realiza poda, reentrenamiento ni nueva cuantización del backbone.

La innovación técnica concreta es la deduplicación de almacenamiento del payload Engram: 768.022.850 filas de 256 valores a 110 bytes por fila, 84.482.513.500 bytes antes de cabeceras. Maya usa ficheros separados para las capas 1 y 14; Unsloth usa una tabla combinada, y los contratos de cabecera y runtime difieren. El ahorro frente al GGUF upstream equivalente va de 26,113 GB (UD-IQ1_S, UD-IQ1_M) a 76,802 GB (Maya-XS-IQ1_S, Maya-S-IQ2_XXS, UD-IQ3_XXS, UD-IQ3_S).

## Capacidades

- Generación de texto en inglés y chino heredada de DeepSeek-V4.1-Flash: razonamiento, código, matemáticas y escritura técnica, siempre que la variante se ejecute con el runtime cualificado.
- Uso de tablas Engram de lookup completo, que el modelo original emplea para memorización y consulta; su efecto exacto sobre calidad no está verificado en estos paquetes.
- Capacidades multimodales: los ficheros vision/projector son opcionales y quedan fuera de los totales de tamaño; su soporte efectivo en Sakura no está confirmado.
- DSpark/drafter (decodificación especulativa): presente como fichero opcional fuera de los totales; no hay datos de rendimiento con él.
- Tool calling, agentes y razonamiento multi-paso: heredados del backbone, pero no verificados en estos paquetes.
- Modo de razonamiento con etiquetas think: no confirmado en la información proporcionada.

## Casos de uso

- Despliegue local de DeepSeek-V4.1-Flash en equipos con disco limitado: usar UD-IQ3_S (346,829 GB de ficheros principales) o UD-IQ3_XXS (317,934 GB) cuando el almacenamiento sea la restricción principal y se acepte un backbone cuantizado en IQ3.
- Evaluación de la técnica Engram Q3_K en investigación: comparar la perplejidad y la calidad del backbone original frente a Sakura con el mismo runtime, para medir el coste real de comprimir las tablas de lookup en Q3_K (requiere ejecutar las pruebas que el autor no ha hecho).
- Pipeline de cuantización con requisitos de trazabilidad: cada variante está fijada a una revisión verificada de la model card y a hashes SHA-256 de ficheros principales, lo que permite reproducir builds en entornos de auditoría.
- Escenarios con runtime GGML/llama.cpp específico: las variantes Unsloth usan una rama fijada de DeepSeek-4.1 en llama.cpp y las Maya la revisión de Project Maya; útil en entornos donde la versión del runtime está congela­da por contrato.
- Almacenamiento y distribución de modelos en entornos con ancho de banda reducido: los ahorros de 26 a 76 GB por variante reducen el coste de transferencia y espejo de pesos GGUF.
- Experimentación con cuantizaciones agresivas (IQ1_S, IQ2_XXS): disponibles como paquetes ligeros para probar el límite inferior de cuantización, siempre asumiendo que no hay evaluación de calidad publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existen puntuaciones de calidad de generación, perplejidad, velocidad ni encaje en hardware para estas releases; las verificaciones realizadas cubren integridad, layout, direccionamiento y rutas aisladas de decodificador (192 filas Q3 reales en ambas capas, cabeceras reales y hashes).

## Requisitos de hardware

- VRAM estimada: no disponible; el autor advierte de que el tamaño en disco no equivale al consumo en memoria. Referencia orientativa: los ficheros principales van de 199,824 GB (Maya-XS-IQ1_S) a 346,829 GB (UD-IQ3_S).
- GPU recomendadas: no disponible; no se han ejecutado pruebas en GPU ni en Windows/AMD. El autor indica que la paridad CPU y la compilación CUDA no constituyen un test de inferencia en GPU.
- Encaje en GPU consumer: no disponible; a la vista de los tamaños de paquete (mínimo 199,824 GB) no cabe en GPU consumer individuales salvo partición externa, pero no hay datos confirmados.
- Opciones de despliegue: llama.cpp con la rama fijada de DeepSeek-4.1 para variantes Unsloth; Project Maya en la revisión exacta con parche fuente para Maya-S y Maya-XS (Maya-XS requiere soporte de backbone IQ1 en v1.1.22). Runtimes stock arbitrarios no están cualificados.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Variante Sakura | Backbone upstream (GB) | Backbone sin cambios (GB) | Ficheros principales Sakura (GB) | Ahorro (GB) |
|---|---:|---:|---:|---:|
| Maya-XS-IQ1_S | 276,626 | 115,342 | 199,824 | 76,802 |
| UD-IQ1_S | 232,980 | 122,384 | 206,867 | 26,113 |
| UD-IQ1_M (1214) | 250,404 | 139,809 | 224,292 | 26,113 |
| UD-IQ2_XXS (1214) | 300,475 | 165,303 | 249,786 | 50,690 |
| Maya-S-IQ2_XXS | 339,478 | 178,193 | 262,676 | 76,802 |
| UD-Q2_K_XL | 334,794 | 199,622 | 284,104 | 50,690 |
| UD-IQ3_XXS | 394,737 | 233,452 | 317,934 | 76,802 |
| UD-IQ3_S | 423,631 | 262,346 | 346,829 | 76,802 |

Referencias de tamaño comparadas en la propia model card: el checkpoint original en safetensors ronda los 510,297 GB y el Maya-S original ocupa 339,478 GB. No se dispone de comparativa de rendimiento frente a modelos de la misma categoría ni de benchmarks de alternativas.

## Limitaciones y advertencias

- No se ha realizado ninguna prueba de inferencia completa sobre los paquetes modificados: no hay garantía de calidad de generación, perplejidad, velocidad ni encaje en hardware.
- Q3_K aplicado a las tablas Engram es una compresión con pérdida sobre datos de lookup; el impacto en la calidad no está medido.
- Los ahorros de tamaño no implican equivalencia funcional: cabeceras y contratos de runtime difieren entre Maya y Unsloth, y el payload reutilizado no hace que los ficheros completos sean intercambiables.
- Las variantes UD-IQ1_M y UD-IQ2_XXS están construidas sobre DeepSeek-V4.1-Flash-1214, no sobre 1017; la de 1214 usa una tabla Q3_K de otro proveedor.
- Requiere runtimes estrictamente fijados: rama de DeepSeek-4.1 en llama.cpp para Unsloth, revisión y parche de Project Maya para Maya; Maya-XS necesita soporte IQ1 de backbone en v1.1.22. Runtimes stock arbitrarios no están cualificados.
- Los ficheros opcionales (vision/projector, DSpark/drafter, imatrix, runtime) quedan fuera de los totales y su disponibilidad funcional no está verificada.
- Discriminación de riesgos heredada del modelo base (sesgos en inglés y chino) no documentada en la model card.
- Solo se distribuye almacenamiento público de HF; el autor señala que el almacenamiento público de HF sigue siendo "best-effort" (texto truncado en la model card).
- Licencia MIT declarada, pero las notas MIT relevantes se mantienen dentro de cada paquete de pesos y deben revisarse por variante.

## Enlaces

- Repositorio catálogo: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Overview
- Variante Maya-XS-IQ1_S: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-XS-Engram-Q3_K-GGUF
- Variante UD-IQ1_S: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ1_S-Engram-Q3_K-GGUF
- Variante UD-IQ1_M (1214): https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1214-Unsloth-UD-IQ1_M-Engram-Q3_K-GGUF
- Variante UD-IQ2_XXS (1214): https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1214-Unsloth-UD-IQ2_XXS-Engram-Q3_K-GGUF
- Variante Maya-S-IQ2_XXS: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Variante UD-Q2_K_XL: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-Q2_K_XL-Engram-Q3_K-GGUF
- Variante UD-IQ3_XXS: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_XXS-Engram-Q3_K-GGUF
- Variante UD-IQ3_S: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ3_S-Engram-Q3_K-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Backbone Maya: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF
- Backbone Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
