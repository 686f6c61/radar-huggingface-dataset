# Quazim0t0/On-Fly-Jev

## Resumen

On-Fly-Jev es un modelo de clasificación de texto de tipo "decisiones tipadas" construido sobre un tronco de red neuronal de picos (SNN) inspirado en el conectoma de la mosca de la fruta. Lo desarrolla Quazim0t0 y su propuesta es poco convencional: en lugar de generar texto, recibe un estado (texto o JSON) junto con preguntas tipadas (`choice`, `score`, `noul`) y devuelve probabilidades calibradas en un único pase hacia delante. No hay decodificación autoregresiva ni generación de tokens.

El tronco, FlyNeuron-SNN-96M, tiene 96 millones de parámetros y cada unidad es una copia de una de las 100 neuronas reales del conectoma MaleCNS v1.0 de Janelia / Google. Sobre ese tronco se aplica un merge 50/50 de dos checkpoints de la misma línea de desarrollo: el mejor FlyNeuron-Jev previo y ese mismo modelo tras dos épocas adicionales sobre la nueva mezcla de datos. El resultado es un modelo de 2,0 GB en el repositorio, licencia Apache 2.0, pensado para investigación.

Su relevancia es fundamentalmente metodológica y de eficiencia: alcanza unas 137 decisiones por segundo con una latencia p50 de 7,3 ms por decisión, lo que lo sitúa como la opción más rápida de su grupo de comparación y con el mejor ECE (0,045). Es el segundo modelo de la familia Jev del autor, tras Byrne-Jev, y está orientado explícitamente a velocidad manteniendo calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de picos (SNN) con tronco FlyNeuron-SNN-96M; unidades copiadas de 100 neuronas del conectoma de Drosophila (Janelia / Google MaleCNS v1.0); cabeceras de decisión tipada |
| Parametros totales | 96M (tronco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp32 en los experimentos reportados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una red neuronal de picos cuyo tronco replica, unidad a unidad, 100 neuronas reales del conectoma MaleCNS v1.0 de la mosca de la fruta. Sobre ese tronco se montan cabeceras de decisión tipada que responden a preguntas de tipo `choice` (elección entre opciones), `score` (puntuación) y `noul` (probabilidad de etiqueta en clasificación multi-etiqueta). Cada respuesta se produce en un único pase hacia delante, sin generación.

El checkpoint final es un promedio de pesos 50/50 entre el mejor FlyNeuron-Jev previo y ese modelo tras dos épocas adicionales sobre la mezcla nueva de datos. Los conjuntos de datos declarados son LocalLLaMA/typed-decisions, ZefanCai/Open-Jev y openai/gsm8k. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal; la innovación declarada es la propia arquitectura SNN basada en conectoma y el esquema de merge.

## Capacidades

- Clasificación y decisión tipada: responde preguntas `choice`, `score` y `noul` sobre un estado de entrada en texto o JSON.
- Salida de probabilidades calibradas en un único pase hacia delante, sin generación de texto.
- Clasificación multi-etiqueta: una pregunta sí/no por cada etiqueta candidata (por ejemplo `product_area`, `aspects`, `genres`); una etiqueta cuenta cuando `noul` >= 0,5.
- Procesamiento de estados estructurados en JSON, lo que permite integrarlo en bucles de juego o sistemas de agentes.
- Control de agentes en entornos: demostrado en ViZDoom, donde el estado del juego entra como JSON y el modelo elige la acción.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión, audio y tool calling: no disponibles.

## Casos de uso

- Toma de decisiones en bucles de juego o simulación: el modelo consume el estado del entorno como JSON y devuelve una acción por tick; en ViZDoom logra 23,4 ms por decisión incluyendo E/S del juego, lo que permite unos 43 decisiones por segundo en un bucle en vivo.
- Enrutamiento de tickets y correos: con cabeceras de dos y tres vías (`ticket_route`, `email_triage`, `agent_handoff`) obtiene precisión por encima del azar y latencias de milisegundos, adecuado para triaje en tiempo real dentro de un pipeline de soporte.
- Clasificación de sentimiento y reseñas: las cabeceras `review_sentiment` y `restaurant_review` alcanzan precisiones de 0,440 y 0,330 respectivamente, útiles para etiquetado masivo de reseñas con requisitos de latencia estrictos.
- Moderación y etiquetado de pantalla: la cabecera `screen_tags` (0,290) permite anotar contenido de forma aproximada y muy rápida cuando el coste por decisión es el factor limitante.
- Filtrado previo en pipelines de datos: con 137 decisiones por segundo en GPU y 4 por segundo en CPU, sirve para prefiltrar grandes corpus antes de pasarlos a modelos mayores y más caros.
- Investigación en neurociencia computacional: al estar construido sobre neuronas reales del conectoma de Drosophila, permite experimentar con arquitecturas SNN biológicamente inspiradas y comparar su calibración frente a transformers convencionales.
- Evaluación de calibración en producción: su ECE de 0,045 lo hace apto para sistemas donde las probabilidades se usan directamente como umbrales o para estimar incertidumbre.

## Benchmarks y rendimiento

Split de test de typed-decisions (400 casos, 2.000 decisiones, 5 preguntas por caso, GPU local):

| Modelo | Parametros | Accuracy | Soft acc. | Brier ↓ | ECE ↓ | ms / caso (p50) | Decisiones / s |
|---|---|---|---|---|---|---|---|
| On-Fly-Jev (spiking) | 96M | 0,666 | 0,528 | 0,132 | 0,045 | 36,6 | ~137 |
| Byrne-Jev | 70M | 0,630 | 0,509 | 0,134 | 0,045 | 110,7 | ~45 |
| TypeSafe Jev 1.13.0 | no disponible | 0,727 | 0,580 | 0,148 | 0,144 | 710 | ~7 |
| ModernBERT-base (especialista) | 149M | 0,646 | 0,542 | 0,119 | 0,179 | 349 | ~14 |
| Laya typed-decisions (fine-tuned) | 421M | 0,766 | 0,471 | no disponible | no disponible | no disponible | no disponible |
| Teacher self-agreement (techo) | no disponible | 0,735 | no disponible | no disponible | no disponible | no disponible | no disponible |

En el split de desarrollo de fastino/fast-decisions (100 filas x 17 dominios, 2.900 cabeceras), con GPU en bf16, la precisión global es del 24,6 % y la latencia p50 por fila de 22,7 ms (p95 42,5 ms). En CPU (i5-12600KF, fp32, 10 hilos) la precisión es del 25,0 % con p50 de 167,7-174,4 ms y p95 de 977,9-984,5 ms, unas 4 decisiones por segundo y 2.103 MB de RSS en pico. Las cabeceras de conjuntos de etiquetas amplios (support_intent 0,040, support_topic 0,050, document_type 0,080) quedan cerca del azar, mientras que las de dos y tres vías son las que superan claramente ese umbral. En las 10 fuentes públicas reservadas, Byrne-Jev es superior (media 0,746 frente a 0,682).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 96M de parámetros, en bf16 el peso ronda los 0,2 GB y en fp32 unos 0,4 GB, pero el repositorio ocupa 2,0 GB y el RSS en CPU medido es de 2.103 MB.
- GPU: los datos de velocidad se obtuvieron en GPU local con CUDA y bf16; no se especifica el modelo de GPU empleado.
- Consumer GPU: por tamaño de parámetros cabría en cualquier GPU de consumo con al menos 2-4 GB de memoria libre, aunque no se aportan mediciones en ese hardware.
- CPU: funciona en CPU; medido en un Intel Core i5-12600KF con PyTorch fp32 y 10 hilos, con p50 de 167,7 ms por decisión en el peor caso multi-etiqueta.
- Despliegue: PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~137 decisiones/s en GPU (7,3 ms p50 por decisión, 36,6 ms p50 por caso de 5 decisiones), ~43 decisiones/s en el bucle de ViZDoom, ~4 decisiones/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Accuracy | ECE ↓ | ms / caso (p50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| On-Fly-Jev | 96M | 0,666 | 0,045 | 36,6 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Byrne-Jev | 70M | 0,630 | 0,045 | 110,7 | no disponible | Pesos abiertos en Hugging Face |
| TypeSafe Jev 1.13.0 | no disponible | 0,727 | 0,144 | 710 | no disponible | API alojada (la latencia incluye red) |
| ModernBERT-base | 149M | 0,646 | 0,179 | 349 | no disponible | Pesos abiertos |
| Laya typed-decisions | 421M | 0,766 | no disponible | no disponible | no disponible | Fine-tuned, sin datos de calibración ni velocidad |

On-Fly-Jev es unas 19 veces más rápido que TypeSafe Jev, 9,5 veces más rápido que ModernBERT-base y 3 veces más rápido que Byrne-Jev por caso. En precisión supera a ModernBERT-base y Byrne-Jev, pero queda por debajo de TypeSafe Jev y Laya, que son mayores o alojados.

## Limitaciones y advertencias

- Precisión modesta: 0,666 de accuracy frente a 0,727 de TypeSafe Jev y 0,766 de Laya; no es adecuado como clasificador de alta precisión sin revisión humana.
- Cabeceras de etiquetas amplias cerca del azar: en fastino/fast-decisions, support_intent (0,040), support_topic (0,050) y document_type (0,080) no son utilizables en producción.
- Generalización limitada: en las 10 fuentes públicas reservadas rinde peor que Byrne-Jev (0,682 frente a 0,746).
- Modelo de investigación: el autor lo presenta como trabajo experimental, sin garantías de robustez en dominios no cubiertos por los datos de entrenamiento.
- Idiomas soportados no documentados: no hay evidencia de cobertura multilingüe.
- Longitud de contexto no documentada: no se puede asumir una ventana amplia para estados de entrada largos.
- Sin generación de texto: no sirve para tareas generativas, resumen, diálogo abierto ni razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero la falta de datos sobre sesgos y evaluación en dominios sensibles exige auditoría previa.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de decisiones erróneas con probabilidad alta en cabeceras poco entrenadas.
- Rendimiento en CPU muy variable y sensible a la carga del sistema: las mediciones p95 se disparan hasta casi 1 segundo en cabeceras multi-etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quazim0t0/On-Fly-Jev
- Modelo previo Byrne-Jev: https://huggingface.co/Quazim0t0/Byrne-Jev-79M
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset ZefanCai/Open-Jev: https://huggingface.co/datasets/ZefanCai/Open-Jev
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Vídeo de demostración en ViZDoom (deadly corridor, e2): https://huggingface.co/Quazim0t0/On-Fly-Jev/resolve/main/videos/flyneuron-jev_deadly_corridor_e2_20260927-0650.mp4
- Vídeo de demostración en ViZDoom (deadly corridor, e1): https://huggingface.co/Quazim0t0/On-Fly-Jev/resolve/main/videos/flyneuron-jev_deadly_corridor_e1_20260927-0650.mp4
