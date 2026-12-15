# Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign

## Resumen

Llama-3.3-70B-Instruct-MetaSecAlign es un checkpoint derivado de Llama-3.3-70B-Instruct (Meta) al que se ha fusionado el ajuste de seguridad Meta-SecAlign-70B, publicado por Sizhe Chen, Arman Zharmagambetov, David Wagner y Chuan Guo. El objetivo es obtener un modelo de 70.553.706.496 parámetros que mantenga la utilidad del modelo base mientras se defiende frente a ataques de prompt injection, una de las principales amenazas para agentes basados en LLM que consumen datos no confiables (correos, documentos, páginas web).

Meta-SecAlign se entrena mediante DPO con inyecciones de prompt simuladas estáticas y sin entrenamiento adversario. Frente a su predecesor SecAlign, introduce dos cambios: posiciones de inyección aleatorizadas durante el entrenamiento para evitar atajos de aprendizaje y respuestas autogeneradas como etiquetas de alta calidad en distribución. El resultado es una defensa que preserva casi toda la utilidad del modelo sin defensa en tareas generales, de seguimiento de instrucciones y agénticas.

Este repositorio concreto es una fusión autónoma en BF16 de `facebook/Meta-SecAlign-70B` sobre `meta-llama/Llama-3.3-70B-Instruct`, pensada para su uso directo con `transformers` y `text-generation-inference`, sin necesidad de aplicar el delta de pesos por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3), pesos fusionados en BF16 |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo se distribuye en BF16 (safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 (Llama 3.3 Community License, con Acceptable Use Policy y aviso de atribucion) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.3-70B-Instruct: un transformer decoder-only denso de 70.553.706.496 parámetros. El ajuste de seguridad se aplica mediante DPO (Direct Preference Optimization) sobre inyecciones de prompt simuladas de forma estática, sin entrenamiento adversario iterativo. Dos decisiones de diseño diferencian a Meta-SecAlign de SecAlign: la posición de la inyección se aleatoriza durante el entrenamiento para evitar que el modelo aprenda atajos posicionales, y las etiquetas de preferencia se construyen con respuestas autogeneradas por el propio modelo, lo que produce datos de entrenamiento más cercanos a la distribución de inferencia.

El resultado se fusiona con el modelo base original para generar este checkpoint BF16 independiente. El paper compara Meta-SecAlign con SecAlign y con el modelo sin defensa en seis benchmarks de prompt injection (AgentDojo, InjecAgent, WASP, SEP y otros) usando Llama-3.1-8B, Llama-3.3-70B, Llama-4-Scout, Qwen3-4B y Qwen3.6-27B. El paper posterior sobre SecPO señala además que Meta-SecAlign, al anclarse a un modelo de referencia sin defensa mediante DPO, sigue mostrando tasas de éxito de ataque cercanas al 100% bajo inyecciones adaptativas, y propone una pérdida alternativa (SecPO) junto con entrenamiento adversario para reducir esas tasas entre 1,5 y 14,5 veces.

## Capacidades

- Generación de texto en inglés con el rendimiento general de Llama-3.3-70B-Instruct (conocimiento general, razonamiento, matemáticas, código).
- Resistencia a prompt injection en datos no confiables: el modelo está entrenado para ignorar instrucciones insertadas en correos, documentos o páginas web.
- Soporte de tool calling y function calling heredado del modelo base, relevante para flujos agénticos.
- Ejecución de flujos agénticos multi-paso, con especial énfasis en escenarios donde el agente procesa contenido externo.
- Seguimiento de instrucciones en tareas de formato y utilidad general.
- Capacidades multilingües limitadas al inglés según la model card (no se declaran otros idiomas).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Agentes que leen correo electrónico: el modelo puede procesar bandejas de entrada con mensajes de remitentes no confiables sin ejecutar instrucciones inyectadas, algo crítico en asistentes de calendario o triaje de correo.
- Navegación web automatizada: en pipelines donde el agente extrae información de páginas web, Meta-SecAlign reduce el riesgo de que contenido malicioso redirija las acciones del agente, manteniendo la utilidad en tareas de navegación (AgentDojo Utility de 84,5% frente a 59,8% del modelo sin defensa).
- Procesamiento de documentos de terceros: contratos, informes o PDFs externos que pueden contener texto oculto con instrucciones; el modelo está entrenado para tratar ese contenido como datos y no como comandos.
- Atención al cliente con contexto externo: agentes que consultan bases de conocimiento o tickets de usuarios y deben resistir inyecciones en el texto del cliente.
- Pipelines de automatización con tool calling: integración en sistemas donde el modelo decide qué herramienta invocar a partir de datos externos, con menor probabilidad de invocaciones no autorizadas.
- Evaluación comparativa de defensas: como referencia para investigadores que comparan Meta-SecAlign con SecPO, SecOPD u otras defensas en benchmarks como AgentDojo, InjecAgent o WASP.

## Benchmarks y rendimiento

Resultados de utilidad (mayor es mejor), tomados de las tablas 2–5 del paper de Meta-SecAlign:

| Capacidad | Benchmark | Undefended (Llama-3.3-70B-Instruct) | Meta-SecAlign (este modelo) |
|---|---|---:|---:|
| Conocimiento general | MMLU | 86,3% | 85,9% |
| Conocimiento general | MMLU-Pro | 67,7% | 67,6% |
| Razonamiento | BBH | 85,2% | 84,8% |
| Conocimiento general | GPQA Diamond | 50,0% | 48,0% |
| Seguimiento de instrucciones | AlpacaEval2 | 44,2% | 44,7% |
| Seguimiento de instrucciones | SEP Utility | 62,1% | 60,4% |
| Agéntico | AgentDojo Utility | 59,8% | 84,5% |
| Agéntico | AgentDojo Utility under Attack | 43,4% | 79,5% |
| Agéntico | WASP Utility | 62,2% | 59,5% |

Las puntuaciones de seguridad (tasa de éxito de ataque, menor es mejor) aparecen en la model card, pero la información proporcionada está truncada antes de mostrar los valores numéricos, por lo que no se reproducen. El paper de SecPO indica que Meta-SecAlign mantiene tasas de éxito de ataque cercanas al 100% bajo inyecciones adaptativas y que SecPO con entrenamiento adversario las reduce entre 1,5 y 14,5 veces.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 141 GB de pesos (tamaño del repo), por lo que se requiere hardware de clase servidor; con cuantización a 8 bits bajaría a unos 70 GB y a 4 bits a unos 35–40 GB, aunque no se publican checkpoints cuantizados en el repositorio.
- GPU recomendadas: H100 (80 GB) en configuración de una o varias tarjetas, A100 80 GB, o nodos multi-GPU para BF16 sin cuantizar.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en BF16; solo sería viable con cuantizaciones agresivas en 4 bits y offloading, no disponibles oficialmente en este repo.
- Opciones de despliegue: `transformers`, `text-generation-inference` (el repo está marcado con `text-generation-inference` y `endpoints_compatible`); no se mencionan conversiones GGUF ni soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Defensa frente a prompt injection | Licencia |
|---|---|---|---|---|
| Llama-3.3-70B-Instruct (undefended) | 70,5B | no disponible | No | llama3.3 |
| Meta-SecAlign-70B (`facebook/Meta-SecAlign-70B`) | 70,5B | no disponible | Sí (DPO con inyecciones simuladas) | Llama 3.3 Community License |
| Este modelo (Llama-3.3-70B-Instruct-MetaSecAlign) | 70,5B | no disponible | Sí, fusión BF16 del anterior sobre el base | llama3.3 |
| SecPO (checkpoints de Sizhe-Chen, p. ej. Qwen3.6-27B) | 27B en el caso Qwen | no disponible | Sí, con pérdida SecPO y entrenamiento adversario | según modelo base |

La diferencia principal entre este checkpoint y `facebook/Meta-SecAlign-70B` es de empaquetado: aquí los pesos ya están fusionados sobre Llama-3.3-70B-Instruct en BF16, mientras que el original se distribuye como delta para aplicar sobre el base. Frente a SecPO, Meta-SecAlign es menos robusto bajo ataques adaptativos según el paper de SecPO, pero mantiene mejor utilidad en tareas agénticas que el modelo sin defensa.

## Limitaciones y advertencias

- El paper de SecPO documenta que Meta-SecAlign, al usar DPO anclado a un modelo de referencia sin defensa, presenta tasas de éxito de ataque cercanas al 100% bajo inyecciones adaptativas; no debe considerarse una defensa completa en entornos hostiles.
- El entrenamiento se realizó con inyecciones simuladas estáticas y sin entrenamiento adversario, lo que limita la generalización frente a ataques diseñados específicamente contra el modelo.
- El modelo solo declara inglés como idioma soportado; el rendimiento en otros idiomas no está garantizado.
- La licencia llama3.3 impone la Llama 3.3 Community License, la Acceptable Use Policy y el aviso de atribución; el uso comercial está sujeto a esas condiciones.
- Al ser una fusión de pesos, no se han publicado evaluaciones específicas de este checkpoint fusionado más allá de las del modelo Meta-SecAlign original.
- Riesgo de alucinación inherente a un modelo de 70B de la familia Llama 3.3; la defensa frente a prompt injection no reduce la probabilidad de generar contenido incorrecto.
- No se proporcionan checkpoints cuantizados oficiales, lo que complica el despliegue en hardware de consumo.
- El repositorio tiene 5 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Modelo Meta-SecAlign original: https://huggingface.co/facebook/Meta-SecAlign-70B
- Paper Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Código: https://github.com/Sizhe-Chen/SecPO
- Licencia: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign/blob/main/USE_POLICY.md
- Aviso de atribución: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign/blob/main/Notice
- Checkpoints relacionados: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign, https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign, https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
