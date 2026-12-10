# nikitastheo/v6-mixed-25k-lower-shared-ewc5-spa-ell-sequential_interleaved

## Resumen

El modelo `nikitastheo/v6-mixed-25k-lower-shared-ewc5-spa-ell-sequential_interleaved` es un modelo de lenguaje causal de pequeno tamano (123,9 millones de parametros) publicado por el usuario nikitastheo en Hugging Face. Se trata de un experimento de investigacion centrado en el entrenamiento secuencial multilingue, concretamente en el cambio de idioma entre espanol y griego (los sufijos `spa-ell` del identificador apuntan a esta combinacion), con un tokenizer compartido de 25.000 tokens y un vocabulario en minusculas.

Su interes no reside en el rendimiento bruto, sino en la metodologia: emplea Elastic Weight Consolidation (EWC, reflejado en el sufijo `ewc5`) para mitigar el olvido catastrofico durante el entrenamiento secuencial, y un esquema de datos intercalados (`sequential_interleaved`) con un cambio de idioma programado en la epoca 10. El modelo se entreno con un script propio basado en Hugging Face Accelerate, sin usar la clase `Trainer`.

Por su tamano y su naturaleza experimental, no es un modelo destinado a produccion, sino una pieza de investigacion para estudiar tecnicas de aprendizaje continuo y multilingue en arquitecturas transformer pequenas. La model card es extremadamente escueta y no documenta benchmarks, licencia ni idiomas oficialmente soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia GPT-2, segun tags y `gpt_base_config.json`) |
| Parametros totales | 123.886.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible oficialmente; por nomenclatura, espanol y griego |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizer | `nikitastheo/goldfish-25k-spa-lower-tokenizer` (25.000 tokens, minusculas) |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de tipo GPT-2, configurado a partir de `configurations/gpt_base_config.json`, con 123,9 millones de parametros totales. El tokenizer asociado es `nikitastheo/goldfish-25k-spa-lower-tokenizer`, con un vocabulario de 25.000 tokens y normalizacion a minusculas (`lower`), lo que reduce el vocabulario efectivo y penaliza la generacion de mayusculas y ciertos caracteres.

El entrenamiento se realizo con `train_clm.py`, un script propio basado en Hugging Face Accelerate (sin `Trainer`). Los hiperparametros documentados son: 23.340 pasos maximos, learning rate de 1e-4, scheduler lineal, 2.334 pasos de warmup, batch size de 32 por dispositivo sin acumulacion de gradientes (batch total de 32). El dato mas relevante es el `language switch epoch: 10`, que indica un entrenamiento secuencial por idiomas con un cambio programado en la decima epoca, combinado con datos intercalados (`sequential_interleaved`). El sufijo `ewc5` sugiere la aplicacion de Elastic Weight Consolidation con un coeficiente de 5 para preservar los pesos aprendidos en la primera fase del entrenamiento y reducir el olvido catastrofico al introducir el segundo idioma. No se documentan el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto autoregresiva en el dominio de los datos de entrenamiento (espanol y, presumiblemente, griego).
- Modelado de lenguaje causal basico; no se documentan capacidades de razonamiento avanzado, codigo o matematicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los idiomas del entrenamiento secuencial (espanol y griego segun la nomenclatura), sin evaluacion publicada.
- Modo thinking, vision o audio: no disponible.
- Compatible con text-generation-inference y endpoints compatibles (segun tags).

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como banco de pruebas para reproducir y analizar el efecto de EWC con coeficiente 5 en un entrenamiento secuencial espanol-griego, comparando la retencion del primer idioma tras el cambio de epoca 10.
- Estudios de tokenizers de vocabulario reducido: permite evaluar el impacto de un vocabulario de 25.000 tokens en minusculas en la calidad de generacion y en la longitud media de las secuencias.
- Experimentos de entrenamiento con Accelerate: al haberse entrenado con un script sin `Trainer`, es util como referencia para validar pipelines de entrenamiento personalizados en GPUs de gama media.
- Generacion de texto de baja latencia en prototipos: con 123,9 millones de parametros, cabe en cualquier GPU consumer y sirve para pruebas de integracion rapida con la API de transformers antes de escalar a modelos mayores.
- Evaluacion comparativa de esquemas de datos intercalados: el modelo permite medir como afecta el intercalado de idiomas frente a un entrenamiento puramente secuencial en tareas de perplexidad por idioma.
- Docencia y demostraciones: por su tamano y su licencia no documentada (uso interno de investigacion), es adecuado para talleres sobre entrenamiento de modelos de lenguaje desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos (123,9 M de parametros a 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en FP16/BF16: aproximadamente 0,25 GB de pesos; en cuantizacion de 8 bits, unos 0,13 GB; en 4 bits, unos 0,07 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia con margen amplio. En A100 o H100 el modelo esta infrautilizado.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (segun tags), llama.cpp y Ollama requeririan conversion previa a GGUF; vLLM es compatible con la arquitectura GPT-2 aunque no se ha verificado.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera un throughput alto (cientos de tokens por segundo) en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nikitastheo/v6-mixed-25k-lower-shared-ewc5-spa-ell-sequential_interleaved | 123,9 M | no disponible | no disponible | Hugging Face (16 descargas) |
| GPT-2 (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face, ampliamente desplegado |
| DistilGPT-2 | 82 M | 1.024 tokens | Apache 2.0 | Hugging Face |
| TinyLlama 1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparacion con GPT-2 es la mas directa por numero de parametros y arquitectura, pero el modelo de nikitastheo carece de la documentacion, licencia clara y evaluacion publica del original de OpenAI. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: no hay benchmarks de perplexidad, MMLU ni ninguna otra metrica, por lo que su calidad real es desconocida.
- Licencia no disponible: no se puede asumir uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados oficialmente: la nomenclatura sugiere espanol y griego, pero no hay confirmacion ni evaluacion por idioma.
- Tokenizer en minusculas: el modelo no distingue mayusculas, lo que degrada la calidad en tareas que requieren formato, nombres propios o siglas.
- Riesgo elevado de alucinacion: con 123,9 M de parametros y un dataset no documentado, la coherencia a largo plazo y la factualidad seran limitadas.
- Entrenamiento secuencial con EWC: aunque EWC mitiga el olvido, es probable que el rendimiento en el primer idioma (espanol) se haya degradado tras el cambio de epoca 10; no hay datos que lo cuantifiquen.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar la configuracion real.
- Modelo experimental con 16 descargas y 0 likes: no hay comunidad ni soporte; los fallos no estan documentados.
- Sin garantias de reproducibilidad: el script de entrenamiento no se distribuye en el repo y los datos no estan descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-spa-ell-sequential_interleaved
- Tokenizer asociado: https://huggingface.co/nikitastheo/goldfish-25k-spa-lower-tokenizer
- Perfil del autor: https://huggingface.co/nikitastheo
