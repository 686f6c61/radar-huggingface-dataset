# original-el8/Step-5-Preview-FLARE

## Resumen

Step-5-Preview-FLARE es un paquete de ejecución en calidad alfa preparado para el modelo Step-5 Preview de StepFun, distribuido por el usuario original-el8 y construido exclusivamente para la vista previa comunitaria del runtime Flare. Incluye pesos del modelo, kernels CUDA compilados y grafos de ejecución capturados, por lo que no puede cargarse directamente con Transformers, vLLM, SGLang ni llama.cpp: requiere el runtime nativo en Rust de Flare.

El paquete implementa una receta de cuantización mixta: expertos enrutados en NVFP4, proyecciones gate/up en MXFP8 y cachés KV en FP8. Soporta atención dispersa con ventana deslizante y regiones comprimidas, entradas de imagen y predicción multi-token causal (MTP) para decodificación especulativa. Está preparado para paralelismo tensorial de cuatro vías sobre cuatro GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, con hasta 16 peticiones concurrentes, hasta tres tokens borrador MTP por ronda y hasta cuatro imágenes por petición.

Su relevancia radica en que muestra una vía de despliegue de inferencia de alto rendimiento fuera del ecosistema Python habitual, con ajuste de kernels y captura de grafos realizados en la fase de preparación. El límite de secuencia preparado es de 466.048 tokens, aunque el contexto disponible depende de la memoria GPU destinada a almacenamiento KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención dispersa (ventana deslizante y regiones comprimidas) y predicción multi-token causal (MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la receta usa expertos enrutados, lo que sugiere arquitectura MoE, pero no se especifica el número) |
| Longitud de contexto | 466.048 tokens (límite de secuencia preparado; el contexto real depende de la memoria GPU para KV) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (proyecciones gate/up), FP8 (cachés KV) |
| Idiomas soportados | no disponible |
| Licencia | stepfun-model-license-1.0 (other) |
| Formato de pesos | safetensors firmados (step5-tp4-mtp3-c16-fp8kv-signed.safetensors) |

## Arquitectura y entrenamiento

La información disponible corresponde a un paquete de runtime, no a una model card de entrenamiento. Se sabe que el modelo base es stepfun-ai/Step-5-Preview-NVFP4 y que la receta de Flare combina expertos enrutados en NVFP4 con proyecciones gate/up en MXFP8 y cachés KV en FP8. La arquitectura incorpora atención dispersa con ventana deslizante y regiones comprimidas, además de predicción multi-token causal (MTP) empleada para decodificación especulativa con hasta tres tokens borrador por ronda.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable del paquete es la preparación previa de kernels CUDA y la captura de grafos de ejecución, de modo que el servicio se ejecuta mediante el runtime nativo en Rust de Flare sin Python ni compilación en tiempo de ejecución. El paquete ocupa aproximadamente 350 GB y requiere al menos 360 GB de disco libre para la descarga.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Entrada de imágenes: hasta cuatro imágenes por petición según la configuración preparada.
- Decodificación especulativa mediante predicción multi-token causal (MTP), con hasta tres tokens borrador por ronda.
- Atención dispersa con ventana deslizante y regiones comprimidas para manejar secuencias muy largas (hasta 466.048 tokens preparados).
- Servicio concurrente: hasta 16 peticiones simultáneas en la configuración de referencia.
- Caché de prefijos en disco para reutilizar estado de prompts y conversaciones entre peticiones.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Análisis de documentos extensos con imágenes: el límite de secuencia preparado de 466.048 tokens permite procesar informes, expedientes o contratos largos junto con figuras y capturas, manteniendo el contexto completo en una sola petición.
- Procesamiento por lotes de alto rendimiento en un host: con cuatro RTX PRO 6000 Blackwell y hasta 16 peticiones concurrentes, el paquete es adecuado para servir cargas de trabajo intensivas en un entorno controlado sin dependencias de Python.
- Evaluación de técnicas de decodificación especulativa: la integración nativa de MTP con hasta tres tokens borrador por ronda permite medir ganancias de latencia en un runtime en Rust sin sobrecarga de orquestación Python.
- Reutilización de contexto conversacional: la caché de prefijos en disco (configurable, por ejemplo hasta 100 GiB) permite reanudar conversaciones o prompts repetidos sin recalcular todo el prefijo, útil en asistentes con system prompts largos.
- Investigación en cuantización mixta: la combinación NVFP4/MXFP8/FP8 sirve como banco de pruebas para estudiar el impacto de cada esquema de cuantización en calidad y rendimiento sobre hardware Blackwell.
- Despliegue aislado en contenedor: el flujo con Docker y el runtime Flare facilita entornos reproducibles con GPU dedicadas, adecuado para laboratorios que necesitan inferencia multimodal sin exponer el modelo a frameworks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está preparado para cuatro GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB cada una (384 GB totales) en un único host, con paralelismo tensorial de cuatro vías.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (revisión `gb202`). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo; el requisito mínimo documentado son cuatro GPU profesionales Blackwell.
- Almacenamiento: aproximadamente 350 GB de paquete y al menos 360 GB libres para la descarga; espacio adicional si se habilita la caché de prefijos en disco.
- Opciones de despliegue: exclusivamente el runtime Flare (imagen Docker `ghcr.io/local-inference-lab/flare:latest` o instalación en host con `flare run`). No es compatible con Transformers, vLLM, SGLang ni llama.cpp.
- Concurrencia y latencia: hasta 16 peticiones concurrentes y hasta tres tokens borrador MTP por ronda; no se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Step-5-Preview-FLARE (este) | no disponible | 466.048 tokens preparados | safetensors firmados, solo Flare | stepfun-model-license-1.0 | Paquete alfa para vista previa comunitaria |
| stepfun-ai/Step-5-Preview-NVFP4 | no disponible | no disponible | safetensors NVFP4 | stepfun-model-license-1.0 | Modelo base en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base stepfun-ai/Step-5-Preview-NVFP4, del que este paquete deriva y cuya model card se cita para los valores por defecto de muestreo (temperatura 1.0, top-p 0.95, top-k desactivado). No se dispone de datos de rendimiento ni de especificaciones de modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Calidad alfa: el propio autor describe el paquete como alpha-quality y destinado exclusivamente a una vista previa comunitaria de Flare.
- Dependencia total de Flare: los archivos no pueden cargarse con Transformers, vLLM, SGLang ni llama.cpp; cualquier uso fuera de Flare no está soportado.
- Hardware muy restrictivo: requiere cuatro RTX PRO 6000 Blackwell de 96 GB en un mismo host; no hay ruta documentada para otros aceleradores.
- Licencia: stepfun-model-license-1.0 (categoría "other"); deben revisarse los términos antes de cualquier uso comercial.
- Contexto efectivo variable: aunque el límite preparado es de 466.048 tokens, el contexto disponible depende de la memoria GPU reservada para KV.
- Idiomas y sesgos: no se documentan idiomas soportados ni análisis de sesgos en la información disponible.
- Riesgo de alucinación: no se aportan evaluaciones de fiabilidad ni benchmarks que permitan cuantificarlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La información disponible no detalla el proceso de entrenamiento ni datos de evaluación, por lo que no es posible verificar afirmaciones de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/original-el8/Step-5-Preview-FLARE
- Modelo base: https://huggingface.co/stepfun-ai/Step-5-Preview-NVFP4
- Model card del modelo base (notas de evaluación): https://huggingface.co/stepfun-ai/Step-5-Preview-NVFP4#evaluation-notes
- Licencia: https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE.txt
- Imagen Docker de Flare: ghcr.io/local-inference-lab/flare:latest
