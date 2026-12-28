# ThowiLabs/Qwen4-35B-A3B-Cyber-repack

## Resumen

ThowiLabs/Qwen4-35B-A3B-Cyber-repack es un empaquetado de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Cyber, preparado para su ejecución directa con llama.cpp en GPUs de consumo y de centro de datos. Se trata de un modelo multimodal (image-text-to-text) de arquitectura Qwen4 con 35.000 millones de parámetros en formato A3B, es decir, con aproximadamente 3.000 millones de parámetros activos por inferencia, y un peso total declarado en el Hub de 55.518.065.792 parámetros.

El repack no entrena pesos nuevos: reempaqueta los quants hasta Q8_0 de sergiogmn/Qwen4-35B-A3B-Cyber-GGUF aplicando la receta Vector de PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF. Esta receta separa la tabla PLE (capa de embeddings de parámetros) a RAM del sistema, incluye un mmproj BF16 de visión de 0,90 GB, un runtime llama.cpp b13267 con CUDA 12.8 precompilado, un script de arranque adaptativo `serve.sh` y una plantilla LoopGuard para mitigar bucles repetitivos.

Su relevancia práctica radica en que permite ejecutar un modelo multimodal con contexto de hasta 262.144 tokens en tarjetas como la T4 (16 GB), la L4 (24 GB) o la L40S (48 GB), y en A100 80 GB para el cuant Q8_0, con API compatible con OpenAI. El autor publica además una prueba real como agente de auditoría de seguridad sobre un código web, con resultados mixtos y una advertencia explícita sobre bucles de repetición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen4) con routing tipo MoE A3B (aproximadamente 3.000 M de parámetros activos), con decodificación especulativa MTP opcional |
| Parametros totales | 35.000 millones (modelo A3B); 55.518.065.792 de pesos declarados en metadatos del Hub |
| Parametros activos | Aproximadamente 3.000 millones (designación A3B) |
| Longitud de contexto | Hasta 262.144 tokens (131.072 recomendado en T4 16 GB) |
| Tipos de cuantizacion | GSQ-RCO IQ2_S, GSQ-RCO IQ3_XXS, Q3_K_M, Q4_K_M, IQ4_XS, Q5_K_M, Q6_K y Q8_0; LoRA de 74 MB y mmproj BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B en configuración multimodal image-text-to-text. La nomenclatura A3B indica un diseño de mezcla de expertos con unos 3.000 millones de parámetros activos por token sobre un total de 35.000 millones, lo que reduce el coste de inferencia frente a un modelo denso de tamaño equivalente. El repack añade la receta Vector de PabloJuGo: la tabla PLE se carga en RAM del sistema (21,76 GB en los quants GSQ-RCO IQ2_S e IQ3_XXS, 11,52 GB en Q4_K_M, 14,23 GB en Q8_0) mientras el tronco reside en VRAM, y los quants de la rama K tradional (Q3_K_M, IQ4_XS, Q5_K_M, Q6_K) llevan la tabla incluida en el archivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica documentada en la model card se centra en el despliegue: decodificación especulativa MTP activada por defecto si el tronco la soporta, runtime llama.cpp b13267 con CUDA 12.8 precompilado, `serve.sh` que presupuesta VRAM y asigna contexto de forma adaptativa, y una plantilla LoopGuard para contención de repeticiones. Se incluye un adaptador LoRA suelto de 74 MB que se carga con `--lora`. El autor indica que se omitieron el Q4_K_M de archivo único (duplica al de dos shards) y la imatrix.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con soporte de modo agente en arneses de código.
- Procesamiento de imagen y texto (image-text-to-text) mediante el mmproj BF16 de 0,90 GB, habilitando entrada visual.
- Llamada a herramientas y ejecución de agentes: la prueba documentada registra 152 llamadas a herramientas en 218 mensajes dentro de una sola sesión.
- Contexto largo de hasta 262.144 tokens, útil para análisis de repositorios y código fuente extenso.
- Decodificación especulativa MTP opcional para acelerar la generación.
- Adaptación mediante LoRA (`--lora`) con un adaptador de 74 MB incluido en el repositorio.
- Servidor con API compatible con OpenAI en `/v1` e interfaz web en `/`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de seguridad de aplicaciones web: el modelo lee código fuente real, formula hipótesis comprobables sobre vulnerabilidades (cabeceras de proxy, flujos OAuth/PKCE, límites de peticiones) y las verifica ejecutando pruebas. La evaluación publicada demuestra que es adecuado para exploración acotada con supervisión humana.
- Análisis de repositorios grandes con contexto largo: con 262.144 tokens puede cargar módulos completos de un proyecto y rastrear el flujo de una petición desde el framework hasta el binario compilado, como se documenta en la prueba con la implementación de proxies confiables.
- Automatización de tareas de pentesting asistido: combinación de ataque activo (por ejemplo, fuerza bruta contra espacios de PIN de 6 dígitos, 900.000 combinaciones) con auditoría paralela de endpoints y modelos de datos.
- Despliegue en servidores modestos con visión: el cuant IQ2_S de 13,39 GB arranca en una T4 de 16 GB con mmproj incluido y devuelve `/health` 200; útil para pruebas de concepto o entornos con presupuesto de GPU limitado.
- Asistente de código con tool calling: integrable vía API compatible con OpenAI en pipelines que requieran ejecución de herramientas, lectura de ficheros y llamadas a comandos, con MTP para reducir latencia.
- Revisión de documentación de seguridad y extracción de hallazgos: aunque la prueba documentada muestra debilidades (no logró extraer 5 findings de una CLI), el modelo puede emplearse en tareas de resumen y clasificación de resultados con revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta una evaluación cualitativa en pruebas de agente: autonomía sin correcciones de rumbo durante los tramos evaluados, un bucle de 9 repeticiones de la misma comprobación por malinterpretar la salida de `ps`, imposibilidad de resolver una contradicción sobre límites de peticiones y ausencia de informe final al terminar la sesión con unos 46-50% del espacio de búsqueda cubierto.

## Requisitos de hardware

- T4 (16 GB): GSQ-RCO IQ2_S con tronco de 13,39 GB, mmproj 0,90 GB y contexto de 131.072 o más; requiere unos 32 GiB de RAM por la tabla PLE. El IQ3_XXS de 15,54 GB entra justo con contexto 131.072 y poca VRAM libre.
- L4 (24 GB): IQ3_XXS con contexto 262.144, visión y MTP activo; Q4_K_M de 21,37 GB con visión y contexto 131.072.
- L40S (48 GB): Q3_K_M (28,61 GB), IQ4_XS (31,89 GB), Q5_K_M (39,48 GB) y Q6_K (43,76 GB, justo).
- A100 80 GB: Q8_0 de 45,01 GB con tabla PLE en RAM de 14,23 GB.
- Opciones de despliegue: llama.cpp b13267 con CUDA 12.8 (runtime incluido y precompilado), `serve.sh` con API compatible con OpenAI y servidor web, y carga de LoRA con `--lora`.
- Latencia y throughput: no disponibles de forma numérica; la model card menciona que MTP está activo por defecto para reducir tiempos de generación, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThowiLabs/Qwen4-35B-A3B-Cyber-repack | 35.000 M (3.000 M activos) | 262.144 | Sin benchmarks publicados; evaluación cualitativa de agente | Apache 2.0 | Hugging Face, 3.345 descargas, GGUF |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | Mismo modelo base | No disponible | No disponible | No disponible | GGUF, origen de los cuants |
| PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF | Mismo modelo base | 262.144 (por nombre) | No disponible | No disponible | GGUF, origen de la receta Vector |
| ThowiLabs/Qwen4-35B-A3B-Heretic-v3-IQ3XXS-repack | Mismo modelo base, variante Heretic | No disponible | Recomendado por el autor frente a bucles de repetición | No disponible | Hugging Face |

No se dispone de datos de comparación con modelos de otras familias y tamaños equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo entra ocasionalmente en bucles repitiendo texto; recomienda entonces el repack Heretic v3 IQ3XXS como alternativa. La plantilla LoopGuard del arranque está orientada a contener este comportamiento.
- En pruebas de agente se documentan fallos concretos: interpretación errónea de la salida de `ps` con 9 repeticiones de la misma comprobación, hipótesis contradictorias sin cerrar sobre límites de peticiones y abandono de 5 hallazgos de una herramienta CLI sin evidencia de que no fueran críticos.
- Las sesiones pueden terminar sin cierre ni informe final; no es apto para auditoría autónoma sin supervisión de principio a fin.
- Los quants GSQ-RCO requieren aproximadamente 32 GiB de RAM adicional por la tabla PLE fuera del archivo GGUF.
- En T4 16 GB el IQ3_XXS queda muy ajustado en VRAM con contexto 131.072.
- El repositorio ocupa 287,8 GB por incluir todos los quants, LoRA y runtime; conviene descargar solo el cuant objetivo.
- Licencia Apache 2.0 según la model card, pero los modelos base y los repositorios de origen no detallan su licencia en la información disponible; conviene verificarla antes de uso comercial.
- Mensajes de error y advertencia del autor sobre usos de seguridad: los resultados de auditoría deben revisarse manualmente.
- Idiomas soportados y sesgos: no disponibles en la información proporcionada.

## Enlaces

- https://huggingface.co/ThowiLabs/Qwen4-35B-A3B-Cyber-repack
- https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
- https://huggingface.co/ThowiLabs/Qwen4-35B-A3B-Heretic-v3-IQ3XXS-repack (recomendado por el autor frente a bucles de repetición)
