# SJTU-DENG-Lab/Draft_Forcing_Raven-H3

## Resumen

Draft Forcing for RAVEN-H3 es un par de checkpoints publicados por el laboratorio SJTU-DENG-Lab que implementa generación especulativa entre distintas arquitecturas (cross-backbone) para generación de vídeo autorregresiva. El sistema combina un modelo borrador (draft) de 1,3B parámetros, afinado con LoRA sobre Self-Forcing 1.3B, con un verificador aprendido que decide qué propuestas del borrador son aceptables y cuáles deben devolverse al modelo objetivo. El modelo objetivo es RAVEN-H3, basado en MiniMax-H3 Base FL2VA con el LoRA de streaming de 4 NFE de los autores de RAVEN, que permanece congelado.

La relevancia del trabajo está en trasladar el paradigma de decodificación especulativa, habitual en modelos de lenguaje, al terreno de la generación de vídeo autorregresiva: en lugar de ejecutar el modelo grande en cada chunk, un borrador ligero propone el siguiente fragmento leyendo características cacheadas del objetivo, y un verificador entrenado (Anchor Gap verifier) filtra las propuestas inciertas. Esto ataca directamente el coste computacional de la inferencia de vídeo, donde cada paso implica decodificación iterativa sobre latentes.

El checkpoint liberado funciona en modo solo vídeo y se distribuye bajo licencia Apache 2.0, con pesos en formato PyTorch (.pt) y un tamaño de repositorio de 4,5 GB. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Generación de vídeo autorregresiva con decodificación especulativa cross-backbone: borrador (draft) + verificador aprendido sobre objetivo congelado |
| Parámetros totales | 1,3B en el modelo borrador; parámetros del objetivo RAVEN-H3 no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints en punto flotante .pt; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (los modelos y adaptadores descargados por separado se rigen por sus términos upstream) |
| Formato de pesos | PyTorch (.pt): RAVEN-H3_Draft.pt y RAVEN-H3_Verifier.pt |

## Arquitectura y entrenamiento

El sistema se articula en tres piezas. El borrador es un Self-Forcing 1.3B (checkpoint DMD) afinado con LoRA por los autores de Draft Forcing, que incorpora fusión de características del objetivo y un mapeador latente Sol congelado embebido. El objetivo es RAVEN-H3, formado por MiniMax-H3 Base FL2VA más el LoRA de streaming de 4 NFE de los autores de RAVEN, y permanece congelado durante todo el proceso. El tercer componente es un verificador aprendido de Anchor Gap, entrenado sobre rollouts especulativos generados por este mismo borrador y su objetivo.

La innovación central es la generación especulativa entre arquitecturas distintas: el borrador lee características cacheadas del objetivo y propone el siguiente chunk, y el verificador enruta las propuestas inciertas de vuelta al objetivo. La cadena de dependencias es relevante para reproducir el sistema: Self-Forcing 1.3B se apoya en Wan 2.1 T2V 1.3B, mientras que el objetivo se construye sobre MiniMax-H3. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en modo solo vídeo.
- Generación de vídeo autorregresiva por chunks con decodificación especulativa.
- Propuesta de chunks por parte de un borrador ligero de 1,3B con fusión de características del objetivo.
- Verificación aprendida de propuestas mediante Anchor Gap, con enrutado de casos inciertos al modelo objetivo.
- Aceleración de inferencia respecto a ejecutar el objetivo completo en cada paso (beneficio cualitativo del paradigma; sin cifras publicadas).
- Soporte multilingüe limitado al inglés.
- No se documentan tool calling, function calling, capacidades de agente ni modo de razonamiento explícito.

## Casos de uso

- Prototipado rápido de vídeo generativo: el borrador de 1,3B permite iterar sobre prompts y estilos con un coste muy inferior al del objetivo completo, antes de lanzar la generación final verificada.
- Investigación en decodificación especulativa: el par draft/verifier sirve como banco de pruebas reproducible para estudiar aceptación de propuestas y tasas de rechazo en modelos de vídeo.
- Generación de vídeo por streaming: el objetivo incorpora el LoRA de streaming de 4 NFE, lo que encaja con escenarios de generación continua de fragmentos donde la latencia por chunk es crítica.
- Producción de clips cortos para previsualización: útil en pipelines de previsualización de anuncios o storyboards donde se necesita vídeo aproximado antes del render final.
- Evaluación comparativa de verificadores: el Anchor Gap verifier permite medir el equilibrio entre velocidad y fidelidad al sustituir el objetivo por el borrador en distinto grado.
- Docencia y divulgación: la separación clara entre borrador, mapeador latente y verificador facilita explicar el paradigma especulativo con un caso de vídeo real.
- Integración en investigación académica sobre eficiencia: punto de partida para extender la técnica a otros backbones de vídeo, dado que el diseño es cross-backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: el checkpoint pesa 4,5 GB en el repositorio; en FP16 el borrador de 1,3B ocupa aproximadamente 2,6 GB solo en pesos, más el mapeador latente Sol congelado y las características cacheadas del objetivo.
- El objetivo RAVEN-H3 (MiniMax-H3 Base FL2VA más LoRA de streaming) requiere ejecutarse en paralelo o estar disponible para el enrutado del verificador; su huella de VRAM no está documentada en la información disponible.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del objetivo, se espera necesitar GPU de centro de datos (A100, H100) para el pipeline completo, y GPU consumer de gama alta (RTX 4090, 24 GB) posiblemente solo para el borrador.
- No se confirma que el pipeline completo quepa en GPU consumer.
- Opciones de despliegue: el autor indica que se usa el cargador de checkpoints de Draft Forcing para borrador, mapeador y verificador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Draft Forcing for RAVEN-H3 | 1,3B (borrador) + objetivo no disponible | No disponible | Especulativo cross-backbone sobre RAVEN-H3 | Apache 2.0 | Hugging Face (SJTU-DENG-Lab) |
| Self-Forcing 1.3B | 1,3B | No disponible | Generación de vídeo autorregresiva (base del borrador) | No disponible en la información | Hugging Face (gdhe17) |
| Wan 2.1 T2V 1.3B | 1,3B | No disponible | Text-to-video | No disponible en la información | Hugging Face (Wan-AI) |
| Draft Forcing Krea-Realtime-14B | 14B (objetivo) | No disponible | Especulativo con objetivo Krea Realtime | No disponible en la información | Hugging Face (SJTU-DENG-Lab) |

La comparación con alternativas de la misma categoría (generación de vídeo especulativa) se limita al release hermano de Krea Realtime 14B del mismo laboratorio; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modo solo vídeo: este release no cubre audio ni otras modalidades.
- Idioma limitado al inglés en la metadata del modelo.
- El sistema depende de varios componentes descargados por separado (Self-Forcing, Wan 2.1, MiniMax-H3, LoRA de streaming de RAVEN), cada uno con sus propios términos de licencia; la Apache 2.0 del release no cubre esos componentes upstream.
- El verificador puede enrutar propuestas al objetivo, lo que reduce la aceleración efectiva en escenarios de alta incertidumbre; no se publican tasas de aceptación.
- Riesgo de degradación de calidad en los chunks aceptados por el borrador frente a la generación con el objetivo completo; no cuantificado en la información disponible.
- Sin benchmarks publicados: no es posible validar afirmaciones de calidad o velocidad frente a alternativas.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; madurez de producción no demostrada.
- No se documentan sesgos conocidos, riesgo de alucinación visual ni limitaciones de contexto; deben asumirse los del objetivo subyacente.
- La fecha de creación del repositorio (2026-12-06) y el identificador arXiv 2611.30328 deben verificarse antes de citar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3
- Paper (arXiv): https://arxiv.org/abs/2611.30328
- Código (GitHub): https://github.com/SJTU-DENG-Lab/DraftForcing
- Checkpoint hermano Krea Realtime 14B: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Krea-Realtime-14B
- Modelo base Self-Forcing 1.3B: https://huggingface.co/gdhe17/Self-Forcing
- Checkpoint DMD de Self-Forcing: https://huggingface.co/gdhe17/Self-Forcing/blob/main/checkpoints/self_forcing_dmd.pt
- Wan 2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- LoRA de streaming 4 NFE de RAVEN: https://huggingface.co/mvp-lab/MiniMax-H3-RAVEN-Streaming-LoRA
- MiniMax-H3 Base FL2VA: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/main/FL2VA
- Pesos del borrador: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3/blob/main/RAVEN-H3_Draft.pt
- Pesos del verificador: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3/blob/main/RAVEN-H3_Verifier.pt
