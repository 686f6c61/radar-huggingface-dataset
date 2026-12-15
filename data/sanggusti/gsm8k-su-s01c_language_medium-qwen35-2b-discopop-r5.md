# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5` es un checkpoint de generación de texto alojado en Hugging Face por el usuario `sanggusti`. Por el identificador se deduce que parte de una base Qwen de aproximadamente 2.000 millones de parámetros (etiqueta `qwen35-2b`), que ha sido ajustado mediante DPO (Direct Preference Optimization) con la librería TRL, y que el entrenamiento está orientado a tareas de razonamiento matemático del conjunto GSM8K. El sufijo `discopop-r5` sugiere una variante o ronda de experimentación concreta, aunque no se documenta su significado.

La model card está generada automáticamente y no contiene información sustantiva: todos los campos relevantes aparecen como "[More Information Needed]". No se especifican licencia, idiomas, datos de entrenamiento, hiperparámetros ni resultados de evaluación. El repositorio ocupa 3,9 GB en formato safetensors y es compatible con `transformers` y `endpoints_compatible`.

Su relevancia es limitada fuera del contexto de experimentación del autor: se trata de un artefacto de investigación sin documentación, sin métricas publicadas y sin licencia declarada, por lo que no es apto para uso en producción sin una evaluación propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, según el identificador `qwen35-2b`); detalles no disponibles |
| Parametros totales | No disponible (el identificador sugiere ~2B, sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en una arquitectura de tipo transformer de la familia Qwen (etiqueta `qwen3_5_text`, identificador `qwen35-2b`) y que ha sido sometido a un ajuste con DPO mediante la librería TRL, según las etiquetas `trl` y `dpo` del repositorio. El nombre incluye `gsm8k`, lo que apunta a un entrenamiento o evaluación centrado en el conjunto GSM8K de problemas matemáticos de primaria.

No se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de fases previas de SFT o RLHF, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se especifican hiperparámetros de entrenamiento (tasa de aprendizaje, beta de DPO, número de épocas) ni la infraestructura de cómputo empleada.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Razonamiento matemático orientado a problemas tipo GSM8K, inferido del nombre del checkpoint.
- Ajuste por preferencias mediante DPO, lo que en principio alinea las respuestas con preferencias humanas, aunque no hay evidencia publicada del efecto.
- Compatibilidad con la API de `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Experimentación académica con DPO: el checkpoint sirve como punto de partida para reproducir o comparar recetas de DPO sobre un modelo Qwen de ~2B en tareas matemáticas, siempre que se documente la configuración empleada.
- Evaluación de razonamiento aritmético: puede utilizarse para medir la degradación o mejora en GSM8K tras el ajuste DPO frente al modelo base, como parte de un estudio comparativo interno.
- Generación de respuestas conversacionales en prototipos: al estar etiquetado como `conversational`, puede integrarse en demos locales con `transformers` para probar diálogos multi-turno, aunque sin garantías de calidad.
- Base para fine-tuning posterior: al ser un checkpoint pequeño (~2B según el identificador), es manejable en una GPU de consumo para experimentos de ajuste adicional con LoRA o QLoRA.
- Investigación sobre alineación: útil para estudiar cómo afecta DPO a la calibración y a la tendencia a alucinar en modelos pequeños.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines de carga con `transformers`, `vLLM` o `TGI` en un modelo de tamaño reducido antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~2B parámetros en fp16 requiere aproximadamente 4-5 GB de VRAM para los pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits podría bajar a ~1,5-2 GB. Estas cifras son estimaciones basadas en el tamaño del identificador y no en datos verificados del repositorio.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: probablemente sí, en función de la cuantización, pero no confirmado.
- Opciones de despliegue: `transformers` (confirmado por la librería declarada); `vLLM`, `llama.cpp`, `Ollama` o `TGI` no están confirmados y requerirían conversión a GGUF o verificación de compatibilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han publicado métricas ni especificaciones que permitan una comparación rigurosa con alternativas como Qwen2.5-1.5B, Gemma-2-2B o Phi-3-mini. La única referencia es el propio identificador, que sugiere una base Qwen de ~2B, pero sin datos de rendimiento no es posible establecer una comparativa válida.

## Limitaciones y advertencias

- La model card está generada automáticamente y no contiene información sustantiva: no hay descripción de uso previsto, sesgos, riesgos ni recomendaciones.
- Licencia no declarada: no se puede asumir uso comercial permitido; en ausencia de licencia explícita, el uso en producción conlleva riesgo legal.
- Idiomas no especificados: no hay garantía de soporte multilingüe ni de calidad en castellano.
- Riesgo de alucinación: sin evaluación publicada, no se puede descartar; los modelos pequeños ajustados con DPO pueden degradar su calibración.
- Sin benchmarks: no hay evidencia de que el ajuste DPO haya mejorado el rendimiento en GSM8K ni en otras tareas.
- Longitud de contexto desconocida: no se puede planificar su uso en escenarios que requieran ventanas largas.
- Repositorio con 0 descargas y 0 likes: no hay señal de validación por parte de la comunidad.
- El ajuste DPO sobre un modelo base pequeño puede introducir sesgos de preferencia no documentados.
- No se especifica el modelo base exacto ni la versión de Qwen, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5
- Paper de referencia citado en los tags (Machine Learning Impact calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
