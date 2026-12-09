# raymerjacque/Electra-Dante-Q4_K_M-GGUF

## Resumen

Electra-Dante es un ajuste fino (fine-tune) del modelo base Qwen 3.6, un transformer híbrido que combina capas Gated DeltaNet con un mezcla de expertos (MoE) dispersa. El modelo lo mantiene y desarrolla MakuluLinux para su sistema operativo AI-OS, con nombre en clave Rift, y está orientado a habilidades de escritorio, prompts de identidad y flujos de llamada a herramientas (tool calling) dentro de ese entorno. El checkpoint publicado es una conversión a GGUF con cuantización Q4_K_M, pensada para ejecución local.

El modelo cuenta con 35.505.251.456 parámetros totales según los safetensors originales, de los cuales aproximadamente 3.000 millones están activos por token gracias a la arquitectura MoE dispersa. El repositorio ocupa 22,1 GB y el archivo GGUF Q4_K_M pesa 20,57 GiB. La licencia declarada es Apache 2.0.

Su relevancia es acotada: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y con una model card muy breve. Resulta útil como ejemplo de integración de un MoE híbrido de 35B en un SO de escritorio, pero no hay información pública sobre benchmarks, datos de entrenamiento ni evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + MoE dispersa (herencia Qwen 3.6) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras, no confirmadas aquí |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 20,57 GiB); safetensors del modelo base referenciados |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que intercala capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de mezcla de expertos dispersa. El modelo totaliza 35,5B parámetros con unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso del mismo tamaño. Esta combinación procede del linaje Qwen 3.6, según las etiquetas de la model card.

El ajuste fino se realizó en BF16 con LoRA sobre el modelo base, orientado a habilidades de escritorio de AI-OS Rift, prompts de identidad y flujos de tool calling. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. La conversión a GGUF Q4_K_M se realizó tras el fine-tune.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Llamada a herramientas (tool calling) y function calling, entrenados explícitamente según la model card.
- Habilidades de escritorio e integración con el entorno AI-OS Rift.
- Prompts de identidad específicos del sistema MakuluLinux.
- Razonamiento multi-paso y uso como agente: no confirmado en la documentación disponible.
- Capacidades multilingües: no disponible.
- Visión, audio o modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Asistente de escritorio integrado en AI-OS Rift: el fine-tune está entrenado sobre habilidades de escritorio del sistema, por lo que puede gestionar tareas de automatización local y comandos del entorno con tool calling.
- Automatización de flujos con llamada a herramientas: al haberse ajustado sobre workflows de tool calling, encaja en pipelines donde el modelo debe invocar funciones del sistema operativo o APIs locales.
- Ejecución local en hardware de consumo: con cuantización Q4_K_M (20,57 GiB) y ~3B parámetros activos, puede desplegarse en estaciones de trabajo con GPU de gama alta y memoria suficiente, sin depender de la nube.
- Prototipado de agentes de escritorio: útil para experimentar con un MoE híbrido de 35B en entornos de investigación de agentes, aunque sin benchmarks públicos que avalen su calidad.
- Personalización de identidad conversacional: los prompts de identidad permiten adaptar el tono y rol del asistente en aplicaciones de escritorio.
- Base para fine-tunes posteriores: al estar bajo Apache 2.0 y en GGUF, sirve como punto de partida para ajustes adicionales o para comparar el comportamiento de arquitecturas híbridas Gated DeltaNet + MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 20,57 GiB; se recomienda al menos 24 GB de VRAM para cargarlo completo en GPU, o bien repartir capas entre GPU y CPU.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, justo al límite), RTX 3090 (24 GB). Para GPUs de 16 GB o menos, es necesario el offloading parcial a RAM del sistema.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con la cuantización Q4_K_M, siempre que el contexto no sea muy largo.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI requerirían los pesos en safetensors del modelo base, no incluidos aquí.
- Latencia y throughput: no disponibles; al tener ~3B parámetros activos, el throughput debería ser superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Electra-Dante Q4_K_M | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF en HF |
| Qwen 3.6 (base) | 35,5B | ~3B | no disponible | Apache 2.0 | safetensors en HF |
| MoE densos de ~30-35B | ~30-35B | todos | variable | variable | variable |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único comparable documentado es el propio modelo base Qwen 3.6 del que deriva.

## Limitaciones y advertencias

- Sin benchmarks ni evaluación independiente: no hay datos que permitan estimar su calidad frente al modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación específica para este fine-tune.
- Sesgos: no documentados; el ajuste sobre prompts de identidad y habilidades de escritorio puede introducir sesgos hacia el entorno MakuluLinux.
- Idiomas: no especificados; no se puede garantizar soporte multilingüe.
- Contexto: la longitud de ventana no está declarada, lo que dificulta planificar despliegues con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen 3.6 y de los datos de fine-tune.
- Madurez: repositorio con cero descargas y cero likes, creado y actualizado el mismo día, sin pipeline declarado; tratarlo como experimental.
- Producción: sin métricas de latencia, throughput ni robustez, no se recomienda su uso en producción sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Dante-Q4_K_M-GGUF
- MakuluLinux: no disponible en la información proporcionada
- Paper o blog del modelo base Qwen 3.6: no disponible en la información proporcionada
