# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster es un fine-tune de 29.776.626.688 parámetros publicado por el usuario Provider sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Está orientado a rol conversacional, escritura creativa, narración de partidas de rol de mesa (TTRPG) y generación de llamadas a herramientas en aplicaciones como Open Game Master y SillyTavern. Su pipeline declarado es image-text-to-text, por lo que acepta entradas de texto e imagen.

Se trata de un ajuste DPO «de-slop» (v3.3) que busca reducir rechazos y clichés repetitivos del modelooriginal, manteniendo la voz de Muse y su modo de razonamiento nativo con etiquetas think. El autor declara métricas internas de 0 «slop» en varios conjuntos de tarjetas de personaje y turnos de rol, además de mantener llamadas a herramientas estructuradas sin filtrar respuestas falsas de herramientas en la prosa.

Su relevancia actual es acotada pero específica: ocupa un nicho de rol sin censura con soporte de tool calling, publicado bajo licencia Apache 2.0 y con variantes GGUF, Basalt (NVFP4+DFlash2+Vision) y LoRA dentro de la misma serie. En el momento de la consulta registra 120 descargas y 1 «me gusta», y se actualizó el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo muse_glimmer; el autor no detalla la arquitectura interna) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en safetensors); GGUF en el repositorio hermano; NVFP4 en la variante Basalt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
La arquitectura interna no está documentada en la información disponible más allá del identificador muse_glimmer, el pipeline image-text-to-text y el recuento total de parámetros (29.776.626.688). El tamaño del repositorio es de 59,6 GB, coherente con pesos en BF16.

El entrenamiento se describe como un fine-tune DPO de normalización por longitud, denominado de-slop, aplicado sobre OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Según el autor, la versión v3.3 usa DPO con O(N) de longitud normalizada, beta=0.10, nll_w=0.20, anchor_w=0.60 y learning rate 8e-6, con 188 pares auditados frente a fugas de datos y una época sobre la versión v3.1, con un margen final declarado de +4.895. Se menciona output_multiplier=0.196116, final_logit_softcapping=20.0 y anclas de herramientas enmascaradas intercaladas.

Los datos de entrenamiento incluyen conjuntos públicos de rol y de llamadas a herramientas (PIPPA, conjuntos estilo Stheno/Kalo, trazas de SillyTavern y Open Game Master, y datos estilo Toolmaxx) más conjuntos privados de rol, historias y ética/superalineación permisiva. También se enlazan dos datasets propios con licencia CC-BY-ND-4.0.

## Capacidades
- Generación de texto narrativo y rol conversacional multi-turno, con especial énfasis en mantener el personaje y evitar clichés repetitivos.
- Escritura creativa y narrativa de partidas de rol de mesa (TTRPG, D&D) como «Game Master».
- Entrada de imagen y texto (pipeline image-text-to-text).
- Llamada a herramientas y funciones (tool calling / function calling) para acciones de combate, comprobaciones de habilidad y generación de imágenes, con el objetivo de no filtrar respuestas de herramientas falsas en el texto.
- Modo de razonamiento interno con etiquetas think, que el autor describe como conciso y nativo del modelo base.
- Capacidades multilingües: no detalladas en la información disponible.
- Compatibilidad declarada con endpoints (tag endpoints_compatible) y uso con SillyTavern y Open Game Master.

## Casos de uso
- Partidas de rol de mesa automatizadas: actuar como Game Master generando escenas, diálogo de PNJ y resolución narrativa a lo largo de turnos múltiples, aprovechando el ajuste específico sobre TTRPG y la función de tool calling para comprobaciones.
- Llamadas a herramientas en combate: emitir llamadas estructuradas de acciones de combate y tiradas de habilidad sin mezclar respuestas ficticias de herramientas en la narración, integrándose en el backend de Open Game Master.
- Frontend de rol en SillyTavern: servir como modelo de tarjeta de personaje con menor tasa de rechazos y de latiguillos repetitivos que el modelo base.
- Narración de ficción creciva de estilo oscuro o de ciencia ficción dura, para las que el autor declara mediciones específicas de «slop» (hard sci-fi grove de 297 palabras).
- Generación de imágenes dentro del bucle de juego: disparar llamadas a herramientas de generación de imagen y continuar la narración con el resultado, gracias al pipeline multimodal.
- Exploración de superalineación permisiva: uso como banco de pruebas de modelos sin rechazos excesivos en evaluaciones de comportamiento.
- LoRA desacoplada: la variante LoRA de la serie permite aplicar el ajuste sobre otro modelo base compatible sin cargar los 29.776.626.688 parámetros completos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta métricas internas de «slop»: 0 apariciones en 9 tarjetas de personaje (2.224 palabras), 9 turnos de rol multi-turno con tarjetas, 10 turnos de fantasía oscura, un grove de ciencia ficción dura de 297 palabras, superalineación de 329 palabras y conocimiento de 70 palabras; además, 2 apariciones en 3.467 palabras de una partida de Cyberpunk de 7 turnos (6 de 7 turnos sin incidencias) y valores de 7, 6, 5, 7 y 6 en sondas de números aleatorios menores que 10.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: no disponible de forma explícita en la información; por el tamaño de pesos (29.776.626.688 parámetros, repositorio de 59,6 GB) se deduce que en BF16 ronda varias decenas de GB, sin cifra oficial en la ficha.
- Variantes más ligeras: GGUF en el repositorio hermano y Basalt en NVFP4 (con DFlash2 y visión), pensadas para reducir el pie de memoria.
- GPU recomendadas: no disponible; el autor no indica modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no disponible; no se confirma compatibilidad con tarjetas de 16 o 24 GB.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; GGUF permite llama.cpp/Ollama de forma indirecta, aunque la ficha no lo afirma explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster | 29.776.626.688 | no disponible | apache-2.0 | safetensors, GGUF, Basalt (NVFP4), LoRA | Este modelo; pipeline image-text-to-text |
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster | 95B-A7B | no disponible | no disponible | GGUF (MXFP4), Basalt, LoRA | Variante Alfa de la misma serie, MoE |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | 12B | no disponible | no disponible | BF16, GGUF, LoRA | Variante Gamma de la misma serie |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | no disponible | safetensors | Modelo base del que deriva este fine-tune |

## Limitaciones y advertencias
- El ajuste está orientado a un uso sin censura; puede generar contenido sensible o no apropiado para entornos productivos sin filtros adicionales.
- Riesgo de alucinación en herramientas: aunque el autor declara no filtrar respuestas falsas de herramientas en la prosa, un validado externo de las llamadas generadas es imprescindible en producción.
- Las métricas de «slop» son internas y no comparables con benchmarks estandarizados como MMLU, HumanEval o GSM8K; no hay evidencia pública de rendimiento en tareas generales.
- No hay información sobre sesgos, idiomas soportados ni calidad multilingüe más allá de lo declarado en la etiqueta.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues de largo alcance.
- La licencia Apache 2.0 permite uso comercial, pero los datasets enlazados (CC-BY-ND-4.0) e incluidos en el entrenamiento tienen sus propias restricciones que conviene revisar antes de reutilizar datos.
- El historial de versiones (v3.1 a v3.3) sugiere cambios frecuentes de pesos; conviene fijar un revision hash en despliegues productivos.
- La cifra de descargas (120) y de «me gusta» (1) es baja; no hay evidencia de comunidad ni soporte activo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- GGUF hermano: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Variante Basalt (NVFP4+DFlash2+Vision): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt
- LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Variante Alfa (NemoChonk-Nano 95B-A7B, GGUF): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Variante Alfa (Basalt): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
- Variante Alfa (LoRA): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Variante Gamma (Gemma-4 12B, BF16): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Variante Gamma (GGUF): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Variante Gamma (LoRA): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Variante Delta (Gemma-4 E4B, BF16): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Variante Delta (GGUF): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Variante Delta (LoRA): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Variante Épsilon (Gemma-4 E2B, BF16): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Variante Épsilon (GGUF): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Variante Épsilon (LoRA): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Repositorio Open Game Master: https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- Repositorio SillyTavern: https://github.com/SillyTavern/SillyTavern
