# Xylolabs/Ling-3.2-flash-Uncensored-GGUF

## Resumen

`Xylolabs/Ling-3.2-flash-Uncensored-GGUF` es una versión cuantizada en formato GGUF del modelo `inclusionAI/Ling-3.2-flash`, modificada mediante técnicas de abliteration para eliminar las capas de rechazo y restricciones de contenido. El modelo original pertenece a la familia Ling de inclusionAI y emplea una arquitectura Mixture of Experts (MoE) con un total de 563.946.483.520 parámetros en el check de pesos del Hub. Esta variante está empaquetada específicamente para su uso con llama.cpp y publica múltiples valores de cuantización con ficheros imatrix.

El modelo está pensado para desarrolladores e investigadores que necesitan un modelo conversacional de gran tamaño con contexto amplio, sin filtros de contenido, ejecutable en infraestructura local o en entornos con llama.cpp. La abliteration lo hace relevante para casos donde los modelos estándar rechazan peticiones legítimas de contenido sensible (ficción adulta, seguridad ofensiva autorizada, análisis legal o médico sin filtros excesivos), aunque también aumenta el riesgo de respuestas no deseadas en producción. El repo está protegido por acceso restringido (gated) y publicado bajo licencia MIT con fecha de actualización de 2027-01-01.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, con abliteration |
| Parámetros totales | 563.946.483.520 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Múltiples cuantizaciones GGUF (imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | inclusionAI/Ling-3.2-flash |
| Tamaño del repositorio | 2618.7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de la familia Ling-3.2-flash de inclusionAI. Los pesos se distribuyen en expertos dispersos, lo que permite un total de 563 mil millones de parámetros con un coste de cómputo de inferencia inferior al de un modelo denso equivalente. La variante publicada por Xylolabs aplica un proceso de abliteration (proyección ortogonal), que identifica y anula las direcciones ocultas responsables del comportamiento de rechazo, reduciendo el sesgo de censura sin reentrenar los pesos.

El proceso de cuantización empaqueta el modelo en varios ficheros GGUF compatibles con llama.cpp, con matrices de calibración imatrix generadas a partir del modelo base. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original recibió RLHF, DPO u otro tipo de alineación. La modificación de abliteración se realizó sobre los pesos ya entrenados y no añade datos nuevos.

## Capacidades

- Generación de texto conversacional con formato de chat multi-turno.
- Razonamiento y resolución de problemas sobre dominios generales.
- Generación y análisis de código.
- Respuestas sin laser de rechazo ante contenido sensible, gracias a la abliteration.
- Compatible con los endpoints de llama.cpp y servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Soporte de contexto largo (valor exacto no disponible).
- Capacidades multilingües no documentadas en la ficha; los idiomas no se han publicado.

## Casos de uso

- Escritura creativa sin filtros: generación de narrativa (ficción adulta, horror, temática política) donde los modelos alineados suelen rechazar o rodean las peticiones.
- Investigación en seguridad de IA: análisis de respuestas generadas sin recorte para estudiar mecanismos de alineación y comportamiento under adversarial prompts.
- Asistente legal o médico interno: discusión de escenarios clínicos o legales sensibles sin rechazo previo, con revisión humana obligatoria.
- Generación y revisión de código ofensivo autorizado (pentesting, análisis de malware) en el contexto de equipos de seguridad con permisos explícitos.
- Análisis de contenidos de usuarios en plataformas (moderación asistida por IA), donde el modelo debe poder discutir y categorizar contenido sensible sin bloquear su propia evaluación.
- Prototipado rápido de chatbots en local: ejecución en llama.cpp con cuantización Q4/Q5 para entornos sin GPU grande, aunque el tamaño del repo obliga a seleccionar un único fichero de cuantización.
- Simulación de diálogos de crisis o role-play en investigación sociológica, sin el sesgo de evasión que introducen los guardarraíles estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 563.946.483.520 parámetros. Un fichero GGUF Q4_0 de un modelo de este tamaño rondaría los 280-300 GB de VRAM; Q8 rondaría los 560-570 GB. El valor exacto por cuantización no está publicado y debe leerse en la tabla de ficheros del repo.
- GPUs recomendadas: la inferencia en memoria completa requiere nodos multi-GPU (varias H100 80 GB o A100 80 GB). No cabe en una única GPU consumer ni en RTX 4090.
- Opciones de offload en consumer GPU: es posible cargar parcialmente en VRAM con capas en RAM (llama.cpp permite `-ngl`), pero con 563B parámetros la velocidad sería muy reducida salvo que el sistema tenga >300 GB de RAM (por ejemplo, servidores con 256-512 GB de RAM para el fichero Q4).
- Despliegue: llama.cpp, servidores compatible con OpenAI (`llama-server`), Ollama (requiere importación de fichero externo por el tamaño del GGUF), vLLM (si se dispone de suficiente memoria) y TGI no disponible para GGUF nativo.
- Latencia y throughput estimados: no disponibles. Dependen de la cuantización, el número de capas descargadas a GPU y el ancho de banda de memoria.
- Tamaño del repo: 2618.7 GB, lo que implica seleccionar ficheros específicos del árbol de cuantizaciones; no se recomienda descargar el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-Uncensored-GGUF | 563.946.483.520 (metadatos Hub) | no disponible | MIT | Gated | Abliterated, GGUF, llama.cpp |
| inclusionAI/Ling-3.2-flash | 563.946.483.520 (según base) | no disponible | no disponible | no disponible | Modelo base; probablemente alineado y en safetensors según el tag base_model:quantized |
| Modelos MoE densos de rango similar (DeepSeek-V3/R1, Qwen2.5-Max, Mixtral) | tamaños entre ~47B y 671B | entre 32K y 128K (según modelo) | variable (MIT, Apache, Llama, DeepSeek license) | publícos en HF | Contexto y rendimiento ya publicados; alternativas no abliterated |

La comparativa con modelos comparables no está documentada en la información disponible; el modelo de referencia más cercano es `inclusionAI/Ling-3.2-flash` como base directa. No se dispone de métricas comparativas de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de lenguaje de tipo MoE de gran tamaño, no se han publicado tasas de error ni benchmarks.
- Sesgos conocidos: la compresión de rechazo (abliteration) reduce los filtros y también puede cambiar la distribución de respuestas hacia contenido menos seguro, sin garantía de calidad uniforme.
- Idiomas soportados no documentados: no se garantiza cobertura multilingüe sin evaluación.
- Licencia MIT aplicada por el empaquetador; no está claro si la licencia de los pesos base (inclusionAI) permite la redistribución modificada; es una advertencia importante antes de usar en producción.
- Acceso restringido (gated): se requiere aceptar condiciones en Hugging Face para descargarlo; no se permite uso anónimo ni redistribución sin término aceptado.
- La abliteration no elimina necesariamente todos los mecanismos de seguridad: puede producir respuestas inconsistentes entre temas y entre prompts, con riesgo en producción.
- El repo pesa 2618.7 GB; hay que seleccionar manualmente la cuantización, lo que complica la descarga en entornos con ancho de banda o almacenamiento limitado.
- No se ha documentado el número de parámetros activos, lo que impide estimar con precisión el coste de inferencia por token.
- No hay valores de contexto ni de idiomas, por lo que se desaconseja usarlo en producción multilingüe sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash (enlace referenciado por el tag `base_model`)
- No se han encontrado papers, blogs o repos adicionales en la información proporcionada.
