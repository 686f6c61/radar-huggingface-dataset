# SJTU-DENG-Lab/Draft_Forcing_Krea-Realtime-14B

## Resumen

Draft Forcing for Krea Realtime 14B es un par de checkpoints que implementa la tecnica Draft Forcing sobre el modelo de generacion de video Krea Realtime 14B, que actua como target congelado. Lo desarrolla SJTU-DENG-Lab (Universidad Jiao Tong de Shanghai), y resuelve el problema del coste computacional de la generacion de video autorregresiva: en lugar de invocar el modelo grande de 14B para cada chunk de video, un draft de 1.3B propone chunks que un verificador aprendido acepta o rechaza.

La relevancia es doble. Por un lado, aplica el paradigma de decodificacion especulativa (speculative decoding) al dominio del video autorregresivo, donde el cuello de botella no es solo el coste por token sino la coherencia temporal entre chunks. Por otro, el verificador es on-policy y aprendido (Anchor Gap verifier), no un simple criterio de aceptacion basado en umbrales fijos.

El repositorio (4.2 GB) contiene dos ficheros `.pt`: el draft fusionado de 1.3B con LoRA y fusion de features del target, y el verificador. El target Krea Realtime 14B se descarga aparte y esta sujeto a sus propios terminos. La licencia declarada es Apache 2.0 y el idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generacion de video autorregresiva con decodificacion especulativa (draft 1.3B + target 14B + verificador aprendido) |
| Parametros totales | 14B (target) + 1.3B (draft); el repo contiene el draft y el verificador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt`, sin variantes GGUF/FP8 publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch): `SelfForcing14B_Draft.pt` y `SelfForcing14B_Verifier.pt` |

## Arquitectura y entrenamiento

El sistema combina tres componentes. El target es Krea Realtime 14B, un modelo de video autorregresivo destilado de Wan 2.1 T2V 14B que permanece congelado durante toda la inferencia. El draft es Self-Forcing 1.3B (checkpoint DMD), construido sobre Wan 2.1 T2V 1.3B, al que se le aplico un LoRA entrenado por los autores de Draft Forcing y una fusion de features del target (target-feature fusion) para proponer chunks de video. El tercer componente es un verificador aprendido de Anchor Gap, entrenado on-policy contra el draft publicado y el target Krea.

El mecanismo es analogo a la decodificacion especulativa en LLMs: el draft genera propuestas de chunks, el verificador estima si la propuesta es suficientemente cercana a lo que produciria el target y, en caso afirmativo, la acepta; en caso contrario, el chunk vuelve al target de 14B. Esto reduce el numero de pasos costosos del modelo grande manteniendo la calidad del target. El LoRA esta fusionado en el draft liberado, de modo que el fichero `SelfForcing14B_Draft.pt` es autosuficiente para el draft. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de video texto-a-video (pipeline `text-to-video`), con el target Krea Realtime 14B produciendo los chunks finales.
- Aceleracion de inferencia mediante propuestas de draft y verificacion aprendida, con fallback al target cuando la propuesta no supera el criterio del verificador.
- Generacion autorregresiva de video por chunks, adecuada para secuencias de duracion extendida.
- Soporte de idioma ingles unicamente.
- No se documentan capacidades de tool calling, function calling, agentes, vision sobre imagen de entrada, audio ni modo thinking en la informacion disponible.
- No se documentan capacidades multilingues mas alla del ingles.

## Casos de uso

- Prototipado rapido de texto-a-video: usar el draft de 1.3B con el verificador para iterar sobre prompts en ingles antes de lanzar la generacion final con el target de 14B, reduciendo el coste por iteracion.
- Generacion de video de larga duracion en produccion: la naturaleza autorregresiva por chunks permite producir clips extendidos manteniendo coherencia temporal, con el verificador filtrando chunks de baja calidad.
- Reduccion de coste en pipelines de generacion de video: desplegar el par draft+verificador para absorber la mayoria de propuestas y reservar el target de 14B solo para los chunks rechazados.
- Investigacion en decodificacion especulativa para video: el par de checkpoints sirve como referencia reproducible para comparar estrategias de drafting y verificacion en modelos autorregresivos de video.
- Generacion de material audiovisual de marketing: clips cortos en ingles para redes sociales, donde la latencia reducida del esquema especulativo permite generar variantes en paralelo.
- Evaluacion de tecnicas de destilacion y forzado: comparar la calidad de chunks aceptados por el verificador frente a los generados directamente por el target, como banco de pruebas para metodos de Self-Forcing y DMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El target Krea Realtime 14B requiere una GPU de gran capacidad; el repo solo incluye draft (1.3B) y verificador, que se descargan aparte del target.
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 14B en precision completa excede la VRAM de GPUs de consumo, por lo que el target necesitara GPUs de datacenter (A100 80 GB, H100) o cuantizacion no documentada.
- El draft de 1.3B es ligero y previsiblemente cabe en GPUs de consumo, aunque no se confirma en la documentacion.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; los checkpoints son `.pt` de PyTorch y el codigo de referencia esta en el repositorio GitHub de DraftForcing.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Draft Forcing Krea Realtime 14B (este) | 14B target + 1.3B draft | no disponible | Video autorregresivo con draft especulativo y verificador aprendido | apache-2.0 | Hugging Face (draft y verificador; target aparte) |
| Krea Realtime 14B | 14B | no disponible | Video autorregresivo destilado de Wan 2.1 T2V 14B | no disponible | Hugging Face (`krea/krea-realtime-video`) |
| Self-Forcing 1.3B | 1.3B | no disponible | Video autorregresivo con DMD sobre Wan 2.1 T2V 1.3B | no disponible | Hugging Face (`gdhe17/Self-Forcing`) |
| Wan 2.1 T2V 14B | 14B | no disponible | Difusion texto-a-video | no disponible | Hugging Face (`Wan-AI/Wan2.1-T2V-14B`) |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El target Krea Realtime 14B se descarga por separado y se rige por sus propios terminos, que pueden diferir de la licencia Apache 2.0 del par draft+verificador.
- El verificador es aprendido y on-policy: su tasa de aceptacion y su comportamiento fuera de la distribucion de entrenamiento no estan documentados, lo que introduce riesgo de degradacion silenciosa de calidad.
- No se publican benchmarks, curvas de calidad frente al target ni tasas de aceptacion, por lo que no es posible cuantificar el ahorro real ni la perdida de fidelidad.
- Los checkpoints estan en `.pt`, sin variantes GGUF o cuantizadas, lo que limita el despliegue en entornos de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- Riesgo de alucinacion visual y de artefactos temporales inherente a los modelos de video generativo; no se documentan mitigaciones especificas.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Krea-Realtime-14B
- Paper (arXiv): https://arxiv.org/abs/2611.30328
- Codigo (GitHub): https://github.com/SJTU-DENG-Lab/DraftForcing
- Pesos RAVEN-H3: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3
- Modelo base Self-Forcing 1.3B: https://huggingface.co/gdhe17/Self-Forcing
- Checkpoint DMD de Self-Forcing: https://huggingface.co/gdhe17/Self-Forcing/blob/main/checkpoints/self_forcing_dmd.pt
- Wan 2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Wan 2.1 T2V 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Krea Realtime 14B: https://huggingface.co/krea/krea-realtime-video
