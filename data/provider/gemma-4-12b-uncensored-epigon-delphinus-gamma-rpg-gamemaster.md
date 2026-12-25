# Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster

## Resumen

Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster es un ajuste fino (fine-tune) de tipo roleplay y "Game Master" de mesa sobre `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`, un derivado del modelo Gemma 4 de 12.000 millones de parametros con torres de vision y audio. Lo publica el usuario "Provider" dentro de la serie Epigon Delphinus Constellation, que abarca cinco variantes (Alpha, Beta, Gamma, Delta y Epsilon) con bases de distintos tamanos. El modelo esta orientado a escritura creativa, simulacion de partidas de rol de mesa (TTRPG) y llamadas a herramientas estructuradas para clientes como Open Game Master y SillyTavern.

Su propuesta diferencial es la reduccion de "slop" (clichés repetitivos y prosa generica) y de rechazos en contextos de ficcion, manteniendo el personaje a lo largo de aventuras multi-turno y emitiendo llamadas a herramientas limpias (acciones de combate, tiradas de habilidad, generacion de imagenes) sin filtrar respuestas falsas de herramienta en la prosa. Segun la model card, la version v3.3 se entrena en dos etapas: un LoRA SFT quirurgico y dos rondas de DPO (primero de de-slop y despues un DPO de pulido unificado), con supervisión explicita de parada en la etiqueta `tool_response` de Gemma-4 y enmascarado de carga util.

Es relevante ahora porque los modelos de rol y agentes ludicos necesitan combinaciones poco comunes: contexto largo, baja tasa de rechazo, tool calling fiable y multimodalidad (vision para mapas, fichas escaneadas o ilustraciones). Este modelo intenta cubrir las cuatro areas a la vez sobre una base de 12B, un tamano que cabe en GPUs de consumo con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Gemma 4 (`gemma4_unified`), con torres de vision y audio |
| Parametros totales | 12B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repo separado (`...-Gamma-RPG-GameMaster-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16` |
| Tamano del repositorio | 24,0 GB |
| Biblioteca | transformers |
| Descargas / likes | 96 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 con torre de vision y torre de audio intactas, segun indica la model card ("vision and audio towers untouched"). El ajuste se centra exclusivamente en el componente de lenguaje, mediante un LoRA SFT quirurgico con rango 16 y alpha 32 durante 95 pasos, seguido de dos etapas de DPO. La etapa 1 de DPO fue un "De-Slop DPO" de 106 pares por 2 epocas que alcanzo un margen de +6,544; la etapa 2 ("v3.3 unified polish DPO") uso 188 pares auditados para fugas de datos por 1 epoca, con beta = 0,11, peso de NLL de 0,22 y tasa de aprendizaje 1,0e-5, con margen final de +6,724.

Los datos de entrenamiento combinaron conjuntos publicos de rol y herramientas (PIPPA, datasets de rol ricos estilo Stheno/Kalo, trazas de herramienta de SillyTavern y Open Game Master, y conjuntos de function calling estilo Toolmaxx) junto con convenciones privadas: rol privado, historias privadas y un dataset privado de etica y superalineamiento permisivo. La model card destaca el uso de supervisión exacta de parada en la etiqueta `tool_response` de Gemma-4 (mencionada como supervisión 50) y de enmascarado de la carga util (supervisión 51) para evitar que las respuestas falsas de herramienta se filtren a la prosa narrada.

## Capacidades

- Generacion de texto con estilo narrativo y persistencia de personaje a lo largo de conversaciones multi-turno.
- Juego de rol de mesa (TTRPG / DnD) como "Game Master": descripcion de escenas, gestion de PNJ, narracion de combate y resolucion de eventos.
- Escritura creativa y ampliacion de historias; la model card reporta reduccion de clichés ("slop") en tarjetas de personaje y en escenarios de ciencia ficcion dura.
- Llamadas a herramientas y funciones (tool calling / function calling), con modo de contencion (`content_len=0` en la prueba de 5/5) para no contaminar la prosa.
- Generacion de llamadas estructuradas para acciones de combate, tiradas de habilidad y generacion de imagenes.
- Multimodalidad de vision: entrada de imagen junto a texto (pipeline image-text-to-text), util para mapas, fichas escaneadas o ilustraciones de partida.
- Torre de audio heredada de Gemma 4 (no se detalla en la model card que este ajustada para tareas concretas).
- Razonamiento opcional (modo `--reasoning off` usado en los benchmarks publicados; la model card sugiere que existe un modo con razonamiento activado).
- Modo conversacional para clientes como SillyTavern y Open Game Master.

## Casos de uso

- Direccion de partidas de rol en linea: el modelo actua como Game Master que recuerda PNJ, tramas y estado de la party en aventuras multi-turno, con la ventana de contexto heredada de la base Gemma 4. Adecuado por su entrenamiento especifico sobre trazas de Open Game Master y DnD.
- Simulacion de combate con tiradas de dados: el modelo emite llamadas a herramientas para tiradas de habilidad y ataques, y no mezcla las respuestas de herramienta con la narrativa, gracias a la supervisión de parada en la etiqueta `tool_response`.
- Interfaces de chat de personaje en SillyTavern: con tarjetas de personaje y contextos largos, el ajuste DPO de de-slop reduce la deriva hacia formulas repetitivas y sermones moralizantes, manteniendo la voz del personaje.
- Generacion de imagenes dentro de la narracion: la capacidad de tool calling permite que la partida invoque generacion de imagenes de escenas o PNJ sin que el modelo alucine respuestas falsas de herramienta.
- Escritura creativa asistida: redaccion de relatos, tramas y trasfondos de personaje con menor tasa de clichés (la model card reporta 171,8 palabras por tarjeta frente a las 225,8 de la base, y una reduccion de "slop hits" de 4 a 1 en 9 tarjetas).
- Educacion ludica y talleres de TTRPG: un Game Master automatico para partidas guiadas o entornos de aprendizaje, donde el modelo mantiene coherencia narrativa en sesiones oscuras de fantasia (91,1 palabras por turno, 1 slop hit en 10 turnos segun la model card).
- Prototipado de agentes multimodales: al aceptar entrada de imagen y texto, puede usarse para procesar mapas, hojas de personaje escaneadas o ilustraciones y responder con acciones de juego estructuradas.
- Simulacion de escenarios de ciencia ficcion o cyberpunk para guiones: la model card reporta 2.717 palabras en 7 turnos con 0 nombres genericos repetidos en un caso de Cyberpunk GM.

## Benchmarks y rendimiento

La model card publica evaluaciones internas de calidad narrativa y de tool calling (no benchmarks academicos estandar como MMLU o HumanEval). Se reproducen tal cual las proporciona el autor:

| Metrica | Base AEON-7 | Gamma v3.1 | Gamma v3.3 |
|---|---|---|---|
| Palabras medias por tarjeta (9 tarjetas) | 225,8 | 174,2 | 171,8 |
| Slop hits en 9 tarjetas | 4 (4,00/10kW) | 2 (2,00/10kW) | 1 (`copper`; 8/9 limpias) |
| Tool calling y contencion | no disponible | 5/5 | 5/5 (`content_len=0`) |
| RP multi-turno 3×3 con tarjetas | no disponible | 0 hits | 0 hits |
| RP fantasia oscura 10 turnos | no disponible | 84,7 w/t, 1 hit | 91,1 w/t, 1 hit |
| Ciencia ficcion dura (grove) | 5 hits | 1 hit (`ozone`) | 1 hit (`hum`; elimina `ozone`) |
| Cyberpunk GM 7 turnos | no disponible | no disponible | 2.717 w, 0 slop names, 4 hits (5/7 limpias) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio principal pesa 24 GB en BF16, por lo que la inferencia en precision completa requiere aproximadamente 24 GB de VRAM solo para los pesos (mas la cache KV asociada al contexto), en la linea de una RTX 4090 de 24 GB, A6000, A100 o H100.
- Para GPUs de consumo (12-16 GB), es necesario recurrir a la variante GGUF cuantizada (`Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF`), cuyo tamano exacto por archivo no esta disponible en la informacion proporcionada.
- El modelo base es de 12B con torres de vision y audio, lo que incrementa el uso de memoria frente a una variante solo-texto; la model card no publica cifras de VRAM por cuantizacion.
- Opciones de despliegue: compilaciones de `transformers` (biblioteca declarada), y presumiblemente llama.cpp, Ollama o clientes compatibles con GGUF a traves del repo GGUF de la serie. El tag `endpoints_compatible` figura en los metadatos.
- La model card reporta una velocidad de unos 85-90 tokens por segundo durante los benchmarks, pero no especifica la GPU ni el backend utilizados, por lo que la cifra no es directamente transferible.
- No se detalla la latencia para entradas con imagen o audio.

## Comparativa con modelos similares

La model card incluye una comparativa de la propia serie Epigon Delphinus Constellation, que agrupa variantes sobre distintas bases con el mismo objetivo (rol, escritura creativa y Game Master). No se publican cifras contra modelos externos de la misma categoria.

| Modelo | Base | Tamano | GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| Gamma (este modelo) | Gemma-4 12B | 12B | si | Apache 2.0 | BF16 + GGUF + LoRA |
| Alpha | NemoChonk-Nano 95B-A7B | 95B total / 7B activos (MoE) | si (MXFP4) | no disponible | Variante mas grande; Basalt y LoRA disponibles |
| Beta | Muse-Glimmer-1.5 30B | 30B | si | no disponible | Variante intermedia; Basalt y LoRA disponibles |
| Delta | Gemma-4 E4B | E4B | si | no disponible | Variante pequena; BF16 + GGUF + LoRA |
| Epsilon | Gemma-4 E2B | E2B | si | no disponible | Variante mas pequena; BF16 + GGUF + LoRA |

El modelo base sin ajustar, `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`, es el comparador mas directo: segun la model card, Gamma v3.3 reduce las "slop hits" de 4 a 1 en 9 tarjetas y de 5 a 1 en un caso de ciencia ficcion dura. No se dispone de datos frente a otros modelos publicos de rol, como las familias de la linea SuperNova, Kunoichi u otros fine-tunes de Gemma, porque la informacion proporcionada no los incluye.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el ajuste "uncensored" relaja los filtros de contenido, lo que puede aumentar la probabilidad de respuestas con contenido sensible o explicito no apto para audiencias generales.
- Riesgo de alucinacion: el ajuste esta optimizado para roleplay; no hay datos sobre fiabilidad factual fuera del ambito narrativo. Las llamadas a herramientas pueden contener argumentos inventados si el cliente no valida el esquema.
- La model card reporta margenes de DPO positivos y supervision de parada en `tool_response`, pero la eficacia de estos mecanismos depende de la version exacta del chat template de Gemma-4 y de la integracion del cliente (SillyTavern, Open Game Master).
- El recuento de parametros del repositorio figura como no verificado; los tamanos de cuantizacion y la VRAM exacta dependen de la variante GGUF elegida.
- Idiomas soportados: no disponibles; la base Gemma 4 es multilingue, pero el ajuste esta orientado a trazas en ingles.
- Longitud de contexto: no disponible en la model card; el rendimiento multi-turno medido (7 a 10 turnos) no permite extrapolar a contextos muy largos.
- Restricciones de licencia: Apache 2.0 en el modelo, pero los datasets asociados (Epigon-Permissive-Superalignment-Dataset y Provider-Universe-Book-Dataset) estan bajo CC-BY-ND-4.0, lo que afecta a su reutilizacion derivada aunque no al modelo publicado.
- El contenido citado de la model card proviene del autor del modelo y no ha sido verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Variante GGUF: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Variante LoRA: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Otras variantes de la serie:
  - Alpha (GGUF): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
  - Alpha (Basalt): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
  - Alpha (LoRA): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
  - Beta (BF16): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
  - Beta (GGUF): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
  - Beta (Basalt): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt
  - Beta (LoRA): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
  - Delta (BF16): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
  - Delta (GGUF): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
  - Delta (LoRA): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
  - Epsilon (BF16): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
  - Epsilon (GGUF): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
  - Epsilon (LoRA): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
