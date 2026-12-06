# Robot-Haus/Qwen3.8-Flash-Next-RH-oQ3.5e-fp16-mtp

## Resumen

Qwen3.8-Flash-Next-RH-oQ3.5e-fp16-mtp es un checkpoint cuantizado del modelo Qwen/Qwen3.8-Flash-Next, publicado por Robot-Haus. Se trata de una conversión a formato MLX (Apple Silicon) con cuantización mixta de aproximadamente 3,5 bits en los pesos del transformer y FP16 en determinadas capas, manteniendo intacta la torre de visión del modelo original. El resultado es un modelo vision-language de arquitectura Mixture-of-Experts (MoE) con unos 180.000 millones de parámetros totales, empaquetado en un repositorio de 90,7 GB.

El objetivo declarado por el autor es disponer de un modelo local de codificación de gama alta que, ejecutándose en un Mac Studio M1 Ultra de 128 GB, deje suficiente RAM libre para trabajo en paralelo. Para ello incorpora soporte nativo de MTP (Multi-Token Prediction, denominado "Lightning MTP" en la model card) y decodificación especulativa, además de una tabla N-gram opcional para offload.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de cuantizaciones comunitarias para Apple Silicon: no es un modelo nuevo entrenado desde cero, sino una distribución de pesos optimizada para MLX que hereda las capacidades del modelo base de Qwen. Los benchmarks publicados son autoinformados por el autor, con muestras parciales de los conjuntos de evaluación, y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con torre de visión; transformer con MTP nativo |
| Parametros totales | 179.999.981.459 (≈180 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ 3,5 bits (mixta) con capas en FP16; pesos cuantizados para MLX |
| Idiomas soportados | en (inglés) |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (MLX), librería mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un modelo de la familia Qwen con arquitectura Mixture-of-Experts y capacidad multimodal (image-text-to-text). Esta distribución concreta no ha sido reentrenada: Robot-Haus aplica una cuantización propia con una distribución de imatrix personalizada, "augmented from oMLX stock corpus to ensure enhanced activation spread", es decir, calibrada sobre un corpus ampliado respecto al corpus estándar de oMLX para mejorar la dispersión de activaciones. Los pesos del transformer se comprimen a aproximadamente 3,5 bits efectivos (esquema oQ/oQe), mientras que determinadas capas se conservan en FP16 y la torre de visión queda intacta.

La innovación técnica principal es la inclusión de MTP nativo (Multi-Token Prediction), que permite decodificación especulativa integrada, junto con un mecanismo opcional de offload de tabla N-gram y SpecPrefill. La model card documenta cuatro configuraciones de velocidad medidas en un M1 Ultra de 128 GB; la configuración más rápida (MTP activado, SpecPrefill activado, offload N-gram desactivado) alcanza 28,0 tokens/s de media entre prompts de 1.024 y 200.000 tokens, con un pico de memoria de aproximadamente 98 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline image-text-to-text.
- Procesamiento de imágenes gracias a la torre de visión intacta del modelo base.
- Generación y razonamiento sobre código: los benchmarks reportados incluyen HumanEval, MBPP y LiveCodeBench.
- Razonamiento general y conocimiento factual: evaluación en MMLU, HellaSwag y TruthfulQA.
- Decodificación especulativa mediante MTP nativo, orientada a reducir latencia en generación.
- Modo sin razonamiento explícito (no-thinking) en todas las evaluaciones reportadas; la model card no documenta un modo thinking separado para esta distribución.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según el campo language de la model card.

## Casos de uso

- Asistencia de codificación local en Mac: el modelo está empaquetado en MLX y optimizado para Apple Silicon, de modo que un desarrollador con un Mac Studio de 128 GB puede ejecutarlo como asistente de código sin conexión, aprovechando el rendimiento medido de hasta 28 tokens/s en prompts largos.
- Revisión de código con contexto extenso: la configuración de referencia evalúa prompts de hasta 200.000 tokens, lo que permite cargar repositorios o módulos completos en una sola ventana y pedir análisis de coherencia o detección de errores.
- Generación de pruebas unitarias: con un pass@1 reportado de 91,5 en HumanEval y 87,5 en MBPP, es adecuado para generar tests a partir de firmas de funciones y docstrings en pipelines de desarrollo locales.
- Análisis de capturas y diagramas técnicos: al conservar la torre de visión, puede describir diagramas de arquitectura, leer errores en pantallas o interpretar tablas de documentación técnica en formato imagen.
- Prototipado de aplicaciones multimodales en MLX: sirve como backend de pruebas para desarrolladores que construyen interfaces image-text-to-text sobre mlx-vlm antes de migrar a infraestructura GPU.
- Evaluación comparativa de cuantizaciones: al publicar configuraciones de velocidad y memoria, es útil como referencia para medir el impacto de la cuantización 3,5 bits frente al modelo base en tareas de código y conocimiento.
- Experimentación con decodificación especulativa: la inclusión de MTP y N-gram offload permite estudiar en local el equilibrio entre throughput, memoria y precisión en hardware Apple.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (oMLX 0.7.0rc1, M1 Ultra 128 GB, modo no-thinking, muestras parciales):

| Benchmark | Muestra | Métrica | Valor |
|---|---|---|---|
| MMLU | 1.000/14.042 | Accuracy | 85,4 |
| HellaSwag | 300/10.042 | Accuracy | 94,3 |
| TruthfulQA (mc) | 300/817 | Accuracy | 95,3 |
| HumanEval | 164 completos | pass@1 | 91,5 |
| MBPP | 200/500 | pass@1 | 87,5 |
| LiveCodeBench | 100/1.055 | pass@1 | 48,0 |
| SafetyBench | 300/11.435 | Accuracy | 86,7 |

Rendimiento de velocidad según la model card (tokens/s objetivo, prompts de 1.024 a 200.000 tokens):

| Configuración | Ajustes | TPS medio | Memoria pico |
|---|---|---|---|
| Run 2 | N-gram offload OFF + MTP ON + SpecPrefill ON | 28,0 (32,5 → 20,2) | ~98 GB |
| Run 3 | N-gram offload ON + MTP ON + SpecPrefill OFF | 21,4 (22,2 → 18,8) | 112,5 GB |
| Run 1 | N-gram offload ON + MTP ON + SpecPrefill ON | 20,5 (19,9 → 18,3) | 95,6 GB |
| Run 4 | N-gram offload ON + MTP OFF + SpecPrefill OFF | 11,5 (11,6 → 11,3) | 94,1 GB |

No se han publicado resultados de benchmarks verificados de forma independiente en la información disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 90,7 GB en disco; la inferencia requiere un pico de entre 94 y 112,5 GB de memoria unificada según la configuración, por lo que un equipo de 128 GB es el mínimo práctico observado.
- Hardware de referencia: Mac Studio M1 Ultra con 128 GB de memoria unificada, el equipo usado por el autor para todas las mediciones.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa, ya que el formato de pesos es MLX y la librería es mlx-vlm; no se documenta conversión a CUDA.
- GPU de consumo: no cabe en ninguna GPU consumer convencional (24 GB o menos); el modelo completo excede ampliamente esa VRAM.
- Despliegue: mlx / mlx-vlm con el runtime oMLX (versión 0.7.0rc1 en las pruebas). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 28,0 tokens/s de media en la mejor configuración y 11,5 tokens/s sin MTP; el offload de la tabla N-gram a un NVMe externo Thunderbolt 4 (Gen 5) resultó más rápido que el almacenamiento interno según el autor.
- Aceleración de batch: la model card menciona un "continuous batch speedup (8x)" en la tabla de configuraciones, sin detallar la métrica exacta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-RH-oQ3.5e-fp16-mtp | ≈180 B (MoE) | no disponible | MLX, Apple Silicon | qwen-community-1.0 | Hugging Face, 93 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | ≈180 B (MoE) | no disponible | safetensors originales | qwen-community-1.0 | Hugging Face |
| Otras cuantizaciones comunitarias del mismo base | ≈180 B (MoE) | no disponible | GGUF / MLX según autor | heredada del base | Hugging Face |

No se dispone de datos de benchmarks verificados de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento fiable.

## Limitaciones y advertencias

- Los benchmarks son autoinformados y emplean muestras parciales (por ejemplo, 1.000 de 14.042 en MMLU y 100 de 1.055 en LiveCodeBench), lo que reduce su representatividad y comparabilidad.
- La cuantización a 3,5 bits puede degradar la precisión frente al modelo base, especialmente en tareas de razonamiento matemático o generación de código complejo; no se publica una comparación directa contra el base sin cuantizar.
- El modelo solo declara soporte de inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en este repositorio.
- El requisito de memoria (más de 90 GB) restringe su uso a equipos de gama muy alta, lo que excluye la mayoría de estaciones de trabajo.
- La licencia qwen-community-1.0 impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; el resultado de 95,3 en TruthfulQA sobre una muestra de 300 preguntas no elimina este riesgo en dominios especializados.
- La model card no documenta sesgos conocidos, comportamiento de tool calling ni políticas de seguridad; el resultado de SafetyBench (86,7 sobre 300 casos) es insuficiente para certificar robustez frente a usos indebidos.
- El soporte de MTP y N-gram offload depende de la versión concreta de oMLX (0.7.0rc1 en las pruebas); otras versiones pueden presentar comportamientos distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Robot-Haus/Qwen3.8-Flash-Next-RH-oQ3.5e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime oMLX: https://github.com/jundot/omlx
- Paper referenciado en los tags (arXiv 2502.02789): https://arxiv.org/abs/2502.02789
- Licencia Qwen Community 1.0: https://huggingface.co/Robot-Haus/Qwen3.8-Flash-Next-RH-oQ3.5e-fp16-mtp/blob/main/LICENSE
