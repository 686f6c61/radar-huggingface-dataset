# SLM-Records/appvoid__picollama

## Resumen

picollama es un modelo de lenguaje base de escala reducida (35,155,584 parametros) desarrollado por SLM-Records dentro de su linea de experimentacion en modelado de lenguaje compacto ("Small-scale language modeling. Experimental by design."). Se presenta como un modelo "deep, compact" entrenado desde cero sobre 23.000 millones de tokens con el tokenizador de TinyLlama, orientado exclusivamente a generacion de texto en ingles.

El modelo busca explorar hasta donde puede llegar un transformer muy pequeño con un presupuesto de entrenamiento relativamente alto respecto a su tamano. Es relevante dentro del ecosistema open source como caso de estudio academico de scaling y como baseline para investigacion en modelos sub-100M, aunque sus cifras de evaluacion (HellaSwag 28,38 %, ARC Challenge 22,87 %) indican un rendimiento muy por debajo de modelos pequenos consolidados como los de la familia Pythia o SmolLM.

La ficha se basa en los metadatos del Hub y en la model card publicada; no se dispone de informacion detallada sobre arquitectura interna, proceso de entrenamiento o resultados adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only); detalles internos no disponibles |
| Parametros totales | 35.155.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 0,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card lo describe como un modelo "deep, compact" entrenado sobre 23.000 millones de tokens con el tokenizador de TinyLlama (vocabulario de 32.000 tokens aproximadamente). Los datos proceden de tres corpus publicos: HuggingFaceFW/fineweb-edu, CEAMFA/rewrite y openbmb/Ultra-FineWeb-L3, todos orientados a texto educativo o reescrito de calidad alta en ingles. No se documenta si hubo fases de ajuste supervisado, RLHF o DPO; las etiquetas y la model card apuntan a un modelo base sin alineamiento posterior.

No se publican datos sobre numero de capas, dimensiones de atencion, uso de GQA, activaciones o innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.). El tag "tensorboard" sugiere que el autor registro metricas de entrenamiento, pero no se enlaza ningun panel publico.

## Capacidades

- Generacion de texto en ingles en modo base (continuacion, completado de frases, generacion libre).
- Razonamiento limitado: las metricas de sentidi comun y aritmetica son bajas (PIQA 60,23 %, ArithMark 33,10 %), lo que sugiere capacidad emergente muy incipiente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue practicamente nula: solo se declara ingles.
- Sin modalidades adicionales (no vision, no audio, no thinking mode documentado).

## Casos de uso

- Estudio de scaling laws en modelos sub-100M: util como punto de datos experimental para comparar rendimiento frente a presupuesto de tokens (23B) con el de otros modelos compactos.
- Baseline de investigacion academica: sirve para medir mejoras de tecnicas de tokenizacion, curricula o data mixing frente a una referencia base ya entrenada.
- Generacion de texto offline en dispositivos con recursos minimos: el tamano de 0,2 GB en safetensors permite inferencia en CPU o en GPUs integradas para tareas de completado de texto simple sin requisitos de calidad altos.
- Prototipado rapido de pipelines de generacion: permite validar infraestructura (servidores, APIs, formatos) antes de sustituir el modelo por uno mayor, gracias a su bajo coste de carga.
- Educacion y demostraciones didacticas: muestra de forma tangible como se comporta un modelo base no alineado y por que las metricas de sentido comun son bajas sin datos de instruccion.
- Benchmarking de herramientas de inferencia (llama.cpp, ONNX, etc.) en modelos muy pequenos: permite medir overhead de framework y latencia base con un modelo trivial de cargar.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| PIQA | 60,23 % |
| ARC Easy | 37,21 % |
| BananaMind | 33,43 % |
| ArithMark | 33,10 % |
| HellaSwag | 28,38 % |
| ARC Challenge | 22,87 % |

No se han publicado comparaciones directas con modelos similares en la informacion disponible; las cifras absolutas estan cerca del azar en varias tareas (ARC Challenge, HellaSwag) y son coherentes con un modelo base de 35M sin ajuste instruccional.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 70 MB para pesos, mas overhead de activaciones; en cuantizacion 8-bit o 4-bit se puede reducir a 40-20 MB.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) es suficiente; tambien funciona en GPUs integradas o incluso en CPU.
- Cabe en cualquier GPU de consumo actual (incluidas GTX de la serie 10 y portatiles); es un modelo que corre comodamente en Raspberry Pi 4/5 con llama.cpp.
- Opciones de despliegue: transformers con PyTorch, llama.cpp/GGML (previa conversion desde safetensors), Ollama (si se publica GGUF o se genera localmente), vLLM y TGI son viables tecnicamente aunque sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de 35M se espera throughput muy alto en GPU (miles de tokens por segundo) y decenas de tokens por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia |
|---|---|---|---|---|
| picollama | 35,1 M | No disponible | Apache 2.0 | PIQA 60,23 %, HellaSwag 28,38 %, ARC-C 22,87 % |
| Pythia-70M | 70 M | 2.048 | Apache 2.0 | No disponible en esta ficha |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | No disponible en esta ficha |
| GPT-2 small | 124 M | 1.024 | MIT (pesos), no abierto el entrenamiento | No disponible en esta ficha |

Nota: no se dispone de resultados de los modelos comparados en la informacion proporcionada, por lo que no se establece una comparacion cuantitativa directa. La comparacion es estructural (tamano y licencia) y de disponibilidad, todos redistribuibles bajo licencias permisivas.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones, puede generar texto incoherente o repetitivo.
- Riesgo alto de alucinacion: al no haber sido ajustado con RRHH ni datos de calidad supervisada, las generaciones no son fiables para tareas factuales.
- Rendimiento bajo en tareas de sentido comun (HellaSwag 28,38 %) y razonamiento (ARC Challenge 22,87 %); no recomendado para produccion orientada a usuario final.
- Solo ingles; cualquier uso multilingue producira resultados degradados y no documentados.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero la ausencia de un modelo de ficha completo (no se describe el origen detallado de los datos ni possible contaminacion) traslada el riesgo de evaluacion al usuario.
- Repo sin descargas ni likes en el momento de la consulta (0/0) y con fecha de creacion proxima al cambio de ano 2026; se trata de un release muy reciente y poco validado por la comunidad.
- No se documenta la longitud de contexto; el usuario debe asumir la del tokenizador de TinyLlama y validar experimentalmente.
- Ficha creada como registro de experimentacion; el autor no ofrece garantias de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/appvoid__picollama
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset CEAMFA/rewrite: https://huggingface.co/datasets/CEAMFA/rewrite
- Dataset openbmb/Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Tokenizador TinyLlama (referencia): https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
