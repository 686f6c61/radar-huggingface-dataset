# ridloabelian/nusahukum-qwen3-8b-gguf

## Resumen

NusaHukum-8B v1.0 (GGUF) es una cuantización en formato GGUF del modelo NusaHukum-8B, un ajuste fino de Qwen/Qwen3-8B mediante un adaptador LoRA especializado en dominio legal indonesio. Lo desarrolla el usuario ridloabelian y está pensado para tareas de consulta jurídica en bahasa indonesio: conclusión legal, citación de pasal (artículos de ley) y abstención ante preguntas fuera de dominio. El repositorio distribuye dos artefactos: un modelo fusionado cuantizado en Q4_K_M (4,68 GB) y el adaptador LoRA en F16 (166,5 MB), además de un Modelfile para Ollama.

La relevancia del modelo está en su enfoque de especialización estrecha sobre una base generalista de 8B: en lugar de entrenar desde cero, aplica LoRA sobre Qwen3-8B y mide la mejora en métricas de dominio legal indonesio (exactitud de conclusión legal, tasa de abstención ante pasal falsos, pureza de razonamiento en indonesio). Según la model card, la exactitud de conclusión legal pasa del 23,33 % al 56,67 % y la tasa de abstención correcta ante pasal inventados del 45 % al 85 % sobre un conjunto no visto de 360 casos.

El modelo se publica bajo licencia Apache 2.0, con despliegue orientado a llama.cpp y Ollama. Es un modelo de texto, sin visión ni audio, y su utilidad principal es el asistente jurídico en indonesio con control explícito de alucinaciones normativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con ajuste LoRA |
| Parametros totales | Aproximadamente 8B (el campo safetensors del repo indica 87.293.952, dato inconsistente con la base Qwen3-8B; se toma como referencia el tama\u00f1o nominal de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B, no confirmada) |
| Tipos de cuantizacion | Q4_K_M (modelo fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (dominio principal); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b13097) |
| Tamano del repo | 5,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de la familia Qwen3, y se especializa mediante un adaptador LoRA entrenado sobre datos legales indonesios (repositorio ridloabelian/nusahukum-qwen3-8b-lora). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible.

La conversión a GGUF se realizó con llama.cpp release b13097. Se ofrecen dos rutas: un modelo fusionado cuantizado en Q4_K_M listo para inferencia directa y el adaptador LoRA en F16 para aplicar sobre la base. La innovación declarada no es arquitectónica, sino de comportamiento: el ajuste busca forzar razonamiento en bahasa indonesio (pureza del 99,72 % según la card) y una alta tasa de abstención ante artículos de ley inexistentes (85 % de acierto de abstención en el conjunto de 60 casos con pasal falsos).

## Capacidades

- Generación de texto en indonesio orientada a consultas legales.
- Conclusión legal explícita sobre supuestos jurídicos (exactitud del 56,67 % en el conjunto no visto de 360 casos según la card).
- Citación y manejo de pasal (artículos de ley) con control de abstención ante referencias inventadas.
- Razonamiento en indonesio con pureza declarada del 99,72 % (evita derivar a otros idiomas en la cadena de razonamiento).
- Emisión de aviso legal (legal disclaimer) en el 99,72 % de las respuestas evaluadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara indonesio; el resto no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de consulta jurídica en indonesio: el modelo responde a preguntas sobre normativa indonesia citando pasal y concluyendo sobre el supuesto planteado, con la ventaja de que su tasa de abstención ante artículos inexistentes es del 85 % en la evaluación del autor.
- Triaje legal en atención al ciudadano: primera capa de respuestas para consultas administrativas o civiles, derivando a un profesional cuando el modelo se abstiene o emite aviso legal; el disclaimer aparece en casi todas las respuestas evaluadas.
- Generación de borradores de memorandos jurídicos: redacción de resúmenes y argumentarios en bahasa indonesio a partir de hechos aportados, aprovechando la pureza de razonamiento en indonesio para mantener coherencia terminológica.
- Verificación de citas normativas en pipelines internos: uso del modelo para señalar posibles pasal inventados en documentos, dado su comportamiento entrenado de abstención ante referencias falsas.
- Despliegue local en estaciones de trabajo jurídicas: con el GGUF Q4_K_M de 4,68 GB puede ejecutarse en equipos sin GPU dedicada mediante Ollama o llama.cpp, lo que facilita su uso en entornos con requisitos de confidencialidad.
- Prototipado rápido de productos legales: el comando de Ollama en un solo paso permite validar flujos de consulta antes de invertir en infraestructura, usando el adaptador LoRA F16 para experimentar con la base Qwen3-8B.
- Investigación sobre especialización de dominio con LoRA: el par (adaptador F16 + modelo fusionado) sirve como caso de estudio reproducible de ajuste fino legal sobre una base generalista de 8B.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto no visto (n = 360), comparando base frente a modelo ajustado:

| Metrica | Base | NusaHukum-8B v1.0 |
|---|---:|---:|
| Exactitud de conclusión legal | 23,33 % | 56,67 % |
| Exactitud de abstención ante pasal falsos (n = 60) | 45,00 % | 85,00 % |
| Pureza de razonamiento en bahasa indonesio | 0,00 % | 99,72 % |
| Tasa de aviso legal (disclaimer) | 11,39 % | 99,72 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (4,68 GB de pesos más overhead de contexto); el adaptador LoRA F16 requiere unos 166,5 MB adicionales sobre la base.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M; para mayor contexto o precisión, A100, H100 o RTX 4090 con la base en precisión superior.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, etc.) con Q4_K_M; en CPU también es viable por el tamaño reducido.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/ridloabelian/nusahukum-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097 o posterior) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 GGUF | ~8B | No disponible | Legal indonesio (LoRA sobre Qwen3-8B) | Apache 2.0 | GGUF en HF, Ollama |
| Qwen3-8B (base) | ~8B | No disponible | Generalista multilingüe | Apache 2.0 | Pesos originales en HF |
| Modelos legales indonesios comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Exactitud de conclusión legal del 56,67 %: insuficiente para uso autónomo en asesoramiento jurídico real; requiere revisión humana.
- Riesgo de alucinación normativa: aunque la abstención ante pasal falsos alcanza el 85 %, un 15 % de casos con artículos inventados no se detecta correctamente.
- Cobertura limitada al ordenamiento indonesio y al idioma indonesio; no se declaran capacidades en otros idiomas ni en otras jurisdicciones.
- La model card no documenta composición del dataset de entrenamiento, número de tokens ni etapas de alineación, lo que dificulta evaluar sesgos y cobertura.
- Inconsistencia en metadatos: el campo de parámetros safetensors (87.293.952) no concuerda con la base Qwen3-8B; conviene verificar los pesos antes de desplegar.
- Aviso legal en el 99,72 % de las respuestas: puede resultar redundante en aplicaciones donde ya se muestra un disclaimer a nivel de producto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso jurídico de las respuestas recae en el integrador.
- Sin datos publicados de tool calling, agentes o contexto máximo efectivo; no asumir estas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp (release b13097): https://github.com/ggml-org/llama.cpp/releases/tag/b13097
- Ollama: https://ollama.com
