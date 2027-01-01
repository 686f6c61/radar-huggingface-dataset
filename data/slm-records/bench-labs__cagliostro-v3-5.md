# SLM-Records/bench-labs__cagliostro-v3.5

## Resumen
cagliostro-v3.5 es un modelo de lenguaje causal de 146M de parametros desarrollado por bench-labs y distribuido en el Hub a traves de la organizacion SLM-Records. Se trata de un checkpoint final de cagliostro-v3 al que se le aplico una fase adicional corta de post-entrenamiento centrada en texto instructivo y de tipo libro de texto (Cosmopedia, WikiHow, FineMath, OpenMathInstruct-2), lo que eleva el total de tokens vistos a 75.39B. Su arquitectura es decoder-only tipo transformer, con tokenizer y arquitectura identicos a los de v3, y esta pensado para comparativas de modelos pequenos (sub-150M) y para investigacion sobre eficiencia en entrenamiento.

El modelo resuelve un problema concreto: mostrar hasta donde se puede llevar el rendimiento de un LM de 146M con un presupuesto de computo muy reducido (75B tokens frente a los 2T de SmolLM2-135M o los 600B de SmolLM-135M). Pese a esa diferencia de escala, en la metrica Intelligence Index de la Open SLM Leaderboard obtiene 24.49, ligeramente por encima de SmolLM2-135M (23.95) segun las cifras publicadas por el tablero. Es relevante ahora porque la propia model card documenta con rigor metodologico (bootstrap emparejado con intervalo de confianza al 95%) que la ventaja de 0.36-0.54 puntos sobre SmolLM2-135M no es concluyente con esos cinco benchmarks, lo que lo convierte en un caso practico de como publicar resultados honestos para modelos de juguete.

La licencia Apache 2.0 y el tamano reducido (0.6 GB de repo en float32) permiten descargarlo y ejecutarlo en hardware muy modesto, lo que facilita la reproducibilidad de resultados y las comparativas academicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), con configuracion personalizada (custom_code) |
| Parametros totales | 146.352.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en float32; admite cuantizacion posterior por via de llama.cpp, vLLM, etc., aunque no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.6 GB) |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only de 146M de parametros, la misma que cagliostro-v3 y con el mismo tokenizer. La model card no detalla la profundidad, el numero de cabezas de atencion, la dimension del hidden state ni la longitud de contexto soportada. El modelo es la continuacion del checkpoint de cagliostro-v3 en el paso 762.939 (incluyendo el estado de AdamW), sobre el que se hicieron 4.000 pasos adicionales a 98.304 tokens por paso, lo que suma 0,39B de tokens adicionales para un total de 75,39B.

El entrenamiento de esa fase final se hizo con AdamW (weight decay 0,01), learning rate con warmup en 200 pasos hasta 3e-4 y posterior decaimiento coseno hasta cero; el pico de learning rate es una decima parte del 3e-3 usado en v3. La mezcla de datos de la fase final fue: Cosmopedia v1 (tutoriales WikiHow), 30%; FineWeb-Edu deduplicado, 20,35%; Cosmopedia v1 (libros de texto de OpenStax, Khan Academy y Stanford), 15%; Cosmopedia v2, 13,75%; FineMath 3+, 8,25%; OpenMathInstruct-2, 7,15%; SmolTalk, 2,75%; y DCLM-Baseline, 2,75%. Las seis ultimas filas son la mezcla de cooldown de v3 escalada al 55%, mientras que las dos primeras son datos nuevos (WikiHow se vio aproximadamente 0,7 veces y el segmento de libros de texto corresponde a los primeros 150M tokens de esos subconjuntos).

La fase de post-entrenamiento se realizo sobre una unica GPU RTX PRO 6000 Blackwell en unos 41 minutos a 162.000 tokens por segundo. El autor evaluo seis recetas (SmolTalk puro, mezcla de cooldown de v3, y variantes con WikiHow y libros de texto en dos semillas) y fijo ex ante los criterios de seleccion antes de terminar las carreras: superar 27,13 en el Index de la leaderboard, vencer a SmolLM2-135M remuestreado en el mismo harness, y obtener un intervalo de confianza del 95% en el bootstrap emparejado por encima de cero frente a v3; ademas, una segunda semilla del mismo recipe debia superar 27,13. Solo la receta WikiHow + libros de texto cumplio todos los criterios en ambas semillas.

## Capacidades
- Generacion de texto autoregresiva en ingles para tareas base (no se trata de un modelo instruct; existe una variante chat separada llamada cagliostro-v3.5-chat).
- Modelo base, sin hardening de seguridad por alineamiento; se espera que se utilice como punto de partida o en evaluaciones de few-shot/zero-shot.
- Razonamiento aritmetico basico y compresion de texto, medido por los benchmarks ArithMark-3, HellaSwag, ARC-Easy/Challenge y PIQA.
- Capacidad matematica reforzada por la mezcla de FineMath 3+ y OpenMathInstruct-2 en la fase final.
- Capacidad de seguir instrucciones muy limitada en esta variante base; dicha capacidad se delega a la variante chat.
- Soporte multilingue: solo ingles (en), segun la model card y los metadatos del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso
- Investigacion sobre eficiencia en entrenamiento de modelos pequenos: comparar la curva de perdida y los benchmarks de un modelo de 146M entrenado con 75B tokens frente a baselines mucho mas costosos. La model card publica el loss curve y los pasos detallados, lo que facilita reproducir el analisis.
- Punto de partida para fine-tuning con recursos limitados: al ser un base model Apache 2.0 de 0.6 GB en float32, cabe en cualquier GPU consumer (incluso en 8GB) y se puede afinar en una unica tarjeta con datos propios del dominio. La variante chat publicada demuestra que un epoch de SFT sobre smol-smoltalk es suficiente para obtener un asistente conversacional basico.
- Evaluacion de harness y leaderboards: usar el modelo como caso de control para validar pipelines de lm-evaluation-harness, scripts de ArithMark, metricas de bootstrap emparejado y formulas de Indices compuestos. La model card documenta tanto la formula del Index al publicarse como la del Intelligence Index actual.
- Generacion de texto y completado en entornos embebidos o CPU-only: 146M de parametros y 0.6 GB de pesos en float32 permiten inferencia en portatiles y edge devices sin GPU dedicada, util para prototipos de autocompletado y tareas de baja latencia en ingles.
- Generacion de tutoriales y texto didactico en ingles: la fase final se entreno intencionadamente con WikiHow, Cosmopedia (tutoriales y libros de texto de OpenStax/Khan Academy/Stanford) y FineWeb-Edu, por lo que el modelo es razonable como generador de material educativo basico. No es un asistente conversacional sin fine-tuning adicional.
- Estudio de alineamiento y sesgos en modelos base: al ser un base model sin SFT, sirve para analizar el comportamiento "crudo" de un LM pequeno y comparar el impacto de SFT en el comportamiento (por ejemplo, frente a la variante chat que "cierra sus propios turnos").
- Educacion e investigacion en NLP: dado que la model card detalla los seis experimentos de post-entrenamiento, el autor lo utiliza como material de referencia para explicar buenas practicas de seleccion de recipes basadas en intervalos de confianza.

## Benchmarks y rendimiento
Zero-shot, medido con lm-evaluation-harness y el script de ArithMark-3 sobre los pesos float32 del repositorio:

| Benchmark | Metrica | Puntuacion |
|---|---|---:|
| HellaSwag | acc_norm | 43,41 |
| ARC-Easy | acc_norm | 53,75 |
| ARC-Challenge | acc_norm | 29,35 |
| PIQA | acc_norm | 68,06 |
| ArithMark-3 | acc_norm | 45,30 |
| Open SLM Index al publicarse | - | 27,49 |
| ArithMark-4 (medido por el equipo de la leaderboard) | acc_norm | 34,12 |
| Intelligence Index actual | - | 24,49 |

Comparativa publicada por el autor usando las cifras de la Open SLM Leaderboard:

| Modelo | Parametros | Tokens | Index al publicarse | Intelligence Index actual |
|---|---:|---:|---:|---:|
| cagliostro-v3.5 | 146M | 75,4B | 27,49 | 24,49 |
| SmolLM2-135M | 135M | 2T | 27,13 | 23,95 |
| cagliostro-v3 | 146M | 75B | 26,55 | 23,90 |
| SmolLM-135M | 135M | 600B | 25,74 | 23,18 |
| GPT-X2.5-135M | 135M | 75B | 25,17 | 22,37 |
| Haidass1.5-143M | 143M | 400B | 25,07 | 22,05 |

Advertencia del propio autor: re-evaluado con el mismo harness, SmolLM2-135M obtiene 27,01 frente a cagliostro-v3.5, una diferencia de 0,48, pero el intervalo de confianza al 95% del bootstrap emparejado es [-0,82; +1,75]. En puntos es primero, pero los dos modelos no se distinguen con confianza en esos cinco benchmarks; el autor no reclama mas que eso. Las ganancias de v3 a v3.5 son basicamente ArithMark-3 (+2,6 puntos) y HellaSwag (+0,9); ARC-Easy cae alrededor de un punto, y el autor atribuye la caida a la fase extra de learning rate bajo, no a los datos nuevos (ocurre tambien en v3 entrenado igual con su propia mezcla de cooldown).

## Requisitos de hardware
- VRAM para inferencia: con pesos en float32, 146,352M parametros ocupan aproximadamente 0,59 GB mas el overhead del runtime; en fp16/bf16 puede reducirse a unos 0,3 GB; no se han publicado mediciones de VRAM por cuantizacion.
- GPU recomendadas: la model card cita una RTX PRO 6000 Blackwell para su fase de post-entrenamiento (41 minutos a 162.000 tokens por segundo); para inferencia basta una GPU consumer como RTX 3060, RTX 4060, RTX 4090 o incluso GPU integrada con 2GB de VRAM, y en CPU es practicable dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; no se ha documentado el requisito minimo formal.
- Opciones de despliegue: la model card solo cita la libreria transformers; no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI. El repo es safetensors sin formatos cuantizados publicados, por lo que desplegarlo en llama.cpp o similar requeriria conversion previa.
- Latencia y throughput: el autor informa de 162.000 tokens/segundo durante el entrenamiento en una RTX PRO 6000 Blackwell; no se publican latencias ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Contexto | Licencia | Intelligence Index (leaderboard) |
|---|---:|---:|---|---|---:|
| cagliostro-v3.5 | 146M | 75,4B | no disponible | Apache 2.0 | 24,49 |
| SmolLM2-135M | 135M | 2T | no disponible | Apache 2.0 (segun modelo original) | 23,95 |
| SmolLM-135M | 135M | 600B | no disponible | Apache 2.0 (segun modelo original) | 23,18 |
| cagliostro-v3 | 146M | 75B | no disponible | Apache 2.0 | 23,90 |

Ninguna de estas cifras de contexto se proporciona en la informacion disponible, por lo que no se puede comparar la ventana de contexto. La comparativa de rendimiento se limita a los datos publicados por el autor de cagliostro-v3.5; otras alternativas sub-150M del ecosistema (GPT-X2.5-135M, Haidass1.5-143M) aparecen en la tabla de la seccion de benchmarks con sus datos de tokens e Index.

## Limitaciones y advertencias
- Es un modelo base: no sigue instrucciones, no cierra turnos de forma consistente ni respeta system prompts; para uso conversacional es necesario el fine-tuning (existe cagliostro-v3.5-chat como referencia).
- Solo ingles: no hay capacidad multilingue documentada.
- Ventaja sobre SmolLM2-135M estadisticamente no concluyente: el propio autor indica un intervalo de confianza del 95% de [-0,82, +1,75] en el bootstrap emparejado, de modo que las diferencias de 0,36-0,54 en el Index no deben presentarse como una superioridad solida.
- Riesgo alto de alucinacion: los modelos de 146M entrenados con 75B tokens tienen una cobertura factual muy limitada, y la falta de RLHF/DPO puede favorecer respuestas plausibles pero falsas. No hay filtros de seguridad documentados.
- Sesgos: no se ha publicado analisis de sesgos en la informacion disponible; dado que el conjunto de datos incluye DCLM-Baseline, FineWeb-Edu y Cosmopedia, cabe esperar sesgos derivados del corpus web filtrado, pero no esta cuantificado.
- Limitaciones de contexto: la model card no especifica la longitud de contexto soportada, ni si se ha usado alguna tecnica de extension (RoPE scaling, etc.).
- Datos duplicados o poco documentados: la model card no describe la arquitectura en detalle (capas, cabezas, dimension del hidden size) ni el tokenizer, por lo que reproducir el modelo desde cero no es posible con la informacion publicada.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad de filtrado de contenido y alineamiento de seguridad recae en el usuario.
- Repositorio reciente (subido y actualizado el 2026-12-31): cero descargas y cero likes en el momento de la consulta, sin comunidad ni issues publicos; no hay evidencia de uso en produccion ni de validacion independiente.
- Requiere custom_code: la configuracion usa codigo personalizado de la libreria transformers, lo que implica dependencias no estandar y posibles problemas de mantenimiento futuro.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/SLM-Records/bench-labs__cagliostro-v3.5
- Variante chat: https://huggingface.co/bench-labs/cagliostro-v3.5-chat
- Modelo base original: https://huggingface.co/bench-labs/cagliostro-v3
- Open SLM Leaderboard (Space): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Video demostrativo en la model card: https://huggingface.co/bench-labs/cagliostro-v3.5/resolve/main/cagliostro-v3.5.mp4
- Datasets citados: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
