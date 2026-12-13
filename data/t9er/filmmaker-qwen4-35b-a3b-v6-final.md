# t9er/filmmaker-qwen4-35b-a3b-v6-final

## Resumen

Filmmaker-v6-Transcend es un adaptador LoRA de rango 16 y alpha 32 (unos 51 millones de parametros entrenables) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo desarrolla el usuario t9er y esta especializado en la direccion de series cortas y cortometrajes: transforma conceptos argumentales, biblias de secuelas o borradores desordenados en paquetes de direccion completos, con introspeccion de director en etiquetas think, un borrador de ejecucion legible por humanos y un JSON estricto `DirectorPackage v1.0` listo para motores de video como Seedance 2.x, Kling, Google Veo, Wan 2.x y Universal.

El modelo resuelve un problema muy concreto del flujo de produccion con IA generativa: la traduccion de una idea narrativa a prompts de video tecnicamente validos (duraciones maximas por plano, anclajes de personaje, optica, movimiento de camara, diseno sonoro) sin necesidad de un ingeniero de prompts. Su interes actual radica en que combina un pipeline de post-entrenamiento en tres etapas (SFT, DPO contrafactual y GSPO con RLVR) y reporta mejoras medibles frente a su version anterior en un benchmark ciego de 50 preguntas.

El adaptador se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 18,6 GB, y esta pensado para cargarse sobre el modelo base Qwen4-35B-A3B. La model card declara soporte de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); ~51 millones entrenables en el adaptador |
| Parametros activos | 3.000 millones por token (modelo base MoE) |
| Longitud de contexto | no disponible (MAX_SEQ de entrenamiento: 7680) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. El LoRA tiene rango 16, alpha 32 y unos 51 millones de parametros entrenables. El entrenamiento se realizo con secuencias de hasta 7680 tokens, precision BF16 y FlashLinearAttention sobre una GPU RTX PRO 6000 Blackwell de 95 GB.

El pipeline de post-entrenamiento consta de tres etapas. La primera es un SFT sobre un corpus depurado de 253 episodios de referencia (100% de validez estricta y 98,38 de Craft medio), al que se anadieron 60 episodios dificiles centrados en limites de duracion de Wan (5 s), prompts en ingles con audio para Veo (8 s) y retencion literal de anclajes de personaje; se inicializo desde un adaptador previo de gramatica cinematografica en lugar de apilar checkpoints LoRA. La segunda etapa aplica DPO contrafactual con pares de preferencia de edicion minima alineados a nivel de byte (98,5% de solapamiento de tokens) y negativos anti-bucle. La tercera etapa es un GSPO a nivel de secuencia con RLVR en linea y Clip-Higher, apoyado en las referencias arXiv:2502.11822, arXiv:2609.29050 y arXiv:2510.13786.

Una innovacion destacable es la auditoria pre-vuelo estructurada `[导演工程终审]` dentro de las etiquetas think, inspirada en el trabajo ThinkInside the JSON, que fuerza al modelo a validar restricciones tecnicas antes de emitir el JSON final. Tambien incorpora un paso opcional de autorreparacion guiado por verificador que solo se invoca en los elementos que fallan la validacion local determinista.

## Capacidades

- Generacion de paquetes de direccion completos: introspeccion en etiquetas think, borrador de ejecucion legible y JSON `DirectorPackage v1.0` estricto.
- Direccion de series cortas: episodios completos, biblias de secuelas y consistencia entre entregas.
- Rescate de guiones desordenados: reescritura y estructuracion de borradores (tarea T3 con 100% de Pass@1 en el benchmark del autor).
- Guion a storyboard: desglose de escenas en planos con especificaciones tecnicas.
- Generacion de prompts de video especificos por motor: Seedance 2.x, Kling, Google Veo, Wan 2.x y Universal, respetando limites de duracion por plano.
- Densidad cinematografica: optica de lente, movimiento de camara, diseno sonoro y anclajes de personaje por episodio.
- Revision de director: iteracion sobre propuestas previas con criterios de puesta en escena.
- Capacidades multilingues limitadas a chino e ingles.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Produccion de series cortas con IA generativa: el modelo convierte una idea o biblia de temporada en un paquete de direccion por episodio con JSON listo para motores de video, reduciendo el trabajo manual de ingenieria de prompts.
- Generacion de prompts para Veo con audio: al conocer el limite de 8 s por plano y el formato en ingles con audio, produce prompts que respetan esas restricciones sin intervencion humana (80% de Pass@1 en el benchmark del autor).
- Planificacion para Wan con planos de hasta 5 s: genera desgloses que respetan el techo de duracion, tarea en la que el autor reporta 88,9% de Pass@1.
- Rescate de guiones: toma borradores desordenados o inconsistentes y los reestructura en un guion de produccion con continuidad de personajes y anclajes literales.
- Storyboard automatizado: a partir de un guion cerrado, produce la secuencia de planos con optica, movimiento y diseno sonoro para previsualizacion.
- Remake y desglose de peliculas: analiza una obra existente y genera una version reelaborada con estructura de produccion propia.
- Consistencia de secuelas: mantiene anclajes de personaje y continuidad narrativa a lo largo de varios episodios, util para franquicias de formato corto.
- Preproduccion asistida para equipos pequenos: un estudio sin director tecnico puede obtener paquetes de direccion validables de forma determinista antes de enviarlos al motor de video.

## Benchmarks y rendimiento

Resultados reportados por el autor en su benchmark ciego de 50 preguntas no vistas (6 familias de tarea y 5 motores de video):

| Sistema / modo de inferencia | Pass estricto | Score estricto medio | Craft medio (/100) | JSON valido |
|---|---:|---:|---:|---:|
| Filmmaker-v4-Apex (Pass@1) | 58,0% (29/50) | 83,31% | 96,38 | 94% |
| Filmmaker-v4-Apex (+ pulido local) | 72,0% (36/50) | 87,80% | 96,38 | 94% |
| Filmmaker-v6-Transcend (Pass@1) | 74,0% (37/50) | 87,92% | 97,09 | 94% |
| Filmmaker-v6-Transcend (+ pulido local) | 82,0% (41/50) | 89,94% | 97,09 | 94% |
| Filmmaker-v6-Transcend (+ autorreparacion 1 paso) | 100,0% (50/50) | 99,90% | 99,80 | 100% |

Desglose por tarea y motor (Pass@1 ciego):

| Dimension | v4 | v6 | v6 + reparacion |
|---|---:|---:|---:|
| T1 episodio completo (n=18) | 61,1% | 83,3% | 100,0% |
| T2 consistencia de secuela (n=8) | 75,0% | 75,0% | 100,0% |
| T3 rescate de guion (n=7) | 42,9% | 100,0% | 100,0% |
| T4 guion a storyboard (n=7) | 42,9% | 57,1% | 100,0% |
| T5 revision de director (n=5) | 60,0% | 40,0% | 100,0% |
| T6 desglose y remake (n=5) | 60,0% | 60,0% | 100,0% |
| Wan (<=5 s/plano, n=9) | 22,2% | 88,9% | 100,0% |
| Google Veo (<=8 s, EN+audio, n=10) | 50,0% | 80,0% | 100,0% |
| Kling (<=10 s, n=11) | 72,7% | 90,9% | 100,0% |
| Seedance 2.x (n=13) | 61,5% | 61,5% | 100,0% |
| Universal (n=7) | 85,7% | 42,9% | 100,0% |

Comparativa de densidad cinematografica en una rebanada de 12 preguntas:

| Modelo | Craft medio (/100) | Optica/ep | Movimiento/ep | Sonido/ep | Anclajes/ep | Clichés |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B en crudo | 46,3 | 2,7 | 7,8 | 9,3 | 6,2 | 16 |
| Frontier zero-shot | 82,8 | 21,6 | 19,2 | 8,2 | 13,7 | 4 |
| Frontier + skill pack (~5.500 tok) | 95,6 | 20,6 | 23,0 | 7,5 | 47,0 | 0 |
| Filmmaker-v4-Apex | 99,9 | 36,5 | 19,4 | 37,2 | 40,2 | 0 |
| Filmmaker-v6-Transcend | 99,0 | 62,4 | 29,2 | 44,0 | 44,0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las cifras anteriores son del benchmark propio del autor.

## Requisitos de hardware

- El adaptador pesa 18,6 GB en el repositorio, pero requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada: no disponible de forma oficial; por el tamano del modelo base (35.000 millones de parametros), en BF16 se necesitan del orden de 70 GB o mas solo para pesos, y en cuantizacion de 4 bits aproximadamente 20-25 GB, estimacion orientativa no confirmada por el autor.
- GPU recomendadas: el autor entreno sobre RTX PRO 6000 Blackwell de 95 GB; para inferencia en precision completa se requieren A100 80 GB, H100 80 GB o similares.
- En GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva del modelo base, no verificada por el autor.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria transformers y PEFT; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor menciona 1,18 pasadas forward por episodio de media cuando se activa la autorreparacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Filmmaker-v6-Transcend | 35B totales / 3B activos (LoRA) | no disponible | Direccion de series cortas y prompts de video | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Proposito general | no disponible | Hugging Face |
| Filmmaker-v4-Apex | 35B totales / 3B activos (LoRA) | no disponible | Version anterior del mismo autor | no disponible | Hugging Face |
| Frontier zero-shot | no disponible | no disponible | Proposito general con prompting | no disponible | Comercial |

La comparativa con modelos de proposito general solo esta documentada en la metrica de Craft del benchmark propio (46,3 para el base en crudo frente a 99,0 del adaptador). No hay datos publicos que permitan comparar con otros adaptadores de direccion cinematografica.

## Limitaciones y advertencias

- El benchmark de 50 preguntas es propio del autor y no ha sido validado de forma independiente; las cifras de Pass@1 y Craft deben tomarse con cautela.
- El modelo solo declara soporte de chino e ingles; el castellano no esta cubierto de forma explicita.
- La tarea T5 (revision de director) empeoro frente a v4 en Pass@1 puro (40,0% frente a 60,0%), y la categoria Universal cayo de 85,7% a 42,9%; el autor compensa ambas con autorreparacion, pero el rendimiento en un solo paso es inferior.
- La autorreparacion guiada por verificador requiere un pipeline externo de validacion determinista; sin el, el Pass@1 real es del 74,0% al 82,0%.
- Riesgo de alucinacion en anclajes de personaje y continuidad de secuelas, aunque el autor reporta retencion literal en sus pruebas.
- El adaptador depende del modelo base Qwen4-35B-A3B; cualquier limitacion de este (sesgos, conocimiento desactualizado, contexto) se hereda.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- El modelo esta disenado exclusivamente para produccion audiovisual; su uso como modelo conversacional general no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v6-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint etapa 1: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v6-stage1
- Checkpoint etapa 2: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v6-stage2
- Adaptador etapa 0.5: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-stage05
- Paper ThinkInside the JSON: arXiv:2502.11822
- Paper SLCA-GRPO: arXiv:2609.29050
- Paper ScaleRL: arXiv:2510.13786
