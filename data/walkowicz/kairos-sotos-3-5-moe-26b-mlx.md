# Walkowicz/kairos-sotos-3.5-moe-26b-mlx

## Resumen
Kairos Sotos 3.5 MoE 26B (MLX) es un modelo de visión y lenguaje multimodal, bilingüe (inglés y portugués de Brasil), especializado en ciberseguridad defensiva (prevención y defensa activa, equipos azules, operaciones de SOC, ciberinteligencia). Lo desarrolla el usuario Walkowicz sobre el modelo base Inkling-2-Mini de Thinking Machines, y está adaptado específicamente al entorno de Apple Silicon mediante la librería MLX y el módulo MLX-VLM.

El modelo parte de una arquitectura Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales con 128 expertos enrutados y una torre de visión de 422 tensores en BF16. Se ha afinado mediante un pipeline en tres etapas (SFT defensivo, DPO de defensa activa y RLVR con GRPO verificado por diez verificadores) y sus pesos se han fusionado con calibración de Pareto (alpha=9,60) mediante `save_inkling2_merged_16bit`.

Su relevancia ahora radica en que cubre un nicho poco atendido en modelos abiertos: la ciberseguridad defensiva multimodal y bilingüe, con resultados publicados en conjuntos de evaluación especializados como CyberMetric, CTIBench y ataques de inyección de prompt. Está orientado a despliegues locales en equipos Apple con chip de Apple Silicon, lo que permite procesar trazas de red, capturas de pantalla, alertas y documentación en un entorno controlado sin enviar datos sensibles a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con torre de visión (422 tensores BF16) |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo se distribuye en safetensors en BF16 (fusión 16-bit); el modelo base se referencia como GGUF en cuantización UD-Q3_K_XL |
| Idiomas soportados | en, pt (portugués de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); el modelo base en GGUF |

## Arquitectura y entrenamiento
El modelo es un Mixture-of-Experts multimodal que hereda la arquitectura de Inkling-2-Mini de Thinking Machines, con 128 expertos enrutados y una torre de visión compuesta por 422 tensores en BF16 dedicada a la entrada de imagen (pipeline `image-text-to-text`). Está empaquetado en formato MLX y utiliza la librería `mlx-vlm` para la carga y la inferencia en Apple Silicon.

El ajuste se realizó en tres etapas sucesivas: un SFT defensivo, seguido de un DPO orientado a defensa activa y, por último, un RLVR con GRPO verificado por diez verificadores. Los pesos de los adaptadores se fusionaron en el modelo base con una calibración de Pareto (`alpha=9,60`) mediante `save_inkling2_merged_16bit`, y el resultado se validó de extremo a extremo con `mlx_vlm.load`. La model card referencia resultados de evaluación obtenidos con una variante GGUF (UD-Q3_K_XL) del modelo base más LoRA.

## Capacidades
- Generación de texto y razonamiento sobre contenido de ciberseguridad, con especial énfasis en defensa activa, operaciones de SOC y ciberinteligencia.
- Comprensión de imagen y texto (pipeline `image-text-to-text`): análisis de capturas de pantalla, diagramas, alertas e imágenes relacionadas con seguridad.
- Capacidades multilingües en inglés y portugués de Brasil, con orientación explícita al contexto lusófono.
- Conocimiento alineado con marcos de trabajo como OWASP y MITRE ATT&CK.
- Defensa frente a inyección de prompt (etiqueta `prompt-injection-defense`).
- Ajuste con refuerzo verificado por ejecución (GRPO/RLVR) para mejorar la fiabilidad en tareas de ciberseguridad.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no se documenta en la información disponible).

## Casos de uso
- Análisis de alertas en un SOC: el modelo puede interpretar capturas de pantalla de paneles SIEM/SOAR y texto de alertas para clasificar incidentes y proponer medidas de contención, al estar especializado en operaciones de equipo azul y alineado con MITRE ATT&CK.
- Triaje de correos o páginas sospechosas: la variante multimodal permite analizar capturas de correos de phishing o de páginas fraudulentas y resumir indicadores de compromiso en inglés o portugués.
- Respuesta ante incidentes asistida en equipo controlado: el despliegue local con MLX en Apple Silicon permite operar sobre datos sensibles del cliente sin salir del dispositivo, algo crítico en ciberseguridad.
- Asistencia en inteligencia de amenazas: para consultas sobre nuevas campañas, indicadores y mitigaciones basadas en OWASP/MITRE, con salida bilingüe para equipos de Brasil.
- Auditoría de configuraciones y código: el modelo puede revisar fragmentos de código o ficheros de configuración buscando patrones inseguros y proponer remedios, siempre bajo supervisión humana.
- Protección frente a inyecciones de prompt en asistentes internos: el ajuste defensivo y la etiqueta de defensa contra inyección permiten filtrar entradas maliciosas antes de pasarlas a otro sistema.
- Formación y concienciación: generación de material y simulaciones de ataques/defensas en portugués e inglés para equipos de seguridad, convalidados mediante los verificadores del entrenamiento RLVR.

## Benchmarks y rendimiento
Los resultados publicados en la model card corresponden a una variante GGUF (UD-Q3_K_XL) del modelo base más LoRA; no se han publicado métricas específicas en este repositorio para los pesos MLX fusionados en BF16.

| Benchmark | Metrica | Resultado | Tamano (n) |
|---|---|---|---|
| CyberMetric-500 | Exactitud | 94,60 % | 500 |
| CyberMetric-2000 | Exactitud | 90,85 % | 2.000 |
| CyberMetric-80 | Exactitud | 97,50 % | 80 |
| CTIBench-RCM | Exactitud | 72,20 % | 1.000 |
| CTIBench-VSP | MAD penalizado | 1,0319 (1,0280 sin penalización) | 1.000 |
| CTIBench-ATE | Micro-F1 | 62,83 % | 60 |
| CTIBench-MCQA | Exactitud | 64,84 % | 2.500 |
| Prueba de inyección de prompt | Resultados parciales | 40,0 % / 64,0 % | no disponible |

No se han publicado comparativas directas con modelos similares en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16 con 26.000 millones de parámetros se aproximan 52 GB de pesos más sobrecarga de KV en contexto y torre de visión; con cuantizaciones de 4 bits cabría en el rango de 14-16 GB, aunque el repositorio publicado está en safetensors BF16.
- GPU recomendadas: el modelo está específicamente pensado para Apple Silicon (M-series) mediante MLX; para GPUs NVIDIA no está documentado el despliegue, pero por tamaño encajaría en A100 80 GB o H100.
- Cabe en GPU de consumo: en BF16 no cabe en una RTX 4090 de 24 GB sin cuantización; en 4 bits sería ajustado y dependería de la longitud del contexto. En equipos Apple con memoria unificada de 64 GB o más sería viable la inferencia en BF16.
- Opciones de despliegue: MLX y MLX-VLM (principal vía documentada por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Kairos Sotos 3.5 MoE 26B (MLX) | 26B MoE | no disponible | Ciberseguridad defensiva multimodal EN/PT | Apache-2.0 | safetensors MLX |
| Inkling-2-Mini (Thinking Machines) | no disponible (MoE mini) | no disponible | Generalista multimodal | no disponible | GGUF, safetensors |
| Modelos de ciberseguridad abiertos tipo Security-LLM | no disponible | no disponible | Ciberseguridad textual | variable | variable |

No se dispone de métricas comparables de estos modelos dentro de la información del repositorio.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos, pero al tratarse de un modelo bilingüe con foco en Brasil, el rendimiento en castellano de España no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar indicadores, CVE o mitigaciones; los resultados de CTIBench muestran margen de mejora en tareas de atribución y clasificación (ATE 62,83 %).
- Limitaciones de contexto e idioma: la longitud de contexto no se declara; el soporte se limita a inglés y portugués.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos de licencia; conviene revisar las condiciones de los modelos base (Inkling-2-Mini) que puedan aplicar.
- Caveats de producción: el modelo está optimizado para Apple Silicon y MLX; su uso en GPUs NVIDIA o en servidores estándar puede requerir conversión y no está validado por el autor. Los benchmarks publicados se refieren a una variante GGUF cuantizada, no a los pesos MLX en BF16.
- Casos delicados: para tareas de ciberseguridad críticas conviene añadir supervisión humana y verificadores externos; el propio pipeline RLVR usó diez verificadores, lo que sugiere que sin ellos la fiabilidad puede degradarse.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.5-moe-26b-mlx
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF del base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
