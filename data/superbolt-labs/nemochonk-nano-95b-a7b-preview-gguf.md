# superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la familia de cuantizaciones dinámicas publicada por SuperBolt Labs a partir del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo multimodal de tipo image-text-to-text (procesa imagen y texto como entrada y genera texto) con 95.192.439.439 parámetros totales en los metadatos del Hub, de los cuales el sufijo A7B indica 7.000 millones de parámetros activos por token, lo que apunta a una arquitectura de mezcla de expertos (MoE). El repositorio se distribuye en formato GGUF para llama.cpp y ocupa 310,5 GB.

El problema que resuelve es doble: por un lado, ofrecer una ruta de inferencia en hardware convencional para un modelo de 95B mediante cuantización selectiva por capas; por otro, hacerlo con verificación cuantitativa de fidelidad. SuperBolt Labs puntúa cinco niveles de cuantización frente al profesor nativo MXFP4-BF16 en GGUF (54,04 GiB) con una métrica de divergencia KL (KLD) en cinco dominios, y fija una puerta de liberación de 0,20 nats. Pasaron cuatro niveles (SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS y SB-Q2_K_XL) y se retuvo SB-IQ2_M con 0,65650 nats.

Su relevancia actual radica en ese enfoque de liberación verificada (tag kld-verified) y en el método propietario "Model X-Ray v2" (tag model-xray), que analiza la sensibilidad de cada una de las 40 capas GGUF para asignar precisión de forma no uniforme. El repo incluye además acompañantes multimodales: proyector de visión (mmproj) y módulo de decodificación especulativa multi-token (MTP), ambos de 7,91 GiB en conjunto. La licencia es mistral-5-ecosystem-open-weight-license ("other"), por lo que la reutilización comercial no es libre sin revisar los términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), según la nomenclatura A7B del modelo base; número de capas GGUF: 40 bloques |
| Parámetros totales | 95.192.439.439 (metadatos del Hub) |
| Parámetros activos | 7.000 millones (según el sufijo A7B del nombre) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona capacidad de contexto para Q8_0 por emparejamiento de hardware, sin cifra) |
| Tipos de cuantización | SuperBolt Dynamic: SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL liberadas; SB-IQ2_M retenida (KLD 0,65650 nats). Acompañantes nativos en BF16 para mmproj y MTP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other"); atribución 2026 - Mistral; ver LICENSE.md |
| Formato de pesos | GGUF (librería gguf, orientado a llama.cpp); ficheros acompañantes GGUF de visión (mmproj) y MTP |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal image-text-to-text con 95.192.439.439 parámetros y 7B activos, lo que corresponde a una arquitectura de mezcla de expertos sobre un esqueleto transformer. La model card de esta cuantización no detalla la composición de expertos, el número de capas del transformer original ni el presupuesto de entrenamiento (tokens totales, mezcla del dataset, uso de RLHF o DPO); esos datos no están disponibles en la información proporcionada. El checkpoint nativo de referencia se quantizó en formato MXFP4-BF16 en GGUF con un tamaño de 54,04 GiB, que actúa como profesor para las evaluaciones de fidelidad.

La innovación técnica destacable de esta publicación es el pipeline de cuantización dinámica propietario "Model X-Ray v2", que analiza la sensibilidad de cada uno de los 40 bloques GGUF del modelo y reparte presupuesto de bits de forma no uniforme entre capas. El resultado se despliega en cinco niveles de precisión, cada uno puntuado con KLD en cinco dominios y con tasa de acuerdo top-1 frente al profesor; cuatro superan el umbral de liberación de 0,20 nats y uno se retiene. Además se publican gráficas de Pareto KLD frente a tamaño de checkpoint que comparan X-Ray v2 con X-Ray v1, así como un mapa de calor de KLD por dominio y un análisis de aceptación del módulo MTP en siete dominios. La integración multimodal se resuelve con un proyector de visión (mmproj) y el módulo MTP de decodificación especulativa multi-token, ambos liberados en BF16 nativo con un peso conjunto de 7,91 GiB. Las trayectorias completas de evaluación y los scripts de reproducción de un solo comando están en el repositorio superbolt-labs/evals.

## Capacidades

- Generación de texto conversacional (etiqueta conversational y endpoints_compatible en el Hub).
- Comprensión de imagen integrada en conversación (pipeline image-text-to-text; requiere el fichero mmproj de visión).
- Inferencia multimodal validada con pruebas de humo (smoke tests) en chat y visión, según la model card.
- Decodificación especulativa multi-token mediante el módulo MTP acompañante, con tabla de aceptación medida en siete dominios.
- Ejecución en llama.cpp (tag llama.cpp) y compatibilidad con endpoints del Hub.
- Razonamiento de tipo agente evaluado en benchmarks agenticos (gráfica "BF16 Reference vs SuperBolt SB-IQ4_XS Agentic Benchmarks", con trayectorias abiertas).
- Razonamiento multi-turno: asumible por la naturaleza conversacional del pipeline, sin datos específicos de contexto.
- Idiomas: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible como capacidad documentada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en local con GPU de consumo: usando el nivel SB-IQ4_XS o SB-Q3_K_XL junto al mmproj de visión, el modelo procesa preguntas sobre imágenes desde llama.cpp, evitando depender de APIs externas para datos sensibles.
- Asistente técnico con capturas de pantalla: integrar el modelo en un chatbot que recibe capturas de errores o interfaces y devuelve diagnóstico textual, aprovechando el pipeline image-text-to-text y la decodificación especulativa MTP para reducir latencia por token.
- Despliegue en servidores con VRAM limitada mediante cuantización agresiva: el nivel SB-Q2_K_XL (liberado aun superando la puerta de KLD de 0,20 nats) permite servir un modelo de 95B donde no caben el MIQ4 ni el BF16, con la penalización de fidelidad cuantificada de antemano por los heatmaps de KLD por dominio.
- Evaluación de agentes y flujos multi-paso: el repo publica benchmarks agenticos sobre la variante SB-IQ4_XS frente a la referencia BF16, con trayectorias y scripts reproducibles en superbolt-labs/evals, útiles para equipos que quieren medir el impacto de la cuantización en tareas agenticas antes de desplegar.
- Procesamiento de documentos con imagen y texto: clasificación o extracción desde páginas escaneadas y capturas combinando el proyector de visión con generación de texto, en entornos on-premise donde la licencia Mistral 5 de pesos abiertos del ecosistema sea aceptable tras revisión legal.
- Investigación en cuantización dinámica: el modelo sirve como caso de estudio reproducible de X-Ray v2 (sensibilidad por capa en 40 bloques GGUF), con métricas KLD en cinco dominios y comparativas Pareto v1 frente a v2, para quien investigue métodos de cuantización selectiva.
- Despliegue con decodificación especulativa: emplear el módulo MTP acompañante en llama.cpp para acelerar la decodificación; la model card aporta medidas de prefill, decode y aceptación MTP por dominio para estimar el beneficio antes de invertir en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión estándar (MMLU, HumanEval, GSM8K u otros) en la información proporcionada. Lo que sí consta son datos de fidelidad de cuantización y de rendimiento de inferencia, presentados en gráficas e imágenes de la model card sin cifras textuales extraíbles salvo las siguientes:

| Dato | Valor |
|---|---|
| Profesor de referencia (MXFP4-BF16 GGUF) | 54,04 GiB |
| Puerta de liberación KLD (5 dominios) | 0,20 nats |
| SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL | Liberadas (por debajo de 0,20 nats) |
| SB-IQ2_M | Retenida, KLD 0,65650 nats |
| Acompañantes nativos BF16 (mmproj + MTP) | 7,91 GiB en conjunto |
| Benchmark agentico SB-IQ4_XS frente a BF16 | Disponible en imágenes del repo y en superbolt-labs/evals (sin cifras en texto) |
| Prefill, decode y aceptación MTP en 7 dominios | Disponibles en imágenes del repo (sin cifras en texto) |

## Requisitos de hardware

- VRAM estimada: depende del nivel. El profesor MXFP4-BF16 ocupa 54,04 GiB de pesos; los niveles de cuantización dinámica reducen ese tamaño, aunque no se publican cifras de tamaño por nivel en el texto disponible. Añadir a la VRAM de pesos el coste de contexto KV.
- Acompañantes obligatorios para multimodalidad: mmproj + MTP en BF16 suman 7,91 GiB adicionales sobre el modelo de texto.
- GPU recomendadas: no disponibles explícitamente; la model card incluye una gráfica de "emparejamiento de hardware y capacidad de contexto en Q8_0", lo que sugiere guías por tarjeta. Por el tamaño de pesos (54 GiB incluso en MXFP4), un único acelerador de 80 GB (A100 80 GB, H100 80 GB) o configuraciones multi-GPU son necesarios para el profesor y previsiblemente para los niveles altos; los niveles comprimidos y el offload a CPU vía llama.cpp son la vía para GPU de consumo.
- Cabe en GPU de consumo: no confirmado en los datos; requeriría offload parcial con llama.cpp para el nivel más pequeño liberado (SB-Q2_K_XL).
- Opciones de despliegue: llama.cpp (formato GGUF, tag explícito), endpoints compatibles del Hub y, presumiblemente, cualquier runtime GGUF (Ollama, LM Studio) sin soporte documentado de mmproj/MTP; vLLM y TGI no aparecen mencionados.
- Latencia y throughput: la model card publica tablas medidas de prefill, decode y aceptación MTP en siete dominios, pero sin cifras en el texto proporcionado; consultar las imágenes del repo.
- Memoria de checkpoint: la card incluye una gráfica de memoria de pesos que contempla los acompañantes compactos de visión y MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,19B totales, 7B activos | No disponible | KLD < 0,20 nats en 4 niveles; SB-IQ2_M retenido con 0,65650 nats; benchmarks agenticos y MTP en gráficas | mistral-5-ecosystem-open-weight-license (other) | GGUF en Hugging Face, 40.792 descargas, 310,5 GB de repo |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,19B totales (según base_model) | No disponible | Profesor de esta publicación; MXFP4-BF16 GGUF de 54,04 GiB | Mistral 5 ecosistema (heredada) | Modelo base en Hugging Face |
| SB-IQ2_M (mismo autor) | 95,19B totales, 7B activos | No disponible | KLD 0,65650 nats, por debajo del umbral; no liberado | Igual que el conjunto | No publicado |
| Otros GGUF de modelos MoE de ~95B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de profundidad comparativa frente a otras familias de modelos, ya que la información proporcionada solo cubre el ecosistema NemoChonk-Nano y sus propios niveles de cuantización.

## Limitaciones y advertencias

- Estado de vista previa ("Preview") en el nombre del modelo y del repositorio: esperar cambios entre versiones y menor estabilidad que en una release estable.
- Alucinación: no hay tasas publicadas; como en cualquier modelo generativo multimodal, los errores pueden producirse especialmente en contenido de imagen ambiguo o texto pequeño.
- Penalización de cuantización: aunque cuatro niveles superan la puerta de 0,20 nats, la degradación por dominio está cuantificada en los heatmaps (KLD y acuerdo top-1 en cinco dominios); puede ser desigual por dominio y el nivel SB-Q2_K_XL, siendo el más comprimido, es el que más cerca estará del umbral.
- SB-IQ2_M no está liberado (KLD 0,65650 nats), señal de que no se recomienda bajar de SB-Q2_K_XL.
- Idiomas: no documentados; no asumir cobertura multilingüe del castellano sin pruebas propias.
- Contexto máximo: no publicado en el texto; la capacidad real en Q8_0 depende del emparejamiento de hardware y del coste KV, por lo que hay que fijar la ventana con holgura.
- Licencia: mistral-5-ecosystem-open-weight-license con etiqueta "other"; no equivale a Apache 2.0 ni MIT. Antes de uso comercial, revisar LICENSE.md para condiciones de atribución ("2026 - Mistral"), restricciones y requisitos de despliegue.
- Multimodalidad dependiente de ficheros acompañantes: sin mmproj no hay visión; sin MTP no hay decodificación especulativa. Los acompañantes compactos anunciados ahorran 0,00 GiB frente a los BF16 nativos, según el texto de la card: su ventaja es funcional, no de memoria.
- Tamaño del repositorio: 310,5 GB por el conjunto de niveles GGUF; prever solo descargar los ficheros del nivel elegido.
- Estado de la métrica de fidelidad: KLD frente a un profesor ya cuantizado en MXFP4-BF16, no frente al modelo en precisión original; la fidelidad medida es relativa a ese profesor.
- Despliegue: solo documentado llama.cpp; otros runtimes (vLLM, TGI) y servidores que no soporten GGUF multimodal o MTP quedan fuera del soporte explícito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Trajectorias y scripts de evaluación: https://github.com/superbolt-labs/evals
- Licencia (fichero incluido en el repo): https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
- Gráficas de la model card (constructor de URLs del repo):
  - Benchmarks agenticos: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/agentic_benchmarks_light.png
  - Fidelidad KLD y top-1: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/fidelity_light.png
  - Pareto KLD frente a tamaño (X-Ray v2 vs v1): https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/pareto_light.png
  - Velocidad (prefill, decode, aceptación MTP): https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/speed_light.png
  - Memoria de pesos con acompañantes: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/memory_light.png
  - Emparejamiento de hardware y contexto en Q8_0: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/hardware_pairing_light.png
  - Sensibilidad de capas (Model X-Ray, 40 bloques GGUF): https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/xray_light.png
  - KLD por dominio: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/domain_kld_light.png
  - Acuerdo top-1 por dominio: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/domain_top1_light.png
  - Acompañantes nativos BF16 frente a compactos: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF/resolve/main/assets/companions_light.png
