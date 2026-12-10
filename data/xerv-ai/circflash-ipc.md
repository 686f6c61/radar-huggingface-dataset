# Xerv-AI/CircFlash-iPC

## Resumen

CircFlash-iPC es un modelo de lenguaje causal de 128,6 millones de parámetros desarrollado por Xerv-AI, entrenado con una variante de *predictive coding* incremental (iPC) como alternativa a la retropropagación global de extremo a extremo. La arquitectura combina recurrencia circular con pesos compartidos (6 bloques únicos repetidos 2 veces, 12 capas efectivas), atención FlashAttention con máscara causal, salida temprana condicionada por confianza y aprendizaje continuo en línea mediante el método `ipc_step`. El modelo se entrenó íntegramente en una única GPU AMD Instinct MI300X con ROCm 7.1 y precisión bfloat16.

El interés del modelo es fundamentalmente de investigación: propone un esquema de aprendizaje local por bloque con propagación de error amortiguada (`gamma_x = 0.90`) que evita mantener el grafo de autograd entre capas, reduciendo el uso de VRAM en torno a un 24,6 % frente a un transformer equivalente en sus pruebas controladas. La model card incluye ablaciones honestas que reconocen que, con `gamma_x = 1.0`, el método colapsa matemáticamente a retropropagación por bloques, por lo que la contribución real se limita al régimen amortiguado.

Se trata de un modelo pequeño (contexto de 512 tokens, vocabulario tiktoken de 50.304 entradas, dimensión oculta 1024), solo en inglés, con licencia Apache 2.0 y sin descargas ni interacciones en el momento de redactar esta ficha. Es adecuado para experimentación con reglas de aprendizaje local y aprendizaje continuo, no para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con recurrencia circular (6 bloques únicos repetidos 2 veces = 12 capas efectivas), RMSNorm pre-norm, RoPE, SwiGLU, FlashAttention SDPA causal |
| Parametros totales | 128.607.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; el repositorio no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |
| Dimensión oculta (`d_model`) | 1024 (16 cabezas de atención, `head_dim = 64`) |
| Dimensión FFN (`d_ff`) | 2816 |
| Vocabulario | 50.304 tokens (tiktoken `gpt2`, 50.257 reales con padding para alineación a tensor cores), cabeza LM con pesos atados |
| Mecanismo de salida temprana | Salida condicionada por umbral de confianza `tau` sobre `max P(y|x)` tras el primer bucle |
| Regla de aprendizaje | iPC con actualizaciones locales por bloque, error amortiguado `gamma_x = 0.90`, sin grafo de autograd entre capas |
| Hardware de entrenamiento | AMD Instinct MI300X VF (196,3 GB HBM3, 304 CUs, `gfx942`), PyTorch 2.13.0+rocm7.1, bfloat16 |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer causal con recurrencia circular: seis bloques únicos (RMSNorm, RoPE, atención Flash SDPA causal y FFN SwiGLU) se aplican dos veces en secuencia, dando 12 capas efectivas. Cada bucle incorpora puertas residuales aprendidas por bucle y por bloque (`loop_gates[n_loops, n_unique, d_model]`) que modulan la contribución de cada bloque. Tras el primer bucle, el modelo puede emitir una predicción si la probabilidad máxima supera el umbral `tau` (salida temprana condicionada por confianza); en caso contrario, continúa al segundo bucle. La cabeza LM está atada a los embeddings de entrada.

El entrenamiento emplea *Incremental Predictive Coding*: cada bloque recibe un estado de actividad desconectado (`detach`) del bloque anterior, produce su salida y el error de predicción se propaga de arriba abajo con un factor de amortiguamiento `gamma_x = 0.90`, actualizando cada bloque localmente sin retener el grafo de autograd entre capas. La model card documenta cinco iteraciones (v1 a v4) sobre `HuggingFaceFW/fineweb-edu` (muestra `sample-10BT`) con semillas idénticas, con perplejidades de validación que van de 2116,01 (v1, MSE local puro con desajuste de escala) a 145,39 (v3, que el autor reconoce equivalente a retropropagación por bloques al fijar `gamma_x = 1.0`). La versión final (v4, `ipc_v4_true_local`) alcanza 162,08 de perplejidad con un 24,6 % menos de VRAM (19,91 GB frente a 26,41 GB), aunque un 18 % más lenta en energía (2,19 kJ por millón de tokens). También se realizó un ajuste supervisado (SFT) con `yahma/alpaca-cleaned` y un escalado hasta 1.050 millones de tokens.

## Capacidades

- Generación de texto causal en inglés con contexto máximo de 512 tokens.
- Razonamiento de un solo paso y continuación de texto; no se documentan modos de razonamiento extendido ni etiquetas think.
- Salida temprana adaptativa: puede responder con 6 capas efectivas si la confianza supera el umbral, reduciendo cómputo y energía.
- Aprendizaje continuo en línea mediante `ipc_step`, que permite adaptar los pesos a nuevos datos en tiempo de ejecución sin reentrenamiento completo.
- Capacidad de ejecutarse en hardware AMD (ROCm) además de CUDA, según la implementación del autor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multimodales.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación en reglas de aprendizaje local: el modelo sirve como banco de pruebas reproducible para comparar iPC frente a retropropagación por bloques, con registros JSON de ablaciones incluidas en el repositorio.
- Experimentación con aprendizaje continuo: `ipc_step` permite adaptar el modelo a un dominio nuevo en línea, útil para estudiar olvido catastrófico y estabilidad de actualizaciones locales en modelos pequeños.
- Estudio de salida temprana y eficiencia energética: el umbral `tau` permite medir el compromiso entre calidad y consumo en GPUs AMD MI300X, con datos de potencia de socket ya publicados.
- Prototipado de bajo coste en GPUs de consumo: con 128,6 M de parámetros y pesos en bfloat16 (unos 0,5 GB), cabe en cualquier GPU consumer moderna para pruebas de inferencia.
- Generación de texto breve en inglés para tareas controladas (resúmenes de una frase, clasificación generativa) donde el contexto de 512 tokens sea suficiente.
- Docencia y divulgación sobre predictive coding: la arquitectura circular con puertas por bucle es un ejemplo didáctico de alternativas biológicamente inspiradas a la retropropagación.
- Validación de portabilidad ROCm: referencia para medir rendimiento de PyTorch 2.13 sobre `gfx942` frente a implementaciones CUDA.

## Benchmarks y rendimiento

Los datos publicados en la model card son perplejidades de validación sobre `fineweb-edu` (sample-10BT) en ablaciones internas, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Variante | Perplejidad de validación | VRAM | Energía (kJ/1M tok) | Notas |
|---|---|---|---|---|
| `ipc_v1` (MSE local puro) | 2116,01 | 19,92 GB | No disponible | Desajuste de escala 1/(B·T) |
| `ipc_v2` (normalización corregida + skip) | 273,44 | No disponible | No disponible | Ruido por error skip mal alineado |
| `ipc_v3` (`gamma_x = 1.0`) | 145,39 | No disponible | No disponible | Equivale a retropropagación por bloques |
| `ipc_v4_true_local` (final) | 162,08 | 19,91 GB | 2,19 | 24,6 % menos VRAM, 18 % más lento |
| `alt_sparse_ipc` | 1307,58 | No disponible | No disponible | Fracaso: saltar bloques inferiores |
| `ipc_v4_nsettle2` (`gamma_x = 0.7`, 2 pasos) | 2147,12 | No disponible | No disponible | Divergencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,26 GB en bfloat16 para los pesos (128,6 M de parámetros); con activaciones y caché KV para 512 tokens, el consumo real será inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor valida el entrenamiento en AMD Instinct MI300X (196,3 GB HBM3), pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU consumer: sí, en cualquier RTX 30/40, RX 6000/7000 o superior; también en iGPU con memoria unificada suficiente.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponible. La model card reporta energía (2,19 kJ por millón de tokens en `ipc_v4_true_local`) pero no latencia ni tokens por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| CircFlash-iPC | 128,6 M | 512 | Apache 2.0 | iPC con recurrencia circular y salida temprana | Hugging Face, 0 descargas |
| GPT-2 small (referencia) | 124 M | 1024 | MIT | Transformer causal estándar | Ampliamente disponible |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Transformer causal con suite de interpretabilidad | Ampliamente disponible |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Transformer causal moderno con datos curados | Ampliamente disponible |

La comparación directa con estos modelos es limitada: CircFlash-iPC no publica evaluaciones en benchmarks estándar, su contexto es cuatro veces menor y solo cubre inglés. Su ventaja diferencial es el esquema de aprendizaje local y el aprendizaje continuo, no el rendimiento absoluto.

## Limitaciones y advertencias

- Solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto muy corto (512 tokens), insuficiente para documentos largos, conversaciones multi-turno extensas o código de gran tamaño.
- Perplejidad de validación de 162,08 en `fineweb-edu`, sustancialmente peor que la de transformers pequeños modernos equivalentes; no es un modelo para uso generalista en producción.
- La propia model card reconoce que con `gamma_x = 1.0` el método iPC colapsa a retropropagación por bloques, lo que limita la novedad teórica del enfoque.
- Riesgo de alucinación y de texto incoherente fuera de dominios cercanos al corpus de entrenamiento (`fineweb-edu` y `alpaca-cleaned`), dado el tamaño y la perplejidad del modelo.
- El aprendizaje continuo en línea (`ipc_step`) puede provocar olvido catastrófico y deriva de pesos si se aplica sin control; no se documentan salvaguardas.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integración con motores de inferencia habituales, lo que complica el despliegue estándar.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y la baja calidad esperada desaconsejan ese uso sin evaluación previa.
- Cero descargas y cero interacciones en Hugging Face en el momento de redactar la ficha: no hay validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xerv-AI/CircFlash-iPC
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste supervisado: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Registros de resultados: carpeta `results/` dentro del repositorio del modelo en Hugging Face
