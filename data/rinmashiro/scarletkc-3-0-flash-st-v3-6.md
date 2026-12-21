# RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6

## Resumen

ScarletKc-3.0-Flash-ST-v3.6 es un fine-tune de rol literario en chino orientado a SillyTavern, desarrollado por el usuario RINMASHIRO sobre el checkpoint ScarletKc/ScarletKc-3.0-Flash, que a su vez deriva de la arquitectura MoE dispersa Qwen4-35B-A3B. El modelo esta disenado para generacion de prosa novelistica y conversacion multi-turno en escenarios de roleplay, con enfasis en mantener la agencia del jugador, evitar cliches narrativos y sostener coherencia de personaje en contextos largos.

El entrenamiento se realizo mediante un pipeline de dos etapas: SFT con LoRA de doble alcance y DPO anclado a referencias en eventos de divergencia. Solo se modificaron 220 matrices de atencion y de expertos compartidos (16,22 M de parametros sobre 55,98 B, es decir, un 0,0290 %), manteniendo congelados los 256 expertos enrutados, las puertas del router, la tabla PLE de 20,5 B, el codificador de vision y la cabeza MTP. El repositorio es un checkpoint archivado y ha sido reemplazado por RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0.

El modelo es relevante como ejemplo de fine-tuning extremadamente selectivo sobre un MoE multimodal de gran tamano, con evaluaciones cualitativas publicadas por el autor (evaluacion ciega de prosa y pruebas de contexto largo) y una licencia Apache 2.0 que facilita su reutilizacion, aunque su nicho es muy especifico y su adopcion publica es practicamente nula (30 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso multimodal (Qwen4-35B-A3B) con tabla PLE de 3-gramas de 20,5 B y cabeza MTP |
| Parametros totales | 56.823.261.843 (aproximadamente 56,8 B) |
| Parametros activos | No disponible de forma explicita; la nomenclatura del modelo base indica aproximadamente 3 B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 safetensors en este repositorio; existe un repositorio GGUF archivado (ScarletKc-3.0-Flash-ST-v3.6-GGUF) con niveles no detallados |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,7 GB de repositorio); PEFT LoRA disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE disperso con 256 expertos enrutados, router gates, una tabla Per-Layer Embedding (PLE) de 3-gramas de 20,5 B de parametros, codificador de vision multimodal y cabeza de prediccion multi-token (MTP). El pipeline de ajuste es un LoRA SFT de doble alcance seguido de DPO anclado a referencias en eventos de divergencia, que modifica unicamente 220 matrices de atencion y de expertos compartidos: 16,22 M de parametros sobre 55,98 B (0,0290 %). Los 256 expertos enrutados, las puertas del router, la tabla PLE, el codificador de vision y la cabeza MTP permanecen 100 % congelados; 27 de los 33 shards safetensors son identicos byte a byte al checkpoint base.

El ajuste se centra en disciplina narrativa: supresion de negaciones contrastivas del tipo "no es X, sino Y", de pausas mecanicas de cronometro ("silencio de dos segundos"), de formato de guion con dos puntos y de cliches fisicos melodramaticos, en favor de anclaje sensorial directo. Tambien introduce notas de direccion en chino dentro de etiquetas think con `reasoning_effort="high"` (aproximadamente 120-240 caracteres) para planificar escena, continuidad espacial y ritmo antes de generar prosa, y un modo sin pensamiento (`reasoning_effort="off"`) para chat rapido. El autor reporta que el checkpoint base esta construido sobre OpenUncensored/Qwen4-35B-A3B-Uncensored y Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de prosa novelistica y roleplay multi-turno en chino, con estilos conversacionales y narrativos.
- Conversacion bilingue chino-ingles y soporte de japones segun los metadatos de idioma.
- Modo de razonamiento configurable mediante `reasoning_effort`: `high` (notas de direccion en chino dentro de etiquetas think) y `off` (chat instantaneo sin pensamiento).
- Capacidad multimodal de entrada imagen-texto por herencia del pipeline image-text-to-text del modelo base, aunque el fine-tune no modifica el codificador de vision.
- Recuerdo de hechos en contexto largo: el autor reporta seguimiento de cambios de hechos en ventanas de 10k-19k tokens en pruebas multi-turno.
- Precision en codigo Python y conversacion casual en ingles, segun la evaluacion del autor.
- Control de agencia del jugador: el modelo se detiene en fronteras fisicas o conversacionales sin hablar ni actuar por el usuario.
- Resistencia a menus de decision no solicitados tipo game-master en historiales contaminados.

## Casos de uso

- Roleplay narrativo en SillyTavern: el modelo esta ajustado especificamente para este entorno, con parametros de muestreo recomendados por modo (`temperature` 1.0 y `top_p` 0.95 en modo thinking; 0.7 y 0.80 en modo off) y control de agencia del jugador para evitar que el asistente decida por el usuario.
- Escritura creativa asistida en chino: la supresion de cliches contrastivos y de pausas mecanicas permite generar prosa novelistica con anclaje sensorial, util en borradores de ficcion o novelas por entregas.
- Chat conversacional de baja latencia: el modo `reasoning_effort="off"` con `max_new_tokens` de 1024-2048 permite conversaciones casuales sin coste de planificacion interna.
- Simulacion de personajes con memoria de contexto largo: el seguimiento reportado de cambios de hechos en ventanas de 10k-19k tokens lo hace apto para partidas o sesiones extensas donde los detalles cambian con el tiempo.
- Evaluacion de tecnicas de fine-tuning selectivo: al modificar solo 0,0290 % de los parametros y mantener 27 de 33 shards identicos, sirve como caso de estudio reproducible de LoRA SFT mas DPO sobre MoE congelado.
- Generacion de codigo Python en contextos conversacionales: el autor reporta precision mantenida en Python tras el ajuste, aprovechable en asistentes de chat que intercalan codigo y dialogo.
- Entrada multimodal imagen-texto: por herencia del pipeline image-text-to-text, puede recibir imagenes junto con texto, aunque el fine-tune no entrena el codificador de vision y no hay evaluaciones publicadas de esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica evaluaciones cualitativas propias:

| Suite de evaluacion | Resultados clave |
|---|---|
| Evaluacion ciega aleatorizada de literatura y RP (4 vias) | 3,75 / 5,00 global (puesto 1); 3,92 / 5,00 en prosa pura; agencia de traspaso 4,28; integridad 4,20; fidelidad de personaje 3,98 |
| Rollouts de contexto largo e historial contaminado | 0 etiquetas think sin cerrar, 0 etiquetas think vacias, 0 repeticiones de bloque de 4 lineas, 0/6 contaminaciones por menus en 6 turnos |
| Suite holdout no vista (disparo unico) | 0/24 etiquetas think sin cerrar, 0/24 etiquetas think vacias, 0/24 bucles de 4 lineas, 0/15 deriva de pensamiento en ingles, 3/3 chat en ingles, 3/3 recuerdo de hechos, 0,07/1k de slop (0 negaciones contrastivas, 0 cliches de cronometro en 14,9k caracteres no vistos) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB de pesos, por lo que se requiere al menos una GPU de 141 GB (H200) o varias GPU en paralelo; el repositorio ocupa 113,7 GB.
- En cuantizacion de 8 bits los pesos rondarian los 57 GB; en 4 bits, unos 28-29 GB, aunque no se detallan los niveles GGUF disponibles en el repositorio archivado.
- GPU recomendadas: H100, H200 o A100 80 GB en configuracion multi-GPU para BF16; en cuantizacion baja podria caber en una RTX 4090 de 24 GB solo con cuantizacion de 4 bits y dependiendo de la longitud de contexto.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI para servido en produccion, llama.cpp u Ollama a traves del repositorio GGUF archivado; el tag endpoints_compatible indica compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles; el modelo es MoE con aproximadamente 3 B activos segun la nomenclatura, lo que reduce el coste por token frente a un denso de 56,8 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v3.6 (este) | 56,8 B totales (MoE) | No disponible | Fine-tune de roleplay en chino | Apache 2.0 | Archivado; 30 descargas |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 | 56,8 B totales (MoE) | No disponible | Version sucesora con soporte completo de `reasoning_effort` | Apache 2.0 | Publicado; recomendado por el autor |
| ScarletKc/ScarletKc-3.0-Flash | 56,8 B totales (MoE) | No disponible | Checkpoint base del fine-tune | No disponible | Publicado |
| Qwen/Qwen4-35B-A3B | 56,8 B totales (MoE) | No disponible | Modelo base multimodal | No disponible | Publicado |

La comparativa con modelos de la misma categoria fuera de esta familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio archivado y obsoleto: el autor indica explicitamente que ha dejado de actualizarse y recomienda migrar a RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, que anade soporte completo de `reasoning_effort` en cuatro niveles y mejoras de retencion de estado en arranque en frio.
- Adopcion practicamente nula: 30 descargas y 0 likes, sin validacion independiente de las evaluaciones publicadas, que son autoinformadas por el autor.
- Sesgo de dominio: el ajuste esta orientado a prosa literaria en chino y roleplay en SillyTavern; su rendimiento en tareas generales de razonamiento, matematicas o codigo no se ha evaluado de forma estandarizada.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; el modelo deriva de un base marcado como "Uncensored", lo que puede implicar menor filtrado de contenido y mayor probabilidad de respuestas no seguras en produccion.
- Cobertura de idiomas limitada a chino, ingles y japones; no hay soporte declarado de castellano.
- Longitud de contexto no documentada: aunque el autor reporta pruebas en ventanas de 10k-19k tokens, no se especifica el maximo oficial del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene una cadena de derivacion (OpenUncensored/Qwen4-35B-A3B-Uncensored y Qwen/Qwen4-35B-A3B) cuyas condiciones no se detallan en la informacion disponible y conviene verificar antes de produccion.
- El codificador de vision y la cabeza MTP estan congelados, por lo que las capacidades multimodales no se han ajustado ni evaluado en este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6
- Version sucesora recomendada: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- GGUF de la version sucesora: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- LoRA de la version sucesora: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-LoRA
- GGUF archivado de este checkpoint: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF
- LoRA archivado de este checkpoint: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Base del modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
