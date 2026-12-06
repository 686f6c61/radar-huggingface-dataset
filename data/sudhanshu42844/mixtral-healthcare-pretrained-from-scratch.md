# sudhanshu42844/mixtral-healthcare-pretrained-from-scratch

## Resumen

MedSparse Healthcare es un modelo de lenguaje de dominio sanitario entrenado desde cero (sin inicialización a partir de pesos preentrenados) por Sudhanshu Shukla, publicado bajo el identificador `sudhanshu42844/mixtral-healthcare-pretrained-from-scratch`. Se trata de un transformer decoder-only con mezcla de expertos dispersa (MoE top-2) inspirado en Mixtral, con 38.779.008 parámetros totales, 4 capas, dimensión oculta 384 y atención con query grouping (6 cabezas de consulta, 2 de clave/valor). No contiene pesos de los modelos oficiales de Mistral/Mixtral.

El modelo es un artefacto de investigación: pretende servir como base reproducible para experimentos de pretraining en dominio biomédico y como inicialización de un modelo posterior de ajuste supervisado (MedSparse Healthcare Medical SFT). Su entrenamiento se realizó sobre el subconjunto `common-pile/pubmed_filtered`, con tokenizador propio entrenado sobre texto del dominio y un objetivo de cross-entropy causal más una penalización auxiliar de balanceo de carga del router.

Es relevante ahora por dos motivos: por un lado, ejemplifica el patrón de arquitecturas MoE pequeñas y entrenadas desde cero para dominios verticales, un enfoque que reduce el coste de experimentación frente a los modelos densos; por otro, su tamaño (0,2 GB de repositorio, 38,8 M de parámetros) permite reproducir el pipeline completo en hardware de consumo. Conviene subrayar que no es un dispositivo médico ni un sistema de soporte a decisiones clínicas, y que no se han publicado evaluaciones clínicas independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa top-2 (inspirada en Mixtral) |
| Parametros totales | 38.779.008 |
| Parametros activos | no disponible (4 expertos por bloque, top-2 por token) |
| Longitud de contexto | 2048 tokens configurados; entrenamiento con secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar publicados) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (Copyright 2026 Sudhanshu Shukla) |
| Formato de pesos | safetensors, config.json, tokenizer.json |
| Capas del decoder | 4 |
| Dimension oculta | 384 |
| Cabezas de atencion (Q / KV) | 6 / 2 (grouped-query attention) |
| Expertos por bloque | 4, top-2 por token |
| Dimension intermedia del experto | 768 |
| Normalizacion y posicion | RMSNorm / RoPE |
| No linealidad del experto | SwiGLU |
| Pasos de optimizador exportados | 5000 |
| Estado del checkpoint | completo respecto al objetivo de 5000 pasos |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 4 capas con dimensión oculta 384, atención de consultas agrupadas (6 cabezas Q, 2 KV) y capas feed-forward sustituidas por bloques MoE con 4 expertos de dimensión intermedia 768, de los que se activan 2 por token. Emplea RoPE para codificación posicional, RMSNorm para normalización y SwiGLU como no linealidad en los expertos. El vocabulario lo define un tokenizador propio entrenado sobre texto del dominio sanitario, y debe coincidir exactamente con el del checkpoint para reconstruir el modelo.

El entrenamiento parte de inicialización aleatoria y optimiza cross-entropy causal de siguiente token junto con un objetivo auxiliar ponderado de balanceo de carga del router MoE. La fuente documentada es `common-pile/pubmed_filtered`, filtrada por los criterios de texto sanitario y metadatos de licencia del repositorio. El checkpoint exportado corresponde a 5000 pasos de optimizador, que es el objetivo configurado para la etapa 1. La longitud de secuencia usada en el entrenamiento fue de 128 tokens, muy inferior a la longitud máxima configurada de 2048, de modo que la ventana larga es una capacidad arquitectónica y no una capacidad demostrada. La partición de validación se realizó mediante hash determinista de documentos.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a vocabulario y estilo del corpus biomédico (PubMed).
- Modelado de lenguaje causal: la pérdida de entrenamiento y la perplejidad son las métricas reportadas por el autor.
- Razonamiento de dominio limitado: al estar preentrenado solo sobre literatura biomédica, no se documenta capacidad de razonamiento general, matemáticas o código.
- Enrutamiento MoE disperso: activa 2 de 4 expertos por token, lo que permite estudiar dinámicas de especialización de expertos.
- Tokenizador específico de dominio sanitario, entrenado desde texto biomédico.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en enrutamiento MoE: el modelo permite instrumentar qué expertos se activan por token y por tipo de texto biomédico, con solo 4 expertos y 4 capas, lo que hace viable el análisis exhaustivo de las matrices de routing en una sola GPU.
- Reproducción de pipelines de pretraining desde cero: al publicarse configuración, tokenizador y pesos, sirve para validar recetas de entrenamiento (LR, schedule, balanceo de carga) sobre un corpus acotado y con un coste de cómputo bajo.
- Inicialización de modelos de ajuste supervisado médico: es el punto de partida declarado del modelo MedSparse Healthcare Medical SFT, de modo que equipos que quieran replicar esa cadena pueden usar estos pesos como base.
- Experimentos de tokenización de dominio: el tokenizador entrenado sobre PubMed permite comparar tasas de compresión y cobertura frente a tokenizadores generalistas en texto clínico.
- Docencia y formación técnica: con 38,8 M de parámetros y 0,2 GB de repositorio, es un caso práctico manejable para explicar atención GQA, RoPE, RMSNorm y MoE en un curso de arquitecturas de lenguaje.
- Pruebas de infraestructura de despliegue: útil para validar scripts de carga, exportación y servido de arquitecturas PyTorch nativas no registradas en Transformers, antes de escalar a modelos mayores.
- Análisis de perplejidad sobre subconjuntos de PubMed: permite medir cómo varía la pérdida según sección o tipo de artículo, como señal de calidad del corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan evaluaciones clínicas verificadas de forma independiente, ni evaluaciones de seguridad médica, ni garantías frente a alucinaciones; las únicas métricas mencionadas son la cross-entropy y la perplejidad de entrenamiento, que miden pérdida de lenguaje y no exactitud médica.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp32): aproximadamente 155 MB solo para pesos (38,8 M × 4 bytes), más activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16: unos 78 MB de pesos, con huella total por debajo de 1 GB incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también A100/H100 si se integra en pipelines mayores, aunque están sobredimensionadas para este modelo.
- Cabe en GPU de consumo sin problema, e incluso en CPU para inferencia de demostración.
- Opciones de despliegue: al ser una arquitectura PyTorch nativa no registrada en Transformers, no es compatible directamente con vLLM, TGI ni llama.cpp sin conversión; el autor proporciona `load_model.py` que importa el paquete `mixtral_lab.MixtralLM`. Para servir en producción habría que escribir un wrapper propio (por ejemplo, un servidor FastAPI alrededor del script de carga).
- Latencia y throughput: no disponibles en la información proporcionada; con 38,8 M de parámetros y secuencias cortas se espera latencia de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSparse Healthcare (este modelo) | 38,8 M | 2048 configurados / 128 entrenados | MoE top-2, 4 capas | Apache 2.0 | Hugging Face, pesos safetensors |
| Mixtral 8x7B (referencia arquitectónica) | 46,7 B totales / 12,9 B activos | 32.768 tokens | MoE top-2, 32 capas | Apache 2.0 | Peso oficial Mistral AI |
| Modelos biomédicos tipo PubMedBERT | ~110 M | 512 tokens | Transformer encoder | MIT / según variante | Hugging Face |
| Modelos tipo BioGPT | ~347 M | 1024 tokens | Transformer decoder GPT-2 | MIT | Hugging Face / Microsoft |

La comparación con Mixtral 8x7B es solo arquitectónica: este modelo toma la idea de MoE top-2 pero con tres órdenes de magnitud menos parámetros y sin datos ni receta de entrenamiento comparables. Frente a PubMedBERT y BioGPT, la diferencia clave es el enfoque MoE y el entrenamiento desde cero, no una mejora de rendimiento demostrada; no hay benchmarks que permitan situarlo por encima o por debajo de esas alternativas.

## Limitaciones y advertencias

- No es un dispositivo médico ni un sistema de soporte a decisiones clínicas; el autor lo declara explícitamente inadecuado para diagnóstico, tratamiento, dosificación, triaje o decisiones automatizadas sobre pacientes.
- Riesgo alto de alucinación en contenido médico: no hay evaluación de seguridad ni garantías de fidelidad factual, y el corpus de entrenamiento puede contener errores, duplicados y guías clínicas históricas obsoletas.
- La longitud de contexto configurada (2048) no está respaldada por el entrenamiento, realizado con secuencias de 128 tokens; el modelo no generalizará de forma fiable a contextos largos.
- Solo inglés; no se documenta cobertura multilingüe.
- El corpus de entrenamiento puede contener información personal identificable embebida y ambigüedad de licencias; el filtrado de metadatos no equivale a permiso de redistribución de los pesos derivados.
- Licencia Apache 2.0 para pesos y código, pero los datos de entrenamiento conservan sus propios términos; conviene revisar `common-pile/pubmed_filtered` y sus fuentes originales antes de un uso comercial.
- No es un `AutoModelForCausalLM` de Transformers: requiere el paquete `mixtral_lab` y el script de carga del autor, lo que complica su integración en stacks estándar.
- No es intercambiable con checkpoints oficiales de Mixtral pese al nombre original del repositorio.
- El checkpoint corresponde a una etapa 1 de pretraining de 5000 pasos; no ha pasado por ajuste de instrucciones ni por alineación (RLHF/DPO), por lo que su comportamiento conversacional será limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/mixtral-healthcare-pretrained-from-scratch
- Modelo de ajuste supervisado derivado: https://huggingface.co/sudhanshu42844/medsparse-healthcare-medical-sft
- Repositorio del proyecto en GitHub: https://github.com/su394611-del/MedSparse-Healthcare-LLM-From-Scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/common-pile/pubmed_filtered
