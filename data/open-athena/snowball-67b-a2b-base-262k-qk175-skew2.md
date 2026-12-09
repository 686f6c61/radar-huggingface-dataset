# open-athena/snowball-67b-a2b-base-262k-qk175-skew2

## Resumen

Snowball 67B-A2B es un modelo de lenguaje base de tipo Mixture-of-Experts (MoE) desarrollado por open-athena dentro del ecosistema Marin. Con 67.078.882.816 parámetros totales y aproximadamente 2.000 millones de parámetros activos por token, se posiciona como un modelo disperso de gran escala orientado a contextos extremadamente largos: su ventana de contexto alcanza los 262.144 tokens, ampliada específicamente en una fase final de entrenamiento (del paso 156.000 al 157.000) con un factor `qk_mult=1.75` y un sobremuestreo 2× de documentos de contexto largo.

El modelo emplea 26 capas, 256 expertos con cuatro seleccionados por token y un vocabulario de 128.256 tokens. Se distribuye como exportación BF16 de un checkpoint de entrenamiento (paso 157.000), no como un modelo ajustado por instrucciones: la model card indica explícitamente que es un modelo base y que debe usarse para completado de texto, no para diálogo conversacional guiado.

Su relevancia actual reside en dos factores. Primero, la relación entre parámetros totales y activos (67B/2B) permite un coste de cómputo por token comparable a un modelo denso de 2B, manteniendo la capacidad representacional de un modelo mucho mayor. Segundo, la ventana de 262K tokens lo sitúa en la liga de modelos de contexto largo, un nicho donde las opciones abiertas con licencia permisiva siguen siendo escasas. El despliegue requiere el fork de vLLM de Marin, que registra la arquitectura `GrugMoeForCausalLM` / `grug_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Grug (`GrugMoeForCausalLM` / `grug_moe`), transformer con 26 capas |
| Parametros totales | 67.078.882.816 (67B) |
| Parametros activos | Aproximadamente 2B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos BF16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | Safetensors (BF16) |
| Expertos | 256, con 4 seleccionados por token |
| Vocabulario | 128.256 tokens |
| Cabezas KV | 5 |
| Tamano del repositorio | 134,2 GB |
| Libreria de despliegue | vLLM (fork de Marin) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 26 capas y 256 expertos, de los cuales se activan cuatro por token. Esta configuración de enrutamiento disperso explica la relación 67B/2B: el modelo almacena 67.000 millones de parámetros pero solo computa en torno a 2.000 millones por token, lo que reduce el coste de inferencia a niveles de un modelo denso pequeño a cambio de un requisito de memoria proporcional al total de parámetros. El modelo tiene cinco cabezas KV, un detalle que condiciona la estrategia de paralelismo en producción: la configuración de servicio documentada usa ocho H100 con tensor parallelism 1, data parallelism 8 y expert parallelism.

El entrenamiento forma parte de una comparativa de contexto largo del proyecto Marin (issue 8977). La extensión de contexto se realizó entre los pasos 156.000 y 157.000, elevando la ventana hasta 262.144 tokens con un multiplicador QK de 1,75 y un sobremuestreo 2× de documentos largos durante esa fase. El export publicado corresponde al paso 157.000 y aplica los sesgos de router QB pendientes antes de la conversión; el estado del optimizador se excluye. La model card no detalla el volumen total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, no se espera alineación por preferencias. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto por completado: el modelo está diseñado para continuación de texto, no para seguir instrucciones.
- Razonamiento y conocimiento general derivados del preentrenamiento a gran escala, sin ajuste instructivo.
- Procesamiento de documentos muy largos: ventana de 262.144 tokens, adecuada para corpus extensos en una sola pasada.
- Capacidad multilingüe limitada: la model card solo declara inglés.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso guiado.
- Sin capacidades de visión ni audio.
- Sin modo de razonamiento explícito (thinking mode) ni etiquetas think.
- No se ha ejecutado una prueba de paridad numérica ni de generación sobre esta exportación concreta; la validación se limita a nombres de tensores, dtype BF16, configuración, tamaños y sumas SHA-256.

## Casos de uso

- Análisis de corpus jurídicos o normativos: el modelo puede ingerir contratos, expedientes o compendios de hasta 262K tokens en una sola ventana, lo que permite resumir o extraer cláusulas sin fragmentar el documento y perder dependencias entre secciones.
- Procesamiento de repositorios de código completos: con contexto largo se pueden pasar varios ficheros y su documentación asociada para tareas de completado o generación de documentación técnica, aunque sin ajuste instructivo la salida requiere post-procesado.
- Generación de datos sintéticos a escala: al ser un modelo base con 2B parámetros activos, el coste por token es bajo en relación con su capacidad, lo que lo hace adecuado para producir grandes volúmenes de texto de preentrenamiento o de dominio específico.
- Investigación en contexto largo: sirve como banco de pruebas para estudiar degradación de atención, recuperación de información en ventanas de 262K y estrategias de enrutamiento MoE, dado que procede de una comparativa experimental documentada.
- Indexación y búsqueda semántica sobre documentos extensos: sus representaciones internas pueden emplearse en pipelines de recuperación sobre textos largos, complementando un motor de búsqueda vectorial.
- Fine-tuning posterior para dominios verticales: al ser un modelo base con licencia OpenMDW 1.1, puede adaptarse con SFT o LoRA a tareas concretas (clasificación, extracción de entidades, resumen) partiendo de un checkpoint ya entrenado en contexto largo.
- Evaluación comparativa de arquitecturas MoE: útil para equipos que investigan el equilibrio entre parámetros totales y activos en cargas de trabajo de inferencia con presupuesto de memoria fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al registro de servicio y evaluación del proyecto Marin (issue 8702) para las exportaciones base con QK 1,57 y 1,75, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de recuperación en contexto largo en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 134 GB solo para pesos, más overhead de activaciones y caché KV; se requieren múltiples GPU de 80 GB.
- Configuración de referencia documentada: ocho H100 con tensor parallelism 1, data parallelism 8 y expert parallelism, condicionada por las cinco cabezas KV del modelo.
- GPU recomendadas: H100 80 GB en clúster de ocho unidades; A100 80 GB como alternativa con mayor presión de memoria y posible necesidad de ajustar el paralelismo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta consumer en BF16. No se publican cuantizaciones GGUF, por lo que no hay una ruta validada para llama.cpp u Ollama.
- Opciones de despliegue: exclusivamente el fork de vLLM de Marin, que registra `GrugMoeForCausalLM` / `grug_moe`. TGI, llama.cpp y Ollama no soportan esta arquitectura según la información disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones para esta exportación.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Snowball 67B-A2B | 67B / ~2B | 262.144 | OpenMDW 1.1 | vLLM fork Marin | Modelo base, solo inglés, requiere fork específico |
| Mixtral 8x7B | 46,7B / ~12,9B | 32.768 | Apache 2.0 | vLLM, llama.cpp, TGI | MoE con 8 expertos, contexto mucho menor |
| Qwen1.5-MoE-A2.7B | 14,3B / ~2,7B | 32.768 | Apache 2.0 | vLLM, llama.cpp, TGI | Relación total/activo similar, contexto estándar |
| DeepSeek-V2-Lite | 15,7B / ~2,4B | 32.768 | DeepSeek License | vLLM, SGLang | MoE eficiente, sin ventana de 262K |

La comparación con alternativas de contexto largo (por ejemplo, variantes de 128K o 1M tokens) no está disponible en la información proporcionada, ya que no se han publicado cifras de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones de forma fiable y su uso previsto es el completado de texto. Aplicarlo a tareas conversacionales sin fine-tuning producirá resultados inconsistentes.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otras lenguas no está validado y previsiblemente será deficiente.
- Riesgo de alucinación: inherente a un modelo de preentrenamiento sin alineación por preferencias; no se ha evaluado su tasa de factualidad.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o seguridad. El corpus de entrenamiento y su composición no se detallan.
- Validación limitada de la exportación: la model card indica que no se ha ejecutado prueba de generación ni de paridad numérica sobre esta subida; solo se verificaron tensores, dtype, configuración, tamaños y checksums.
- Dependencia de un fork: el despliegue exige el fork de vLLM de Marin. Las versiones estándar de vLLM, TGI o llama.cpp no soportan `grug_moe`, lo que limita la portabilidad y añade riesgo de mantenimiento.
- Requisito de hardware elevado: 134 GB de pesos en BF16 implican clúster multi-GPU; no hay ruta de cuantización publicada para reducir el coste.
- Licencia OpenMDW 1.1: conviene revisar los términos completos antes de un uso comercial, ya que no es una licencia Apache 2.0 ni MIT y puede incluir condiciones adicionales de atribución o uso responsable.
- Madurez: 36 descargas y ninguna interacción social en el Hub; el modelo procede de un experimento de investigación y no de un lanzamiento con soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew2
- Comparativa de contexto largo de Marin (issue 8977): https://github.com/marin-community/marin/issues/8977
- Registro de servicio y evaluación (issue 8702): https://github.com/marin-community/marin/issues/8702
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- Manifiesto de exportación: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew2/blob/main/export-manifest.json
- Licencia OpenMDW 1.1: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew2/blob/main/LICENSE
