# PureTensorAI/MiniCPM5-2B-NVFP4-QAD

## Resumen

MiniCPM5-2B-NVFP4-QAD es una cuantización NVFP4 (W4A4, pesos y activaciones en 4 bits) del modelo base openbmb/MiniCPM5-2B, publicada por PureTensorAI. El checkpoint empaqueta pesos E2M1 de 4 bits con escalas FP8 E4M3 por grupo de 16, en formato compressed-tensors `nvfp4-pack-quantized`, y se sirve con el kernel FP4 nativo de vLLM. El archivo ocupa 2,18 GB frente a 5,03 GB de la versión BF16.

El proceso de cuantización combina GPTQ sobre capas `Linear` de los 42 bloques transformer con una destilación corta consciente de cuantización (QAD) en la que el modelo BF16 actúa como profesor y la pérdida es divergencia KL sobre distribuciones del siguiente token. Los embeddings, la cabeza de salida y las normalizaciones se mantienen en BF16.

Es relevante porque muestra el compromiso real de una cuantización W4A4 agresiva en un modelo de 2B: recupera aproximadamente la mitad de la pérdida de calidad respecto a una cuantización 4-bit sin destilación, pero sigue por detrás del BF16 y de su hermano weights-only, y solo compensa en escenarios de alta concurrencia. Es una release de prueba, no afiliada ni avalada por OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (42 bloques), derivada de openbmb/MiniCPM5-2B |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere tamaño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A4: pesos E2M1 de 4 bits y activaciones de entrada de 4 bits, escalas FP8 E4M3 por grupo de 16; embeddings, cabeza de salida y normas en BF16 |
| Idiomas soportados | No disponible (los benchmarks publicados son solo en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, esquema compressed-tensors `nvfp4-pack-quantized` |

## Arquitectura y entrenamiento

El modelo parte de los pesos oficiales BF16 de openbmb/MiniCPM5-2B y cuantiza todas las capas `Linear` de los 42 bloques transformer, dejando en BF16 los embeddings de tokens, la cabeza de salida y todas las normalizaciones. La cuantización se hizo en dos fases. Primero, GPTQ con `dampening_frac` 0.01 y `actorder` estático sobre las primeras 512 muestras de `mlabonne/open-perfectblend`, con hasta 2.048 tokens por muestra. Después, una destilación consciente de cuantización: el modelo BF16 es el profesor, la pérdida es divergencia KL sobre las distribuciones del siguiente token, solo entrenan los pesos cuantizados, las escalas permanecen fijas y los gradientes atraviesan directamente el redondeo a 4 bits.

El presupuesto de destilación fue de 1.451 pasos y 1,69M de tokens, con AdamW, learning rate 5e-6, warm-up y decaimiento coseno. Los datos de destilación son `mlabonne/open-perfectblend` en formato chat desde la fila 20.000, excluyendo las fuentes matemáticas (MetaMathQA, Orca-Math) para que GSM8K siga siendo una prueba justa. Se usaron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. Tras el entrenamiento, los pesos se ajustan a la rejilla de 4 bits, se guardan y se recargan; todas las métricas publicadas se midieron sobre el archivo recargado. La destilación duró unos 20 minutos en una GPU.

## Capacidades

- Generación de texto conversacional en formato chat (hay plantilla de chat aplicable con `apply_chat_template`).
- Razonamiento y matemáticas básicas: el modelo base rinde en GSM8K y el checkpoint conserva parte de esa capacidad.
- Capacidad multilingüe: no disponible; los benchmarks publicados son únicamente en inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think), visión y audio: no disponibles en la información proporcionada.
- Inferencia acelerada en vLLM mediante el kernel FP4 nativo (FlashInfer CUTLASS).

## Casos de uso

- Servicio de chat de alta concurrencia: con 32 peticiones concurrentes el checkpoint alcanza 1,50x el throughput del BF16 en vLLM, por encima del hermano weights-only (1,28x); es el escenario donde esta cuantización tiene sentido.
- Despliegue con restricciones de memoria: el archivo de 2,18 GB frente a 5,03 GB en BF16 permite cargar el modelo en GPUs con menos VRAM, aunque con la pérdida de calidad documentada.
- Generación de texto en pipelines de evaluación y prototipado: la ruta de Transformers con `compressed-tensors` permite verificar el comportamiento del checkpoint antes de moverlo a producción.
- Tareas de razonamiento aritmético de dificultad media: con 66,03 de exact match offline en GSM8K (64,82 servido en vLLM), es viable para asistentes de cálculo sencillo donde no se exija la precisión del BF16.
- Clasificación y resumen conversacional: el modelo mantiene el 84,0% de coincidencia con el token top del BF16 en el conjunto de chat, suficiente para tareas de resumen y respuesta breve.
- Experimentación con cuantización W4A4: sirve como referencia reproducible de GPTQ más destilación corta para investigar el compromiso calidad-throughput en modelos de 2B.
- Despliegue en GPUs Blackwell: el kernel FP4 nativo de vLLM está pensado para hardware con soporte FP4, como la estación Blackwell (compute capability 12.0) usada en las mediciones.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | BF16 | 4-bit sin destilacion | Este checkpoint |
|---|---:|---:|---:|
| MMLU, accuracy (14.042 preguntas, offline) | 57,29 | 51,03 | 54,17 |
| GSM8K, exact match (1.319 problemas, offline) | 72,48 | 59,89 | 66,03 |
| GSM8K servido por vLLM en kernel FP4 nativo | 72,10 | 58,15 | 64,82 |
| KL media frente a BF16, WikiText-2 (131.072 tokens) | 0 | 0,164 | 0,154 |
| KL media frente a BF16, chat (224.534 tokens) | 0 | 0,201 | 0,164 |
| Mismo token top que BF16, WikiText-2 / chat | 100% | 80,1% / 83,1% | 80,7% / 84,0% |

Comparación con el hermano weights-only (vLLM 0.34.0, GPU Blackwell, generaciones greedy fijas de 256 tokens):

| Metrica | BF16 | Hermano weights-only | Este checkpoint |
|---|---:|---:|---:|
| Kernel vLLM | - | weight-only FP4 (Marlin) | native FP4 (FlashInfer CUTLASS) |
| MMLU (offline) | 57,29 | 54,60 | 54,17 |
| GSM8K (servido) | 72,10 | 68,23 | 64,82 |
| Throughput, un stream | 1,00x | 1,40x | 1,36x |
| Throughput, 8 concurrentes | 1,00x | 1,53x | 1,55x |
| Throughput, 32 concurrentes | 1,00x | 1,28x | 1,50x |

Notas del autor: la ganancia de la destilación frente a no destilar es significativa (McNemar pareado: MMLU p = 1e-14, GSM8K p = 2e-5), pero el checkpoint sigue siendo significativamente peor que BF16 (MMLU p = 2e-16, GSM8K p = 6e-7). Las cifras offline emulan la aritmética de 4 bits, lo que es optimista para activaciones de 4 bits; el autor recomienda fiarse de la fila servida, que suele ser 1 a 3 puntos inferior. MMLU no se midió en el modelo servido.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 2,18 GB; con overhead de runtime de vLLM se puede servir en GPUs de gama media, aunque no se publica una cifra de VRAM exacta.
- GPUs recomendadas: el autor midió en una estación NVIDIA Blackwell (compute capability 12.0), que es donde el kernel FP4 nativo (FlashInfer CUTLASS) está disponible.
- GPU de consumo: no disponible; el kernel nativo FP4 depende de hardware Blackwell, y en GPUs anteriores vLLM usaría otras rutas no documentadas en la model card.
- Opciones de despliegue: vLLM (recomendado, `vllm serve PureTensorAI/MiniCPM5-2B-NVFP4-QAD`); Transformers con `compressed-tensors` para verificación (aritmética emulada, no apta para velocidad); llama.cpp, Ollama y TGI no aparecen documentados para este checkpoint.
- Latencia y throughput: 1,36x el throughput de BF16 en un stream, 1,55x con 8 concurrentes y 1,50x con 32 concurrentes, medido en vLLM 0.34.0 sobre Blackwell.

## Comparativa con modelos similares

| Modelo | Formato | MMLU | GSM8K | Throughput (32 conc.) | Licencia |
|---|---|---:|---:|---:|---|
| openbmb/MiniCPM5-2B (BF16) | BF16 | 57,29 (offline) | 72,10 (servido) | 1,00x | Apache 2.0 |
| PureTensorAI/MiniCPM5-2B-NVFP4A16 (weights-only) | FP4 pesos, activaciones 16 bits | 54,60 (offline) | 68,23 (servido) | 1,28x | Apache 2.0 |
| PureTensorAI/MiniCPM5-2B-NVFP4-QAD (este) | NVFP4 W4A4 | 54,17 (offline) | 64,82 (servido) | 1,50x | Apache 2.0 |

No hay datos disponibles de otros modelos de 2B comparables en la información proporcionada.

## Limitaciones y advertencias

- La calidad es inferior a BF16 (3,1 puntos menos en MMLU, 7,3 menos en GSM8K servido) y también inferior al hermano weights-only (0,43 puntos menos en MMLU, 3,41 menos en GSM8K servido).
- La destilación fue corta (unos 20 minutos en una GPU); el autor indica que una ejecución más larga probablemente recuperaría más calidad, pero no se ha hecho.
- Un solo entrenamiento, una sola muestra de calibración y sin semillas repetidas: no hay estimación de varianza entre ejecuciones.
- Los benchmarks son únicamente en inglés; no hay evaluación multilingüe ni de seguridad.
- Las métricas offline emulan la aritmética de 4 bits y son optimistas para activaciones de 4 bits; el propio autor advierte de que el rendimiento servido puede ser 1 a 3 puntos inferior.
- La KL en el conjunto de chat se midió sobre datos de la misma familia que parte de los datos de destilación, por lo que la fila de WikiText-2 es la referencia más limpia.
- Es una release de prueba, no afiliada ni avalada por OpenBMB.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribución.
- El kernel FP4 nativo de vLLM está orientado a hardware Blackwell; en otras GPUs el rendimiento y el soporte pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PureTensorAI/MiniCPM5-2B-NVFP4-QAD
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Hermano weights-only: https://huggingface.co/PureTensorAI/MiniCPM5-2B-NVFP4A16
- Dataset de calibración y destilación: `mlabonne/open-perfectblend` (referenciado en la model card, sin URL directa en la información disponible)
- No se han proporcionado otros enlaces a papers, blogs, repositorios o demos en la información disponible.
