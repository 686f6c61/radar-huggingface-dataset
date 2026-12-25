# Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA

## Resumen

El modelo `Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA` es un adaptador PEFT LoRA publicado por el usuario Provider sobre el modelo base `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`. Está orientado a rol (roleplay), escritura creativa y dirección de partidas de rol de mesa (TTRPG) como Game Master, con soporte nativo de tool calling y function calling para integraciones como Open Game Master y SillyTavern. El adaptador tiene rango `r=16` y `α=32`, y ocupa 0,3 GB en el repositorio.

El objetivo declarado es mantener la coherencia de personaje a lo largo de aventuras multiturno largas, reducir los clichés repetitivos ("LLM slop") y las respuestas predicadoras, y emitir llamadas a herramientas estructuradas limpias (acciones de combate, pruebas de habilidad, generación de imágenes) sin filtrar respuestas falsas de herramientas al texto en prosa. Es relevante porque la serie Epigon Delphinus Constellation cubre varios modelos base con adaptadores LoRA, GGUF y cuantizaciones específicas, permitiendo reutilizar el mismo entrenamiento de estilo y herramientas sobre distintos tamaños.

El modelo se entrenó con SFT en dos fases (RP quirúrgico con máscara de `|tool_response` y trazas de herramientas), seguido de DPO en versiones v3.1 y v3.3, con un margen final reportado de +6,724. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer multimodal (base Gemma-4-12B) |
| Parametros totales | No disponible (adaptador LoRA; el base es de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; existe versión GGUF del modelo completo) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`r=16`, `α=32`) que se aplica sobre el modelo base `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`. No se detalla en la información disponible la arquitectura interna del base más allá de su carácter multimodal (etiquetas `multimodal`, `vision`). El adaptador se distribuye en formato PEFT y debe cargarse junto con el base; no es un modelo autocontenido.

El entrenamiento siguió un esquema en fases: SFT con máscara de `|tool_response` en datos de rol y trazas de herramientas, seguido de una fase DPO (v3.1) y un pulido unificado DPO (v3.3) con margen final de +6,724. Los datasets públicos citados incluyen PIPPA, datos de rol estilo Stheno/Kalo, trazas de herramientas de SillyTavern y Open Game Master, y datos de function calling estilo Toolmaxx, además de datasets privados de rol, historias y "permissive superalignment". No se reporta el número de tokens de entrenamiento ni la composición exacta.

La recomendación de inferencia del autor es desactivar el modo de razonamiento (`--reasoning off` o `enable_thinking=False`, etiquetas think) y usar `temp=0.7–0.75`, `top_p=0.9`, `min_p=0.05` y `rep_pen=1.0`.

## Capacidades

- Generación de texto en modo rol y escritura creativa, con orientación a mantener personaje y estilo a lo largo de conversaciones multiturno.
- Reducción de rechazos ("uncensored") y de respuestas predicadoras, según el autor.
- Tool calling y function calling nativos, con emisión de llamadas estructuradas para acciones de combate, pruebas de habilidad y generación de imágenes.
- Enmascarado de respuestas de herramientas (`|tool_response`) para evitar que respuestas falsas se filtren en la prosa.
- Soporte multimodal y de visión heredado del modelo base (etiquetado como `multimodal`, `vision`).
- Integración específica con SillyTavern y Open Game Master (TTRPG/DnD como Game Master).
- Capacidad declarada de reducir "LLM slop": clichés repetitivos y prosa genérica.

## Casos de uso

- Dirección de partidas de rol de mesa (TTRPG/DnD) en Open Game Master: el modelo actúa como Game Master emitiendo llamadas a herramientas para resolución de combate, pruebas de habilidad y generación de imágenes, manteniendo coherencia narrativa entre turnos.
- Rol conversacional en SillyTavern: gestión de conversaciones multiturno con personajes persistentes y menor tendencia a salir del personaje o a respuestas negativas.
- Escritura creativa asistida: generación de escenas narrativas y ficción con control de estilo, reduciendo clichés y prosa formulaica.
- Generación de contenido para entornos de ficción interactiva: el adaptador emite llamadas estructuradas que pueden conectar con motores de juego o de imágenes.
- Agentes de función calling en entornos de juego: el modelo puede encadenar acciones multi-paso (acción, resolución, actualización de estado) siempre que el system prompt defina las herramientas.
- Prototipado de sistemas de juego con personaje persistente: útil para probar mecánicas de agente narrativo sobre el modelo base de 12B sin reentrenar.
- Evaluación de técnicas de desbloqueo y reducción de rechazos en modelos abiertos: sirve como referencia para investigar técnicas de DPO y superalignment permisivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico reportado es el margen final de DPO de +6,724 en la versión v3.3, que no corresponde a un benchmark estándar.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; los requisitos reales dependen del modelo base de 12B sobre el que se aplica.
- VRAM estimada para el modelo base de 12B: no disponible en la información proporcionada. Como referencia general de un transformer de 12B, en BF16 requiere aproximadamente 24 GB de VRAM; en cuantización de 4 bits ronda los 7-8 GB, pero estos valores no están confirmados en la model card.
- GPU recomendadas: no indicadas por el autor.
- Cabe en GPU de consumo: no disponible; depende del base y de la cuantización empleada.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con bibliotecas compatibles con PEFT (transformers + peft). No se indican opciones de servidor (vLLM, TGI, llama.cpp, Ollama) para el adaptador; existe una versión GGUF del modelo completo en otro repositorio de la serie.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-12B-Epigon-Delphinus-Gamma-RPG-GameMaster (LoRA, este) | AEON-7 Gemma-4-12B it Abliterated | Adaptador sobre 12B | No disponible | DPO margin +6,724 (v3.3) | Apache 2.0 | LoRA; BF16 y GGUF en la misma serie |
| Gemma-4-12B-Epigon-Delphinus-Gamma-RPG-GameMaster (BF16) | Misma familia | 12B completo | No disponible | No disponible | Apache 2.0 | BF16 |
| Gemma-4-12B-Epigon-Delphinus-Gamma-RPG-GameMaster (GGUF) | Misma familia | 12B cuantizado | No disponible | No disponible | Apache 2.0 | GGUF |
| Epigon-Delphinus-Delta (Gemma-4 E4B) | Gemma-4 E4B | Menor (E4B) | No disponible | No disponible | Apache 2.0 | BF16, GGUF, LoRA |
| Epigon-Delphinus-Epsilon (Gemma-4 E2B) | Gemma-4 E2B | Menor (E2B) | No disponible | No disponible | Apache 2.0 | BF16, GGUF, LoRA |

Las alternativas más directas son las versiones BF16 y GGUF del mismo modelo Gamma, y los modelos Delta y Epsilon de la misma serie con base Gemma-4 de menor tamaño. No hay datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: no funciona de forma aislada y requiere cargar el base `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`.
- La etiqueta "uncensored" implica una reducción deliberada de rechazos; el contenido generado puede ser inapropiado para ciertos entornos y requiere filtrado y supervisión en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni benchmarks; el uso en tareas factuales no está avalado.
- Los datasets de entrenamiento incluyen fuentes públicas y privadas no auditadas; pueden introducir sesgos de estilo o de contenido.
- Longitud de contexto e idiomas soportados no están documentados; aunque el base sea multilingüe, el adaptador está entrenado presumiblemente en inglés (datasets PIPPA, Stheno, SillyTavern, etc.).
- Restricción de licencia: el adaptador declara Apache 2.0, pero el modelo base es de terceros; el uso comercial debe verificar la licencia del base y de los datasets citados (los datasets públicos se listan como CC-BY-ND-4.0).
- La recomendación de desactivar el modo de razonamiento implica que el modelo no está pensado para tareas de razonamiento complejo ni para benchmarks matemáticos o de código.
- El número de descargas (73) y "likes" (1) indica un ecosistema muy pequeño; el soporte y la validación comunitaria son limitados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Versión BF16 del Gamma: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Versión GGUF del Gamma: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Open Game Master: https://opengamemaster.com
- GitHub Open Game Master: https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- GitHub SillyTavern: https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
