# SJTU-DENG-Lab/Draft_Forcing_Raven-H3

## Resumen

Draft Forcing para RAVEN-H3 es un par de checkpoints (un draft de 1,3B y un verificador aprendido) que implementa generacion especulativa entre backbones distintos para generacion de video autoregresiva. Lo desarrolla SJTU-DENG-Lab y se publica bajo licencia Apache 2.0. El objetivo es acelerar la inferencia del modelo objetivo RAVEN-H3 (MiniMax-H3 Base FL2VA con un LoRA de streaming de 4-NFE) sin modificar sus pesos: el draft lee caracteristicas cacheadas del objetivo y propone el siguiente chunk, mientras que un verificador de Anchor Gap decide que propuestas inciertas vuelven al modelo objetivo.

El draft parte de Self-Forcing 1.3B (checkpoint DMD), que a su vez se construye sobre Wan 2.1 T2V 1.3B, y se adapta mediante LoRA con fusion de caracteristicas del objetivo y un mapeador latente Sol congelado embebido. Es relevante porque aplica decodificacion especulativa, una tecnica consolidada en LLM, al dominio de la generacion de video autoregresiva, donde el coste por chunk es alto. Esta version funciona solo en modo video, sin audio, y el repo ocupa 4,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion/flow-matching para video autoregresivo; el draft es un transformer de video (Self-Forcing 1.3B sobre Wan 2.1 T2V 1.3B) con LoRA y mapeador latente Sol congelado; el verificador es un Anchor Gap aprendido |
| Parametros totales | 1,3B en el draft; el objetivo RAVEN-H3 se carga por separado (tamano no disponible en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): RAVEN-H3_Draft.pt y RAVEN-H3_Verifier.pt |

## Arquitectura y entrenamiento

El sistema es un esquema de generacion especulativa cross-backbone. El modelo objetivo es RAVEN-H3, formado por MiniMax-H3 Base FL2VA mas el LoRA de streaming 4-NFE de los autores de RAVEN, y permanece congelado. El draft es un Self-Forcing 1.3B (checkpoint DMD, derivado de Wan 2.1 T2V 1.3B) afinado con LoRA por los autores de Draft Forcing, con fusion de caracteristicas del objetivo y un mapeador latente Sol congelado embebido. El draft consume caracteristicas cacheadas del objetivo y propone el siguiente chunk de video; un verificador aprendido de Anchor Gap, entrenado sobre rollouts especulativos del draft y del objetivo, decide que propuestas inciertas se derivan al modelo objetivo.

El pipeline de inferencia usa el cargador de checkpoints de Draft Forcing para el draft, el mapeador y el verificador. El LoRA de streaming 4-NFE de RAVEN se carga aparte sobre MiniMax-H3 Base FL2VA para constituir el objetivo. No se detallan en la informacion disponible el numero de tokens o clips de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion principal es trasladar la decodificacion especulativa con verificador aprendido a la generacion de video autoregresiva, reduciendo el numero de evaluaciones del modelo objetivo por chunk.

## Capacidades

- Generacion de texto a video (text-to-video) en modo solo video; no soporta audio en esta version.
- Generacion autoregresiva de video por chunks con decodificacion especulativa asistida por draft.
- Verificacion aprendida (Anchor Gap) que enruta propuestas inciertas al modelo objetivo.
- Fusion de caracteristicas del objetivo en el draft mediante LoRA y mapeador latente Sol congelado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales: modo especulativo con draft de 1,3B y verificador aprendido; sin modo thinking, vision ni audio.

## Casos de uso

- Aceleracion de inferencia de RAVEN-H3 en produccion: desplegar el par draft + verificador para reducir las evaluaciones del objetivo congelado por chunk, manteniendo la calidad del modelo objetivo en las propuestas verificadas.
- Generacion de video a partir de texto en pipelines de creacion de contenido: usar el draft para proponer chunks y el verificador para filtrar, obteniendo clips de forma mas rapida que con el objetivo solo.
- Investigacion en decodificacion especulativa para video: servir como referencia reproducible de generacion especulativa cross-backbone con verificador aprendido, comparando tasas de aceptacion y latencia frente al objetivo puro.
- Prototipado de streaming de video en entornos con GPU limitada: el draft de 1,3B permite explorar propuestas de chunks con menor coste computacional antes de invocar el objetivo.
- Evaluacion de verificadores aprendidos: usar el checkpoint RAVEN-H3_Verifier.pt para estudiar el enrutamiento de propuestas inciertas y el impacto en la fidelidad del video generado.
- Integracion en servicios de generacion de video bajo demanda: combinar el draft y el objetivo para equilibrar latencia y calidad en cargas de trabajo interactivas, siempre en modo video sin audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 4,5 GB y el draft es de 1,3B, pero el objetivo RAVEN-H3 se carga por separado y su huella no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; depende del objetivo RAVEN-H3 y del mapeador Sol, no solo del draft de 1,3B.
- Opciones de despliegue: cargador de checkpoints de Draft Forcing para draft, mapeador y verificador; el LoRA de streaming 4-NFE se carga aparte sobre MiniMax-H3 Base FL2VA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el objetivo declarado es la aceleracion mediante generacion especulativa, sin cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Draft Forcing RAVEN-H3 (este) | Draft 1,3B + objetivo RAVEN-H3 (tamano no disponible) | no disponible | no disponible | Apache 2.0 | Hugging Face (SJTU-DENG-Lab) |
| Self-Forcing 1.3B (gdhe17) | 1,3B | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Wan 2.1 T2V 1.3B | 1,3B | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| MiniMax-H3 Base FL2VA (objetivo base) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

No hay datos de benchmarks ni de contexto para establecer una comparativa cuantitativa; la comparativa se limita a la relacion de dependencia entre checkpoints.

## Limitaciones y advertencias

- Solo funciona en modo video; no genera audio en esta version.
- Solo soporta ingles segun la model card.
- Requiere cargar por separado el objetivo RAVEN-H3 (MiniMax-H3 Base FL2VA mas el LoRA de streaming 4-NFE) y el draft; los modelos y adaptadores descargados aparte se rigen por sus terminos upstream.
- La licencia Apache 2.0 cubre este repositorio, pero el uso comercial del objetivo y de los adaptadores upstream depende de sus licencias, no detalladas en la informacion disponible.
- No se publican benchmarks ni cifras de latencia o tasa de aceptacion, por lo que el beneficio real de aceleracion no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible; es un modelo de generacion de video, no de texto, y no se documentan sesgos.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se detallan requisitos de VRAM ni opciones de cuantizacion, lo que complica planificar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3
- Checkpoint draft: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3/blob/main/RAVEN-H3_Draft.pt
- Checkpoint verificador: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3/blob/main/RAVEN-H3_Verifier.pt
- Paper (arXiv): https://arxiv.org/abs/2611.30328
- Pagina del proyecto: https://sjtu-deng-lab.github.io/Draft-Forcing/
- Codigo (GitHub): https://github.com/SJTU-DENG-Lab/DraftForcing
- Checkpoint Krea Realtime 14B relacionado: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Krea-Realtime-14B
- Self-Forcing 1.3B (modelo base del draft): https://huggingface.co/gdhe17/Self-Forcing
- Checkpoint DMD de Self-Forcing: https://huggingface.co/gdhe17/Self-Forcing/blob/main/checkpoints/self_forcing_dmd.pt
- Wan 2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- LoRA de streaming 4-NFE de RAVEN: https://huggingface.co/mvp-lab/MiniMax-H3-RAVEN-Streaming-LoRA
- MiniMax-H3 Base FL2VA: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/main/FL2VA
