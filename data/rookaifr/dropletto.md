# rookaifr/dropletto

## Resumen

Dropletto es un modelo de lenguaje de tipo decoder-only transformer desarrollado por el usuario rookaifr y publicado en Hugging Face bajo licencia MIT. Con aproximadamente 5 millones de parametros (5.049.600 exactamente), se entrena desde cero sobre el dataset TinyStories y un pequeno corpus de "personalidad" escrito a mano, sin usar pesos preentrenados ni destilacion. Su proposito no es competir con modelos de gran escala, sino demostrar que es posible entrenar y desplegar un modelo conversacional funcional en CPU y en un Space gratuito de Hugging Face.

La arquitectura sigue el esquema transformer pre-norm con 6 bloques que combinan atencion causal con RoPE y MLP SwiGLU. El modelo usa un tokenizador BPE a nivel de byte con 2.048 tokens, entrenado especificamente para este proyecto en Python puro. El checkpoint ocupa unos 20 MB y se ejecuta en float32 sobre CPU o en bfloat16 con autocast en GPU.

El modelo es relevante como caso de estudio reproducible de entrenamiento end-to-end: el repositorio incluye tokenizador, bucle de entrenamiento, scripts de preparacion de datos y la aplicacion Gradio del Space. No obstante, sus capacidades son muy limitadas: no razona, no escribe codigo y carece de conocimiento del mundo real, por lo que debe considerarse una pieza educativa o de demostracion mas que un asistente utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, con RoPE y SwiGLU |
| Parametros totales | 5.049.600 (embeddings de entrada atados a la cabeza de salida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 posiciones rotatorias (entrenado con ventanas de 256 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint en float32 / bfloat16) |
| Idiomas soportados | no disponible (entrenado principalmente en ingles por TinyStories) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (.pt, ~20 MB) |
| Bloques | 6 x (atencion causal RoPE + MLP SwiGLU) |
| Tamano oculto | 256 (8 cabezas x 32 dimensiones) |
| Feed-forward | 640 (SwiGLU, gate/up/down) |
| Normalizacion | RMSNorm (epsilon = 1e-5) |
| Tokenizador | BPE a nivel de byte, 2.048 tokens (256 bytes + 1.788 merges + 4 especiales) |
| Precision | float32 (CPU) / bfloat16 (GPU autocast) |
| Vocabulario | 2.048 tokens |

## Arquitectura y entrenamiento

Dropletto es un transformer decoder-only con pre-normalizacion. Cada uno de los 6 bloques combina atencion causal con embeddings rotatorios (RoPE, theta = 10.000) y un MLP SwiGLU con dimension intermedia de 640. La dimension oculta es de 256, repartida en 8 cabezas de atencion de 32 dimensiones cada una. Los embeddings de entrada estan atados a la cabeza de salida, lo que reduce el recuento de parametros. La normalizacion usa RMSNorm con epsilon = 1e-5.

El entrenamiento se realiza en dos etapas sobre un total de aproximadamente 5,3 millones de tokens. La pre-trainacion usa 20.000 documentos de TinyStories (~4,9 millones de tokens) mas unos 370.000 tokens de datos de chat e instrucciones escritos a mano, con el 9 % de los lotes extraidos del bin de chat. Se emplea AdamW (beta1 0,9, beta2 0,99, weight decay 0,1), recorte de gradiente 1,0, warmup lineal de 60 pasos y decaimiento coseno con LR pico 2e-3. El lote es de 32 secuencias x 256 tokens (8.192 tokens por paso) durante 340 pasos. La segunda etapa es un SFT de chat de 100 pasos con LR 2e-4 sobre una mezcla equilibrada de turnos de persona y de historias (0,82 millones de tokens). Todo el entrenamiento se ejecuto en 4 hilos de CPU sobre un i5-8600K a 1.500-2.600 tokens/s.

## Capacidades

- Generacion de texto conversacional breve: saludos, small talk y preguntas sobre si mismo.
- Narracion de historias infantiles cortas al estilo TinyStories.
- Respuestas a preguntas factuales muy simples (sol, agua, animales, colores, contar), aunque con alta tasa de error.
- Formato de chat basico con turnos usuario/asistente aprendido mediante SFT.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidades multilingues no disponibles; el entrenamiento se basa en TinyStories, predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: el repositorio incluye tokenizador, bucle de entrenamiento y scripts de datos, lo que permite reproducir el pipeline completo en ~40 minutos de CPU y estudiar cada componente.
- Prototipado de interfaces de chat en Spaces gratuitos: al ocupar ~20 MB y ejecutarse en CPU basica, sirve para validar la integracion de Gradio y el flujo de carga de checkpoints antes de escalar a modelos mayores.
- Pruebas de humo en pipelines de despliegue: su bajo coste permite verificar extremo a extremo el empaquetado, la carga del checkpoint y la inferencia sin consumir recursos de GPU.
- Generacion de historias infantiles de relleno en entornos de test: util para poblar fixtures o demos con texto narrativo simple sin depender de APIs externas.
- Benchmark de referencia para tecnicas de tokenizacion: el tokenizador BPE en Python puro sin dependencias sirve como base para comparar implementaciones y medir el impacto del vocabulario en modelos pequenos.
- Ejercicio de docencia en cursos de NLP: permite ilustrar de forma tangible conceptos como RoPE, RMSNorm, SwiGLU, atado de embeddings y SFT con un modelo que cabe en memoria y se entrena en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta perdidas de validacion y perplejidad:

| Etapa | Tokens | Tiempo | Val loss (historias / chat) |
|---|---|---|---|
| Pre-entrenamiento | 2,79 M | 32 min | 2,7235 / 2,6409 |
| SFT de chat | 0,82 M | 5,5 min | 2,7809 / 2,6398 |

Perplejidad final en held-out: 16,1 en historias y 14,0 en turnos de chat.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa ~20 MB y el modelo completo en float32 ocupa del orden de decenas de MB.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU con soporte de PyTorch mediante autocast a bfloat16.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Despliegue: PyTorch nativo con los scripts `sample.py` y `app.py` (Gradio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el entrenamiento se ejecuto a 1.500-2.600 tokens/s en 4 hilos de un i5-8600K; no se reportan cifras de inferencia, aunque por el tamano se espera muy baja latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dropletto | 5,05 M | 512 | MIT | Hugging Face (repo propio) |
| TinyStories-1M (roneneldan) | ~1 M | no disponible | MIT | Hugging Face |
| TinyStories-33M (roneneldan) | ~33 M | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros y licencia.

## Limitaciones y advertencias

- Sin conocimiento del mundo real: solo conoce lo contenido en sus ~5,3 millones de tokens de entrenamiento.
- No razona, no escribe codigo y produce con frecuencia texto sin sentido; la propia model card lo describe como "un juguete, no un asistente".
- Alta tasa de error en preguntas factuales simples.
- Ventana de contexto de 512 posiciones, entrenado con ventanas de 256 tokens, lo que limita conversaciones multi-turno largas.
- Idiomas: no se declaran idiomas soportados; el sesgo hacia el ingles derivado de TinyStories es probable.
- Riesgo de alucinacion muy elevado por su escala.
- Licencia MIT permite uso comercial, pero las capacidades reales hacen inviable su uso en produccion.
- No se han publicado evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rookaifr/dropletto
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Git LFS (requerido para el despliegue via git): https://git-lfs.com/
