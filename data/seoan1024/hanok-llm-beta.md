# seoan1024/Hanok-LLM-Beta

## Resumen

Hanok LLM 1.0 (variante Beta) es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por seoan1024, presentado como un stack modular de investigación centrado en el idioma coreano. El modelo se distribuye bajo una filosofía de "modelo nativo en PyTorch" con separación estricta de responsabilidades entre modelo, datos, entrenamiento, inferencia, evaluación y exportación, lo que lo convierte en una base útil para experimentación y reproducción de pipelines de entrenamiento más que en un modelo listo para producción.

Con aproximadamente 1.000 millones de parámetros, 33 bloques transformer, dimensión oculta de 1.280 y 10 cabezas de atención, el modelo emplea componentes estándar en la arquitectura moderna: RMSNorm, RoPE con theta 10.000, SwiGLU y embeddings atados entre entrada y salida. El vocabulario es de 30.004 tokens y la longitud de secuencia de entrenamiento por defecto es de 1.024 tokens.

Es relevante ahora por su carácter abierto (licencia MIT) y por la disponibilidad del código completo de entrenamiento, inferencia y exportación a formatos estándar (Transformers, GGUF, Ollama), lo que permite a investigadores reproducir el flujo completo en un entorno Windows + CUDA. No obstante, el autor advierte explícitamente de que se trata de una versión beta experimental con calidad de respuesta potencialmente inestable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (KoreanLLM) con RMSNorm, RoPE, SwiGLU, pre-norm y embeddings atados |
| Parametros totales | 1.000.000.000 (aproximado, embeddings atados, vocab 30.004) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud de secuencia de entrenamiento por defecto: 1.024 tokens) |
| Tipos de cuantizacion | no disponible (exportación a GGUF vía llama.cpp, cuantizaciones no especificadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo); exportación a GGUF y Ollama; checkpoints nativos .pth |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only nativo en PyTorch con 33 bloques, dimensión oculta de 1.280, 10 cabezas de atención de dimensión 128, capa intermedia SwiGLU de 5.881 unidades, normalización RMSNorm con epsilon 1e-6, codificación posicional rotatoria RoPE con theta 10.000, estilo residual pre-norm y pesos de embedding y salida atados. Soporta KV cache por capa. El vocabulario es de 30.004 tokens.

El entrenamiento sigue un pipeline pretrain → SFT con acumulación de gradiente, schedule coseno, reanudación desde checkpoint y una GUI opcional de monitorización. Los datasets declarados incluyen eliceai/korean-webtext-edu, wikimedia/wikipedia, kuotient/gsm8k-ko, BCCard/gemma-4-31B-korean-on-policy-150k, beomi/KoAlpaca-v1.1a y mkd-chanwoo/aihub_conversation. El SFT aplica enmascaramiento de respuesta (response-only masking). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en coreano como idioma principal.
- Razonamiento y matemáticas básicas, con presencia de gsm8k-ko en el corpus de entrenamiento.
- Conversación multi-turno mediante SFT con enmascaramiento de respuesta.
- Soporte de inferencia con temperatura, top-k, top-p y penalización por repetición.
- Exportación a Transformers (bundle Llama), GGUF (llama.cpp) y Ollama.
- Evaluación de perplejidad y benchmark de elección múltiple en coreano.
- Soporte de KV cache para generación eficiente.
- Tool calling / function calling: no disponible.
- Capacidades de agente y multi-step reasoning: no disponible.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Investigación y reproducción de pipelines de entrenamiento: el repositorio incluye código de pretrain, SFT, evaluación y exportación, lo que permite reproducir el flujo completo con checkpoints propios y estudiar cada subsistema de forma aislada.
- Experimentación con arquitecturas transformer en coreano: al ser un modelo nativo en PyTorch con configuración explícita (33 capas, 1.280 ocultas, 10 cabezas), sirve como banco de pruebas para variaciones de hiperparámetros, normalización o codificación posicional.
- Generación de texto en coreano para prototipos: con licencia MIT y pesos en safetensors, puede integrarse en demos y prototipos de aplicaciones de texto en coreano sin restricciones comerciales.
- Evaluación comparativa de modelos pequeños en coreano: el benchmark de elección múltiple incluido permite medir regresiones entre checkpoints durante el desarrollo.
- Despliegue local en entornos Windows + CUDA: el flujo documentado está pensado para Windows 11 con CUDA 12.x, lo que facilita pruebas en estaciones de trabajo con GPU consumer.
- Exportación a llama.cpp y Ollama: permite empaquetar el modelo en formato GGUF y servirlo en entornos locales o embebidos para pruebas de latencia y cuantización.
- Fine-tuning específico de dominio en coreano: al ser un modelo de 1B con licencia permisiva, es viable ajustarlo con datasets propios para tareas de clasificación, extracción o resumen en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 1B parámetros, en fp16 se requieren aproximadamente 2 GB de pesos más overhead de KV cache; en cuantización de 8 bits, alrededor de 1 GB; en 4 bits, alrededor de 0,5-0,7 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, el modelo cabe en GPU consumer de gama media y alta (RTX 3060, 4060, 4090) y en GPUs de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: sí, por tamaño (1B parámetros), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: Transformers (bundle Llama), llama.cpp (GGUF), Ollama, y el propio stack nativo de inferencia en PyTorch del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanok LLM 1.0 Beta | 1.000 M | no disponible (entrenamiento a 1.024) | coreano | MIT | Pesos en HF, código en GitHub |
| Modelos comparables de 1B en coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoría. Se recomienda evaluar contra otros modelos decoder-only de ~1B orientados a coreano disponibles en Hugging Face, pero los datos de rendimiento de Hanok no están publicados.

## Limitaciones y advertencias

- Modelo en versión beta experimental: el propio autor advierte de que las respuestas pueden ser inexactas o inestables y que la calidad puede variar.
- Idiomas: entrenado exclusivamente para coreano; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto limitado: la longitud de secuencia de entrenamiento por defecto es de 1.024 tokens, lo que restringe tareas que requieran contexto largo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgos; al entrenar con web text y datasets conversacionales, es probable la presencia de sesgos propios de esas fuentes.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Tool calling y capacidades de agente: no documentadas, por lo que no deben asumirse en integraciones.
- Estado de los pesos: la model card indica que los pesos principales se publicarán a medida que avance el entrenamiento; la variante Beta puede no incluir pesos finales.

## Enlaces

- Hugging Face: https://huggingface.co/seoan1024/Hanok-LLM-Beta
- Repositorio principal: https://github.com/seoan1024/Hanok-LLM
- Base de investigación: https://github.com/seoan1024/Korean-llm
- Repositorio del modelo principal: https://huggingface.co/seoan1024/Hanok-LLM
- Repositorio de la variante Base: https://huggingface.co/seoan1024/Hanok-LLM-Base
