# SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF

## Resumen
MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF es una cuantización en formato GGUF publicada por SC117 sobre el modelo base openbmb/MiniCPM5-15B-A2.5B. Se trata de un transformer de tipo Mixture of Experts (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2,5 mil millones de parámetros activos, según se deduce del nombre. El paquete combina dos intervenciones: una variante "abliterada" de baja negativa a responder (lower-refusal) y una colección de ocho niveles de cuantización "FIT" generados con calibración imatrix.

Su relevancia práctica está en la relación entre tamaño y pérdida de calidad. El autor reporta que en FIT-Q4_K_M (8,485 GiB) la divergencia KL frente a la referencia BF16 E_rank3_euclid es de 0,016493, un 83,45 % (6,0×) inferior a la de un Q4_K_M estándar. Esa cifra interesa a quien despliega modelos MoE en GPU de consumo o en placas integradas sin renunciar al comportamiento del modelo original.

La ficha se centra en las características de la cuantización y del modelo del que deriva. La información sobre entrenamiento, datos, benchmarks y licencia de uso del modelo base no está detallada en la model card disponible; lo que sí consta es que la licencia declarada del repositorio es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según etiquetas del repositorio |
| Parametros totales | 15.002.556.640 (metadatos del Hub) |
| Parametros activos | No disponible explícitamente; el nombre del modelo indica ~2,5B (A2.5B) |
| Longitud de contexto | No disponible el valor numérico; la model card y las tags indican soporte de contexto largo ("long-context") |
| Tipos de cuantizacion | GGUF; 8 niveles FIT generados con imatrix, incluido FIT-Q4_K_M (8,485 GiB) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (repositorio declarado) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Datos adicionales del repositorio: ID `SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF`, biblioteca `gguf`, tamaño del repositorio 72,4 GB, 46.851 descargas y 22 likes en el momento de la consulta. Modelo base: `openbmb/MiniCPM5-15B-A2.5B`.

## Arquitectura y entrenamiento
La arquitectura es un transformer con MoE según las etiquetas (`moe`, `mixture-of-experts`). Con 15B parámetros totales y ~2,5B activos, cada token activa solo una fracción de los expertos, lo que reduce el coste de inferencia y de memoria en comparación con un modelo denso equivalente en número total de parámetros.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información en la model card disponible. La cuantización FIT se generó con imatrix y se evaluó comparando cada nivel contra una referencia BF16 identificada como E_rank3_euclid. El repositorio incluye una guía técnica (TECHNICAL.md) y sumas de comprobación SHA256 (SHA256SUMS.txt) para verificar los ficheros descargados.

La variante "abliterated" implica una modificación de pesos orientada a reducir los comportamientos de rechazo del modelo base. No se detalla en la información disponible la metodología exacta (capas afectadas, dirección ortogonal o regresión), ni el impacto medido sobre capacidades generales.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento declarado en el pipeline y las etiquetas del repositorio.
- Soporte de tool calling, según las etiquetas del autor.
- Capacidad de manejo de contexto largo, según las etiquetas.
- Cuantización orientada a despliegue on-device y en memoria limitada.
- Menor probabilidad de rechazo de peticiones que la variante base, por la intervención abliterada.
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso
- Inferencia local en equipos de escritorio: llama.cpp puede cargar FIT-Q4_K_M con 8,485 GiB de pesos, lo que permite ejecutar un modelo MoE de 15B en GPUs de consumo de 12-16 GB.
- Asistentes conversacionales on-device: para aplicaciones en chino o inglés que requieren privacidad y no pueden delegar el contenido a una API externa.
- Agentes con tool calling: las etiquetas declaran soporte de llamadas a funciones, útil para automatizar consultas a APIs o flujos de varios pasos en entornos controlados.
- Procesamiento de documentos largos en inglés o chino: el etiquetado de contexto largo permite resumir informes o extraer información de entradas extensas.
- Evaluación de modelos abliterados: sirve como caso de estudio sobre el efecto de la reducción de rechazo en la calidad de las respuestas y en la adherencia a instrucciones.
- Despliegue en entornos sin GPU dedicada con llama.cpp o servidores compatibles con GGUF, gracias al peso reducido del nivel Q4.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Únicamente se reportan métricas de fidelidad de la cuantización frente a la referencia BF16:

| Metrica | FIT-Q4_K_M | STD-Q4_K_M (baseline local) |
|---|---|---|
| Divergencia KL (KLD) | 0,016493 | No disponible el valor; se indica que FIT-Q4_K_M la reduce un 83,45 % (6,0×) |
| Tamaño de pesos | 8,485 GiB | No disponible |

Nota: STD-Q4_K_M y STD-Q8_0 se usaron solo como líneas base de evaluación local y no se distribuyen en este repositorio.

## Requisitos de hardware
- VRAM estimada: FIT-Q4_K_M ocupa 8,485 GiB de pesos; con KV cache y buffers de llama.cpp se recomienda reservar al menos 10-12 GB para contexto moderado.
- Otros niveles FIT disponibles en el repositorio (ocho en total) permiten bajar o subir el tamaño según la GPU; los tamaños de los niveles restantes no están detallados en la información disponible.
- GPUs recomendadas: RTX 4090 (24 GB) y RTX 4080/3090 permiten FIT-Q4_K_M con contexto amplio; GPUs de 16 GB como RTX 4080 Super o RTX 4060 Ti 16 GB son suficientes para Q4 con contexto reducido.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más para el nivel Q4_K_M; los niveles superiores pueden requerir 24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), LM Studio y cualquier servidor compatible con GGUF. vLLM y TGI no se mencionan como soportados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF (este) | 15,0B | ~2,5B | Contexto largo, valor no disponible | Apache-2.0 | GGUF (8 niveles FIT) |
| openbmb/MiniCPM5-15B-A2.5B | 15,0B (según nombre) | ~2,5B | No disponible | No disponible en esta ficha | No disponible |
| Otras cuantizaciones GGUF del modelo base | No disponible | No disponible | No disponible | Seguiría la del base | GGUF |

No se dispone de información suficiente para comparar el rendimiento del modelo con alternativas de la misma categoría. En la documentación solo consta la comparación de fidelidad de cuantización entre FIT-Q4_K_M y STD-Q4_K_M.

## Limitaciones y advertencias
- La intervención abliterada modifica los pesos para reducir rechazos, lo que puede afectar a la adherencia a instrucciones, a la seguridad de las salidas y a la coherencia en dominios sensibles. No hay evaluación pública del efecto sobre capacidades en este repositorio.
- El modelo solo declara soporte de inglés y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- La longitud máxima de contexto no está cuantificada en la ficha; no debe asumirse un valor concreto sin consultar los archivos de configuración del GGUF o el README técnico.
- Riesgo de alucinación no evaluado en la información disponible; núcleo de los LLM sin datos de benchmarks.
- La licencia Apache-2.0 del repositorio corresponde a la cuantización; la licencia del modelo base no consta en la información proporcionada, por lo que conviene revisarla antes de un uso comercial.
- El tamaño del repositorio (72,4 GB) implica descargas muy pesadas si se quieren todos los niveles; recomienda seleccionar solo el nivel FIT deseado.
- Los datos sobre el proceso FIT provienen del propio autor, sin verificación independiente publicada en la información disponible.
- Uso en producción: no hay benchmark de tareas ni mediciones de latencia o throughput que respalden afirmaciones de rendimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF
- Versión en chino de la model card: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
- Guía técnica: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/blob/main/TECHNICAL.md
- Sumas de comprobación SHA256: https://huggingface.co/SC117/MiniCPM5-15B-A2.5B-abliterated-FIT-GGUF/blob/main/SHA256SUMS.txt
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Sitio del autor: https://sc117.org
