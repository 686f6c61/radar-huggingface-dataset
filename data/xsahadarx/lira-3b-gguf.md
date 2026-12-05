# xsahadarx/Lira-3B-GGUF

## Resumen

Lira-3B-GGUF es un ajuste fino del modelo Qwen2.5-3B-Instruct desarrollado por el usuario xsahadarx para servir como "cerebro offline" de Lyra (Лира), un personaje hada compañera del mod Fairy Companion para Terraria (tModLoader). El modelo no busca competir en capacidades generales, sino encarnar un personaje concreto con un registro conversacional específico en ruso e inglés, orientado a roleplay dentro del videojuego.

El ajuste se realizó mediante QLoRA sobre aproximadamente 42.000 diálogos en el personaje de Lyra, cubriendo ambos idiomas. Se distribuye exclusivamente en formato GGUF con cuantización Q6_K (unos 2,5 GB), pensado para inferencia en CPU mediante llama.cpp, de modo que el mod pueda descargarlo y ejecutarlo en el equipo del jugador sin necesidad de GPU dedicada ni conexión a servicios en la nube.

Es relevante como ejemplo de ajuste fino de nicho sobre un modelo pequeño (3B) para un caso de uso muy acotado: un compañero conversacional dentro de un juego. La integración está resuelta a nivel de producto (comando `/fairy install` en el juego), lo que reduce la fricción de despliegue a cero para el usuario final. La licencia heredada es la Qwen Research License, de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens; el ajuste no lo especifica) |
| Tipos de cuantizacion | Q6_K (unica publicada, ~2,5 GB) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen2.5-3B-Instruct. El ajuste se realizó con QLoRA (LoRA cuantizado) sobre aproximadamente 42.000 diálogos escritos en el personaje de Lyra, en ruso e inglés. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset, la configuración de LoRA (rango, alpha, capas objetivo) ni si hubo etapas adicionales de alineación como DPO o RLHF más allá del ajuste supervisado implícito en los diálogos.

No se documentan innovaciones técnicas propias: el valor del modelo reside en el dataset de personaje y en la distribución en GGUF Q6_K para ejecución en CPU, no en cambios arquitectónicos. La conversión a GGUF permite su uso con llama.cpp, lo que habilita despliegue local en hardware modesto.

## Capacidades

- Generación de texto conversacional en ruso e inglés, orientada a mantener el personaje de Lyra.
- Roleplay consistente con una personalidad definida (hada compañera), entrenada sobre diálogos específicos.
- Conversación multi-turno dentro del contexto del juego (Terraria / tModLoader).
- Ejecución offline en CPU mediante llama.cpp, sin dependencia de servicios externos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada a ru y en según la model card; no se garantiza comportamiento fiable en otros idiomas.

## Casos de uso

- Compañero conversacional en Terraria: el mod Fairy Companion descarga el modelo con `/fairy install` y lo ejecuta en local para que el hada dialogue con el jugador durante la partida, sin conexión a internet.
- Roleplay de personaje en juegos y prototipos: sirve como referencia de cómo ajustar un modelo de 3B con QLoRA para encarnar un personaje concreto con un dataset de decenas de miles de diálogos.
- Asistente local en CPU para equipos sin GPU: el GGUF Q6_K (~2,5 GB) permite inferencia en portátiles modestos, útil para demos y entornos con hardware limitado.
- Modding de tModLoader: desarrolladores de mods pueden estudiar la integración (descarga automática del GGUF y llamada a llama.cpp) como plantilla para incorporar NPC conversacionales.
- Prototipado de chatbots bilingües ru/en de bajo coste: el modelo ofrece una base pequeña y ligera para experimentar con diálogos en ambos idiomas antes de escalar a modelos mayores.
- Evaluación de ajustes de nicho: investigadores pueden usar este caso para analizar cómo un ajuste QLoRA sobre un modelo de 3B degrada o preserva capacidades generales frente al base Qwen2.5-3B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU para la cuantización publicada; Q6_K (~2,5 GB) está pensada para ejecución en CPU con llama.cpp. En GPU, el peso en memoria rondaría los 2,5-3 GB más overhead de contexto.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos ~4 GB de memoria podría ejecutar el GGUF vía llama.cpp con offload parcial o total.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 4 GB o más (por ejemplo, GTX 1650, RTX 3050 en adelante), aunque el diseño apunta a CPU.
- Opciones de despliegue: llama.cpp (principal, según la model card); otros runners compatibles con GGUF (Ollama, LM Studio, etc.) no están documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Lira-3B-GGUF | 3B | no disponible | ru, en | Qwen Research (no comercial) | GGUF Q6_K | Ajuste QLoRA de personaje para Terraria |
| Qwen2.5-3B-Instruct | 3B | hasta 32.768 tokens | multilingue | Qwen Research / Apache 2.0 segun variante | safetensors, GGUF | Modelo base; capacidades generales superiores, sin personaje |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | multilingue | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista de tamano similar |
| Phi-3.5-mini | 3,8B | 128.000 tokens | multilingue | MIT | safetensors, GGUF | Alternativa generalista con licencia permisiva |

La comparación con el modelo base es la más directa: Lira-3B gana en consistencia de personaje y pierde previsiblemente en capacidades generales, tool calling y cobertura idiomática. Frente a Llama 3.2 3B y Phi-3.5-mini, la diferencia principal es la licencia (Qwen Research no comercial frente a licencias más permisivas) y el propósito acotado.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial. Cualquier despliegue comercial requiere revisar los términos del modelo base.
- Riesgo de alucinación elevado en un modelo de 3B ajustado sobre diálogos de personaje; no es fiable para tareas factuales.
- Capacidades generales (código, matemáticas, tool calling) probablemente degradadas respecto a Qwen2.5-3B-Instruct por el ajuste de nicho; no documentadas.
- Cobertura idiomática limitada a ruso e inglés; comportamiento en castellano no garantizado.
- Dataset de entrenamiento de origen no verificado (diálogos generados o recopilados sin detalle); posibles sesgos de personaje y de estilo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al base ni frente a alternativas.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y mantenimiento no contrastados.
- Longitud de contexto efectiva del ajuste no documentada; no asumir los 32.768 tokens del base.
- Diseñado para un mod concreto; su uso fuera de ese contexto no está validado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/xsahadarx/Lira-3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio del mod Fairy Companion (tModLoader): no disponible en la informacion proporcionada
- Paper o blog del ajuste: no disponible en la informacion proporcionada
