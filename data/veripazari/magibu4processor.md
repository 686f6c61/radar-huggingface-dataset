# veripazari/Magibu4Processor

## Resumen

Magibu4Processor es un procesador multimodal (tokenizer y pipeline de preprocesado de texto, imagen y vídeo) derivado de Gemma 4 31B de Google, desarrollado originalmente por alibayram y archivado por VeriPazarı. Su objetivo es reducir el coste de tokenización del turco cotidiano sin sacrificar el resto de capacidades del modelo base: parte del vocabulario original de Gemma, elimina 77.144 entradas y añade 19.800 piezas turcas nuevas, manteniendo intactas las reglas BPE, la cobertura Unicode, el byte fallback y los tokens especiales.

El resultado es un vocabulario de 204.800 entradas (185.000 retenidas de Gemma y 19.800 turcas) con 389.684 reglas BPE válidas. Sobre el conjunto agregado de evaluación en turco (16.196 ejemplos), el procesador emite un 20,54% menos de tokens que el tokenizer original de Gemma 4 31B, a cambio de un incremento del 4,39% en inglés FLORES-200 y del 1,74% en código.

Es relevante porque ataca uno de los cuellos de botella prácticos del despliegue multilingüe: la longitud efectiva de secuencia y el coste por token en lenguas aglutinantes como el turco. No obstante, conviene subrayar que este repositorio contiene únicamente el procesador y los mapas de IDs; no incluye pesos de modelo funcionales, y la calidad generativa downstream queda pendiente de evaluar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Procesador multimodal sobre arquitectura Gemma 4 (transformer multimodal); el repositorio contiene tokenizer y processor, no pesos |
| Parametros totales | No disponible (el modelo base de referencia es Gemma 4 31B; este repositorio no incluye checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; artefactos en JSON (`tokenizer.json`, `tokenizer_config.json`, `processor_config.json`, `config.json`, `generation_config.json`) y mapas de IDs en JSON |

## Arquitectura y entrenamiento

El procesador reutiliza el pipeline de entrada de Gemma 4 31B para texto, parches de imagen y características de vídeo, y sustituye el vocabulario mediante poda y expansión. La poda se guió por cobertura sobre corpus de turco, multilingüe y código, favoreciendo formas cotidianas frecuentes, contextos diversos y candidatos que fusionan dos piezas en tokenizaciones reales de Gemma. Se conservaron el orden original de las reglas BPE, la cobertura de caracteres Unicode, el byte fallback y los tokens especiales. Los candidatos turcos provienen de NC Turkish BPE 128K de Nesibe.

El vocabulario final se organiza en dos rangos: IDs 0–184.999 para las 185.000 entradas retenidas de Gemma y 185.000–204.799 para las 19.800 adiciones turcas. El repositorio incluye mapas bidireccionales de IDs (Gemma → destino y destino → Gemma) para permitir el remapeo de pesos dependientes del vocabulario, como los embeddings de entrada y la cabeza de salida. No se documenta entrenamiento con RLHF/DPO ni fases de ajuste; el artefacto es puramente de tokenización y preprocesado, y la model card indica explícitamente que para generación de texto se requiere un checkpoint adaptado aparte.

## Capacidades

- Tokenización BPE con 389.684 reglas válidas y vocabulario de 204.800 entradas.
- Preprocesado multimodal: texto, parches de imagen y características de vídeo verificados contra el procesador original de Gemma 4.
- Reducción del 20,54% de tokens en turco agregado (16.196 ejemplos), con un 20,15% en turco cotidiano retenido y un 23,07% en turco cotidiano reciente.
- Preservación de la fidelidad de decodificación: el texto decodificado coincide con el tokenizer original en los 235.948 registros de evaluación, sin tokens desconocidos adicionales.
- Soporte de marcadores especiales para prompts de imagen mediante `processor.image_token`.
- Compatibilidad con `AutoProcessor` de Transformers (verificado con la versión 5.26.0) y backend estándar `TokenizersBackend`.
- Idiomas: turco e inglés; cobertura multilingüe amplia verificada sobre 203 configuraciones idioma-escritura de FLORES con solo un +0,08% de tokens.
- No incluye capacidades de generación por sí mismo: no hay pesos, ni tool calling, ni agentes, ni modo de razonamiento en este repositorio.

## Casos de uso

- Reducción de coste de inferencia en turco: al emitir aproximadamente un 20% menos de tokens en texto turco, se reduce proporcionalmente el coste por petición y se libera ventana de contexto en despliegues de chat o resumen en turco.
- Adaptación de un checkpoint de Gemma 4 31B al turco: los mapas de IDs permiten remapear embeddings y cabeza de salida para inicializar un modelo ajustado con el nuevo vocabulario, paso previo a un fine-tuning específico.
- Procesamiento de documentos turcos largos: con menos tokens por palabra, caben más documentos o fragmentos en una misma ventana, útil en pipelines de RAG sobre corpus turcos.
- Sistemas de atención al cliente en turco: la tokenización más compacta reduce latencia y coste en conversaciones multi-turno, siempre que se disponga de un checkpoint adaptado.
- Preprocesado multimodal con imágenes: el procesador mantiene el formato de entrada de Gemma 4 para prompts con imagen, lo que permite reutilizar pipelines existentes de image-text-to-text.
- Investigación en tokenización de lenguas aglutinantes: los conjuntos de evaluación por slice y los mapas de tokens permiten reproducir y comparar estrategias de poda y expansión de vocabulario.
- Evaluación comparativa de eficiencia de tokenizers: útil para medir impacto de la longitud de secuencia antes de invertir en entrenamiento, dado el ahorro medido en turco frente al coste moderado en inglés y código.

## Benchmarks y rendimiento

Los datos disponibles son métricas de tokenización, no de calidad generativa. Se presentan a continuación.

| Conjunto de evaluación | Tokens originales | Tokens nuevos | Cambio |
|---|---:|---:|---:|
| Turco cotidiano retenido (6.500 ejemplos) | 70.022 | 55.914 | −20,15% |
| Turco cotidiano reciente (105 ejemplos) | 1.955 | 1.504 | −23,07% |
| Turco agregado (16.196 ejemplos) | 314.530 | 249.911 | −20,54% |
| Inglés FLORES-200 (1.012 ejemplos) | 27.114 | 28.303 | +4,39% |
| Código (163 extractos) | 48.694 | 49.540 | +1,74% |
| 203 configuraciones FLORES no turcas | 10.544.421 | 10.552.998 | +0,08% |

Métrica adicional: en el test UD de turco, la recall de frontera de raíz pasó del 47,36% al 36,01%. Las últimas 4.800 adiciones aparecieron como 1.937 tipos distintos en turco retenido y se emitieron 2.951 veces. No se han publicado resultados de benchmarks de calidad generativa (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos de modelo, solo tokenizer y processor.
- GPU recomendadas: no aplica al procesador; para un checkpoint de Gemma 4 31B adaptado se requeriría hardware de gama alta (A100/H100 o múltiples GPU), aunque este dato no está confirmado en la información proporcionada.
- GPU de consumo: el procesador en sí se ejecuta en CPU y no requiere GPU; la viabilidad de un checkpoint de 31B en GPU de consumo no está documentada aquí.
- Opciones de despliegue: `AutoProcessor` de Transformers (verificado con 5.26.0). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Magibu4Processor (este) | Procesador/tokenizer multimodal | 204.800 | No disponible | Apache 2.0 | Hugging Face |
| Tokenizer original de Gemma 4 31B | Tokenizer multimodal | No disponible en la información | No disponible | Términos de Gemma | Hugging Face |
| NC Turkish BPE 128K (nesicn) | Tokenizer BPE turco | 128K (según nombre) | No aplica | No disponible | Hugging Face |

No se dispone de datos de rendimiento generativo para comparar con alternativas; la comparación se limita a vocabulario, licencia y disponibilidad.

## Limitaciones y advertencias

- No contiene pesos de modelo: no puede generar texto por sí mismo; requiere un checkpoint adaptado y el remapeo de pesos dependientes del vocabulario.
- El remapeo de embeddings y cabeza de salida es obligatorio antes de usar un checkpoint original de Gemma con este procesador; hacerlo mal produce salidas incoherentes.
- El ahorro en turco conlleva un coste en inglés (+4,39%) y en código (+1,74%), relevante si el uso principal no es turco.
- La recall de frontera de raíz en turco empeora (de 47,36% a 36,01%), lo que puede afectar a tareas que dependen de segmentación morfológica.
- La calidad generativa downstream no ha sido evaluada; las métricas miden solo segmentación y longitud de secuencia.
- El modelo base no incluye encoder de audio; las comprobaciones de audio se limitan a preprocesado e IDs de placeholder.
- Riesgo de sesgos y alucinación: no evaluado en la información disponible; depende del checkpoint base que se utilice.
- Uso comercial: la licencia del repositorio es Apache 2.0, pero el modelo base Gemma tiene sus propios términos que deben respetarse al derivar checkpoints.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día: madurez y soporte comunitario limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Magibu4Processor
- Repositorio original: https://huggingface.co/alibayram/Magibu4Processor
- Modelo base Gemma 4 31B: https://huggingface.co/google/gemma-4-31B
- Configuración original de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B/blob/main/config.json
- Tokenizer turco de origen (NC Turkish BPE 128K): https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Métricas por slice: https://huggingface.co/veripazari/Magibu4Processor/blob/main/evaluation/token-metrics.csv
- Métricas detalladas: https://huggingface.co/veripazari/Magibu4Processor/blob/main/evaluation/metrics.json
- Comprobaciones del procesador: https://huggingface.co/veripazari/Magibu4Processor/blob/main/evaluation/processor-checks.json
- Mapa Gemma → IDs destino: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/gemma-old-to-new.json
- Mapa IDs destino → Gemma: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/cloner-target-to-source-ids.json
- Candidatos turcos: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/added-turkish-tokens.json
- Entradas eliminadas: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/removed-gemma-tokens.json
- Plataforma del archivo: https://veripazari.com.tr
