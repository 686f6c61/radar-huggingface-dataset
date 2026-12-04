# olka-fi/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una cuantización de solo pesos (weight-only) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario olka-fi. El modelo base es un transformer disperso de tipo Mixture-of-Experts (MoE) con capacidades de imagen-a-texto, desarrollado por el equipo Qwen de Alibaba. Esta versión reduce el checkpoint de aproximadamente 114 GB en bf16 a unos 66 GB aplicando cuantización MXFP4 únicamente a los expertos enrutados del bloque MoE, manteniendo el resto de los pesos en bf16 sin alteración.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware con memoria unificada limitada, como una NVIDIA DGX Spark (GB10), manteniendo una calidad cercana al original: el error relativo de pesos medido en los expertos cuantizados es de aproximadamente un 11,5 % (similitud coseno de 0,993). El modelo conserva el pipeline image-text-to-text, por lo que mantiene la torre de visión intacta en bf16.

El checkpoint se distribuye en formato compressed-tensors (`mxfp4-pack-quantized`), generado con llm-compressor 0.15.0 y pensado para servirse con vLLM mediante una imagen específica (`vllm/vllm-openai:qwen4`), ya que el soporte de Qwen4 aún no está en una release estable de vLLM. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención completa y lineal (Mamba), hiper-conexiones, torre de visión y cabeza MTP; cuantización MXFP4A16 en expertos enrutados |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio recomendada (`--max-model-len 32768`) |
| Tipos de cuantizacion | MXFP4A16: pesos FP4 (E2M1) en grupos de 32 con escalas E8M0 compartidas; activaciones en 16 bits; solo expertos enrutados cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (`mxfp4-pack-quantized`); repo de 66,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención completa con atención lineal de tipo Mamba, hiper-conexiones, una torre de visión para entrada de imágenes y una cabeza MTP (multi-token prediction) para decodificación especulativa. La capa MoE contiene 40 capas con 256 expertos enrutados cada una, además de expertos compartidos, routers y tablas de embedding n-gram por capa (PLE) de aproximadamente 41 GB. Esta cuantización afecta exclusivamente a las proyecciones gate, up y down de los expertos enrutados (unos 32B parámetros), dejando en bf16 el `lm_head`, los `embed_tokens`, las tablas PLE, la atención completa y lineal (incluido el indexador QSA), los expertos compartidos, los routers, las hiper-conexiones, las conv1d, la torre de visión y la cabeza MTP.

El proceso de cuantización es data-free (sin conjunto de calibración) mediante redondeo al más cercano, ejecutado con `llmcompressor.model_free_ptq`. No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica destacable es la preservación bit a bit de todos los pesos sensibles a la calidad y la conversión del almacenamiento de expertos de tensores 3D fusionados a tensores por experto (`experts.{i}.gate_proj`, etc.).

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto), según el pipeline image-text-to-text.
- Razonamiento matemático: obtiene 95,5 en GSM8K sin modo thinking, lo que evidencia capacidad de resolución de problemas aritméticos.
- Modo thinking configurable: el servicio admite `--reasoning-parser qwen4` y el parámetro `reasoning_effort` (la evaluación se hizo con `none`).
- Tool calling / function calling: soportado vía `--tool-call-parser qwen4` en vLLM.
- Decodificación especulativa con la cabeza MTP (hasta 3 tokens especulativos, con compartición de índice entre iteraciones).
- Capacidades multilingües: no disponible en la información proporcionada.
- Procesamiento de imágenes a través de la torre de visión conservada en bf16.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para historiales largos e instrucciones de negocio extensas, con tool calling para consultar sistemas internos.
- Asistente multimodal de documentación: al aceptar imagen y texto, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos, manteniendo la torre de visión intacta en bf16.
- Razonamiento matemático y financiero: su rendimiento de 95,5 en GSM8K lo hace adecuado para cálculo de presupuestos, validación de facturas o resolución de problemas cuantitativos en pipelines automatizados.
- Agentes multi-paso con herramientas: la combinación de tool calling, modo thinking y decodificación especulativa permite construir agentes que planifican, invocan APIs y verifican resultados con latencia reducida.
- Despliegue en hardware de borde o estación de trabajo: con unos 22 GiB de pesos en GPU y 66 GB de repo, puede servirse en una DGX Spark (GB10) o en GPUs con memoria unificada, habilitando inferencia local de un MoE de 35B.
- Generación de código asistida con contexto largo: la ventana de 32k permite incluir repositorios o módulos completos en el prompt, y el tool calling facilita integraciones con linters o ejecutores de tests.
- Prototipado de investigación en cuantización: sirve como referencia para estudiar el impacto de MXFP4 en expertos MoE, dado que el resto de pesos permanece en bf16 y permite aislar el efecto de la cuantización.

## Benchmarks y rendimiento

| Benchmark | Este modelo |
|---|---|
| GSM8K (test completo, 1.319 preguntas, sin thinking, greedy, 0-shot) | 95,5 (1.260/1.319) |

Throughput medido en una DGX Spark (GB10) con `vllm/vllm-openai:qwen4`, prompts de GSM8K y 512 tokens generados:

| Peticiones concurrentes | Decodificación por petición sin MTP | Salida total sin MTP | Decodificación por petición con MTP (3 tokens) | Salida total con MTP | Aceleración | Tokens aceptados por paso |
|---|---|---|---|---|---|---|
| 1 | 34,5 tok/s | 34 tok/s | 59,4 tok/s | 58 tok/s | 1,72× | 2,92 |
| 4 | 30,3 tok/s | 120 tok/s | 43,6 tok/s | 168 tok/s | 1,39× | 2,93 |
| 16 | 18,2 tok/s | 289 tok/s | 24,5 tok/s | 372 tok/s | 1,29× | 2,85 |

Tiempo hasta el primer token: 83, 188 y 405 ms sin MTP; 132, 204 y 444 ms con MTP para 1, 4 y 16 peticiones concurrentes. No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GiB de pesos en GPU con los expertos en MXFP4 y el resto en bf16; el resto del checkpoint (tablas n-gram PLE, unos 41 GB) se mantiene en memoria host.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware de referencia validado; en GPUs discretas se requiere al menos 24 GB de VRAM para pesos más caché KV, aunque no se documenta validación en A100/H100.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 5090) siempre que se gestione la memoria host para las tablas PLE; no se aportan mediciones en estas GPUs.
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:qwen4` (arm64 y amd64); no se documenta soporte en llama.cpp, Ollama ni TGI.
- Configuración de memoria en GB10: con `--gpu-memory-utilization 0.80` y MTP quedan ~1,6 GiB para caché KV (41k tokens) y las peticiones se encolan a 16 concurrentes; con 0.90 hay 13,7 GiB de caché KV (341k tokens). `--max-num-seqs 64` es necesario con MTP para no superar los bloques de estado de atención lineal.
- Latencia y throughput: ver tabla de benchmarks; el mejor rendimiento agregado medido es de 372 tok/s con MTP y 16 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4 (este) | 56,8B totales / 3B activos | 32.768 | MXFP4A16 en expertos | Apache 2.0 | Hugging Face, vLLM imagen qwen4 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma familia o tamaño para completar la comparativa con cifras de rendimiento.

## Limitaciones y advertencias

- La cuantización introduce un error relativo de pesos de aproximadamente el 11,5 % en los expertos enrutados; aunque la similitud coseno es alta (0,993), puede haber degradación en tareas sensibles a la precisión numérica.
- El método es data-free (sin calibración), por lo que no se ha optimizado para dominios específicos.
- El soporte de Qwen4 no está en una release estable de vLLM; es necesario usar la imagen `vllm/vllm-openai:qwen4`, lo que implica riesgo de cambios de API y menor soporte a largo plazo.
- En GB10, la memoria es unificada y `--gpu-memory-utilization` cuenta las tablas n-gram en memoria host; una configuración inadecuada deja la caché KV muy reducida y provoca encolado de peticiones.
- Con MTP activado, el valor por defecto de `--max-num-seqs` (256) supera los bloques de estado de atención lineal y el arranque falla; debe fijarse en 64.
- El idioma y la cobertura multilingüe no están documentados en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo base de gran tamaño, se recomienda validación humana en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento originales.
- El pipeline image-text-to-text requiere gestión de imágenes; no se documentan límites de resolución o número de imágenes por petición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olka-fi/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- README del modelo base incluido en el repo: ./README-base-model.md
- Licencia: ./LICENSE
