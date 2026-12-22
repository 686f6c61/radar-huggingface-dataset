# nkiyohara/ia-1.3b-fineweb-edu

## Resumen

Interdomain Attention 1.3B · FineWeb-Edu es un modelo de lenguaje causal de tipo base entrenado para predicción del siguiente token, desarrollado por Naoki Kiyohara y colaboradores (con recursos de cómputo de Isambard-AI) y publicado bajo el identificador `nkiyohara/ia-1.3b-fineweb-edu`. Emplea la arquitectura Interdomain Attention (IA), una variante de estado recurrente basada en SSM/S4D en la que cada query lee una memoria recurrente de claves para combinar información de una segunda memoria de valores, con un coste de estado constante de 51.511.296 bytes por secuencia en FP32 independiente de la longitud del prefijo.

El modelo tiene 1.352.406.784 parámetros, 24 capas, anchura 2.048, 32 cabezas de 64 dimensiones y 64 modos S4D por cabeza, con una proyección de salida no atada de 32.000 tokens. Se entrenó sobre 25.980.567.552 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens. Es relevante como referencia abierta de una arquitectura alternativa a la atención transformer estándar, con resultados publicados en arXiv:2605.24330 y código de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Interdomain Attention (IA), SSM/S4D con memoria recurrente de claves y valores |
| Parametros totales | 1.352.406.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con secuencias de 4.096 tokens; evaluado hasta 14K en el paper |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32/BF16, sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, mayoritariamente inglés) |
| Licencia | Apache 2.0 (pesos); tokenizador externo bajo Llama 2 Community License |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura Interdomain Attention sustituye la atención por pares de tokens por un mecanismo de memoria recurrente: cada query lee una memoria de claves y combina información de una segunda memoria de valores, con historiales de convolución asociados. El estado ocupa 51.511.296 bytes por secuencia en FP32, un coste independiente de la longitud del prefijo (excluyendo pesos, activaciones y logits). La red tiene 24 capas, anchura 2.048, 32 cabezas de 64 dimensiones, 64 modos S4D por cabeza y una proyección de salida no atada de 32.000 tokens.

El entrenamiento consumió 25.980.567.552 tokens del subconjunto FineWeb-Edu 100BT en secuencias de 4.096 tokens. No se documenta en la model card el uso de RLHF, DPO ni instrucción tuning: es un modelo base de text completion. La validación final alcanzó una perplejidad de 8,01 (NLL 2,080848) en el paso 49.554, frente a 7,98 (NLL 2,077238) en el mejor punto del run en el paso 47.000.

## Capacidades

- Generación de texto por continuación de prompt (text completion), sin formato de chat ni instrucciones.
- Modelado de lenguaje causal con ventana de entrenamiento de 4.096 tokens.
- Capacidad de razonamiento de sentido común evaluada en ocho tareas (54,54 % de precisión media según el paper).
- Capacidad multilingüe: no documentada; el corpus FineWeb-Edu es predominantemente inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Modo de razonamiento (thinking mode), visión o audio: no disponible.
- Recuperación exacta de información en contexto largo: limitada, con degradación marcada (ver benchmarks).

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: reproducción y extensión del paper arXiv:2605.24330 usando el checkpoint como referencia de 1.3B parámetros con estado recurrente de coste constante.
- Generación de texto en dominios educativos: continuación de explicaciones, resúmenes y material didáctico, aprovechando el entrenamiento sobre FineWeb-Edu.
- Experimentos de eficiencia en memoria de estado: validación de la afirmación de coste de estado independiente de la longitud del prefijo (51,5 MB por secuencia en FP32) en tareas de modelado de lenguaje.
- Fine-tuning como base para tareas específicas: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para SFT en tareas de dominio acotado.
- Evaluación de perplejidad como referencia: comparación de perplejidad en WikiText-2 (19,77) y LAMBADA (14,76) frente a otros modelos de 1.3B.
- Prototipado de decodificación en flujos de texto: generación de borradores o continuaciones en pipelines de texto donde no se requiere instrucción ni chat.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| FineWeb-Edu validation (final, paso 49.554) | NLL 2,080848 / PPL 8,01 | Mejor del run: NLL 2,077238 / PPL 7,98 (paso 47.000) |
| Media en 8 tareas de sentido común | 54,54 % de precisión | Resultado del paper |
| LAMBADA | PPL 14,76 | Resultado del paper |
| WikiText-2 | PPL 19,77 | Resultado del paper |
| Long-context (6 corpus), media | PPL 15,77 a 4K; 15,56 a 8K; 15,71 a 14K | Resultado del paper |
| RULER passkey retrieval | 65,50 % a 1K; 28,00 % a 2K; 9,50 % a 4K; 3,50 % a 8K | Degradación con la longitud |
| Phonebook retrieval | 0 % en los cuatro tamaños probados | Sin recuperación exacta |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB en FP16/BF16 solo para pesos (1.352.406.784 parámetros × 2 bytes); en FP32, unos 5,4 GB. El repo ocupa 5,4 GB.
- Estado recurrente adicional: 51.511.296 bytes por secuencia en FP32 (unos 49 MB), más activaciones y logits.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con 8 GB o más de VRAM puede alojar los pesos en FP16; para FP32 se recomienda 12 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: el paquete de referencia `interdomain_attention` con PyTorch (`IALanguageModel.from_pretrained`). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Interdomain Attention 1.3B | 1,35B | 4K entrenamiento (evaluado a 14K) | IA / SSM S4D | Apache 2.0 | Hugging Face (87 descargas) |
| Mamba-1.4B | ~1,4B | 2K–8K | SSM selectivo | Apache 2.0 | Hugging Face |
| GPT-Neo 1.3B | 1,3B | 2.048 | Transformer | MIT | Hugging Face |
| OPT-1.3B | 1,3B | 2.048 | Transformer | OPT-175B License | Hugging Face |

Los datos de Mamba-1.4B, GPT-Neo 1.3B y OPT-1.3B se incluyen como referencia de categoría; no se han extraído de la información proporcionada para este modelo y no se comparan resultados de benchmarks directamente.

## Limitaciones y advertencias

- Modelo base de text completion: no está ajustado para instrucciones ni para formato de chat; puede generar texto falso, sesgado u ofensivo.
- La memoria fija puede descartar detalles necesarios para recuperación exacta: RULER passkey cae del 65,50 % a 1K al 3,50 % a 8K, y Phonebook es 0 % en todos los tamaños probados.
- Evaluar la precisión y el recall sobre los datos de destino antes de usar en producción.
- El tokenizador no está incluido en el repositorio: es necesario obtener acceso al tokenizador de Llama 2 (meta-llama/Llama-2-7b-hf), sujeto a la Llama 2 Community License.
- El código de referencia es un paquete externo (`interdomain_attention`), no integrado en transformers; la compatibilidad con ecosistemas de despliegue estándar no está documentada.
- Idiomas soportados no documentados; el entrenamiento con FineWeb-Edu implica sesgo hacia inglés.
- Restricciones de licencia: pesos bajo Apache 2.0; el tokenizador externo tiene licencia propia; FineWeb-Edu usa ODC-By 1.0.
- Los resultados de benchmarks del paper no se han verificado con el checkpoint exportado salvo la comprobación de conversión con entradas sintéticas cortas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkiyohara/ia-1.3b-fineweb-edu
- Paper (arXiv): https://arxiv.org/abs/2605.24330
- Código de referencia (v1.0.0): https://github.com/nkiyohara/interdomain-attention/tree/v1.0.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
