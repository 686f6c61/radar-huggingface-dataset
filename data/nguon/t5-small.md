# Nguon/t5-small

## Resumen

Nguon/t5-small es un checkpoint de la arquitectura T5 (encoder-decoder) de Hugging Face, etiquetado por su autor como "ShoeT5 · Small CPU text denoiser". Se trata de un modelo entrenado desde cero con inicialización aleatoria —no un T5-small preentrenado por Google— sobre un conjunto de datos sintético de 500 eventos de e-commerce (zapatillas y productos relacionados) agrupados en 218 sesiones. La tarea aprendida es de denoising de texto: reconstruir registros cortos completos a partir de texto con fragmentos enmascarados con el token `<mask>`.

La configuración es muy reducida: 2 capas de encoder, 2 de decoder, dimensión oculta de 128, 4 cabezas de atención, feed-forward de 384 y embeddings atados, con 870.144 parámetros en total. El vocabulario (BPE a nivel de bytes) se construyó solo con datos de entrenamiento y tiene 640 tokens. El contexto efectivo está limitado a 96 tokens, incluido el token EOS.

Su relevancia es metodológica más que práctica: sirve como ejemplo reproducible de entrenamiento auto-supervisado con enmascarado por tramos (span masking) al 25 % de los tokens, entrenamiento en CPU (4 hilos, 16 GB RAM) y publicación reproducible en Hugging Face. El propio autor advierte de que no tiene instruction tuning ni base de conocimiento fiable, y que nunca deben usarse los precios generados como datos de catálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), embeddings atados |
| Parametros totales | 870.144 |
| Longitud de contexto | 96 tokens (incluido EOS) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors FP32; no consta soporte GGUF/4-bit) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (biblioteca transformers) |

Detalles adicionales de configuracion: 2 capas de encoder y 2 de decoder, `d_model` = 128, 4 cabezas, `d_ff` = 384, vocabulario de 640 tokens (BPE a nivel de bytes entrenado solo con el split de entrenamiento).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 estándar (encoder-decoder con self-attention y cross-attention), pero a una escala mínima: 870.144 parámetros con embeddings compartidos entre encoder, decoder y capa de salida. Se inicializa de forma aleatoria y no parte de pesos preentrenados de T5. El tokenizador BPE a nivel de bytes se construye específicamente sobre el corpus, dando un vocabulario de 640 entradas.

El entrenamiento es auto-supervisado mediante text denoising: en cada época se enmascaran tramos aleatorios de 1 a 3 tokens que cubren aproximadamente el 25 % de los tokens de entrada, cada región contigua se sustituye por un único token `<mask>` y el objetivo es la secuencia original completa; el padding se ignora en la pérdida. Los datos son 500 eventos de 218 sesiones (campos de marca, categoría, color, talla, precio, acción y reseña), de los que solo 160 reseñas están pobladas con 25 cadenas no vacías distintas. Con semilla 42, el split reserva 22 sesiones (59 filas) para validación y 441 para entrenamiento. La mejor época publicada es la 12; el criterio de selección es la menor entropía cruzada media de validación por token objetivo, y se guarda en `best/model.safetensors`. No hay RLHF, DPO ni instruction tuning, y no se emplean timestamps, SKU ni secuencias como entrada.

## Capacidades

- Reconstrucción de texto corto con huecos: rellena segmentos marcados con `<mask>` en registros estructurados tipo pipe-delimited (por ejemplo, `Nike Boots | color <mask> | EU 38 | USD 173.88 | return`).
- Generación condicional encoder-decoder en la tarea de denoising aprendida; no es un modelo de chat ni de instrucciones.
- Aprendizaje continuado (continued pretraining): el autor documenta cómo seguir entrenando con nuevos CSV (`--init`, `--resume`) manteniendo el vocabulario y bajando el learning rate a 2e-4.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingüe: no; solo inglés y vocabulario de 640 tokens.
- Sin visión, audio ni modo de razonamiento (no hay etiquetas think ni variantes thinking).

## Casos de uso

- Evalucación metodológica de text denoising: reproducir el pipeline completo (tokenizador BPE propio, span masking al 25 %, selección por cross-entropy de validación) para entender cómo se entrena un T5 desde cero con 870 k parámetros en CPU.
- Prototipado de baselines en CPU: el checkpoint corre en máquinas sin GPU (objetivo declarado: 4 núcleos virtuales y 16 GB de RAM), lo que sirve para validar sharding de CSV, presupuesto de tokens (96) y tiempos de época antes de escalar a modelos mayores.
- Completado de registros de catálogo en entornos internos de prueba: dado un registro con campos enmascarados, reintroduce valores plausibles del dominio de entrenamiento; útil solo para demos y tests, nunca como fuente de precios reales.
- Text denoising en pipelines de datos: como componente para estudiar la calidad de reconstrucción y la perplejidad de un modelo pequeño frente a corrupciones controladas de un corpus estructurado.
- Educación y formación en NLP: el ZIP incluye `train.py`, `test_project.py`, `predict.py`, `publish.py`, `metrics.json` y un notebook `ShoeT5.ipynb`, además de un notebook autocontenido que recrea scripts y muestra sin el ZIP.
- Pruebas de flujo de publicación en Hugging Face: el script `publish.py` valida el flujo de subida privada con `HF_TOKEN`, comprobación de nombres de fichero y exclusión de estado de optimizador y credenciales.
- Investigación sobre memorización y sobreajuste: con solo 25 reseñas distintas repetidas entre sesiones, el modelo es un buen caso de estudio de cómo la repetición infla las métricas de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la mejor época (12) y remite a `metrics.json` para la huella de los datos de entrenamiento y las pérdidas; el autor advierte explícitamente de que la repetición de textos entre sesiones hace que la pérdida subestimada sea optimista para dominios de producto nuevos. Las métricas publicadas corresponden a la tarea de denoising sobre el propio conjunto sintético, no a benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (870.144 parámetros equivalen a unos 3,5 MB de pesos en FP32, más el estado de inferencia y el vocabulario de 640 tokens); en la práctica el modelo cabe en cualquier dispositivo.
- GPU recomendadas: innecesaria. El autor fija como objetivo una CPU con 4 núcleos virtuales y 16 GB de RAM; el entrenamiento documentado usa `--threads 4` y `--batch 16`.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) con enorme holgura, aunque no aporta ventaja frente a CPU.
- Opciones de despliegue: `transformers` (pipeline `text2text-generation`), `text-generation-inference` y `endpoints_compatible` según las etiquetas del Hub; no consta soporte de llama.cpp, Ollama, vLLM ni TGI verificado para este checkpoint.
- Latencia y throughput: no disponible; no se han publicado mediciones. El prompt de la model card indica que el entrenamiento se hace por épocas en CPU y sugiere reducir `--batch` a 4 u 8 si falta memoria y probar `--threads` 1, 2 y 4 para el rendimiento en CPU, comparando `best/metrics.json`.
- Instalación: Python 3.11 o 3.12, `torch` (en CPU con el índice oficial de PyTorch), dependencias de `requirements.txt`; requiere internet solo en la primera instalación. En macOS se indica `python -m pip install torch` sin índice específico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Preeentrenamiento | Licencia | Uso |
|---|---|---|---|---|---|
| Nguon/t5-small (ShoeT5) | 870.144 | 96 tokens | Desde cero, datos sintéticos propietarios (500 filas) | no disponible | Denoising de registros cortos; investigación metodológica |
| google-t5/t5-small | 60,5 M | 512 tokens (según config) | C4 (auto-supervisado masivo) | Apache 2.0 | Tarea general de secuencia a secuencia; base para fine-tuning |
| google/flan-t5-small | 77 M | 512 tokens (según config) | T5 + instruction tuning (FLAN) | Apache 2.0 | QA, instrucciones ligeras, clasificación |
| t5-efficient-tiny (Google) | ~14,9 M | 512 tokens (según config) | C4 | Apache 2.0 | Baseline de encoder-decoder pequeño |

Nota: el checkpoint Nguon/t5-small tiene casi dos órdenes de magnitud menos de parámetros que t5-small de Google y un contexto 5 veces menor (96 tokens frente a 512). Cualquier elección entre ellos depende del objetivo: el de Nguon solo es útil para reproducir la metodología de denoising auto-supervisado, mientras que t5-small de Google admite fine-tuning en tareas reales. No se dispone de datos comparativos de rendimiento en benchmark para el modelo de Nguon.

## Limitaciones y advertencias

- Sin instruction tuning ni base de conocimiento: el autor indica que no tiene knowledge base de retail ni capacidad fiable para recuperar hechos desconocidos. Nunca deben usarse los precios generados como datos de catálogo.
- Riesgo de alucinación alto en cualquier tarea fuera del dominio de entrenamiento: el modelo solo ha visto 500 filas y 25 reseñas distintas; cualquier relleno fuera de patrones presentes en esos registros será inventado.
- Contexto limitado a 96 tokens incluido EOS; textos más largos se truncan, y el vocabulario de 640 tokens es muy pequeño para automatizar tareas generales.
- Solo inglés y con vocabulario construido sobre el corpus específico: no es multilingüe.
- La pérdida de validación es optimista: la repetición de formulaciones entre sesiones infla la métrica; el autor recomienda evaluar en ejemplos independientes antes de cualquier uso práctico.
- Licencia "no disponible": no hay términos legales publicados, lo que impide asumir permisos de uso comercial o redistribución. Además, el modelo puede memorizar datos de entrenamiento; conviene revisar los derechos de compartición de la muestra antes de republicar.
- Los checkpoints de entrenamiento (`last.pt`) incluyen estado de optimizador y RNG; solo deben cargarse checkpoints locales de confianza.
- Restricción operativa documentada: el entrenador mantiene las filas tokenizadas en RAM y requiere reducir `--batch` a 4 u 8 si la memoria es escasa; para grandes corpus hay que trabajar en shards de CSV manejables y mantener un conjunto de evaluación fijo.
- No hay métricas de benchmark ni mediciones de latencia publicadas; cualquier uso en producción requiere evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/Nguon/t5-small
- Repositorio del modelo en el Hub (tarjeta y ficheros): https://huggingface.co/Nguon/t5-small/tree/main
- Paper de referencia de la arquitectura T5 (Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer): https://arxiv.org/abs/1910.10683
- Documentación de transformers para T5: https://huggingface.co/docs/transformers/model_doc/t5
- Instalación de PyTorch en CPU: https://download.pytorch.org/whl/cpu
- Fichero `metrics.json` del run publicado (referenciado en la model card): https://huggingface.co/Nguon/t5-small/blob/main/metrics.json
