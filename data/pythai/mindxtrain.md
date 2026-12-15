# PYTHAI/mindXtrain

## Resumen

PYTHAI/mindXtrain no es un modelo de lenguaje en sentido estricto, sino un framework de entrenamiento y fine-tuning publicado como repositorio en Hugging Face. Desarrollado por PYTHAI, se presenta como un fork específico para la línea mindX del proyecto upstream mindXtrain, creado por Professor Codephreak, cuyo repositorio en GitHub quedó archivado. El repositorio tiene un tamaño de 0.0 GB y cero descargas, lo que indica que no contiene pesos de modelo entrenados.

El framework está orientado a fine-tuning de LLMs de pesos abiertos mediante LoRA sobre AMD MI300X con ROCm 7.2.1, y a servir los modelos resultantes a través de una API compatible con OpenAI. Su característica técnica distintiva es una sonda de autotune AOT de 60 segundos que fija el plan de entrenamiento al inicio (atención CK-vs-Triton, heurística hipBLASLt, configuración RCCL), prohibiendo el autotune JIT en el bucle de producción.

La relevancia actual del proyecto radica en su enfoque de "proof-of-recall": un bucle denominado dcoach que imprime una persona en un modelo pequeño sobre CPU y mide si el modelo la recuerda antes y después del entrenamiento, con un veredicto que alimenta un bucle de retroalimentación de autotune. El proyecto incluye además integración con bankml, un runtime en Rust sin dependencias que sirve endpoints OpenAI y Ollama con recibos de verificación por respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un framework de entrenamiento, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el framework soporta configuraciones FP8, MXFP4, GPTQ, Q8_0 y Q4_K, aunque bankml las rechaza) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio no contiene pesos; el tamaño es 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio corresponde a un framework de entrenamiento escrito en Python, con una instalación base solo para CPU que pasa su suite completa de pytest (ruff y mypy limpios) y 672 tests en verde cuando se instalan los extras de entrenamiento. Muchos módulos se distribuyen como Python real ejecutable en un portátil sin GPU, mientras que las rutas pesadas de entrenamiento, evaluación y cuantización quedan condicionadas a grupos de dependencias opcionales.

El entrenamiento se realiza mediante LoRA sobre modelos de pesos abiertos, con pasos de GPU que requieren una AMD MI300X con ROCm 7.2.1 dentro de la imagen `rocm/primus:v26.2`. El framework consume datos JSONL generados por el ciclo de sueño de mindX a través de la fuente de datos `mindx_dreams` y fine-tunea un modelo de fallback pequeño en una única MI300X. La innovación técnica destacada es la sonda de autotune AOT de 60 segundos que fija el plan de entrenamiento al inicio, en contraste con Axolotl, LLaMA-Factory, Unsloth, torchtune y Primus, que realizan autotune JIT.

## Capacidades

- Entrenamiento y fine-tuning de LLMs de pesos abiertos mediante LoRA.
- Sonda de autotune AOT de 60 segundos que fija atención CK-vs-Triton, heurística hipBLASLt y configuración RCCL al inicio del entrenamiento.
- Bucle de prueba de recall (dcoach): imprime una persona en un modelo pequeño sobre CPU y mide la recall antes y después del entrenamiento mediante los componentes "classroom" y "boardroom".
- Bucle de retroalimentación de autotune que ajusta la siguiente ejecución según el veredicto del boardroom.
- Servido de modelos entrenados mediante vLLM o SGLang con API compatible con OpenAI, con opción de servir el LoRA nativamente sobre la base o fusionado con `--merge`.
- Integración con bankml, runtime en Rust sin dependencias, token-idéntico a llama.cpp b11192, que sirve endpoints OpenAI `/v1` y Ollama `/api` con recibos sha256 por respuesta.
- Conversión de pesos SmolLM2 / mindx-genN fusionados a GGUF F16 de forma byte-idéntica a llama.cpp, con fijación por sha256.
- Interfaz de operador y coach en `https://mindx.pythai.net/coach` y API pública de trabajos de entrenamiento con autenticación bearer.
- CLI con 9 verbos, incluyendo `init`, `bench`, `serve` y `--dry-run`.

## Casos de uso

- Fine-tuning de LLMs de pesos abiertos en hardware AMD: el framework permite entrenar adaptadores LoRA sobre una MI300X con ROCm 7.2.1, evitando la dependencia de CUDA y ofreciendo un plan de entrenamiento fijo desde el inicio gracias a la sonda de autotune AOT.
- Autoentrenamiento de un agente mindX: el ciclo de sueño de mindX escribe datos JSONL que el framework consume mediante la fuente `mindx_dreams` para fine-tunear un modelo de fallback pequeño en una única GPU, cerrando el bucle de mejora continua.
- Verificación de que el entrenamiento funciona: el bucle dcoach imprime una persona en un modelo pequeño sobre CPU y mide la recall antes y después (por ejemplo, de 0.07 a 0.28), con un veredicto aprobado que alimenta el siguiente ciclo de autotune.
- Despliegue de modelos fine-tuneados como servicio compatible con OpenAI: `mindxtrain serve run.yaml --to vllm` o `--to sglang` lanza el servidor con el LoRA servido nativamente o fusionado, con logs y pid bajo `out/runs/<run>/serve/<to>/`, y retorna cuando `/v1/models` lista la etiqueta.
- Servido con verificación criptográfica de respuestas: mediante bankml, cada respuesta incluye un recibo con sha256 de modelo, petición y respuesta, útil en entornos donde se requiere trazabilidad auditable de las inferencias.
- Conversión y publicación de pesos a GGUF: `mindxtrain serve run.yaml --to bankml` fusiona el LoRA y ejecuta `bankml create` para convertir pesos SmolLM2 / mindx-genN a GGUF F16 byte-idéntico a llama.cpp, fijándolos por sha256.
- Integración en pipelines de CI/CD de entrenamiento: la CLI con 9 verbos y la opción `--dry-run` permiten validar planes de entrenamiento sin GPU y detectar configuraciones incompatibles antes de lanzar trabajos reales.
- Evaluación y cuantización: con los extras `ml`, `eval` y `data` instalados, el framework cubre entrenamiento, evaluación y curación de datos en un único paquete ordenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Instalación base solo para CPU: funciona en un portátil sin GPU y pasa la suite completa de pytest (564 tests en la instalación base, 672 en verde con los extras de entrenamiento).
- Pasos de GPU (`bench` sin `--dry-run`, `train`, `quantize`, `serve`): requieren una AMD MI300X con ROCm 7.2.1, ejecutándose dentro de la imagen `rocm/primus:v26.2`.
- En hosts sin GPU, `serve` utiliza los backends de CPU y rechaza configuraciones que requieren GPU indicando el motivo.
- vLLM requiere instalar el extra `serve` (`uv sync --extra serve`); SGLang debe instalarse por separado.
- bankml es un runtime en Rust sin dependencias, token-idéntico a llama.cpp b11192, que sirve endpoints OpenAI y Ollama desde su propio forward pass.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Framework | Enfoque | Hardware objetivo | Autotune | Licencia |
|---|---|---|---|---|
| mindXtrain | Fine-tuning LoRA + serving con proof-of-recall | AMD MI300X (ROCm 7.2.1) | AOT fijo de 60 s, JIT prohibido en producción | Apache 2.0 |
| Axolotl | Fine-tuning de LLMs | GPU NVIDIA principalmente | JIT | Apache 2.0 |
| LLaMA-Factory | Fine-tuning de LLMs | GPU NVIDIA | JIT | Apache 2.0 |
| Unsloth | Fine-tuning optimizado en memoria | GPU NVIDIA | JIT | Apache 2.0 |
| torchtune | Fine-tuning nativo de PyTorch | GPU NVIDIA | JIT | BSD |
| Primus | Entrenamiento distribuido | AMD (ROCm) | JIT | No disponible |

La comparativa se limita a los datos disponibles en la información proporcionada; no se dispone de benchmarks comparativos de rendimiento entre estos frameworks.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: su tamaño es 0.0 GB y no es un modelo descargable para inferencia directa.
- El proyecto se declara en estado de "production deployment in progress", por lo que no está finalizado para producción.
- Los pasos de GPU requieren hardware AMD MI300X con ROCm 7.2.1; no hay soporte documentado para GPU NVIDIA en la información disponible.
- bankml rechaza, indicando el motivo, las configuraciones cuantizadas (FP8, MXFP4, GPTQ, Q8_0, Q4_K), las arquitecturas que no sean Llama y las instrucciones de Modelfile que no puede reproducir.
- El repositorio upstream en GitHub está archivado; todo el desarrollo nuevo se concentra en el Hub de Hugging Face.
- El repositorio tiene cero descargas y cero likes, sin evidencia pública de adopción.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma, al no tratarse de un modelo de lenguaje con pesos publicados.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto depende de componentes externos (vLLM, SGLang, bankml, ROCm) con sus propias licencias y requisitos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PYTHAI/mindXtrain
- Repositorio upstream en GitHub (archivado): https://github.com/Professor-Codephreak/mindXtrain
- Commit de fork: https://github.com/Professor-Codephreak/mindXtrain/commit/661bd411738d11e633b25c681bbd5676556bab7d
- Dataset mindXascension: https://huggingface.co/datasets/PYTHAI/mindXascension
- Dataset mindX-docs: https://huggingface.co/datasets/PYTHAI/mindX-docs
- Mapeo de mindX-docs: https://huggingface.co/datasets/PYTHAI/mindX-docs/blob/main/MAPPING.md
- Generación aceptada mindXtrain39: https://huggingface.co/PYTHAI/mindXtrain39
- Interfaz de operador y coach: https://mindx.pythai.net/coach
- API pública de trabajos de entrenamiento: https://mindx.pythai.net/v1/training/jobs
- bankml: https://github.com/cryptoAGI/bankml
