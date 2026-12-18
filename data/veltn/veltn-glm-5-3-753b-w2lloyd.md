# Veltn/VELTN-GLM-5.3-753B-W2Lloyd

## Resumen

VELTN-GLM-5.3-753B-W2Lloyd es una derivada cuantizada del modelo base zai-org/GLM-5.3, publicado por el usuario Veltn bajo su propia especificacion de cuantizacion (formato Veltn). Se trata de un modelo de mezcla de expertos (MoE) con atencion dispersa (DSA) de aproximadamente 753.000 millones de parametros totales y 40.000 millones activos por token, disenado para generacion de texto en ingles y chino con una ventana de contexto de 1.048.576 tokens.

El principal valor del modelo es la compresion agresiva: reduce el peso nativo en FP8 de 755,7 GB a 207,58 GB (193,32 GiB) repartidos en 141 shards, lo que supone una reduccion aproximada del 72,5 %. Lo consigue aplicando cuantizacion de 2 bits con centroides Gaussianos Lloyd-Max y transformada de Hadamard (FWHT-128) a los expertos MoE enrutados, cuantizacion de 4 bits con Hadamard (FWHT-64) a las proyecciones de atencion, y preservando en FP16 las capas de embedding, normalizacion, router y lm_head.

Es relevante porque permite desplegar un modelo de escala 753B en infraestructura mucho mas modesta que su version FP8 o BF16, aunque con la contrapartida de requerir un formato propietario (.npz) y un runtime especifico (VELTN-BioMind) que, segun la model card, se encuentra en vista previa privada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion dispersa (DSA, glm_moe_dsa) |
| Parametros totales | ~753B (etiqueta 744B/40B) |
| Parametros activos | 40B (8 expertos enrutados + 1 compartido por token, sobre 256 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 2 bits (w2_lloyd, FWHT-128) en expertos MoE; 4 bits (w4_hadamard, FWHT-64) en proyecciones de atencion; FP16 en embed, norm, router, lm_head y bias |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | glm-5.3-license (licencia "other" del modelo base) |
| Formato de pesos | .npz (141 shards, 207,58 GB / 193,32 GiB); exportable a safetensors mediante veltn_loader |
| Tamano del repo | 32,0 GB (segun metadatos de Hugging Face) |
| Hidden size / cabezas | 6.144 / 64 |
| Centroides W2-Lloyd | [-1,5104, -0,4528, 0,4528, 1,5104] |
| Libreria | veltn |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del GLM-5.3 base: un transformer de mezcla de expertos con atencion dispersa (DSA), 256 expertos enrutados de los que se activan 8 mas 1 compartido por token, un tamano oculto de 6.144 y 64 cabezas de atencion. La ventana de contexto alcanza 1.048.576 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card no lo detalla.

La innovacion tecnica de esta derivada reside en el esquema de cuantizacion por grupos: los expertos MoE enrutados se comprimen a 2 bits con cuantizacion Lloyd-Max de centroides gaussianos y transformada rapida de Walsh-Hadamard de 128 puntos (FWHT-128), con grupo de 128 y escalas en float16; las proyecciones de atencion se comprimen a 4 bits con FWHT-64, grupo de 64 y escalas en float16; y las capas sensibles (embedding, normalizacion, router, lm_head y bias) se mantienen en FP16 sin transformar. El resultado es un contenedor .npz de 141 shards que puede convertirse a un state_dict de PyTorch o exportarse a safetensors con la herramienta veltn_loader.py incluida en el repositorio.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y procesamiento de contexto largo, hasta 1.048.576 tokens.
- Arquitectura MoE con 40B de parametros activos, orientada a inferencia de alto rendimiento.
- Capacidad de exportacion a safetensors y carga en PyTorch mediante veltn_loader.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- No se documentan capacidades multilingues mas alla de en y zh.

## Casos de uso

- Analisis de documentos extensos: con una ventana de 1M tokens, el modelo puede procesar libros completos, expedientes legales o repositorios de codigo en una sola pasada sin fragmentacion, lo que resulta adecuado para tareas de resumen y extraccion sobre corpus muy largos.
- Generacion de texto en chino e ingles: el soporte bilingue en y zh lo hace util para sistemas de atencion al cliente o generacion de contenido en mercados que requieren ambos idiomas.
- Despliegue en infraestructura limitada: la reduccion del 72,5 % frente a FP8 permite servir un modelo de 753B en nodos con menos memoria, siempre que se disponga del runtime VELTN-BioMind o se exporten los shards a safetensors.
- Investigacion en cuantizacion extrema: el esquema W2-Lloyd con Hadamard es un caso de estudio para evaluar el impacto de la cuantizacion a 2 bits en modelos MoE de gran escala.
- Experimentacion con atencion dispersa: la arquitectura DSA del modelo base permite estudiar el comportamiento de mecanismos de atencion dispersa en contextos de 1M tokens.
- Prototipado de pipelines de inferencia: la API de veltn_loader facilita la inspeccion de shards y la conversion a formatos estandar para integrar el modelo en flujos de evaluacion existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso comprimido ocupa 207,58 GB (193,32 GiB), por lo que se necesita al menos esa cantidad de memoria mas el overhead de activaciones y KV cache; no se dispone de cifras exactas de VRAM para inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, se requeriria un nodo multi-GPU de gama alta; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no cabe en GPU de consumo (RTX 4090, etc.) dado el tamano de 207,58 GB.
- Opciones de despliegue: el runtime VELTN-BioMind se encuentra en vista previa privada; la model card menciona veltn_loader para exportar a safetensors y cargar en PyTorch, pero no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-GLM-5.3-753B-W2Lloyd | ~753B (40B activos) | 1M tokens | .npz, 207,58 GB | glm-5.3-license | Publico en HF, runtime en vista previa privada |
| zai-org/GLM-5.3 (FP8) | ~753B (40B activos) | 1M tokens | .safetensors, 755,7 GB | glm-5.3-license | Publico en HF |
| zai-org/GLM-5.3 (BF16) | ~753B (40B activos) | 1M tokens | .safetensors, ~1,5 TB | glm-5.3-license | Publico en HF |

La comparativa se limita al propio modelo base en sus variantes FP8 y BF16, ya que no se dispone de informacion sobre otros modelos cuantizados comparables en la documentacion proporcionada. Frente a FP8, la derivada W2-Lloyd reduce el tamano un 72,5 %; frente a BF16, la reduccion es aun mayor.

## Limitaciones y advertencias

- La cuantizacion a 2 bits en los expertos MoE puede degradar la calidad de generacion frente al modelo base; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El formato de pesos es .npz propietario y requiere veltn_loader o el runtime VELTN-BioMind, que esta en vista previa privada, lo que limita el despliegue en produccion con herramientas estandar.
- La licencia glm-5.3-license es de tipo "other"; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el archivo LICENSE del repositorio.
- El soporte de idiomas se limita a ingles y chino; no se documentan otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion: no se dispone de datos especificos para esta derivada cuantizada.
- Sesgos conocidos: no disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamano del repo en Hugging Face (32,0 GB) no coincide con el tamano declarado en la model card (207,58 GB); debe verificarse antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Veltn/VELTN-GLM-5.3-753B-W2Lloyd
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Especificacion del formato: veltn_format.json (referenciado en el repositorio)
- Licencia: LICENSE (referenciado en el repositorio)
