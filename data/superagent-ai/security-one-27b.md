# superagent-ai/security-one-27b

## Resumen

Security-one-27b es un modelo de clasificación y enrutamiento de seguridad desarrollado por superagent-ai, construido como un fine-tune del modelo autojev-27b de denis-pplx. Su propósito no es la generación de texto libre, sino actuar como un "modelo de decisión" (decision-model) que clasifica entradas de texto e imagen-texto para detectar prompt injection, amenazas de seguridad en código y riesgos de infraestructura. Se presenta como un componente de tipo "system-one", es decir, un router o clasificador que decide cómo debe tratarse una petición antes de que llegue a un modelo generativo principal.

El modelo cuenta con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones), lo que lo sitúa en la categoría de modelos de gran tamaño, y se distribuye en formato safetensors con un repositorio de 54,7 GB. Emplea la arquitectura qwen3_5 (según los tags de Hugging Face) y está etiquetado con el pipeline text-classification, aunque también incluye la modalidad image-text-to-text, lo que sugiere capacidad de procesar entradas multimodales.

Su relevancia actual radica en la creciente necesidad de capas de seguridad dedicadas en despliegues de agentes y asistentes basados en LLM: en lugar de confiar en el propio modelo generativo para detectar ataques, security-one-27b se posiciona como un clasificador especializado que puede integrarse en pipelines de enrutamiento y filtrado. La licencia Apache 2.0 facilita su uso comercial, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según tags); modalidad image-text-to-text |
| Parámetros totales | 27.356.728.560 (~27,4 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | denis-pplx/autojev-27b |
| Tamaño del repositorio | 54,7 GB |
| Acceso | restringido (gated) |
| Librería | transformers; compatible con SGLang (tag sglang) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5, según los tags del repositorio, y se distribuye como un fine-tune del modelo denis-pplx/autojev-27b. Los tags indican que se trata de un modelo de clasificación y decisión ("classification", "decision-model", "jev", "system-one"), orientado específicamente a tareas de seguridad: detección de prompt injection, seguridad de código y seguridad de infraestructura. La presencia del tag "image-text-to-text" sugiere que el modelo base incorpora componentes multimodales, aunque la información disponible no detalla la composición exacta de la torre de visión ni cómo se combina con el codificador de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tune, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El modelo está etiquetado como compatible con SGLang, lo que indica que puede servirse mediante ese motor de inferencia. La información pública disponible sobre el proceso de entrenamiento es, por tanto, escasa y se limita a los metadatos del repositorio.

## Capacidades

- Clasificación de seguridad: detección de prompt injection en entradas de texto, orientada a filtrar peticiones maliciosas antes de que alcancen un modelo generativo.
- Enrutamiento de decisiones: actúa como "decision-model" o "system-one", es decir, un clasificador que decide la categoría o el tratamiento de una entrada.
- Seguridad de código: etiquetado específico para análisis de riesgos en código ("code-security").
- Seguridad de infraestructura: etiquetado para evaluación de riesgos en configuraciones e infraestructura ("infrastructure-security").
- Procesamiento multimodal: el tag image-text-to-text indica capacidad de recibir entradas de imagen y texto, aunque no se detalla el alcance exacto.
- Clasificación de texto: pipeline declarado text-classification, con salida de etiquetas o categorías.
- Compatibilidad con SGLang: puede desplegarse mediante el motor de inferencia SGLang.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repositorio.
- Tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Filtrado de prompt injection en asistentes: el modelo se coloca como primera capa antes de un LLM generativo y clasifica cada entrada del usuario para detectar intentos de inyección de instrucciones, bloqueando o marcando las peticiones sospechosas antes de que lleguen al modelo principal.
- Enrutamiento de peticiones en pipelines de agentes: dado su carácter de decision-model, puede decidir a qué subsistema o herramienta debe dirigirse una petición según su perfil de riesgo, integrándose en un router de agentes multi-paso.
- Revisión de seguridad de código en CI/CD: con el tag code-security, puede clasificar fragmentos de código o diffs en busca de patrones peligrosos, actuando como un paso de verificación automatizada en pipelines de integración continua.
- Auditoría de configuraciones de infraestructura: el tag infrastructure-security sugiere su uso para clasificar configuraciones, manifiestos o políticas y detectar riesgos antes de aplicarlos en producción.
- Moderación de contenido en plataformas: como clasificador de texto, puede emplearse para etiquetar entradas según categorías de riesgo, complementando sistemas de moderación existentes.
- Capa de seguridad en despliegues multimodales: gracias a su modalidad image-text-to-text, puede clasificar entradas combinadas de imagen y texto, por ejemplo en interfaces donde el usuario adjunta capturas o imágenes junto a instrucciones.
- Investigación en seguridad de LLM: sirve como modelo de referencia para estudiar técnicas de detección de ataques y evaluar la robustez de clasificadores especializados frente a modelos generativos generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,4 mil millones de parámetros en safetensors (probablemente BF16), el peso completo ocupa aproximadamente 54,7 GB, por lo que se necesita al menos una GPU con 80 GB de VRAM para cargarlo sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia en precisión completa; configuraciones multi-GPU para mayor throughput.
- Cuantización: no se documentan tipos de cuantización soportados, pero al ser un modelo basado en transformers y safetensors, sería compatible con técnicas habituales como GPTQ, AWQ o GGUF si se generan conversiones, aunque no están publicadas en el repositorio.
- GPU de consumo: no cabe en GPU de consumo típicas (RTX 4090 con 24 GB) sin cuantización agresiva; con cuantización a 4 bits podría aproximarse a los 14-16 GB, pero no hay versiones cuantizadas publicadas.
- Opciones de despliegue: transformers (librería declarada) y SGLang (tag sglang). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| security-one-27b | ~27,4 B | no disponible | Clasificación y enrutamiento de seguridad | Apache 2.0 | Restringido (gated) |
| denis-pplx/autojev-27b (modelo base) | no disponible | no disponible | Clasificación / decisión | no disponible | no disponible |
| Clasificadores de prompt injection típicos (p. ej. modelos BERT pequeños) | <1 B | 512 tokens aprox. | Detección de prompt injection | variable | público |

La comparativa con alternativas específicas de clasificación de seguridad no está disponible en la información proporcionada. Frente a clasificadores pequeños basados en BERT, security-one-27b ofrece un tamaño mucho mayor que podría captar patrones más complejos, a costa de un coste de inferencia significativamente superior.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se dispone de documentación sobre sesgos conocidos; al ser un fine-tune de un modelo base no documentado en detalle, los sesgos de este podrían heredarse.
- Alucinación: como clasificador, el riesgo se manifiesta en falsos positivos y falsos negativos, no en alucinación generativa; no hay datos publicados sobre tasas de error.
- Contexto: se desconoce la longitud máxima de contexto, lo que limita la planificación de despliegues con entradas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que puede añadir fricción en despliegues automatizados.
- Producción: la falta de benchmarks publicados y de documentación sobre cuantización dificulta la estimación de costes y latencia; se recomienda validar con datos propios antes de integrarlo en pipelines críticos.
- Modelo base: al depender de denis-pplx/autojev-27b, cuya documentación no está disponible en la información proporcionada, las garantías sobre el proceso de entrenamiento son limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/superagent-ai/security-one-27b
- Modelo base: https://huggingface.co/denis-pplx/autojev-27b
