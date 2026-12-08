# Outlier-Ai/gemma-3-4b-it-MLX-4bit

## Resumen

`Outlier-Ai/gemma-3-4b-it-MLX-4bit` es una conversión cuantizada a 4 bits en formato MLX del modelo `google/gemma-3-4b-it` de Google DeepMind, publicada por el equipo de Outlier. El modelo original es un transformer decoder-only de 3.880.263.168 parámetros (aproximadamente 3,9 mil millones) diseñado para generación de texto e instrucciones, con soporte declarado de tool calling y capacidades multilingües en 14 idiomas europeos. La conversión de Outlier no altera la arquitectura: solo reduce la precisión de los pesos para que el modelo quepa y se ejecute de forma eficiente en Apple Silicon mediante el framework MLX.

La relevancia de esta ficha es práctica: el repositorio pesa 2,2 GB en safetensors, lo que permite ejecutar un modelo instructivo de casi 4 mil millones de parámetros en un Mac con memoria unificada modesta, sin GPU dedicada ni conexión a la nube. Está pensado para inferencia local en macOS (M1, M2, M3, M4), con despliegue vía `mlx-lm` o mediante la aplicación Outlier del propio autor.

Conviene subrayar que se trata de una conversión de terceros, no del modelo oficial de Google, y que la model card no incluye resultados de benchmarks propios ni detalles del proceso de cuantización (grupo de cuantización, calibración, etc.). La licencia es la Gemma original, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), cuantizado a 4 bits en formato MLX |
| Parámetros totales | 3.880.263.168 (aproximadamente 3,9 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 4 bits (MLX 4-bit); no se detalla el tamaño de grupo ni la calibración |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, ro, cs, hu, sv, da, fi |
| Licencia | gemma (heredada de google/gemma-3-4b-it) |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma 3 4B instructivo de Google: un transformer decoder-only con atención multi-cabeza estándar y las innovaciones propias de la familia Gemma 3. La información proporcionada no detalla el número de capas, dimensiones ocultas, número de cabezas ni la ventana de contexto exacta, por lo que esos datos quedan como "no disponible" en esta ficha. Tampoco se especifica si el modelo original empleó RLHF, DPO u otra fase de alineamiento; la model card de la conversión no lo documenta.

El único cambio respecto al modelo base es la cuantización a 4 bits realizada por Outlier para el framework MLX de Apple. No se publican detalles del algoritmo de cuantización, del tamaño de grupo, del conjunto de calibración ni de la pérdida de calidad respecto al modelo en precisión completa. La model card indica explícitamente que los números que aparecen en ella provienen de experimentos internos y no de las pruebas de release del autor, y que esta conversión no se distribuye dentro de la aplicación Outlier.

## Capacidades

- Generación de texto conversacional e instrucciones en modo chat, con formato de plantilla propio de Gemma 3 instruct.
- Razonamiento y respuesta a preguntas de propósito general.
- Soporte declarado de function calling / tool use (etiquetas `function-calling` y `tool-use` en el repositorio).
- Capacidades multilingües en 14 idiomas: inglés, alemán, francés, español, italiano, portugués, neerlandés, polaco, rumano, checo, húngaro, sueco, danés y finlandés.
- Inferencia local y offline en Apple Silicon (sin claves de API ni conexión a la nube).
- Ejecución mediante `mlx-lm` y mediante la aplicación Outlier para macOS.
- No se documentan en la información disponible capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de escritorio local en macOS: el modelo se carga con `mlx-lm` o con la app Outlier y responde en el propio Mac sin enviar datos a servicios externos, lo que encaja en flujos de trabajo con información sensible.
- Automatización de tareas con tool calling: al declarar soporte de function calling, puede integrarse en agentes locales que invoquen scripts o APIs del sistema operativo, siempre que se valide el formato de llamada en producción.
- Chat multilingüe para equipos europeos: cubre 14 idiomas, incluidos español, francés, alemán, italiano y portugués, lo que permite atender consultas en la lengua del usuario sin un modelo separado por idioma.
- Prototipado rápido de aplicaciones de IA en Mac: con 2,2 GB de pesos, es viable iterar sobre prompts y plantillas de chat en un portátil sin aprovisionar GPU en la nube.
- Generación de borradores y resúmenes de documentos: adecuado para tareas de redacción asistida de baja latencia en local, con revisión humana obligatoria por el riesgo de alucinación.
- Filtrado y clasificación de texto en pipelines offline: puede etiquetar o reformatear texto en entornos sin conectividad, como estaciones de trabajo aisladas.
- Educación y experimentación: sirve para estudiar el comportamiento de un modelo instructivo de 4B cuantizado y comparar su salida con la versión en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la conversión no incluye métricas de MMLU, HumanEval, GSM8K ni de latencia o throughput, y advierte que cualquier cifra mencionada en su contenido procede de experimentos internos y no de pruebas de release.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 2,2 GB en safetensors a 4 bits; en la práctica conviene reservar entre 3 y 5 GB de memoria unificada para pesos, caché KV y overhead del runtime, aunque la cifra exacta no está publicada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4), incluidos MacBook Air, MacBook Pro, Mac mini y Mac Studio, según las etiquetas del repositorio.
- GPU dedicadas: el formato MLX está diseñado para Metal en Apple Silicon; no se documenta soporte para A100, H100 ni RTX 4090 en esta conversión.
- Cabe en GPU de consumo Apple: sí, previsiblemente en cualquier Mac con al menos 8 GB de memoria unificada, aunque no se confirma un mínimo oficial.
- Despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`) y la aplicación Outlier para macOS (`brew install --cask outlier-host/tap/outlier`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gemma-3-4b-it-MLX-4bit | 3,9 B | No disponible | MLX 4-bit, Apple Silicon | gemma | Hugging Face, 118 descargas |
| google/gemma-3-4b-it (base) | 3,9 B | No disponible | safetensors original | gemma | Hugging Face (oficial) |
| Outlier-Ai/Outlier-Nano-4B-MLX-4bit | 4 B (aprox.) | No disponible | MLX 4-bit, Apple Silicon | No disponible | Hugging Face |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | 7 B (aprox.) | No disponible | MLX 4-bit, Apple Silicon | No disponible | Hugging Face, 1.932 descargas |

La comparación directa con alternativas de otros formatos (GGUF para llama.cpp, por ejemplo) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el tamaño en disco y la plataforma de ejecución; frente a las otras conversiones de Outlier, el Gemma 3 4B es el más pequeño de la familia y el que menos descargas acumula.

## Limitaciones y advertencias

- Es una conversión de terceros, no un modelo oficial de Google; la calidad de la cuantización a 4 bits no está documentada ni validada con benchmarks públicos.
- La cuantización a 4 bits puede degradar el razonamiento, la fidelidad factual y la precisión en tool calling respecto al modelo en precisión completa.
- Riesgo de alucinación inherente a un modelo de 3,9 B: no debe usarse como fuente de verdad sin verificación.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de contexto largo con garantías.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad del modelo base.
- La licencia Gemma impone condiciones de uso, incluida la política de uso prohibido de Google; es responsabilidad del integrador revisar los términos antes de un despliegue comercial.
- El soporte está limitado a macOS y Apple Silicon mediante MLX; no hay rutas documentadas para Linux, Windows o GPUs NVIDIA.
- El repositorio tiene un volumen bajo de descargas (118) y un solo like, lo que limita la evidencia comunitaria sobre su comportamiento en producción.
- La model card incluye enlaces promocionales a la aplicación Outlier del autor; no deben interpretarse como validación técnica independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/gemma-3-4b-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Aplicación Outlier: https://outlier.host/
- Conversión gemma-3-27b-it MLX 4-bit: https://huggingface.co/Outlier-Ai/gemma-3-27b-it-MLX-4bit
- Conversión DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversión Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
