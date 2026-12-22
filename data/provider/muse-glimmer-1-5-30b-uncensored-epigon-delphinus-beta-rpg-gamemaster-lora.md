# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA es un adaptador LoRA PEFT publicado por el usuario Provider sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo de 30.000 millones de parametros. El adaptador esta especializado en roleplay sin censura, escritura creativa y direccion de partidas de rol de mesa (TTRPG), con enfasis en reducir rechazos y en eliminar el llamado "slop" de LLM (clichés repetitivos, sermones moralizantes y respuestas genericas).

La pieza diferencial es su entrenamiento mediante DPO con normalizacion de longitud O(N) ("De-Slop DPO"), con beta=0.10, nll_w=0.20, anchor_w=0.60, learning rate 8e-6, 188 pares auditados contra fugas y un margen final de +4.895. El adaptador anade soporte nativo de tool calling y function calling orientado a dos entornos concretos: Open Game Master (motor de partidas de rol asistidas por IA) y SillyTavern (frontend de chat para roleplay).

Es relevante porque muestra un caso de ajuste fino muy especifico de dominio sobre un modelo de 30B, con hiperparametros y composicion de datos documentados, y porque forma parte de una familia ("Epigon Delphinus Constellation") con variantes en BF16, GGUF y LoRA para distintos modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; arquitectura del modelo base no disponible |
| Parametros totales | Modelo base de 30B; numero de parametros entrenables del adaptador no disponible |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existen variantes GGUF del modelo fusionado en la familia |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 0.4 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA independiente que debe aplicarse sobre OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. La arquitectura subyacente del modelo base no se detalla en la informacion disponible; el adaptador se distribuye en formato PEFT con pesos safetensors y un tamano de repositorio de 0.4 GB, coherente con un modulo LoRA sobre un modelo de 30B.

El entrenamiento se realizo con DPO con normalizacion de longitud O(N), etiquetado como "De-Slop DPO", con los hiperparametros beta=0.10, nll_w=0.20, anchor_w=0.60 y learning rate 8e-6, sobre 188 pares auditados contra fugas de datos, alcanzando un margen final de +4.895. Los datos de entrenamiento combinan datasets publicos de roleplay y tool calling (PIPPA, datasets estilo Stheno/Kalo, trazas de herramientas de SillyTavern y Open Game Master, y function calling estilo Toolmaxx) con datasets privados de roleplay, narrativa y un conjunto privado de etica y "permissive superalignment". La configuracion de inferencia recomendada es reasoning_effort en "low", temperatura 0.72-0.75, top_p 0.9, min_p 0.05, repetition penalty 1.0 y max_tokens de al menos 768.

## Capacidades

- Generacion de texto narrativo y creativo: roleplay, storywriting y direccion de partidas de rol.
- Tool calling y function calling nativos, orientados a acciones de combate, tiradas de habilidad y generacion de imagenes.
- Emision de llamadas a herramientas estructuradas sin filtrar respuestas falsas de herramientas dentro de la prosa.
- Mantenimiento de personaje a lo largo de aventuras multi-turno largas.
- Reduccion de rechazos y de respuestas moralizantes ("uncensored").
- Reduccion de clichés y repeticiones mediante el ajuste De-Slop DPO.
- Integracion con SillyTavern y Open Game Master.
- Soporte de etiquetas think con reasoning_effort configurable (valor recomendado: "low").
- Capacidades multilingues: no disponibles.

## Casos de uso

- Direccion de partidas de rol de mesa (TTRPG/D&D) asistida por IA: el adaptador emite llamadas a herramientas para tiradas de habilidad, acciones de combate y resolucion de turnos, lo que permite integrarlo en Open Game Master para arbitrar partidas con reglas estructuradas.
- Roleplay multi-turno en SillyTavern: el ajuste De-Slop DPO reduce clichés y sermones, y el entrenamiento sobre datasets de roleplay rico mantiene la coherencia de personaje en conversaciones largas.
- Escritura creativa y narrativa interactiva: generacion de escenas, dialogos y continuaciones narrativas con menos rechazos en tematicas adultas o controvertidas.
- Generacion de imagenes dentro de la narrativa: las llamadas a herramientas pueden disparar generacion de imagenes sin que el modelo invente respuestas falsas de la herramienta en el texto.
- Prototipado de agentes de juego con function calling: util como banco de pruebas para pipelines de agentes que requieren llamadas estructuradas a herramientas en un dominio acotado.
- Investigacion sobre mitigacion de "slop" y rechazos: los hiperparametros y el metodo DPO documentados permiten reproducir y comparar tecnicas de reduccion de respuestas genericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base de 30B en BF16 requiere del orden de 60 GB de VRAM; en cuantizacion de 4 bits, del orden de 18-20 GB, aunque estos valores no estan confirmados por la model card.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar A100/H100 de 80 GB para BF16 y GPUs consumer de 24 GB para cuantizaciones de 4 bits, sin confirmacion en la informacion.
- Cabe en consumer GPU: no disponible de forma explicita; existe una variante GGUF del modelo fusionado en la familia Epigon Delphinus.
- Opciones de despliegue: el adaptador es PEFT/LoRA y debe cargarse sobre el modelo base; no se documentan backends concretos (vLLM, llama.cpp, Ollama, TGI). Para la variante GGUF, llama.cpp y Ollama serian opciones habituales, no confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA | Base 30B + LoRA | No disponible | Sin benchmarks publicados | Apache 2.0 | LoRA PEFT en HF |
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster (misma familia) | 95B totales, 7B activos (MoE) | No disponible | Sin benchmarks publicados | No disponible | GGUF y LoRA en HF |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster (misma familia) | 12B | No disponible | Sin benchmarks publicados | No disponible | BF16, GGUF y LoRA en HF |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster (misma familia) | 4B | No disponible | Sin benchmarks publicados | No disponible | BF16, GGUF y LoRA en HF |

No se dispone de datos de benchmarks ni de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta ajustado para reducir rechazos ("uncensored"), lo que implica que puede generar contenido sensible o inapropiado; requiere moderacion y politicas de uso en produccion.
- Riesgo de alucinacion en llamadas a herramientas: aunque el entrenamiento busca evitar respuestas falsas de herramientas en la prosa, no hay benchmarks que lo verifiquen.
- No hay datos de benchmarks, contexto, idiomas ni latencia, lo que impide evaluar su rendimiento frente a alternativas.
- El adaptador depende del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored; su comportamiento no es autonomo.
- La licencia declarada es Apache 2.0, pero las condiciones del modelo base y de los datasets (los datasets de la familia se publican como CC-BY-ND-4.0) deben verificarse antes de uso comercial.
- El ajuste se realizo sobre 188 pares de DPO, un volumen pequeno; puede haber sobreajuste al dominio de roleplay y TTRPG.
- No se documentan sesgos conocidos ni limitaciones idiomaticas.

## Enlaces

- Hugging Face (LoRA): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Version BF16: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Version GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Epigon Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
