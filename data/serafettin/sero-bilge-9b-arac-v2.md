# Serafettin/Sero-Bilge-9B-Arac-V2

## Resumen

Sero-Bilge-9B-Arac-V2 es un modelo de lenguaje de 9.031.693.312 parámetros orientado a la llamada de herramientas (tool calling) en turco, publicado por el usuario Serafettin en Hugging Face. Deriva del modelo Sero-Bilge-9B-Sohbet, que a su vez se basa en Bilge-9B de TÜBİTAK BİLGEM; el autor lo presenta como un trabajo independiente y experimental, sin vinculación ni aprobación oficial del organismo.

El modelo resuelve un problema concreto: dada una petición en turco, propone el nombre de una herramienta y sus parámetros. La ejecución corre a cargo de la aplicación que lo integra, no del modelo. La versión publicada se distribuye únicamente como pesos cuantizados en formato GGUF (Q4_K_M, Q5_K_M y Q8_0) generados con imatrix, pensados para servirse con llama.cpp o cualquier runtime compatible con GGUF.

Su relevancia ahora es acotada: es un modelo muy reciente (creado el 31 de diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha, con licencia comunitaria propia (bilge-community-1.0) y soporte exclusivo del turco. Resulta útil para quien necesite un endpoint de tool calling en turco de forma local, pero no hay datos públicos de benchmarks ni de arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Bilge-9B; detalles internos no publicados en la información disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,53 GB), Q5_K_M (6,44 GB), Q8_0 (9,60 GB), generadas con imatrix |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible. Los metadatos indican que el modelo deriva de Serafettin/Sero-Bilge-9B-Sohbet, que a su vez procede de Bilge-9B de TÜBİTAK BİLGEM (9.031.693.312 parámetros totales). No hay datos sobre tipo de transformer, mecanismos de atención, ni-longitud de contexto.

El proceso de ajuste descrito por el autor consiste en aplicar un entrenamiento LoRA adicional sobre los pesos de Sero-Bilge-9B-Sohbet utilizando ejemplos de llamada a herramientas en turco, razonamiento y conversación. Posteriormente se fusionó el adaptador, se añadió una plantilla de herramientas y se convirtieron los pesos a tres formatos GGUF. Los conjuntos de datos mencionados son Turkish Tool Calling y Turkish General Reasoning-28k (ambos de ituperceptron), Turkish Chat SFT v4 (de serhatkagans) y ejemplos de identidad. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. En una prueba interna posterior al entrenamiento, el nombre de la herramienta coincidió en 35 de 40 ejemplos; el autor advierte explícitamente que este resultado no mide la exactitud de los parámetros ni el éxito del GGUF.

## Capacidades

- Generación de texto conversacional en turco.
- Llamada a herramientas (tool calling) en turco: propone nombre de herramienta y parámetros a partir de una petición del usuario.
- Razonamiento y conversación en turco, según el conjunto de datos de ajuste empleado.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue tras una API compatible con OpenAI.
- Integración con el campo `tools` de `/v1/chat/completions` cuando se sirve con llama-server.
- Razonamiento de varios pasos: no disponible de forma documentada.
- Capacidades multimodales (visión, audio): no disponible.
- Capacidades multilingües: limitadas al turco según los metadatos; no se documenta soporte de otros idiomas.

## Casos de uso

- Asistentes de voz o chat en turco con ejecución de herramientas: el modelo devuelve nombre y parámetros de la herramienta y la aplicación decide si los ejecuta, lo que permite construir asistentes de automatización doméstica o de productividad en turco.
- Atención al cliente en turco: se puede integrar un endpoint compatible con OpenAI detrás de un backend que ofrezca herramientas como consultar pedidos o abrir incidencias; el modelo sugiere la herramienta y la aplicación valida y ejecuta.
- Automatización de tareas de escritorio: dado que el autor recomienda pedir confirmación del usuario para acciones destructivas como borrar archivos, encaja en aplicaciones que proponen acciones (renombrar ficheros, crear recordatorios) y piden aprobación antes de ejecutarlas.
- Enrutado de intenciones en pipelines internos: usar el modelo para clasificar una petición turca en una de un conjunto limitado de herramientas y extraer parámetros, como paso previo a una lógica determinista.
- Prototipado de agentes locales en turco: al existir versiones GGUF de 5,53 GB, se puede servir con llama-server en una máquina local sin GPU de gama alta y probar flujos de tool calling antes de pasar a producción.
- Chat conversacional en turco con razonamiento ligero: el ajuste incluye ejemplos de conversación y razonamiento, por lo que puede usarse como asistente de texto general en turco, siempre que la aplicación no dependa de tool calling estricto.
- Integración en aplicaciones que ya usan la API de OpenAI: al ser compatible con endpoints y con el campo `tools`, se puede sustituir la URL base por la del servidor local de llama.cpp sin cambiar el código de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es una prueba interna del autor en la que, tras el entrenamiento, se acertó el nombre de la herramienta en 35 de 40 ejemplos; el propio autor aclara que esta cifra no valida la exactitud de los parámetros, el rendimiento de las versiones GGUF ni la finalización de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según el tamaño de los ficheros GGUF): Q4_K_M ~5,5 GB de pesos, Q5_K_M ~6,4 GB, Q8_0 ~9,6 GB, más la memoria de contexto y del runtime.
- GPU recomendadas: no disponible en la información del modelo; por tamaño, versiones Q4_K_M y Q5_K_M caben en GPU de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090), y Q8_0 requiere 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). En datacenter, A100 o H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, al menos en las tres cuantizaciones mencionadas, siempre que la VRAM exceda el tamaño de los pesos más el contexto.
- Opciones de despliegue: llama.cpp con `llama-server -m <fichero>.gguf --jinja --host 127.0.0.1 --port 8080` (el autor menciona "Bilge destekli llama.cpp", es decir, una versión de llama.cpp con soporte para Bilge); Ollama y otros runtimes GGUF son compatibles en principio, aunque no se documentan en la información disponible. vLLM y TGI no son compatibles con GGUF en su configuración habitual y no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Sero-Bilge-9B-Arac-V2 | 9.031.693.312 | No disponible | bilge-community-1.0 | Turco | GGUF en Hugging Face (Q4_K_M, Q5_K_M, Q8_0) |
| Sero-Bilge-9B-Sohbet (modelo base) | No disponible | No disponible | No disponible en la información | Turco | Hugging Face |
| Bilge-9B (TÜBİTAK BİLGEM) | 9B según la información | No disponible | No disponible en la información | Turco | No disponible en la información |

No se han identificado en la información disponible otros modelos comparables en tool calling en turco.

## Limitaciones y advertencias

- Es un trabajo experimental e independiente: el autor niega cualquier relación de colaboración o aprobación por parte de TÜBİTAK BİLGEM, y no es una versión oficial de Bilge-9B.
- Los tres ficheros GGUF son derivados modificados de pesos preexistentes; hay que revisar la licencia y el aviso (NOTICE) para conocer las obligaciones que se heredan.
- Licencia comunitaria propia (bilge-community-1.0): antes de usarlo comercialmente hay que leer el texto de la licencia; no es una licencia permisiva estándar.
- El modelo solo propone el nombre de la herramienta y sus parámetros: no ejecuta la acción. La aplicación que lo integra debe validar nombres y parámetros antes de ejecutar y debe pedir confirmación del usuario para operaciones destructivas, como recomienda el autor.
- Riesgo de alucinación: la prueba interna de 35/40 solo mide coincidencia del nombre de la herramienta, no la corrección de los parámetros ni la idoneidad de la llamada.
- Sin datos publicados de benchmarks, contexto máximo, ni de calidad multilingüe; no hay evidencia de que funcione correctamente fuera del turco según los metadatos.
- El proyecto tiene cero descargas y cero likes en el momento de redactar esta ficha: no hay comunidad ni informes independientes de uso en producción.
- El despliegue sugerido depende de una versión de llama.cpp con soporte para Bilge; si el runtime no lo reconoce, la comparación de rendimiento con la versión esperada puede variar.
- Se deben respetar las reglas de marca recogidas en TRADEMARK.md antes de usar el nombre del modelo en productos o publicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Serafettin/Sero-Bilge-9B-Arac-V2
- Modelo base: https://huggingface.co/Serafettin/Sero-Bilge-9B-Sohbet
- Licencia: https://huggingface.co/Serafettin/Sero-Bilge-9B-Arac-V2/blob/main/LICENSE
- Aviso (NOTICE): https://huggingface.co/Serafettin/Sero-Bilge-9B-Arac-V2/blob/main/NOTICE
- Reglas de marca: https://huggingface.co/Serafettin/Sero-Bilge-9B-Arac-V2/blob/main/TRADEMARK.md
- Peso Q4_K_M: https://huggingface.co/Serafettin/Sero-Bilge-9B-Arac-V2/resolve/main/Sero-Bilge-9B-Arac-Q4_K_M.gguf
- Peso Q5_K_M: https://huggingface.co/Serafettin/Sero-Bilge-9B-Arac-V2/resolve/main/Sero-Bilge-9B-Arac-Q5_K_M.gguf
- Peso Q8_0: https://huggingface.co/Serafettin/Sero-Bilge-9B-Arac-V2/resolve/main/Sero-Bilge-9B-Arac-Q8_0.gguf
- Bilge (licencia y proyecto): https://bilge.gov.tr/license
- Dataset Turkish Tool Calling: https://huggingface.co/datasets/ituperceptron/turkish-tool-calling
- Dataset Turkish General Reasoning: https://huggingface.co/datasets/ituperceptron/turkish-general-reasoning-28k
- Dataset Turkish Chat SFT v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
