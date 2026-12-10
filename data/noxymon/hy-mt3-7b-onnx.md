# noxymon/Hy-MT3-7B-ONNX

## Resumen

Hy-MT3-7B-ONNX es una conversión a ONNX de 4 bits (int4) del modelo de traducción tencent/Hy-MT3-7B, publicada por el usuario noxymon. No se trata del modelo original, sino de una versión cuantizada y empaquetada específicamente para ejecutarse en el navegador mediante WebGPU, usando la librería transformers.js. El objetivo es claro: llevar un modelo de traducción de 7.000 millones de parámetros a un entorno cliente sin necesidad de servidor, GPU dedicada ni instalación de dependencias pesadas.

El modelo base, Hy-MT3-7B, pertenece a la familia Hunyuan de Tencent y está especializado en traducción automática. Esta conversión mantiene la licencia Apache-2.0 del original y conserva el tokenizador, la plantilla de chat y la configuración de generación byte a byte, modificando únicamente el formato de pesos y algunos metadatos de configuración para que transformers.js pueda cargar los ficheros de datos externos.

La relevancia de esta ficha radica en su carácter práctico: es un ejemplo de despliegue de un modelo de traducción de tamaño medio en el navegador, con pesos de 4,01 GiB distribuidos en tres ficheros externos y una arquitectura densa Hunyuan (hunyuan_v1_dense) con 129 nodos MatMulNBits de 4 bits. Para desarrolladores que evalúan traducción local en cliente, esta build ofrece un punto de partida reproducible, aunque con importantes caveats de validación y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (HunYuanDenseV1ForCausalLM), con GroupQueryAttention y RotaryEmbedding |
| Parametros totales | 7B (heredado del modelo base tencent/Hy-MT3-7B; no se detalla desglose en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la dimensión simbólica de KV-cache se fija estáticamente a 128 en la conversión, pero no se especifica la ventana máxima del modelo base) |
| Tipos de cuantizacion | int4 (MatMulNBits, block size 32, simétrico, accuracy_level 4, escalas float16); entradas y salidas float16 |
| Idiomas soportados | no disponible (la model card no enumera idiomas; se cita una prueba con japonés a indonesio) |
| Licencia | Apache-2.0 (copyright 2026 Tencent) |
| Formato de pesos | ONNX (model_q4f16.onnx con tres ficheros de datos externos: model_q4f16.onnx_data, _data_1, _data_2) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer denso de la familia Hunyuan (clase HunYuanDenseV1ForCausalLM), con 32 nodos GroupQueryAttention, 64 nodos RotaryEmbedding explícitos, normalización de query y key tras el paso rotatorio, y normalizaciones SimplifiedLayerNormalization y SkipSimplifiedLayerNormalization. La proyección QKV y la proyección gate/up están fusionadas (esta última seguida de un Split). En la conversión ONNX se cuantizan 129 nodos MatMulNBits a 4 bits con block size 32, simétrico y sin zero-point, con escalas float16. El peso de lm_head también está cuantizado (128.167 x 4.096), y el embedding de tokens se implementa como un nodo GatherBlockQuantized que lee el mismo peso, de modo que se almacena una sola vez.

El proceso de conversión se realizó con onnxruntime-genai 0.20.0 (model builder) a partir de los safetensors bf16 del commit 769b1a2c00af445807aa1b623a43f21549b9feae del modelo base, con onnxruntime 1.32.0, onnx 1.23.2 y transformers 5.26.0. No hubo fine-tuning, datos de calibración ni entrenamiento adicional: solo conversión, división del fichero de datos externos en tres partes (cada una por debajo de 2.097.152.000 bytes) y fijación estática de la dimensión kv_cache_dim a 128. La model card no aporta información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Traducción automática de texto: es la tarea principal declarada (pipeline_tag: translation) y la única validada explícitamente en la model card (tres líneas cortas de japonés a indonesio).
- Generación de texto autoregresiva con decodificación estándar, soportada por el grafo ONNX Runtime GenAI.
- Soporte de chat mediante plantilla jinja (chat_template.jinja, copiada byte a byte del original).
- Ejecución en navegador con WebGPU mediante onnxruntime-web y transformers.js, con entradas y salidas float16.
- Compatibilidad con el proveedor CPU de ONNX Runtime (probado en Python 1.32.0).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no se detalla la lista de idiomas soportados; solo se evidencia una prueba japonés→indonesio.

## Casos de uso

- Traducción en el navegador sin servidor: integrar el modelo en una aplicación web estática que traduzca texto introducido por el usuario directamente en el cliente mediante WebGPU, eliminando el coste de infraestructura y la latencia de red asociada a una API remota.
- Traducción de contenido efímero con privacidad: procesar textos sensibles (documentos internos, comunicaciones personales) sin que salgan del dispositivo del usuario, ya que toda la inferencia ocurre localmente en el navegador.
- Prototipado rápido de funciones de traducción: usar transformers.js con dtype q4f16 para validar flujos de traducción en demos y pruebas de concepto antes de comprometerse con una infraestructura de servidor.
- Extensiones de navegador o aplicaciones de escritorio basadas en web tech: aprovechar el formato ONNX y la división en tres ficheros externos para empaquetar el modelo en un complemento que traduzca páginas o selecciones de texto.
- Traducción por lotes en entornos sin GPU dedicada: ejecutar el grafo en el proveedor CPU de ONNX Runtime para pipelines de traducción de bajo volumen donde no se justifica un servidor con GPU.
- Educación y experimentación: servir como ejemplo reproducible de conversión de un modelo de 7B a ONNX int4 y de su carga en transformers.js, útil para quienes estudian despliegue de modelos en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no ofrece puntuaciones de calidad ni cifras de benchmark para esta build, y advierte que al estar cuantizada a 4 bits sus salidas difieren del original en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de descarga es de 4,01 GiB (4.305.622.185 bytes en 12 ficheros), lo que da una idea del orden de magnitud de memoria necesaria para los pesos.
- GPU recomendadas: no se especifican modelos concretos; se requiere un adaptador WebGPU que exponga la característica shader-f16.
- Compatibilidad con GPU de consumo: no confirmada; la única prueba documentada se realizó en Microsoft Edge 158.0.4370.61 sobre macOS con WebGPU, sin detallar la GPU empleada.
- Opciones de despliegue: onnxruntime-web con el proveedor de ejecución WebGPU (probado con la versión 1.30.0), transformers.js (@huggingface/transformers 4.3.2, que incluye onnxruntime-web 1.31.0-dev.20260914-8d85527a0) y el proveedor CPU de ONNX Runtime (1.32.0 en Python).
- Latencia y throughput: no disponibles; la model card no aporta mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| noxymon/Hy-MT3-7B-ONNX | 7B | no disponible | ONNX int4 (WebGPU) | Apache-2.0 | Traducción en navegador |
| tencent/Hy-MT3-7B (base) | 7B | no disponible | safetensors bf16 | Apache-2.0 | Traducción, referencia original |
| Otros modelos de traducción de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar esta build con su modelo base. No se han proporcionado datos de benchmarks ni de otros modelos de traducción comparables, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Es una versión modificada, no el modelo original: los pesos están cuantizados a 4 bits y las salidas difieren del original en bf16; no se aportan métricas de degradación de calidad.
- Ausencia total de benchmarks: no hay puntuaciones de BLEU, COMET ni otras métricas de traducción para esta build, lo que impide evaluar su idoneidad en producción sin pruebas propias.
- Validación muy limitada: la única prueba documentada es la traducción de tres líneas cortas de japonés a indonesio en Edge sobre macOS; otros navegadores, GPUs, sistemas operativos y versiones de runtime no han sido probados.
- Dependencia de shader-f16 en WebGPU: los adaptadores que no expongan esta característica no han sido probados y podrían fallar.
- Contexto no documentado: se desconoce la longitud máxima de contexto del modelo base; además, la dimensión de KV-cache se fijó estáticamente a 128 en la conversión, lo que puede limitar la gestión de secuencias largas.
- Idiomas no enumerados: no se detalla qué lenguas soporta el modelo, un dato crítico para evaluar su cobertura en un caso de uso concreto.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en esta build.
- Sesgos: no se aporta información sobre sesgos conocidos del modelo base ni de la conversión.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de copyright de Tencent y el fichero NOTICE incluido.
- Script de post-procesado no publicado: los pasos 2 a 4 de la receta se realizaron con un script que no se ha publicado, lo que dificulta la reproducibilidad exacta de la build.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/noxymon/Hy-MT3-7B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Commit del modelo base referenciado: 769b1a2c00af445807aa1b623a43f21549b9feae
- Librería transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime GenAI (model builder): https://github.com/microsoft/onnxruntime-genai
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
