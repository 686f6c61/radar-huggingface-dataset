# ProKope-AI/ProKope-7B

## Resumen

ProKope-7B es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) desarrollado por ProKope-AI, publicado en Hugging Face bajo la arquitectura Qwen2 y licencia Apache 2.0. Está orientado a generación de texto con un énfasis explícito en capacidades de razonamiento, tal y como reflejan las etiquetas de la model card (reasoning, gsm8k, mmlu-pro, gpqa, musr, bbh, ifeval) y la inclusión de resultados de evaluación en el repositorio.

El modelo se distribuye en formato safetensors para la librería transformers y es compatible con text-generation-inference y endpoints, lo que facilita su despliegue en infraestructuras de inferencia estándar del ecosistema Hugging Face. Su acceso está restringido (gated): es necesario aceptar las condiciones en la plataforma antes de poder descargar los pesos.

La relevancia de esta ficha radica en que ProKope-7B se posiciona como un modelo compacto de razonamiento con licencia permisiva, un segmento muy competido donde la eficiencia de despliegue y la trazabilidad de los benchmarks son determinantes para decidir su adopción en producción. No obstante, la información pública disponible es limitada y muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ProKope-7B emplea una arquitectura transformer decoder-only derivada de Qwen2, según la etiqueta de arquitectura del repositorio. Se trata de un modelo denso de aproximadamente 7,6 mil millones de parámetros, sin mezcla de expertos, lo que implica que todos los parámetros se activan en cada paso de inferencia. El tamaño del repositorio (15,2 GB) es coherente con pesos en precisión BF16/FP16 para ese número de parámetros.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de ajuste supervisado, RLHF o DPO. Las etiquetas del repositorio sugieren un entrenamiento orientado a razonamiento y seguimiento de instrucciones, dado el conjunto de benchmarks declarados (GSM8K, MMLU-Pro, GPQA, MuSR, BBH, IFEval), pero no se detallan innovaciones técnicas como decodificación especulativa, atención lineal o modos de pensamiento explícitos. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline text-generation y compatibilidad con text-generation-inference.
- Razonamiento matemático y de sentido común, evidenciado por la evaluación declarada en GSM8K y BBH.
- Razonamiento de nivel avanzado en preguntas de dominio experto (GPQA) y multietapa (MuSR).
- Seguimiento de instrucciones verificable mediante IFEval.
- Conocimiento general y razonamiento profesional evaluado con MMLU-Pro.
- Compatibilidad con endpoints de Hugging Face, lo que permite integración directa en aplicaciones vía API.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multietapa autónomo: no confirmadas más allá de las métricas de razonamiento declaradas.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de pensamiento explícito (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Asistente conversacional en inglés para atención al cliente: el modelo puede mantener diálogos multiturno y seguir instrucciones de formato, apoyándose en su evaluación IFEval para garantizar respuestas estructuradas; requiere validar previamente la longitud de contexto real.
- Resolución de problemas matemáticos y cuantitativos: adecuado para tutoring automatizado o verificación de cálculos, dado su entrenamiento orientado a GSM8K y razonamiento multietapa.
- Razonamiento sobre documentación técnica y preguntas de dominio experto: su evaluación en GPQA y MMLU-Pro lo hace candidato para asistentes de investigación que responden preguntas complejas en inglés.
- Generación de explicaciones paso a paso en pipelines educativos: el énfasis en razonamiento permite producir cadenas de razonamiento para materiales didácticos, siempre con revisión humana por riesgo de alucinación.
- Prototipado rápido de aplicaciones LLM: al ser un modelo de 7,6B con licencia Apache 2.0 y pesos safetensors, se puede integrar en transformers o TGI sin coste de licencia y con requisitos de hardware moderados.
- Evaluación comparativa interna de modelos de razonamiento: sirve como baseline reproducible en suites de evaluación propias (GSM8K, BBH, IFEval) gracias a la licencia permisiva.
- Despliegue en entornos con requisitos de soberanía de datos: la licencia Apache 2.0 permite ejecución on-premise sin restricciones comerciales adicionales, sujeto a la aceptación de las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

El repositorio incluye la etiqueta eval-results y referencia los benchmarks GSM8K, MMLU-Pro, GPQA, MuSR, BBH e IFEval, pero no se han proporcionado los valores numéricos en la información disponible. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB solo para pesos, más overhead de caché KV y activaciones; se recomienda al menos 20-24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB para pesos; en 4 bits, en torno a 4-5 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas para BF16: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB, justa para contexto corto).
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en BF16 con contexto limitado; en cuantizaciones de 8 o 4 bits podría ejecutarse en GPUs de 12-16 GB, aunque no hay confirmación oficial de pesos cuantizados.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints de Hugging Face están soportados según las etiquetas; llama.cpp, Ollama o vLLM no están confirmados por falta de pesos GGUF o configuraciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ProKope-7B | 7,6B | No disponible | Apache 2.0 | Gated en HF | Enfocado a razonamiento; benchmarks declarados sin cifras publicadas |
| Qwen2-7B | 7,6B | 32.768 tokens (variante base estándar) | Apache 2.0 | Abierto en HF | Arquitectura base de la que deriva ProKope; benchmarks públicos amplios |
| Mistral-7B-v0.3 | 7,2B | 32.768 tokens | Apache 2.0 | Abierto en HF | Referencia densa de 7B con licencia permisiva y amplio ecosistema |
| Llama-3.1-8B | 8,0B | 131.072 tokens | Llama 3.1 Community License | Abierto en HF (con condiciones) | Mayor contexto y ecosistema, pero licencia con restricciones |

La comparación con Qwen2-7B es la más directa por herencia arquitectónica; sin embargo, no se dispone de cifras de rendimiento de ProKope-7B para establecer una comparación cuantitativa fiable. Los datos de contexto de los modelos alternativos corresponden a sus configuraciones estándar publicadas.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de pipelines de CI/CD.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificar la configuración real del modelo.
- Riesgo de alucinación: inherente a los modelos de 7B, especialmente en dominios expertos (GPQA) y en cadenas de razonamiento largas; se recomienda verificación humana en aplicaciones críticas.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad en la información disponible.
- Benchmarks sin cifras: la afirmación de capacidades de razonamiento no está respaldada por resultados numéricos públicos, lo que limita la comparación objetiva.
- Madurez del proyecto: con 4 descargas y 0 likes, el modelo carece de validación por parte de la comunidad; conviene tratarlo como experimental.
- Licencia Apache 2.0: permisiva para uso comercial, pero las condiciones adicionales del acceso gated deben revisarse antes de su explotación en producción.
- Ausencia de cuantizaciones oficiales: el despliegue en hardware de consumo requerirá generar pesos GGUF/AWQ de forma propia, con el riesgo de degradación de calidad no evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProKope-AI/ProKope-7B
- Repositorio de Qwen2 (arquitectura base): https://huggingface.co/Qwen/Qwen2-7B
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
- Paper de Qwen2: https://arxiv.org/abs/2407.10671
- Paper de GSM8K: https://arxiv.org/abs/2110.14168
- Paper de MMLU-Pro: https://arxiv.org/abs/2406.01574
- Paper de GPQA: https://arxiv.org/abs/2311.12022
- Paper de MuSR: https://arxiv.org/abs/2310.16049
- Paper de BBH: https://arxiv.org/abs/2210.09261
- Paper de IFEval: https://arxiv.org/abs/2311.07911
