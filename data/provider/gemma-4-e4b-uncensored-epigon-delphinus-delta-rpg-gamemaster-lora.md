# Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA

## Resumen

Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA es un adaptador LoRA (PEFT) publicado por el usuario Provider sobre el modelo base `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, una variante sin censura de Gemma 4 E4B. El adaptador está orientado a rol (roleplay), escritura creativa y dirección de partidas de rol de mesa (TTRPG), con énfasis en reducir rechazos y "slop" (clichés repetitivos y sermones) y en emitir llamadas a herramientas estructuradas para Open Game Master y SillyTavern.

Técnicamente es un LoRA de rango 16 y alpha 32 aplicado sobre 258 capas lineales del modelo de lenguaje; los módulos de visión, audio, embeddings y proyector quedan sin tocar. El adaptador se entrenó con dos rondas de DPO suaves (146 y 166 pares) intercaladas con anclajes de alineación y enmascarado de la etiqueta de respuesta de herramienta, conservando supuestamente el 5/5 de capacidad de tool calling del modelo base.

Su relevancia es acotada: es un ajuste de nicho, con 1 descarga y 0 likes en el momento de la consulta, pensado para despliegues locales de juegos de rol asistidos por IA, no para uso generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma 4 E4B (texto, visión y audio) |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base no reporta cifra en la información) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe una versión GGUF del mismo modelo en la serie |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga en bfloat16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado sobre 258 capas lineales del modelo de lenguaje del base Gemma 4 E4B, dejando intactos los módulos de visión, audio, embeddings y proyector. El modelo base es un transformer multimodal de la familia Gemma 4 en su variante E4B, cargado mediante `AutoModelForImageTextToText` en bfloat16.

El entrenamiento combina dos rondas de DPO suaves para reducir "slop": v1 con 146 pares, 2 épocas, beta 0,12, learning rate 1,5e-5 y margen +7,383; y v1.1 con 166 pares, 1 época, beta 0,14, learning rate 1,6e-5 y margen +7,377. Estas rondas se intercalaron con enmascarado de parada en la etiqueta de respuesta de herramienta y con anclajes de alineación, con el objetivo declarado de preservar el 5/5 de tool calling. Los datos proceden de conjuntos públicos de rol y llamadas a funciones (PIPPA, Stheno/Kalo, trazas de SillyTavern y Open Game Master, Toolmaxx) más conjuntos privados de rol, relato y "permissive superalignment".

## Capacidades

- Generación de texto creativo y narrativo: rol, escritura de relatos y dirección de partidas de rol de mesa (D&D y similares).
- Llamada a herramientas y funciones estructuradas: acciones de combate, tiradas de habilidad y generación de imágenes, con enmascarado para evitar respuestas falsas de herramienta filtradas en la prosa.
- Soporte multimodal heredado del base: visión y audio (los módulos correspondientes no se modifican con el LoRA).
- Conversaciones multi-turno largas manteniendo el personaje, según la model card.
- Reducción de rechazos y de "slop" (clichés repetitivos, sermones) mediante DPO.
- Compatibilidad con Open Game Master y SillyTavern como entornos de integración.
- Modo de razonamiento: la model card recomienda desactivar las etiquetas think (`enable_thinking=False`) durante la inferencia.

## Casos de uso

- Dirección de partidas de rol de mesa asistida: el modelo actúa como Game Master en Open Game Master, emitiendo llamadas a herramientas limpias para tiradas de habilidad y acciones de combate sin mezclar respuestas falsas en la narración.
- Rol interactivo en SillyTavern: gestiona conversaciones multi-turno con personajes persistentes, con parámetros de muestreo recomendados (temp 0,7–0,75, top_p 0,9, min_p 0,05).
- Escritura creativa y narrativa: generación de relatos y diálogos con menos clichés y sin rechazos, gracias a las rondas de DPO anti-slop.
- Generación de imágenes dentro de la partida: el adaptador puede emitir llamadas a herramientas de generación de imágenes integradas en el flujo narrativo.
- Prototipado de agentes conversacionales con personaje: útil para probar pipelines de tool calling en un modelo pequeño desplegable en local.
- Evaluación de técnicas de alineación permisiva: el adaptador y sus datasets asociados sirven como caso de estudio de DPO suave y anclajes de alineación.
- Asistentes de narrativa multimodal: al conservar visión y audio del base, puede describir imágenes o audio dentro de una escena de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento (margen DPO +7,383 y +7,377; 5/5 de tool calling preservado), sin comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,1 GB y se suma al modelo base Gemma 4 E4B en bfloat16, cuyo tamaño exacto no se indica en la información.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no especificado).
- Opciones de despliegue: PEFT con `transformers` (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText` en bfloat16); existe una versión GGUF de la serie para llama.cpp/Ollama, aunque no se detalla en esta ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA (este) | Gemma-4 E4B (llmfan46) | LoRA PEFT | apache-2.0 | Adaptador de rol y Game Master |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster (BF16) | Gemma-4 E4B | Pesos completos | apache-2.0 | Misma serie, sin adaptador |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF | Gemma-4 E4B | GGUF | apache-2.0 | Misma serie, cuantizado para local |
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA | Gemma-4 E2B | LoRA PEFT | apache-2.0 | Variante menor de la misma serie |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste reduce rechazos de forma deliberada, por lo que puede generar contenido sensible o inapropiado; requiere moderación externa en producción.
- Riesgo de alucinación en llamadas a herramientas: aunque se enmascaró la etiqueta de respuesta de herramienta, no hay evaluación pública de fiabilidad en producción.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe más allá del base.
- Longitud de contexto no disponible; no se puede planificar el uso en conversaciones muy largas sin verificar el base.
- Es un adaptador LoRA: requiere cargar el modelo base `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, con sus propios términos y licencia.
- Licencia apache-2.0 declarada, pero los datasets asociados son CC-BY-ND-4.0, lo que puede restringir la redistribución de derivados.
- Adopción mínima (1 descarga, 0 likes): sin validación comunitaria ni benchmarks públicos.
- La model card recomienda desactivar las etiquetas think y fija parámetros de muestreo concretos; usarla fuera de esos ajustes puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
