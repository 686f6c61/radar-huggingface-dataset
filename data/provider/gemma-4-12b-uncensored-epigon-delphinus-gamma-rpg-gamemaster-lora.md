# Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA

## Resumen

Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA es un adaptador LoRA (PEFT) de rango 16 y alfa 32 publicado por el usuario Provider, disenado para convertir el modelo base AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16 en un modelo especializado en rol, escritura creativa y direccion de partidas de rol de mesa (TTRPG). El adaptador se distribuye como safetensors de 0,3 GB, lo que confirma que solo contiene los pesos delta del LoRA y no el modelo completo, y se aplica sobre el modelo base de 12.000 millones de parametros.

La propuesta del autor es reducir rechazos ("uncensored") y reducir el llamado "LLM slop" (clichés repetitivos y tono predicador) manteniendo la coherencia de personaje en aventuras multi-turno largas, ademas de emitir llamadas a herramientas estructuradas para motores como Open Game Master y SillyTavern. El entrenamiento declarado combina SFT con enmascarado de etiquetas de respuesta de herramienta, seguido de DPO en dos fases (v3.1 y v3.3) con un margen final reportado de +6,724.

Es relevante ahora porque muestra una tendencia concreta: adaptadores pequenos y baratos que especializan modelos multimodales de 12B en nichos de juego de rol con tool calling nativo, en lugar de reentrenar el modelo completo. La ficha se limita a los datos publicados en la model card; no hay informacion sobre idiomas soportados, benchmarks ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma-4 12B; rango r=16, alfa=32 |
| Parametros totales | No disponible (adaptador de 0,3 GB; modelo base de 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; la serie publica variantes GGUF del modelo fusionado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16 |
| Libreria | peft |
| Version del adaptador | Epigon-Delphinus-Gamma v3.3 |

## Arquitectura y entrenamiento

El adaptador se monta sobre un modelo base Gemma-4 de 12B en precision BF16, identificado en la model card como "AEON-Abliterated-K4", lo que sugiere una variante del modelo con las capas de rechazo atenuadas. El LoRA tiene rango 16 y alfa 32, un ajuste de bajo rango tipico para especializacion de estilo y formato sin alterar el conocimiento del modelo base. No se detalla en la informacion disponible si el modelo base emplea atencion lineal, ventana deslizante u otra innovacion concreta de Gemma-4.

El proceso de entrenamiento declarado consta de tres fases: SFT quirurgico orientado a rol con enmascarado de las etiquetas de respuesta de herramienta (para que el modelo aprenda a emitir tool calls sin filtrar respuestas falsas de herramienta en la prosa), una fase DPO v3.1 y una fase final de pulido DPO unificado v3.3 con margen reportado de +6,724. Los datos incluyen conjuntos publicos de rol (PIPPA, estilo Stheno/Kalo), trazas de herramientas de SillyTavern y Open Game Master, datos de function calling estilo Toolmaxx, y conjuntos privados de rol, narrativa y un dataset de "permissive superalignment". El autor recomienda desactivar el modo de razonamiento (etiquetas think) durante la inferencia y usar temperature 0,7-0,75, top_p 0,9, min_p 0,05 y repetition penalty 1,0.

## Capacidades

- Generacion de texto narrativo y escritura creativa orientada a ficcion y rol.
- Interpretacion de personajes y direccion de partidas (Game Master) en TTRPG, con coherencia multi-turno.
- Tool calling y function calling nativo, con enfasis en acciones de combate, tiradas de habilidad y generacion de imagenes.
- Integracion con SillyTavern y Open Game Master mediante trazas de herramientas estructuradas.
- Capacidades multimodales y de vision heredadas del modelo base Gemma-4 12B (segun las etiquetas de la model card).
- Reduccion de rechazos y de "LLM slop" (clichés y tono moralizante), segun declara el autor.
- Modo de razonamiento disponible en el modelo base, aunque el autor recomienda desactivarlo para este adaptador.

## Casos de uso

- Direccion de partidas de rol de mesa (TTRPG): el adaptador emite llamadas a herramientas para resolver tiradas, iniciativa y dano, manteniendo la narracion separada de las respuestas de herramienta gracias al enmascarado de etiquetas durante el SFT.
- Asistente de narracion en SillyTavern: encaja en el flujo de chat multi-turno de SillyTavern con ajustes de muestreo recomendados (temp 0,7-0,75, top_p 0,9), reduciendo clichés y respuestas moralizantes en sesiones largas.
- Generacion de imagenes dentro de la partida: el tool calling permite invocar una herramienta de generacion de imagenes para ilustrar escenas o personajes sin romper la prosa.
- Escritura creativa de ficcion: util para borradores de relatos o dialogos donde se quiere un tono sin filtros editoriales y con menos formulas repetitivas.
- Prototipado de agentes con function calling: sirve como banco de pruebas para pipelines de agentes que necesitan emitir llamadas estructuradas limpias en dominios de juego.
- Evaluacion de tecnicas de desalineacion y superalignment: el autor publica datasets de "permissive superalignment", por lo que el adaptador puede usarse en investigacion sobre reduccion de rechazos y comportamiento permisivo.
- Simulacion de personajes para prototipos de videojuego: dialogos de NPC con memoria de contexto largo, siempre que la ventana del modelo base lo permita (no disponible en la informacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es el margen DPO final de +6,724 reportado por el autor para la fase v3.3, que no es comparable con metricas estandar como MMLU o HumanEval.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; el modelo base de 12B en BF16 requiere aproximadamente 24 GB de VRAM solo para pesos, mas margen para KV cache.
- En cuantizacion de 8 bits el modelo base ronda los 12-13 GB de VRAM; en 4 bits, unos 7-8 GB, lo que permite ejecutarlo en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- GPUs de datacenter recomendadas para BF16: A100 40/80 GB, H100 o L40S.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con transformers + peft; para servirlo se puede fusionar con el modelo base y usar vLLM o TGI. La serie publica variantes GGUF del modelo fusionado, lo que habilita llama.cpp y Ollama, aunque no se detalla en la informacion si esas variantes GGUF incluyen este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma (LoRA) | 12B (base) + LoRA r=16 | No disponible | Rol, TTRPG, tool calling | Apache 2.0 | Hugging Face (adaptador) |
| Epigon-Delphinus-Beta (Muse-Glimmer-1.5 30B) | 30B | No disponible | Rol, TTRPG | No disponible | BF16, GGUF y LoRA en Hugging Face |
| Epigon-Delphinus-Delta (Gemma-4 E4B) | 4B (base) | No disponible | Rol, TTRPG | No disponible | BF16, GGUF y LoRA en Hugging Face |
| Epigon-Delphinus-Epsilon (Gemma-4 E2B) | 2B (base) | No disponible | Rol, TTRPG | No disponible | BF16, GGUF y LoRA en Hugging Face |

La comparativa mas directa son las otras estrellas de la misma constelacion Epigon Delphinus publicadas por el mismo autor: Beta sobre un modelo de 30B, y Delta y Epsilon sobre modelos Gemma-4 mas pequenos (E4B y E2B). Gamma es la variante de 12B, un punto intermedio entre calidad y requisitos de hardware. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- El adaptador esta explicitamente orientado a contenido sin censura; puede generar contenido sensible o inapropiado, por lo que requiere moderacion en produccion.
- Riesgo de alucinacion en tool calls: aunque el entrenamiento enmascara respuestas de herramienta, no hay garantia de que el modelo no invente resultados de tiradas o acciones.
- No hay informacion sobre idiomas soportados; el entrenamiento declarado parece centrado en ingles, por lo que el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 del adaptador no cubre necesariamente el modelo base ni los datasets (los datasets de la serie se publican como CC-BY-ND-4.0, que prohibe obras derivadas).
- El adaptador requiere cargar el modelo base AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, cuyas condiciones de uso y licencia no se detallan en la informacion disponible.
- El autor recomienda desactivar el modo de razonamiento; usarlo puede degradar el comportamiento esperado del adaptador.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No hay benchmarks publicados, por lo que las afirmaciones de reduccion de "slop" y rechazos no estan verificadas de forma independiente.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Variante BF16 de la serie: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Variante GGUF de la serie: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
