# swmt/Rush-0.3B

## Resumen

Rush-0.3B es un modelo de lenguaje de voz (speech-language model) de tipo full-duplex, desarrollado por el usuario swmt, pensado para despliegue en el extremo (edge). Se trata de un fine-tuning del modelo base taobao-mnn/MNN-Pocket-0.3B y cuenta con 0,32B de parámetros totales, lo que lo sitúa en la categoría de modelos ultra-ligeros capaces de ejecutarse en hardware con recursos muy limitados. Su propuesta principal es ofrecer un modelo de voz conversacional con licencia Apache-2.0 al 100 %, sin restricciones de ingresos comerciales, a diferencia de alternativas como EdgeIn-Omni-2B, que emplea CC BY-NC-SA.

El modelo está orientado a aplicaciones de audio en tiempo real, con capacidades de full-duplex (escucha y habla simultáneamente) y una latencia de audio TTFT declarada de 28,47 ms en una RTX 4090, además de un "FastReflex" de 0,151 ms. El autor reporta un 52,97 % en VoiceBench Core-3 (n=4.049) y un 44,83 % en MMSU (n=3.074) con solo 320M de parámetros en el LLM, lo que lo posiciona como una alternativa ligera dentro de la familia Rush, que incluye variantes de 0,8B, 2B y 4B.

Su relevancia actual radica en la combinación de licencia permisiva, tamaño reducido (1,12 GB en BF16, 213 MB en MLX W4) y soporte de audio full-duplex, lo que facilita su integración en dispositivos con restricciones de memoria y en pipelines de voz de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-language model (full-duplex, audio + texto); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 0,32B (320M en el LLM segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (1,12 GB VRAM) y MLX W4 (213 MB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); tamano del repo 3,5 GB |

## Arquitectura y entrenamiento

La model card describe Rush-0.3B como un speech-language model full-duplex con soporte de audio y texto, construido como fine-tuning del modelo base taobao-mnn/MNN-Pocket-0.3B. No se detalla en la informacion disponible el tipo exacto de arquitectura interna (transformer, MoE, SSM o hibrida), ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO.

El autor menciona componentes asociados al proyecto, como el "Fast-Head v10.2" (0,92M de parametros, 1,7-2,7 ms, 0/5 falsos positivos de ruido), "PreEncoderTSE" y "SemanticAddresseeHead", integrados en la suite Duplex-Noise-Bench. Tambien se indica una latencia de audio TTFT de 28,47 ms en RTX 4090 y un "FastReflex" de 0,151 ms, lo que sugiere un diseno orientado a baja latencia en la deteccion de turnos de habla. No se dispone de mas detalles sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto y conversacion en ingles y chino.
- Procesamiento de audio en modo full-duplex (escucha y respuesta simultaneas).
- Modo de baja latencia con "FastReflex" (0,151 ms) y audio TTFT de 28,47 ms en RTX 4090.
- Soporte de interaccion por voz en tiempo real orientada a edge.
- Capacidades de "addressee detection" y separacion de hablante mediante SemanticAddresseeHead y PreEncoderTSE (segun la documentacion del proyecto).
- No se menciona soporte de vision, tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se menciona modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistentes de voz en dispositivos edge: el modelo, con 320M de parametros y 213 MB en MLX W4, puede ejecutarse en hardware con memoria limitada para gestionar conversaciones de voz full-duplex con baja latencia (28,47 ms de audio TTFT en RTX 4090).
- Atencion al cliente automatizada por voz: el modo full-duplex permite detectar cuando el usuario termina de hablar y responder sin turnos rigidos, adecuado para lineas de soporte en ingles y chino.
- Sistemas de interaccion manos libres en automocion o wearables: el tamano reducido y la licencia Apache-2.0 facilitan la integracion en dispositivos con restricciones de computo y sin restricciones comerciales.
- Deteccion de direccion del habla (addressee detection): los componentes SemanticAddresseeHead permiten distinguir si el usuario se dirige al sistema o a otra persona, util en entornos con multiples hablantes.
- Filtrado de ruido en pipelines de voz: la suite Duplex-Noise-Bench y el Fast-Head v10.2 (0,92M, 1,7-2,7 ms) permiten integrar deteccion de ruido con baja tasa de falsos positivos.
- Prototipado rapido de aplicaciones de voz en macOS/Apple Silicon: al estar empaquetado en libreria mlx, se puede desplegar en equipos con chips de Apple para pruebas y demos.
- Evaluacion comparativa de modelos edge: el proyecto Hardware Arena (82 chips edge x small LLMs) sugiere su uso como referencia en benchmarks de silicio edge.

## Benchmarks y rendimiento

| Modelo | Parametros | Modalidades | Licencia | OBQA-455 | Adv-520 | Core-3 (n=4.049) | VAB-765 (n=765) |
|---|---:|---|---|---:|---:|---:|---:|
| Rush-4B (v0.4.0 B3) | 4,0B | Audio+Text | Apache-2.0 | 71,65 % | 99,62 % | 71,89 % | 42,88 % (92,5 % Safety) |
| Rush-Omni-2B (v1.9) | 2,0B | Audio+Vision+Text | Apache-2.0 | 60,88 % | 98,85 % | 66,24 % | 47,55 % |
| EdgeIn-Omni-2B | 2,0B | Audio+Vision+Text | CC BY-NC-SA | 52,53 % | 99,04 % | 63,85 % | 47,80 % (95,0 % Safety) |
| Rush-0.8B (v0.2.0) | 0,85B | Audio+Text | Apache-2.0 | 36,04 % | 94,04 % | 57,88 % | 25,73 % |
| Rush-0.3B (v0.1.0) | 0,32B | Audio+Text | Apache-2.0 | 40,44 % | 73,65 % | 52,97 % | no disponible |

Ademas, la model card reporta para Rush-0.3B un 44,83 % en MMSU (n=3.074), con PT_diff == 0.0. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,12 GB en BF16; 213 MB en cuantizacion MLX W4.
- GPU recomendadas: RTX 4090 (latencia reportada de 28,47 ms de audio TTFT); por su tamano, cabe en practicamente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, con 1,12 GB en BF16 y 213 MB en W4, es compatible con tarjetas de gama baja y con Apple Silicon via MLX.
- Opciones de despliegue: libreria mlx (formato nativo del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: audio TTFT de 28,47 ms en RTX 4090; FastReflex de 0,151 ms; Fast-Head v10.2 con 1,7-2,7 ms. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Rendimiento Core-3 |
|---|---:|---|---|---|---:|
| Rush-0.3B | 0,32B | no disponible | Audio+Text | Apache-2.0 | 52,97 % |
| Rush-0.8B | 0,85B | no disponible | Audio+Text | Apache-2.0 | 57,88 % |
| Rush-Omni-2B | 2,0B | no disponible | Audio+Vision+Text | Apache-2.0 | 66,24 % |
| EdgeIn-Omni-2B | 2,0B | no disponible | Audio+Vision+Text | CC BY-NC-SA | 63,85 % |

Rush-0.3B es la variante mas ligera de la familia Rush y la unica de 0,32B en la comparativa. Frente a Rush-0.8B pierde 4,91 puntos en Core-3 pero reduce el tamano a menos de la mitad; frente a Rush-Omni-2B pierde 13,27 puntos y las capacidades de vision, a cambio de un tamano 6,25 veces menor. Su ventaja diferencial frente a EdgeIn-Omni-2B es la licencia Apache-2.0 sin restricciones comerciales, aunque este ultimo rinde mejor en Core-3 y VAB-765.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el rendimiento en Adv-520 (73,65 %) es notablemente inferior al de modelos mayores de la familia (94-99 %), lo que sugiere menor robustez ante prompts adversarios.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache-2.0, sin restricciones de uso comercial ni limite de ingresos, segun la model card.
- Caveats para produccion: el modelo esta empaquetado en libreria mlx, orientada a Apple Silicon; no se documentan rutas de despliegue en servidores Linux con CUDA (vLLM, TGI, etc.). El rendimiento reportado se ha medido en BF16 con do_sample=False, por lo que la latencia en produccion con muestreo y otros backends puede diferir.
- El modelo base (taobao-mnn/MNN-Pocket-0.3B) condiciona parte de sus capacidades; no se detallan las limitaciones heredadas.
- No se dispone de informacion sobre tool calling, agentes o capacidades multimodales mas alla de audio y texto.

## Enlaces

- Hugging Face: https://huggingface.co/swmt/Rush-0.3B
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Rush-4B: https://huggingface.co/swmt/Rush-4B
- Rush-Omni-2B: https://huggingface.co/swmt/Rush-2B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Coleccion Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Codigo y playbooks (GitHub): https://github.com/Shiyao-Huang/rush
- Hardware Arena: https://shiyao-huang.github.io/hardware-arena/
- Hardware Arena (GitHub): https://github.com/Shiyao-Huang/hardware-arena
- Duplex-Noise-Bench: https://huggingface.co/swmt/duplex-noise-bench-heads
- Duplex-Noise-Bench (GitHub): https://github.com/Shiyao-Huang/duplex-noise-bench
