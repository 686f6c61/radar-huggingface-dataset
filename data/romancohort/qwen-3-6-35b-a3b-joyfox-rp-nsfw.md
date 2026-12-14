# RomanCohort/Qwen-3.6-35B-A3B-joyfox-RP-NSFW

## Resumen

RomanCohort/Qwen-3.6-35B-A3B-joyfox-RP-NSFW es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario RomanCohort, pensado para roleplay y contenido erótico/NSFW en chino. No se trata de un modelo completo, sino de un ajuste fino de bajo rango sobre el modelo base JoyFox-Qwen3.6-35B-A3B-RP-Aggressive, que a su vez deriva de la familia Qwen 3.6 en su variante MoE de 35B de parámetros totales y 3B activos (el sufijo A3B indica arquitectura Mixture of Experts con aproximadamente 3B de parámetros activos por token).

El repositorio es extremadamente ligero (0,1 GB), lo que confirma que contiene únicamente los pesos del adaptador y no los del modelo base. El propósito declarado es especializar el comportamiento conversacional del modelo en escenarios de rol adulto, con un sesgo explícito hacia respuestas "aggressive" heredado del modelo base. Es relevante para quienes investigan ajuste fino paramétricamente eficiente aplicado a dominios de nicho, y como ejemplo de la proliferación de derivados comunitarios sobre arquitecturas MoE abiertas.

La información pública disponible es escasa: cero descargas, un único "like" y una model card mínima. Los detalles sobre datos de entrenamiento, hiperparámetros del LoRA, rango, alpha y composición del dataset no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE tipo Qwen 3.6 |
| Parametros totales | 35B en el modelo base; adaptador de tamano no disponible |
| Parametros activos | ~3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | zh (chino) |
| Licencia | see-base-model-licenses (hereda las licencias del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre el modelo JoyFox-Qwen3.6-35B-A3B-RP-Aggressive. El modelo base pertenece a la familia Qwen 3.6 en configuración Mixture of Experts: 35B de parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Al ser un adaptador, la arquitectura efectiva en tiempo de inferencia es la del modelo base con las matrices de bajo rango inyectadas en las capas seleccionadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, las capas objetivo ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. El nombre del modelo base ("RP-Aggressive") sugiere un ajuste previo orientado a roleplay con un tono marcadamente asertivo, pero no hay documentación técnica que lo confirme. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en chino, orientada a diálogos de rol multi-turno.
- Roleplay y narrativa interactiva con personajes, presumiblemente con un estilo agresivo heredado del modelo base.
- Generación de contenido erótico y NSFW en chino, según la declaración del repositorio.
- Herencia de las capacidades del modelo base Qwen 3.6 MoE (razonamiento, código, matemáticas), aunque el ajuste LoRA puede degradarlas parcialmente al especializar el modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: limitadas al chino según la etiqueta de idioma del repositorio.

## Casos de uso

- Investigación en ajuste fino PEFT: el adaptador sirve como caso de estudio de cómo un LoRA de bajo rango modifica el comportamiento estilístico de un MoE grande sin reentrenar los pesos completos.
- Roleplay conversacional en chino: integrado sobre el modelo base, permite mantener sesiones de interpretación de personajes con contexto multi-turno, aprovechando la ventana de contexto del Qwen 3.6 subyacente.
- Generación de narrativa adulta: para plataformas o prototipos de ficción interactiva dirigidos a audiencia adulta en idioma chino, con las salvaguardas y verificación de edad correspondientes.
- Evaluación comparativa de derivados comunitarios: útil para medir cuánto cambia el estilo y la coherencia de un modelo base tras un ajuste LoRA especializado en tono agresivo.
- Experimentación con despliegue de adaptadores: permite probar arquitecturas de serving que cargan múltiples LoRA sobre una misma instancia del modelo base (por ejemplo, vLLM con soporte multi-LoRA), reduciendo costes de memoria.
- Estudio de sesgos y seguridad: como ejemplo de modelo con contenido NSFW y tono agresivo, sirve para analizar riesgos de toxicidad y diseñar filtros o evaluaciones de seguridad en pipelines de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base completo de 35B de parámetros totales.
- VRAM estimada para el modelo base en BF16: aproximadamente 70 GB, lo que exige GPUs de 80 GB (A100, H100) o múltiples GPUs.
- En cuantización de 8 bits: alrededor de 35-40 GB, viable en una A100 de 40 GB o en dos RTX 4090 de 24 GB.
- En cuantización de 4 bits: alrededor de 18-22 GB, lo que permitiría su ejecución en una RTX 4090 o RTX 3090 de 24 GB, siempre que el soporte de cuantización del modelo base esté disponible.
- Dado que es un MoE con ~3B activos, el throughput por token es inferior al de un modelo denso de 35B, lo que mejora la latencia relativa.
- Opciones de despliegue: vLLM (con soporte de LoRA), TGI, llama.cpp u Ollama si existe una conversión GGUF del modelo base; el adaptador PEFT debe fusionarse o cargarse dinámicamente según el framework.
- Latencia y throughput concretos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-3.6-35B-A3B-joyfox-RP-NSFW (este) | 35B totales / ~3B activos + LoRA | no disponible | see-base-model-licenses | Hugging Face, 0 descargas |
| JoyFox-Qwen3.6-35B-A3B-RP-Aggressive | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen 3.6 35B-A3B (base original) | 35B totales / ~3B activos | no disponible | licencia Qwen | Hugging Face |

La comparativa se limita a la cadena de derivación conocida, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y erótico explícito: no apto para menores ni para entornos de producción sin moderación y verificación de edad.
- El modelo base se describe como "aggressive", lo que puede traducirse en respuestas hostiles, soeces o difíciles de controlar en conversaciones abiertas.
- Riesgo elevado de alucinación y de deriva de personaje en sesiones largas, especialmente con un adaptador de bajo rango que no ha sido validado con benchmarks públicos.
- Cero descargas y un único "like": no hay evidencia de uso comunitario ni de validación independiente de calidad.
- Idioma limitado al chino según la etiqueta del repositorio; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia "see-base-model-licenses": las condiciones de uso comercial dependen íntegramente de la licencia del modelo base Qwen 3.6 y de los términos del derivado JoyFox, que no están documentados en la información disponible.
- No se documentan los datos de entrenamiento del LoRA, por lo que no puede evaluarse el riesgo de memorización de datos personales o de sesgos específicos introducidos por el ajuste.
- El adaptador requiere el modelo base exacto para funcionar; cargarlo sobre otra variante puede producir resultados incoherentes.
- Para producción, es imprescindible implementar filtros de contenido, registros de auditoría y políticas de uso aceptable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RomanCohort/Qwen-3.6-35B-A3B-joyfox-RP-NSFW
- Modelo base declarado: JoyFox-Qwen3.6-35B-A3B-RP-Aggressive (sin URL directa en la información proporcionada)
- Documentación de PEFT: https://huggingface.co/docs/peft
- Familia Qwen en Hugging Face: https://huggingface.co/Qwen
