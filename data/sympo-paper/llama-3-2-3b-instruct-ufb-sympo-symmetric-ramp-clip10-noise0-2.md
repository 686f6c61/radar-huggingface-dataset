# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.2 es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper como artefacto de investigacion asociado al articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica SymPO con una funcion de perdida simetrica de tipo ramp sobre el conjunto HuggingFaceH4/ultrafeedback_binarized, en un escenario controlado en el que el 20% de las etiquetas de preferencia fueron invertidas aleatoriamente.

Se trata de un transformer decoder-only de 3.212.749.824 parametros (aproximadamente 3,2 mil millones), inicializado desde el checkpoint SFT del mismo grupo (sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT) y entrenado durante una unica epoca con beta = 0,1 y recorte del recompensa implicita en [-10, 10]. Su relevancia es metodologica: sirve como referencia reproducible para estudiar la robustez de algoritmos de optimizacion de politicas frente a ruido en las etiquetas, no como un modelo de proposito general optimizado para produccion.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano es de 6,4 GB en formato safetensors. La informacion disponible sobre idiomas no esta detallada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2 3B Instruct, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. Sobre esa base se aplica SymPO con la perdida simetrica "ramp", un metodo de optimizacion de preferencias disenado para ser robusto ante etiquetas ruidosas. La configuracion concreta del ajuste es: beta = 0,1, recorte de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-10, 10], 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, precision bfloat16 y semilla 0.

El conjunto de datos es HuggingFaceH4/ultrafeedback_binarized (split train_prefs). La particularidad experimental es que el 20% de los pares de preferencia fueron corrompidos: en cada par, las etiquetas chosen y rejected se intercambian de forma independiente con probabilidad 0,2 usando la semilla 0. El nombre del checkpoint codifica esta configuracion (symmetric-ramp, clip10, noise0.2). El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de Llama 3.
- Ajuste de preferencias orientado a respuestas alineadas con el conjunto UltraFeedback binarizado.
- Razonamiento y generacion de codigo heredados del modelo base Llama 3.2 3B Instruct (no verificados de forma especifica en la informacion proporcionada).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo es solo de texto).

## Casos de uso

- Investigacion reproducible sobre robustez a ruido en preferencias: el checkpoint permite replicar el experimento de SymPO con un 20% de etiquetas invertidas y comparar frente a baselines como DPO o variantes con perdidas simetricas.
- Evaluacion de metodos de optimizacion de politicas: sirve como referencia para medir como degrada o se mantiene la calidad de alineacion cuando el dataset de preferencias contiene ruido controlado.
- Estudio de la calibracion de recompensas implicitas: el recorte [-10, 10] y el valor beta = 0,1 permiten analizar el efecto del clipping en la estabilidad del entrenamiento.
- Experimentos academicos de ablacion: al compartir inicializacion con el checkpoint SFT del mismo grupo, facilita comparaciones controladas entre etapas de entrenamiento.
- Prototipado de pipelines de RLHF/DPO en entornos de investigacion: util para validar implementaciones propias de SymPO antes de escalar a modelos mayores.
- Analisis de sensibilidad al hiperparametro de ruido: el nombre del checkpoint indica noise0.2, lo que permite compararlo con otras variantes del mismo grupo si estan disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 4 bits (si se generan pesos GGUF/AWQ por cuenta propia): del orden de 2-3 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en produccion; RTX 4090 o RTX 3090 para inferencia local en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 (por ejemplo RTX 3070/4060 Ti con cuantizacion, o RTX 3080/4070 en adelante en bfloat16).
- Opciones de despliegue: transformers (soporte nativo segun la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp, Ollama o vLLM no estan declarados por el autor, aunque el formato safetensors permite convertirlos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.2 | 3,2 B | no disponible | SymPO con perdida simetrica ramp y 20% de ruido | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | no disponible en esta ficha | Instruct base de Meta | llama3.2 | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2 B | no disponible | SFT sobre UltraFeedback | llama3.2 | Hugging Face |
| Alternativas de optimizacion de preferencias sobre Llama 3.2 3B (DPO, IPO, KTO) | 3,2 B | no disponible | Distintas perdidas de preferencia | llama3.2 | no disponible en la informacion proporcionada |

La comparativa se limita a los artefactos del mismo grupo y al modelo base, ya que no se proporcionan datos de rendimiento de terceros.

## Limitaciones y advertencias

- Modelo de investigacion: entrenado con un 20% de etiquetas de preferencia invertidas de forma deliberada, por lo que su calidad de alineacion puede ser inferior a la del modelo base en uso general.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de su rendimiento.
- Riesgo de alucinacion inherente a los modelos de 3,2 B parametros; no se documenta mitigacion especifica.
- Idiomas soportados no documentados en la model card.
- Restricciones de licencia: Llama 3.2 Community License con la Acceptable Use Policy de Meta; el uso comercial esta sujeto a los terminos de dicha licencia y a la politica de uso aceptable.
- El tokenizador conserva la plantilla de chat de Llama 3; un uso sin esa plantilla puede degradar la calidad de las respuestas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- No se publican cuantizaciones oficiales; cualquier despliegue en hardware limitado requiere conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-symmetric-ramp-clip10-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
