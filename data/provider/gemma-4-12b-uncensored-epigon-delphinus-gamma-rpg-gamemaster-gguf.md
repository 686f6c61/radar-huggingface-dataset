# Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF

## Resumen

Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF es una familia de cuantizaciones GGUF, calibradas con `llama-imatrix`, de un ajuste fino del modelo base `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`. Lo publica el usuario Provider bajo licencia Apache 2.0 y esta orientado a rol en vivo (roleplay), escritura creativa y direccion de partidas de rol de mesa (TTRPG) mediante llamadas a herramientas nativas.

El modelo resuelve dos problemas concretos de los asistentes conversacionales en juegos de rol: las negativas o sermones moralizantes (el ajuste se presenta como "uncensored" y "deslopped") y la fuga de respuestas falsas de herramientas dentro de la prosa. Incorpora ademas soporte multimodal heredado del modelo base (torres de vision y audio sin modificar) y un modo de razonamiento que conviene desactivar en produccion con `--reasoning off`.

Con 11.907.350.576 parametros totales (unos 11,9 B), encaja en GPU de consumo de 8 a 24 GB segun cuantizacion. Es relevante ahora porque demuestra un flujo de trabajo reproducible de cuantizacion con imatrix y DPO de "des-slop" sobre un modelo Gemma-4 de 12B, con artefactos LoRA y BF16 publicados en paralelo para quien quiera reproducir o continuar el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (Gemma-4 12B), multimodal con torres de vision y audio heredadas del modelo base; no disponible el detalle exacto de capas y cabezas |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue; el modelo base admite contexto mayor, no disponible el maximo exacto |
| Tipos de cuantizacion | Q8_0 (11,80 GiB), Q6_K (9,11 GiB), Q4_K_M (6,87 GiB), IQ4_XS (6,18 GiB), Q3_K_M (5,67 GiB); calibracion imatrix en Q6_K, Q4_K_M, IQ4_XS y Q3_K_M (48 chunks, PPL final 10,5740 ± 0,25839) |
| Idiomas soportados | No disponibles en la informacion proporcionada; hereda los del modelo base Gemma-4-it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; existen tambien BF16 y LoRA del mismo ajuste en la serie Epigon Delphinus |

## Arquitectura y entrenamiento

El modelo parte de `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`, una variante "abliterated" (con los mecanismos de rechazo atenuados) de Gemma-4 12B instruct. Sobre esa base se aplica un ajuste en dos etapas:

- **Etapa 1, SFT con LoRA quirurgico:** rango 16, alpha 32, 95 pasos, con supervision especifica de parada en etiquetas `<|tool_response>` (50) y enmascarado de carga util (51). Las torres de vision y audio no se tocan.
- **Etapa 2, DPO de "des-slop":** primero con 106 pares durante 2 epocas (margen +6,544) y despues con el conjunto unificado `dpo_pairs_delphinus_v33.jsonl` de 188 pares auditados contra fugas, 1 epoca, beta 0,11, nll_w 0,22, lr 1,0e-5 y margen final +6,724.

Los datos de entrenamiento combinan conjuntos publicos de roleplay y llamadas a herramientas (PIPPA, estilos Stheno/Kalo, trazas de SillyTavern y Open Game Master, function calling estilo Toolmaxx) con conjuntos privados de roleplay, relato y un dataset de "permissive superalignment". El autor reporta efectos medibles del DPO v3.3: 1 acierto de slop de 9 tarjetas (8/9 limpias, solo "copper"), 0 nombres de slop en 2.717 palabras de direccion de partida cyberpunk y 5/5 llamadas nativas a herramientas sin envoltorio.

## Capacidades

- Generacion de texto narrativo y escritura creativa orientada a rol y ficcion.
- Direccion de partidas de rol de mesa (TTRPG): gestion de turnos, tiradas de habilidad, acciones de combate y narrativa consistente en multiples turnos.
- Llamadas a herramientas y funciones nativas (`tool calling` / `function calling`) con etiquetas `<|tool_response>` y sin verter respuestas falsas de herramienta en la prosa.
- Generacion de imagenes invocada como herramienta (el autor menciona acciones de imagen dentro del flujo de juego).
- Multimodalidad heredada: vision y audio disponibles en el modelo base, aunque no se documenta su calidad tras el ajuste.
- Modo de razonamiento con etiquetas think, desactivable con `--reasoning off`.
- Reduccion de cliches repetitivos y de sermones moralizantes ("deslopped", "uncensored").
- Multi-turno con contexto de hasta 32.768 tokens en la configuracion recomendada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Direccion de partidas de TTRPG asistida por IA:** integrado en Open Game Master, el modelo actua como master que describe escenas, resuelve tiradas y emite llamadas estructuradas de herramienta para el estado del juego. Su entrenamiento con trazas de ese proyecto y su contexto de 32K permiten mantener coherencia en aventuras largas.
- **Chat de rol en SillyTavern:** con las trazas de SillyTavern en el entrenamiento y el DPO de des-slop, reduce cliches y sermones en conversaciones multi-turno, manteniendo el personaje en escenas largas.
- **Generacion de imagenes dentro de la partida:** el modelo puede emitir llamadas a herramienta para generar ilustraciones de escena sin mezclar la respuesta de la herramienta con la narracion.
- **Escritura colaborativa de ficcion:** util para continuar relatos con estilo consistente, gracias al ajuste DPO contra formulas repetitivas y a la temperatura recomendada de 0,72 con top-p 0,9 y min-p 0,05.
- **Prototipado de agentes con function calling en local:** sirve como banco de pruebas de bajo coste para validar esquemas de herramientas con `llama-server --jinja` antes de pasar a modelos mayores.
- **Despliegue en equipos con GPU de 8 GB:** las cuantizaciones IQ4_XS y Q3_K_M permiten ejecutar el modelo en tarjetas de 8 GB con contexto de 16K-24K o 32K+ usando cache KV en `q8_0`.
- **Investigacion sobre alineacion permisiva:** los datasets y LoRA publicados permiten estudiar el efecto del DPO en la tasa de rechazos y en la calidad narrativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de su evaluacion cualitativa y de calibracion:

| Metrica | Valor |
|---|---|
| Perplejidad de calibracion imatrix | 10,5740 ± 0,25839 (48 chunks, texto no Epigon) |
| Slop en 9 tarjetas de prueba | 1 acierto ("copper"), 8/9 limpias |
| Nombres de slop en 2.717 palabras de GM cyberpunk | 0 |
| Llamadas nativas a herramientas sin envoltorio | 5/5 |
| Margen DPO final (v3.3) | +6,724 |

## Requisitos de hardware

- **VRAM estimada:** de 5,67 GiB (Q3_K_M) a 11,80 GiB (Q8_0) solo para pesos; anadir la cache KV, que con `q8_0` en K y V y 32K de contexto ocupa varios GB adicionales.
- **GPU recomendadas:** 16-24 GB o mas para Q8_0; 12-16 GB para Q6_K; 10-12 GB para Q4_K_M; 8 GB para IQ4_XS (16K-24K de contexto) o Q3_K_M (32K+).
- **Cabe en GPU de consumo:** si, en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con IQ4_XS o Q3_K_M, y con mas holgura en 12-16 GB (RTX 4070, RTX 4080) y 24 GB (RTX 4090).
- **Opciones de despliegue:** `llama-server` (llama.cpp) con `-ngl 99 --flash-attn on --jinja --reasoning off --cache-type-k q8_0 --cache-type-v q8_0`; tambien compatible con Ollama y otros frontales GGUF, y marcado como `endpoints_compatible` en el Hub.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma (este) | ~11,9 B | 32K en config recomendada | Rol/TTRPG, tool calling, multimodal | Apache 2.0 | GGUF, BF16 y LoRA en el Hub |
| Gemma-4-12B-it-AEON-Abliterated-K4-BF16 (base) | ~12 B | No disponible | Base instruct abliterated | No disponible en la informacion | BF16 en el Hub |
| Muse-Glimmer-1.5 30B-Uncensored-Epigon-Delphinus-Beta | 30 B | No disponible | Rol/TTRPG, misma serie | Apache 2.0 | BF16, GGUF y LoRA |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta | ~4 B | No disponible | Rol/TTRPG, misma serie | Apache 2.0 | BF16, GGUF y LoRA |

Dentro de la propia serie Epigon Delphinus, Gamma ocupa la posicion intermedia en tamano (12B) entre Delta (E4B) y Beta (30B), y es la unica variante de 12B con cuantizaciones GGUF calibradas con imatrix. No se dispone de comparativas de rendimiento frente a modelos de terceros.

## Limitaciones y advertencias

- **Contenido sin filtros:** el ajuste "uncensored" y "abliterated" reduce deliberadamente los rechazos; en produccion hay que anadir moderacion propia si el publico no es adulto o controlado.
- **Riesgo de alucinacion:** como cualquier modelo de 12B, puede inventar reglas, estados de juego o resultados de herramientas; conviene validar las llamadas a herramientas en el codigo del cliente.
- **Fuga de herramientas:** aunque el autor reporta 5/5 llamadas limpias y audita los pares DPO contra fugas, no hay garantia formal de que no se filtren respuestas falsas de herramienta en contextos largos o no vistos.
- **Modo de razonamiento:** si no se pasa `--reasoning off`, el modelo puede gastar tokens en etiquetas think antes de responder, lo que degrada la experiencia de rol y aumenta la latencia.
- **Multimodalidad no evaluada:** las torres de vision y audio se dejan intactas, pero no se documenta su rendimiento tras el ajuste; no asumir calidad equivalente al modelo base.
- **Idiomas:** no se documentan los idiomas soportados; el entrenamiento se describe en ingles (PIPPA, Stheno/Kalo, SillyTavern, Open Game Master), por lo que el rendimiento en castellano es incierto.
- **Licencia:** Apache 2.0 permite uso comercial, pero los datasets asociados son CC-BY-ND-4.0, lo que impide crear derivados de los datos.
- **Tamano del repo:** 42,6 GB, con 779 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (diciembre de 2026) sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Version BF16 de la serie: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- LoRA de la serie: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Variante Beta (30B): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Variante Delta (E4B): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Variante Epsilon (E2B): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Variante Alpha (95B-A7B): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
