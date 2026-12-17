# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.4 es un ajuste fino de investigación de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario sympo-paper como artefacto reproducible del artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica rDPO (una variante robusta de DPO para preferencias ruidosas) sobre el conjunto de datos Alpaca comparison de GPT-4-LLM, en el que se invirtieron aleatoriamente el 40 % de las etiquetas de preferencia (tasa de ruido ε = 0,4).

El modelo parte del checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT y se entrena durante 1 época con β = 0,1, learning rate 5e-6, batch size 64 y precisión bfloat16. Su interés no es el rendimiento de propósito general, sino servir de evidencia empírica de que las pérdidas simétricas permiten optimizar políticas de forma fiable cuando las preferencias contienen ruido de etiqueta, un escenario habitual en datos anotados por humanos o por LLM juez.

Con 3.212.749.824 parámetros y pesos en safetensors (repo de 6,4 GB), es un modelo pequeño orientado a experimentación académica, no a despliegue en producción. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2 3B Instruct, no confirmada aquí) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con tokenizador y plantilla de chat de Llama 3. El ajuste se realiza en dos etapas: primero un SFT sobre instrucciones Alpaca (checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT) y después una optimización de preferencias con rDPO.

Los datos de preferencia proceden de `comparison_data_v2.json` de GPT-4-LLM: tres respuestas de modelos distintos a cada instrucción Alpaca, puntuadas por GPT-4, formando pares con la respuesta mejor y la peor (descartando empates). Se reservan 2.000 prompts como test. Sobre el conjunto de entrenamiento se invirtieron aleatoriamente el 40 % de las etiquetas (chosen y rejected intercambiados con probabilidad 0,4, semilla 0), y el método rDPO se configura con ε = 0,4 para corregir ese ruido.

Hiperparámetros: 1 época, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud máxima 512 tokens (prompt máximo 256), precisión bfloat16, semilla 0. La innovación técnica destacable es el uso de pérdidas simétricas en la optimización de política para tolerar preferencias ruidosas, en lugar de DPO estándar.

## Capacidades

- Generación de texto conversacional en formato chat de Llama 3 (plantilla preservada en el tokenizador).
- Razonamiento básico e instrucciones de propósito general heredadas de Llama 3.2 3B Instruct.
- Generación de código y matemáticas a nivel de un modelo de 3B, sin datos específicos publicados.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la model card).
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- Uso previsto como artefacto de investigación para reproducir experimentos de SymPO.

## Casos de uso

- Reproducción de experimentos académicos: ejecutar `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.4 ...` dentro del código de SymPO para comparar rDPO frente a DPO estándar bajo ruido de etiqueta del 40 %.
- Estudio de robustez al ruido en preferencias: usar este checkpoint como línea base empírica en trabajos sobre aprendizaje por preferencias con anotadores ruidosos o jueces LLM imperfectos.
- Evaluación de pérdidas simétricas: servir de referencia para validar implementaciones de rDPO con β = 0,1 y ε = 0,4 sobre el split de test de 2.000 prompts de Alpaca.
- Ajuste fino posterior controlado: partir de este modelo para experimentos que requieran una política ya entrenada sobre preferencias ruidosas, por ejemplo para estudiar la calibración del modelo tras la optimización.
- Docencia y formación: ilustrar en cursos de alineación de LLM cómo se comporta un modelo de 3B tras SFT + rDPO con ruido, con código y datos reproducibles.
- Inferencia ligera en entornos de investigación: al ser un modelo de 3,2 B en bfloat16, puede cargarse con `transformers` en una GPU de gama media para generar respuestas de prueba con la plantilla de chat de Llama 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos ocupan aproximadamente 6,4 GB, por lo que se necesitan del orden de 7-8 GB de VRAM incluyendo caché de activaciones para secuencias cortas; en cuantización de 8 bits o 4 bits (no publicada, pero aplicable con herramientas externas) bajaría a rangos aproximados de 4 GB y 2-3 GB respectivamente.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, encaja en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090, y en GPUs de datacenter como A100 o H100 sin necesidad de paralelismo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bfloat16; con cuantización de 4 bits, en tarjetas de 4-6 GB.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference y endpoints compatibles (según los tags del Hub). No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.4 | 3,21 B | no disponible | SFT Alpaca + rDPO con 40 % de ruido | Llama 3.2 Community License | Hugging Face (0 descargas, 0 likes) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | no disponible (mismo backbone 3B) | no disponible | SFT Alpaca | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B (según backbone) | no disponible en esta ficha | Instruct base de Meta | Llama 3.2 Community License | Hugging Face |
| DPO estándar sobre Alpaca comparison | no disponible | no disponible | DPO sin corrección de ruido | no disponible | no disponible (no se referencia un checkpoint concreto) |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados en la información proporcionada para ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- Entrenado sobre preferencias con un 40 % de etiquetas invertidas: aunque rDPO está diseñado para corregir ese ruido, el checkpoint puede presentar sesgos de preferencia derivados del conjunto Alpaca comparison y del juez GPT-4 que puntuó las respuestas.
- Riesgo de alucinación propio de un modelo de 3B ajustado con datos sintéticos de GPT-4; no se han publicado evaluaciones de fidelidad.
- Longitud máxima de entrenamiento de 512 tokens (prompt máximo 256): el comportamiento más allá de esa longitud no está validado en este ajuste.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingüe.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial está permitido bajo esas condiciones, pero requiere cumplir sus términos (incluida la atribución "Built with Llama").
- No se documentan soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.
- Los pesos se publican solo en safetensors/bfloat16; no hay cuantizaciones oficiales, por lo que el despliegue en entornos con poca VRAM requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.4
- Modelo base SFT: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código SymPO: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
