# netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-omp-adapted-LayerFit-MLX-2bit es una compilación cuantizada de precisión mixta para Apple Silicon del modelo Inkling-2-Mini, publicado por el usuario netprojects en Hugging Face. Parte del adaptador Oh My Pi de Harness Hub (`harness-hub/Inkling-2-Mini-omp-adapted`), que a su vez deriva del modelo base `thinkingmachines/Inkling-2-Mini`. El resultado es un checkpoint de 26.070.385.152 parámetros (unos 26.000 millones) empaquetado en 9,4 GB, lo que implica una compresión muy agresiva respecto a los pesos originales en BF16.

La build se distribuye en formato MLX safetensors y está pensada exclusivamente para texto: no incluye tensores de visión ni entrada de imágenes. Las 96 proyecciones de atención fusionadas en BF16 fueron recuantizadas al esquema LayerFit estándar, y no se incluyen pesos de draft (modelo borrador para decodificación especulativa). El repositorio no incluye métricas de rendimiento ni resultados de benchmarks.

Su relevancia práctica es acotada pero concreta: ofrece una vía para ejecutar un modelo de ~26B en hardware Apple Silicon con un consumo de almacenamiento reducido, con una ruta de servidor compatible con la API de OpenAI validada por el autor en un test de dos turnos con llamadas a funciones. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de documentación sobre el modelo base limita la evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `inkling2_loop` sugiere una variante con bucles; no confirmado) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit mixta (LayerFit), con proyecciones de atención recuantizadas desde BF16 fusionado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini`. El tag `inkling2_loop` apunta a una posible estructura con capas recurrentes o bucles de cómputo, pero la model card no lo confirma ni aporta detalles sobre el número de capas, la dimensión oculta o el mecanismo de atención. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO.

Lo que sí describe la model card es el proceso de construcción de esta build concreta: se partió del adaptador Oh My Pi (commit `606036379e8be58216e37fa27d6558baa010aa7c`), se fusionaron 96 proyecciones de atención en BF16 y se recuantizaron al esquema LayerFit estándar, dando lugar a un checkpoint de precisión mixta de 2 bits. No se incluyen pesos de draft, por lo que la decodificación especulativa no está disponible en este paquete. El resultado es un modelo solo de texto, sin tensores de visión.

## Capacidades

- Generación de texto conversacional, según el `pipeline_tag` y los tags del repositorio.
- Llamadas a funciones (tool calling): el autor verificó un test de dos turnos vía API compatible con OpenAI que cubre nombre de función, argumentos y continuación con resultado de herramienta.
- Integración con servidor HTTP mediante `serve_text.py` incluido en el snapshot.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Visión: no soportada explícitamente; el paquete es solo texto.
- Modo de razonamiento extendido, agentes multi-paso o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse en Apple Silicon con MLX y servir conversaciones multi-turno mediante el servidor incluido, sin depender de la nube.
- Automatización con llamadas a funciones: dado que el autor validó el flujo de tool calling con la API compatible de OpenAI, puede integrarse en orquestadores que esperen ese contrato (por ejemplo, agentes que consulten APIs externas).
- Prototipado de agentes en local: la ruta de servidor permite conectar el modelo a frameworks cliente que hablen el protocolo de OpenAI, útil para pruebas de concepto antes de migrar a infraestructura mayor.
- Procesamiento de texto por lotes en estaciones de trabajo Mac: con 9,4 GB de pesos, cabe en el almacenamiento y la memoria unificada de equipos Apple de gama alta, lo que permite ejecutar tareas de generación sin GPU dedicada.
- Evaluación de adaptadores Oh My Pi: el checkpoint sirve para comparar el comportamiento del adaptador frente al modelo base en tareas de texto, siempre que se disponga de una referencia.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite incorporar el modelo en productos comerciales, sujeto a las obligaciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el test de dos turnos realizado "no es un benchmark" y no establece compatibilidad con clientes de Oh My Pi.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 9,4 GB; en Apple Silicon la inferencia MLX requiere cargar los pesos en memoria unificada, por lo que se recomienda al menos 16 GB de RAM unificada para dejar margen al contexto y al runtime.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4); no es compatible con CUDA de forma nativa por el formato MLX.
- GPU de consumo: encaja en equipos Mac con memoria unificada suficiente; no aplica a GPUs NVIDIA/AMD convencionales sin conversión previa.
- Despliegue: `mlx-vlm==0.8.2` con el script `serve_text.py` incluido en el snapshot; otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están documentados para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-omp-adapted-LayerFit-MLX-2bit | 26,07 B | no disponible | 2-bit mixta (MLX) | Apache 2.0 | Hugging Face (MLX) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | BF16 original | no disponible | Hugging Face (base) |
| harness-hub/Inkling-2-Mini-omp-adapted | no disponible | no disponible | BF16 fusionado | no disponible | Hugging Face (adaptador) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo texto: no acepta imágenes ni incluye tensores de visión.
- Sin pesos de draft: no se puede usar decodificación especulativa con este paquete.
- Cuantización de 2 bits: la compresión extrema puede degradar la calidad frente al modelo base en BF16; no hay evaluación publicada que lo cuantifique.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares; el test del autor es funcional, no comparativo.
- Idiomas no declarados: se desconoce el soporte multilingüe real y el comportamiento en castellano.
- Contexto desconocido: no se documenta la ventana máxima, lo que impide planificar casos de uso con documentos largos.
- Compatibilidad de cliente no garantizada: el autor advierte que el test no establece compatibilidad con Oh My Pi.
- Riesgo de alucinación y sesgos: no documentados por el autor; deben asumirse los del modelo base, del que tampoco hay información.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador, cuyas licencias no se detallan en la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador Oh My Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Commit del adaptador: `606036379e8be58216e37fa27d6558baa010aa7c`
