# serion78/cieri-7b-salivo

## Resumen

Cieri-7B-Salivo es un paquete de inferencia local que combina el modelo base Qwen/Qwen2.5-Coder-7B-Instruct (7.000 millones de parámetros, familia Qwen2.5, orientado a código) cuantizado a IQ4_XS en formato GGUF, junto con dos adaptadores LoRA propios (v1 y v2) denominados "Salivo", verificados con el backend Kiln. Lo publica el usuario serion78 (propietario Serion, con Ciel como co-mantenedor) dentro del proyecto Cieri-LLM, un arnés de ejecución local para llama.cpp.

El objetivo declarado es ofrecer inferencia rápida en hardware de consumo: la model card indica unos 4,8 GB de VRAM en una RTX 4060 8 GB de portátil. Los LoRA están orientados a mejorar razonamiento y a una tarea específica de "compilación Salivo", medida con un script de evaluación propio (eval_reasoning.py) sobre un conjunto reducido de muestras.

Su relevancia es limitada pero concreta: demuestra un flujo de trabajo reproducible de cuantización + adaptadores LoRA en GGUF para llama.cpp, con métricas declaradas por el autor. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no hay model card detallada de arquitectura ni de datos de entrenamiento, y los benchmarks son internos y de muestra pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2.5 (heredada del modelo base Qwen2.5-Coder-7B-Instruct); no se detalla en la model card |
| Parametros totales | 7B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | IQ4_XS (GGUF); adaptadores LoRA en GGUF de 40,4 MB cada uno |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base cuantizado + adaptadores LoRA en GGUF) |

## Arquitectura y entrenamiento

El modelo es una cuantización IQ4_XS del Qwen2.5-Coder-7B-Instruct original, derivada de la cuantización de bartowski (bartowski/Qwen2.5-Coder-7B-Instruct-GGUF). Sobre esa base se aplican dos adaptadores LoRA denominados "Salivo", entrenados por el autor y verificados con el backend Kiln. El paquete está pensado para cargarse dentro del arnés Cieri-LLM, que ejecuta el modelo con llama.cpp y aplica los adaptadores en tiempo de inferencia ("Live LoRA Adapters").

No se proporcionan datos sobre el número de tokens de entrenamiento de los LoRA, la composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se documenta ninguna innovación técnica más allá del propio flujo de cuantización y aplicación de adaptadores. La model card menciona dos versiones: v1 (por defecto), orientada a razonamiento, y v2 (Stage-2), orientada a la compilación Salivo.

## Capacidades

- Generación de texto y código, heredada de Qwen2.5-Coder-7B-Instruct.
- Razonamiento y depuración de código, con métricas declaradas por el autor en su script de evaluación.
- Tarea específica de "compilación Salivo" (salivo_compile), definida dentro del proyecto Cieri-LLM; su semántica exacta no se documenta en la información disponible.
- Soporte de adaptadores LoRA en formato GGUF aplicables en tiempo de inferencia con llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el paquete está diseñado para ejecutarse en una GPU de consumo de 8 GB (RTX 4060 Laptop) con unos 4,8 GB de VRAM, lo que permite autocompletado y generación de código sin conexión a servicios en la nube.
- Depuración de errores en un flujo de desarrollo: la model card reporta un 50,0% de pass@1 en la tarea de debugging con los LoRA aplicados, útil como asistente interactivo para localizar fallos en fragmentos de código.
- Razonamiento paso a paso sobre problemas de programación: el LoRA v1 alcanza un 85,7% de pass@1 y un 100,0% de pass@2 en la tarea de reasoning según la evaluación del autor, adecuado para experimentación con cadenas de razonamiento en local.
- Integración en el arnés Cieri-LLM: el modelo se carga mediante engine_server.py y se descarga con huggingface_hub, por lo que encaja en pipelines de experimentación reproducibles con llama.cpp.
- Evaluación comparativa de adaptadores LoRA: al incluir dos versiones (v1 y v2) con métricas separadas, sirve para estudiar el compromiso entre razonamiento (v1) y compilación Salivo (v2) en un mismo modelo base.
- Prototipado educativo de cuantización y LoRA en GGUF: el repositorio documenta los ficheros, tamaños y comandos de descarga, lo que lo hace útil como ejemplo práctico de cómo empaquetar un modelo cuantizado con adaptadores para llama.cpp.

## Benchmarks y rendimiento

Los datos provienen de eval_reasoning.py con samples=2, k=2 y SALIVO_BACKEND=kiln, según la model card. Son métricas internas del autor, con muestra pequeña, y no deben compararse directamente con benchmarks públicos.

| Modelo | reasoning (p@1 / p@2) | debugging (p@1) | salivo_compile (p@1 / p@2) | Overall (p@1 / p@2) |
|---|---:|---:|---:|---:|
| 1.5B v1 BARE (sin arnés) | 28,6% / 28,6% | 25,0% | 60,0% / 60,0% | 37,5% / 37,5% |
| 1.5B v1 + Cieri Harness | 35,7% / 42,9% | 25,0% | 100,0% / 100,0% | 53,1% / 56,2% |
| 7B IQ4_XS (sin ajuste + arnés) | 71,4% / 85,7% | 50,0% | 30,0% / 40,0% | 53,1% / 68,8% |
| 7B IQ4_XS + LoRA v1 | 85,7% / 100,0% | 50,0% | 40,0% / 40,0% | 62,5% / 56,2% |
| 7B IQ4_XS + LoRA v2 | 64,3% / 71,4% | 50,0% | 60,0% / 80,0% | 59,4% / 68,8% |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB según la model card, con el modelo IQ4_XS y los LoRA cargados.
- GPU recomendada por el autor: RTX 4060 8 GB de portátil.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM según el dato declarado; no se especifican otras configuraciones.
- Opciones de despliegue: llama.cpp (librería declarada) y el arnés Cieri-LLM (engine_server.py); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cieri-7B-Salivo (este modelo) | 7B (no verificado) | No disponible | Benchmarks internos del autor (ver tabla) | apache-2.0 | Hugging Face, 0 descargas / 0 likes |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en la información proporcionada | No disponible en la información proporcionada | apache-2.0 | Hugging Face (Qwen/Qwen2.5-Coder-7B-Instruct) |
| Cuantización GGUF de bartowski del base | 7B | No disponible en la información proporcionada | No disponible en la información proporcionada | apache-2.0 (heredada) | Hugging Face (bartowski/Qwen2.5-Coder-7B-Instruct-GGUF) |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (por ejemplo, otros modelos de código de 7B) más allá de las referencias al modelo base y a la cuantización de bartowski citadas en la model card.

## Limitaciones y advertencias

- Los benchmarks son internos, con samples=2 y k=2, y provienen del propio autor; la muestra es demasiado pequeña para extraer conclusiones robustas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documentan datos de entrenamiento de los LoRA (tokens, composición del dataset, método de ajuste), lo que impide evaluar sesgos o riesgo de sobreajuste.
- La tarea "salivo_compile" es específica del proyecto Cieri-LLM y su definición no está documentada en la información disponible; los resultados en esa tarea no son transferibles a otros contextos.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe más allá de lo que herede el modelo base.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-7B-Instruct y de la cuantización de bartowski, ya que el paquete las hereda.
- La model card no detalla la longitud de contexto efectiva tras la cuantización ni el comportamiento con contextos largos.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/serion78/cieri-7b-salivo
- Repositorio GitHub del proyecto: https://github.com/Serion89/cieri-llm
- Release con adaptadores LoRA: https://github.com/Serion89/cieri-llm/releases/tag/v0.2.0-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Cuantización de referencia: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF
- Perfil del co-mantenedor: https://github.com/Ciel-441
