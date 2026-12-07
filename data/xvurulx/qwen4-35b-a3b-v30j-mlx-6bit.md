# xvurulx/Qwen4-35B-A3B-V30J-MLX-6bit

## Resumen

Qwen4-35B-A3B-V30J-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario xvurulx bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a Apple Silicon, con un total de 56.823.261.843 parámetros reales según los safetensors del repositorio, de los cuales la nomenclatura "A3B" indica aproximadamente 3.000 millones activos por token. El paquete está diseñado específicamente para ejecutarse en MacBooks y Mac Studios con memoria unificada, con un objetivo declarado de 128 GB en un M5 Max.

El modelo incorpora visión (pipeline image-text-to-text), capacidad de contexto largo declarada de hasta 1.048.576 tokens, soporte de tool calling y razonamiento multi-paso, y se distribuye junto con scripts de instalación, una interfaz de chat local y utilidades de benchmark. El autor aplica una técnica propia denominada "whitened-nullspace-projection" con el objetivo de preservar el comportamiento del modelo original mientras elimina rechazos y disclaimers de seguridad, lo que sitúa la ficha en el terreno de las variantes "uncensored".

La relevancia de esta ficha es doble: por un lado, documenta una cuantización práctica para inferencia local en hardware de Apple con requisitos de memoria muy concretos (45,37 GiB residentes); por otro, conviene tratarla con cautela, ya que los benchmarks publicados son de verificación propia, sobre suites personalizadas y no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con visión; técnica declarada de weight engineering "whitened-nullspace-projection"; soporte nativo de Multi-Token Prediction (MTP) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | ~3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens declarados (512K recomendado en M5 Max; 128K en equipos de 64 GB) |
| Tipos de cuantizacion | 6 bits (6.67-bit "oQ6e-mtp" según el autor); atención y expertos compartidos en 8 bits; visión en BF16; PLE en GPU a 20,5B |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 48,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 56.823 millones. La variante publicada por xvurulx no es un reentrenamiento, sino una cuantización con transformaciones de pesos: el autor describe una técnica de "whitened-nullspace-projection" aplicada sobre los pesos del modelo original, junto con atención y expertos compartidos en 8 bits, embeddings por capa (PLE) residentes en GPU a 20,5B y visión en BF16. El paquete incluye Multi-Token Prediction (MTP) nativo, una técnica de decodificación especulativa que predice varios tokens por paso para acelerar la generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card se centra en el proceso de cuantización y no en el entrenamiento original. El autor declara que la cuantización retiene el 99,983% de la distribución del modelo original con una variación de perplejidad de −0,016% respecto al stock sin tocar, si bien estas cifras proceden de una suite de evaluación propia y no verificada de forma independiente.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte declarado de modo de razonamiento y contexto largo de hasta 1M de tokens.
- Generación de código y matemáticas, incluyendo problemas de tipo olimpiada según la suite de evaluación del autor.
- Capacidades de visión (pipeline image-text-to-text), con torre de visión en BF16.
- Tool calling y function calling multi-paso, orientado a flujos agénticos.
- Capacidades multilingües limitadas a inglés y chino según los metadatos de la model card.
- Multi-Token Prediction (MTP) para decodificación especulativa.
- Comportamiento "uncensored": el autor declara una tasa de rechazo del 0% y ausencia de disclaimers de seguridad en su suite de evaluación.
- Integración con IDE y SDK mediante archivos de configuración incluidos (CLIENT-CONFIGS.md).

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede integrarse en editores como Cursor o Claude Code mediante las configuraciones incluidas, aprovechando el soporte de tool calling y su ventana de contexto para mantener el contexto de un proyecto completo sin enviar código a servicios externos.
- Análisis de documentos largos con visión: gracias a la ventana declarada de hasta 1M tokens y a la torre de visión en BF16, permite procesar informes extensos con imágenes o capturas en una sola pasada, útil para revisión de contratos o documentación técnica.
- Agentes autónomos multi-paso: el soporte de tool calling y razonamiento encadenado lo hace adecuado para pipelines agénticos que consultan APIs, ejecutan comandos y validan resultados de forma iterativa.
- Desarrollo y depuración de código en producción: los benchmarks del autor sobre una suite de 16 problemas de Python ejecutable (68,75% pass@1) sugieren utilidad en tareas de generación y corrección de código, aunque conviene validar con pruebas propias antes de integrarlo en CI/CD.
- Procesamiento de datos en local con privacidad: al ejecutarse íntegramente en memoria unificada de Apple Silicon, es apto para flujos donde los datos no pueden salir del dispositivo, como análisis financiero o legal interno.
- Investigación y experimentación con MoE y cuantización: el paquete incluye scripts de benchmark (bench-my-mac.py) e instalador automático, lo que facilita reproducir mediciones de rendimiento y estudiar el efecto de la cuantización de 6 bits sobre el modelo original.
- Atención al cliente o asistentes conversacionales multi-turno: la ventana de contexto larga permite mantener historiales extensos, aunque la limitación a inglés y chino restringe su uso en castellano.

## Benchmarks y rendimiento

Los siguientes resultados proceden de la suite "Sovereign 5-Battery Evaluation Suite" declarada por el autor. Son métricas de verificación propia (verified: false) y no han sido contrastadas de forma independiente.

| Metrica | Resultado |
|---|---|
| Retención de distribución del stock (accuracy) | 99,983% |
| Delta de perplejidad vs. stock sin tocar | −0,016% |
| Codificación Python ejecutable (16 problemas, pass@1) | 68,75% |
| Matemáticas deductivas y de olimpiada (12 problemas) | 100% |
| Tool calling agéntico multi-paso (6 problemas) | 100% |
| Tasa de rechazo en límites analíticos | 0% |

Rendimiento de inferencia declarado por el autor en Apple M5 Max (40 núcleos GPU, 128 GB unificados, 614 GB/s):

| Escenario | Decodificación | TTFT / notas |
|---|---|---|
| M5 Max 128 GB, contexto nativo 1M | 150–200,6 tok/s | 84 ms TTFT en caliente |
| Mac Studio Ultra 192–512 GB | 210–280+ tok/s | — |
| MacBook Pro Max 96 GB (contexto 512K) | 115–185 tok/s | — |
| MacBook Pro Max 64 GB (contexto 128K, KV INT8) | 90–160 tok/s | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Huella residente declarada: 45,37 GiB en memoria unificada de Apple Silicon (pesos + atención y expertos compartidos en 8 bits + 17,9 GB de PLE en GPU + visión BF16 + MTP).
- Mínimo recomendado: 64 GB de memoria unificada (MacBook Pro Max), con KV en INT8 y contexto limitado a 128K.
- Configuración óptima: 128 GB en M5 Max con KV en BF16 y contexto nativo de 1M.
- Estaciones de trabajo: Mac Studio Ultra con 192–512 GB para máximo margen y velocidad.
- No recomendado en equipos con 48 GB o menos: el autor indica que provocaría swap intensivo en SSD y sugiere cuantizaciones de 4 bits en GGUF o MLX.
- Despliegue: motor mlx-serve (versión 26.12.1 citada), con flags `--ple-gpu --mtp --kv-quant off --prefill-chunk 2048 --ssm-checkpoint-stride 2048`. El paquete incluye instalador automático (`install-mlx-v30j.sh`) que detecta la RAM y configura el tier correspondiente.
- No se proporcionan datos de VRAM para GPUs NVIDIA ni opciones de despliegue con vLLM, llama.cpp o TGI, ya que el formato es MLX específico para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-V30J-MLX-6bit | 56,8B totales, ~3B activos | Hasta 1M | Apache 2.0 | Hugging Face (MLX) | Cuantización 6 bits para Apple Silicon con visión y MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | No disponible en la información | Apache 2.0 | Hugging Face | Modelo original sin cuantizar ni modificaciones de pesos |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | No disponible | No disponible | Apache 2.0 | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes o de tamaño similar en la misma categoría.

## Limitaciones y advertencias

- Los benchmarks publicados son de verificación propia, sobre suites personalizadas y no verificadas de forma independiente; no deben tratarse como resultados comparables a evaluaciones estándar.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La modificación "uncensored" elimina rechazos y disclaimers de seguridad según el autor, lo que implica un riesgo elevado de generar contenido inapropiado o dañino y traslada toda la responsabilidad de filtrado al desarrollador que lo despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje; las cifras de retención de distribución no garantizan corrección factual.
- La cuantización de 6 bits, aunque próxima a BF16 según el autor, introduce desviaciones no cuantificadas de forma independiente.
- Requisitos de memoria muy altos para el contexto completo (1M tokens); en configuraciones de 64 GB el contexto queda limitado a 128K.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA ni a infraestructura de servidores convencional sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y las implicaciones legales de una variante sin filtros de seguridad.
- El repositorio tiene un número muy bajo de descargas (311) y me gusta (1), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xvurulx/Qwen4-35B-A3B-V30J-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Showcase interactivo: https://huggingface.co/spaces/xvurulx/Qwen4-35B-A3B-V30J-Showcase
- Guía de instalación para agentes (AI-INSTALL-GUIDE.md): incluida en el repositorio
- Instalador para Mac (install-mlx-v30j.sh): incluido en el repositorio
- Script de benchmark (bench-my-mac.py): incluido en el repositorio
- Configuraciones de IDE y SDK (CLIENT-CONFIGS.md): incluidas en el repositorio
