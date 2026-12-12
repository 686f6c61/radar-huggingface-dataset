# scoobs28/ScratchMoE-100M

## Resumen

ScratchMoE-100M es un modelo de lenguaje experimental de tipo Mixture-of-Experts (MoE) disperso, desarrollado íntegramente desde inicialización aleatoria por el autor independiente scoobs28. Se trata de un hito de preentrenamiento temprano: 100 millones de tokens procesados en una única GPU NVIDIA L4 en menos de 45 minutos, con un pico de VRAM de 7,64 GiB. El modelo cuenta con 99.801.088 parámetros totales y 52.615.168 parámetros activos por token, distribuidos en 12 capas de transformer (2 densas y 10 MoE).

Arquitectónicamente combina atención con grouped-query attention (8 cabezas de consulta y 2 de clave-valor), codificación posicional RoPE, normalización RMSNorm y enrutamiento top-2 sobre 8 expertos enrutados más 1 compartido por capa MoE. El vocabulario es de 32.768 tokens con un tokenizador BPE a nivel de byte personalizado, y la longitud de secuencia de entrenamiento es de solo 1.024 tokens.

Su relevancia es fundamentalmente didáctica y de investigación: sirve como referencia reproducible de cómo construir y entrenar un MoE desde cero con recursos muy limitados. No está pensado para uso en producción ni para tareas de usuario final, ya que carece de ajuste por instrucciones, alineamiento de seguridad y presenta limitaciones severas de coherencia y razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con Mixture-of-Experts disperso (12 capas: 2 densas + 10 MoE) |
| Parámetros totales | 99.801.088 |
| Parámetros activos | 52.615.168 por token |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en FP32; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (arquitectura PyTorch personalizada; no compatible con AutoModel de Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal con 12 capas, de las cuales 2 son densas y 10 son capas MoE. Cada capa MoE contiene 8 expertos enrutados y 1 experto compartido, con enrutamiento top-2. La dimensión oculta es 512, con 8 cabezas de atención y 2 cabezas de clave-valor (grouped-query attention), codificación posicional RoPE y normalización RMSNorm. El vocabulario es de 32.768 tokens mediante un tokenizador BPE a nivel de byte personalizado.

El preentrenamiento se realizó desde inicialización aleatoria sobre 100.000.000 de tokens, con 2.239.114 tokens de validación, 3.052 pasos de optimizador, AdamW con precisión de cómputo BF16 y pesos en FP32, en una sola NVIDIA L4 durante 44 minutos y 41 segundos. El corpus de entrenamiento se compone de texto web educativo (30%), Wikipedia (20%), libros de texto educativos (15%), matemáticas (10%), Python (8%), matemáticas web (5%), historias (5%), libros (5%) y fandom (2%). No se documenta RLHF, DPO ni ajuste por instrucciones de ningún tipo.

## Capacidades

- Generación de texto causal en inglés, a nivel de modelo base sin ajuste.
- Razonamiento matemático y generación de código muy limitados, según admite el propio autor.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüismo: únicamente inglés.
- Sin modo de pensamiento (thinking mode), visión ni audio.
- Sin ajuste por instrucciones ni alineamiento de seguridad.

## Casos de uso

- Investigación sobre arquitecturas MoE: sirve como implementación de referencia reproducible de un MoE disperso con expertos compartidos y enrutamiento top-2, entrenado en hardware de gama media.
- Preentrenamiento continuado: el autor lo plantea explícitamente como base para seguir preentrenando con más tokens; útil para estudiar curvas de escalado en MoE de pequeño tamaño.
- Experimentos de enrutamiento: permite analizar el comportamiento del enrutador top-2 y el reparto de carga entre expertos en un modelo pequeño y rápido de entrenar.
- Docencia y formación: ejemplo práctico de pipeline completo (tokenizador BPE propio, corpus mixto, entrenamiento en BF16 con AdamW) ejecutable en una sola GPU.
- Pruebas de infraestructura: modelo ligero para validar scripts de carga personalizados, serialización en safetensors y flujos de evaluación de perplejidad.
- Ablaciones controladas: al ser entrenado en menos de una hora, facilita iterar sobre composición del corpus, número de expertos o routing sin coste elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de validación:

| Métrica | Valor |
|---|---|
| Cross-entropy de validación (muestreada) | 3,6250 |
| Perplejidad de validación (muestreada) | 37,5 |
| Bloques de validación muestreados | 64 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (99,8 M de parámetros, ~0,4 GB de pesos); en BF16/FP16 aproximadamente 0,2 GB.
- Entrenamiento documentado: una única NVIDIA L4 con pico de 7,64 GiB de VRAM.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: el repositorio usa una arquitectura PyTorch personalizada y un script `load_model.py` propio; no es compatible con AutoModel de Transformers, por lo que vLLM, TGI, llama.cpp u Ollama no son utilizables sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni comparaciones con otros modelos en la información disponible, y las características del modelo (MoE de ~100 M de parámetros entrenado con solo 100 M de tokens) no permiten una comparación rigurosa con alternativas establecidas.

## Limitaciones y advertencias

- Repetición frecuente en la generación de texto.
- Alucinaciones factuales documentadas por el autor.
- Recuerdo contextual limitado, agravado por una ventana de solo 1.024 tokens.
- Razonamiento matemático débil y capacidad de programación limitada.
- Coherencia inconsistente en textos largos.
- Sin ajuste por instrucciones: no responde adecuadamente a prompts conversacionales.
- Sin alineamiento de seguridad: puede generar contenido inapropiado.
- Solo inglés.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Carga no estándar: requiere el código personalizado del repositorio, lo que complica su integración en ecosistemas habituales.
- Modelo explícitamente experimental y no apto para producción.

## Enlaces

- Hugging Face: https://huggingface.co/scoobs28/ScratchMoE-100M
