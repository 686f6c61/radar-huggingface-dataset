# SicariusSicariiStuff/LLAMA-3_8B_Unaligned

## Resumen
LLAMA-3_8B_Unaligned es un fine-tuning de Llama 3 8B realizado por el usuario SicariusSicariiStuff, orientado a reducir rechazos y sesgo ideológico en las respuestas del modelo. Forma parte de una familia más amplia de modelos denominados "unaligned" o "uncensored" publicados por el mismo autor, que incluye variantes de 70B y modelos de visión como X-Ray_Alpha.

El proyecto busca dos objetivos declarados: disminuir el sesgo político (medido con el Political Compass de 12 ejes) y eliminar los rechazos innecesarios ante preguntas legítimas, manteniendo al mismo tiempo la capacidad de razonamiento del modelo base. El autor indica que este modelo es la última iteración de la rama Llama 8B de su proyecto, y remite a Assistant_Pepe_70B como resultado final de la línea de trabajo.

La ficha se basa en la model card pública del repositorio, que está escrita principalmente como una entrada de blog retrospectiva donde se discute el estado del ecosistema de modelos "uncensored" y el historial del proyecto, en lugar de documentar las especificaciones técnicas del modelo 8B concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3 8B (transformer decoder-only); detalles de modificaciones no disponibles |
| Parametros totales | 8B (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (inferido por el ecosistema Llama 3; no especificado en la model card) |

## Arquitectura y entrenamiento
El modelo parte de Llama 3 8B de Meta y se ha modificado mediante un proceso de fine-tuning orientado a unalignment. La model card no documenta el dataset de entrenamiento, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO o abliteration en esta versión concreta.

El autor describe en la model card ciertos enfoques utilizados en el proyecto: Negative_LLAMA_70B se entrenó sin abliteration (técnica de ablación de direcciones de activación) porque en aquella época degradaba el rendimiento, y se menciona PEW's Heretic como herramienta complementaria para alcanzar niveles de rechazo cercanos a cero. Sin embargo, la model card no especifica qué técnicas concretas se aplicaron a esta variante de 8B.

## Capacidades
- Generación de texto en inglés con menor tasa de rechazos que el modelo instruct original.
- Razonamiento y respuesta a preguntas sobre temas que el modelo instruct base normalmente se negaría a abordar.
- Reducción de sesgo político según la definición del autor (Political Compass de 12 ejes).
- Capacidad multilingüe limitada al inglés según los metadatos.
- No se documentan capacidades de tool calling, agentes, visión, código o matemáticas específicas en la model card.

## Casos de uso
- Investigación sobre alineación y censura en modelos: este modelo permite estudiar de forma empírica cómo varía la tasa de rechazos entre un Llama 3 instruct estándar y su contraparte "unaligned", útil para trabajos académicos sobre seguridad de modelos.
- Generación creativa sin restricciones temáticas: escritura de ficción con contenido sensible (violencia, temas políticos o sociales controvertidos) donde el modelo base suele insertar avisos o negarse a continuar.
- Análisis político y debate: dado su objetivo declarado de neutralidad ideológica (centrismo en el Political Compass), puede usarse en tareas de análisis de argumentaciones políticas evitando el sesgo habitual de los modelos instruct.
- Red teaming y evaluación de seguridad: útil como referencia para equipos que construyen filtros o evaluadores de contenido, ya que genera respuestas que otros modelos censuran.
- Educación y divulgación sobre嘲讽 sesgos: permite mostrar al público cómo los modelos instruct están condicionados ideológicamente, como material de demostración.
- Experimentos de merging: modelos de esta familia han servido históricamente como base para cientos de merges en la comunidad open source; la versión BETA del mismo autor es un ejemplo documentado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona el NatInt (un benchmark de intensidad de neutralidad política, según el contexto) con resultados de familia para otros modelos (Negative_LLAMA_70B: 29.06 NatInt vs Llama 3.1 70B instruct 30.87 y Llama 3.3 70B 31.37, y una tasa de disposición a responder de 7.8/10), pero no se proporcionan resultados del modelo 8B concreto.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: ~16 GB. En cuantización de 8 bits: ~8-9 GB. En 4 bits: ~5-6 GB.
- GPU recomendadas para FP16: A100 40/80 GB, H100, RTX 3090/4090 (esta última cabe en FP16 con margen ajustado).
- GPU consumer compatibles: RTX 3060 12 GB (cuantización 4/8 bits), RTX 3080/4070/4080/4090 (8 bits o FP16), Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, transformers con accelerate.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLAMA-3_8B_Unaligned | 8B | No disponible | Apache-2.0 | Hugging Face |
| LLAMA-3_8B_Unaligned_BETA | 8B | No disponible | Apache-2.0 | Hugging Face (mismo autor) |
| Negative_LLAMA_70B | 70B | No disponible | no disponible | Hugging Face (mismo autor) |
| Llama 3 8B Instruct (base) | 8B | 8K tokens | Llama 3 license | Meta |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El modelo está orientado a temas sensibles y puede generar contenido que otros modelos rechazarían; se debe evaluar en producción con filtros adicionales.
- La model card no documenta qué proceso de entrenamiento se aplicó específicamente a la versión 8B, lo que dificulta reproducir o auditar el modelo.
- El idioma soportado es únicamente inglés según los metadatos.
- La longitud de contexto no está documentada; se asume la del Llama 3 base (8K tokens) pero no se confirma.
- El autor indica que el proyecto "está terminado" y que la versión BETA es la única referencia; la madurez de la versión final 8B no está documentada.
- Uso comercial: licencia Apache-2.0, sin restricciones de uso comercial aparentes, pero se debe verificar la licencia subyacente de Llama 3 de Meta.
- Riesgo de alucinación: no cuantificado en la información disponible.
- El repositorio tiene 0 descargas registradas, lo que puede indicar falta de validación por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/LLAMA-3_8B_Unaligned
- Versión BETA: https://huggingface.co/SicariusSicariiStuff/LLAMA-3_8B_Unaligned_BETA
- Negative_LLAMA_70B: https://huggingface.co/SicariusSicariiStuff/Negative_LLAMA_70B
- Assistant_Pepe_70B: https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_70B
- X-Ray_Alpha (modelo de visión): https://huggingface.co/SicariusSicariiStuff/X-Ray_Alpha
- UGI Leaderboard: https://huggingface.co/spaces/DontPlanToEnd/UGI-Leaderboard
- PEW's Heretic: https://github.com/p-e-w/heretic
