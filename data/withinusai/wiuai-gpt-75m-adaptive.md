# WithinUsAI/WIUAI-GPT-75M-Adaptive

## Resumen

WIUAI-GPT-75M-Adaptive es un modelo de lenguaje causal publicado por WithinUsAI bajo licencia Apache 2.0. A pesar del sufijo "75M" en su nombre, los pesos en safetensors suman 116.501.387 parametros reales, una discrepancia notable que conviene tener en cuenta al planificar el despliegue. El modelo se presenta como un "autonomous ghost GPT" con mecanismos de computo adaptativo, auto-refinamiento y memoria rapida, orientado a generacion de texto conversacional en ingles.

La arquitectura es un transformer causal con grouped-query attention (GQA) y RoPE con escalado YaRN, lo que en teoria permite extender la ventana de contexto hasta 131.072 tokens. Utiliza el tokenizador de gpt-oss-20b, un detalle relevante porque facilita la compatibilidad con herramientas y pipelines ya construidos para esa familia. El repositorio incluye codigo personalizado (`custom_code`), por lo que no es un modelo que funcione con `transformers` sin mas: requiere cargar modulos propios del autor.

El modelo es relevante, mas que por su rendimiento bruto, por su propuesta de diseno: un modelo pequeno con tecnicas de meta-aprendizaje, replay y computo adaptativo que busca imitar comportamientos de modelos mayores mediante auto-refinamiento iterativo. No obstante, el acceso esta restringido (gated) y no se han publicado resultados de benchmarks, por lo que cualquier evaluacion practica exige probarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con grouped-query attention (GQA) y RoPE con escalado YaRN |
| Parametros totales | 116.501.387 (segun safetensors); el nombre comercial indica 75M |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 131.072 tokens (segun tag `context-131072` y configuracion YaRN) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF oficial) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con atencion de consultas agrupadas (GQA), lo que reduce el coste de memoria del KV cache frente a atencion multi-cabeza completa. Emplea RoPE con escalado YaRN para extender el contexto efectivo hasta 131.072 tokens, aunque a este tamano de modelo el contexto largo tiene mas valor para recuperacion de informacion que para razonamiento profundo sobre documentos extensos.

Los tags del repositorio sugieren un entrenamiento orientado a comportamientos "agenticos": `self-refinement` (auto-refinamiento de respuestas), `adaptive-compute` (asignacion variable de computo por token), `fast-memory` (mecanismo de memoria rapida), `meta-learning` y `replay`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El tokenizador es el de gpt-oss-20b, lo que implica un vocabulario grande para un modelo de este tamano y puede afectar a la eficiencia de la capa de embedding. El repositorio incluye codigo personalizado, senal de que parte de estos mecanismos no son estandar y requieren cargar modulos especificos del autor.

## Capacidades

- Generacion de texto causal y conversacional en ingles.
- Auto-refinamiento: el modelo puede revisar y reescribir sus propias respuestas en pasadas sucesivas, segun el tag `self-refinement`.
- Computo adaptativo: ajusta el esfuerzo de calculo por token o por peticion, segun el tag `adaptive-compute`.
- Memoria rapida (`fast-memory`): mecanismo de almacenamiento y recuperacion de informacion dentro de la sesion.
- Meta-aprendizaje y replay: orientado a adaptacion rapida a nuevas tareas a partir de ejemplos.
- Soporte de contexto largo: hasta 131.072 tokens mediante YaRN.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o multimodalidad: no disponible.
- Capacidades multilingues: limitadas al ingles segun los tags.

## Casos de uso

- Prototipado de agentes conversacionales: su tamano reducido permite iterar rapidamente en local sobre bucles de dialogo multi-turno, usando la ventana de 131.072 tokens para mantener historial extenso sin truncar.
- Experimentacion con auto-refinamiento: util como banco de pruebas para investigar como un modelo pequeno mejora respuestas mediante pasadas iterativas de revision, sin el coste de un modelo grande.
- Extraccion de informacion en documentos largos: con contexto de 131.072 tokens puede procesar contratos o informes completos en una sola pasada, aunque la calidad en recuperacion a esa distancia debe validarse empiricamente.
- Generacion de texto asistida en entornos con recursos limitados: al ser un modelo de ~116M de parametros, cabe en GPU de consumo y permite desplegar generacion de texto en portatiles o equipos sin aceleradores dedicados.
- Investigacion en computo adaptativo: permite medir el equilibrio entre latencia y calidad cuando el modelo decide cuanto calcular por token, un area activa en eficiencia de inferencia.
- Educacion y demostraciones: su licencia Apache 2.0 y su tamano lo hacen adecuado para cursos y talleres donde se ensena a cargar, ejecutar y evaluar modelos de lenguaje desde cero.
- Base para fine-tuning ligero: al ser un modelo pequeno con licencia permisiva, sirve como punto de partida para ajustes especificos de dominio con LoRA en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,25 GB solo para pesos (116,5M x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp32: aproximadamente 0,5 GB para pesos.
- KV cache: con contexto de 131.072 tokens y GQA, el coste de cache puede superar ampliamente al de los pesos; conviene limitar la longitud efectiva segun la GPU disponible.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia basica; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En CPU tambien es viable para pruebas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con el codigo personalizado del repositorio; vLLM, llama.cpp, Ollama o TGI no estan confirmados porque no hay pesos GGUF ni integracion estandar declarada.
- Latencia y throughput: no disponibles; al ser un modelo pequeno se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WIUAI-GPT-75M-Adaptive | 116,5M | 131.072 | Apache 2.0 | Gated en Hugging Face | Codigo personalizado, sin benchmarks |
| GPT-2 (124M) | 124M | 1.024 | MIT | Abierto | Referencia clasica, sin GQA ni contexto largo |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Abierto | Entrenado con dataset publico, benchmarks disponibles |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Abierto | Mayor tamano, mejor rendimiento esperado, sin restriccion de acceso |

La comparativa es aproximada: no hay datos de rendimiento del modelo de WithinUsAI, por lo que la eleccion frente a alternativas abiertas con benchmarks publicados (SmolLM, Qwen2.5) debe basarse en pruebas propias.

## Limitaciones y advertencias

- Discrepancia entre el nombre (75M) y los parametros reales (116,5M): planificar memoria y coste con la cifra real.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que complica la automatizacion y la reproducibilidad.
- Solo ingles: no hay soporte multilingue declarado, incluido el castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas; el riesgo de alucinacion en un modelo de este tamano es alto y debe mitigarse con verificacion externa.
- Codigo personalizado: la carga requiere `trust_remote_code` y modulos propios del autor, con el riesgo de seguridad y mantenimiento que ello implica.
- Contexto largo teorico: los 131.072 tokens via YaRN no garantizan buena recuperacion a esa distancia en un modelo de 116M; validar empiricamente antes de confiar en el.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin garantias, el usuario asume la responsabilidad sobre sesgos y errores.
- Sin cuantizaciones oficiales: no hay GGUF ni AWQ publicados, por lo que el despliegue en CPU o en GPUs muy limitadas exige convertir los pesos manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/WIUAI-GPT-75M-Adaptive
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
