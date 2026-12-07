# Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, publicada por Xylolabs para su ejecución nativa en Apple Silicon. El modelo base combina un transformer de lenguaje de aproximadamente 8.190 millones de parámetros con un codificador visual, lo que permite tareas de generación de texto e imágenes a texto dentro de la misma arquitectura. La versión cuantizada reduce el peso del repositorio a 8,70 GB, lo que la hace viable en equipos con memoria unificada de 16 GB en adelante.

La relevancia de esta ficha radica en que traslada un modelo vision-language de 8B al ecosistema MLX, el framework de Apple para inferencia en chips M-series, manteniendo una fidelidad alta respecto al original en BF16: la divergencia KL media frente a la referencia es de 0,001322 en WikiText-2 y la coincidencia top-1 es del 97,84%. Esto permite desplegar localmente un modelo con capacidades de razonamiento, código y visión sin depender de GPU dedicadas ni de servicios en la nube.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para desarrolladores que trabajan en macOS y necesitan un modelo conversacional con soporte visual, tool calling y contexto largo. La cuantización emplea esquema afín de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con codificador visual y decoder de lenguaje |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens en configuraciones de 24 GB o más; 8K en 16 GB |
| Tipos de cuantizacion | 8-bit afín (grupo de 64, normas/escalas/sesgos en BF16); existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-VL-8B-Instruct es un transformer denso de la familia Qwen3-VL que integra un codificador visual con un decoder de lenguaje de aproximadamente 8,19 mil millones de parámetros. La arquitectura completa, la composición del dataset de entrenamiento, el número de tokens vistos y el proceso de alineación (RLHF/DPO) corresponden al modelo original de Alibaba Qwen y no se detallan en la información proporcionada para esta cuantización.

La aportación de Xylolabs es la cuantización: pesos en 8 bits con esquema afín y grupo de 64, manteniendo normas, escalas y sesgos en BF16. La calibración se realizó con OBS (Optimal Brain Surgeon) basado en Hessiano para la variante 4-bit, y la evaluación de fidelidad se hizo mediante divergencia KL y coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. El resultado es una pérdida de fidelidad muy baja: KL de 0,001322 y top-1 del 97,84% en WikiText-2, y KL de 0,001185 y top-1 del 98,35% en el conjunto reservado.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32K tokens en configuraciones de memoria suficientes.
- Comprensión de imágenes y respuesta a preguntas visuales (image-to-text) gracias al codificador visual del modelo base.
- Razonamiento y matemáticas, heredados del modelo Qwen3-VL-8B-Instruct.
- Generación de código y soporte de tool calling / function calling, según las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso, propias de la familia Qwen3-VL-Instruct.
- Ejecución local en Apple Silicon mediante MLX, con integración en el ecosistema mlx_lm.
- Capacidades multilingües: no disponibles en la información proporcionada para esta ficha.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 24 GB o más de memoria unificada, sin enviar datos a la nube.
- Análisis de documentos e imágenes en el portátil: al ser multimodal, permite extraer información de capturas, diagramas o fotos y resumirla en texto, útil para investigadores que trabajan con material visual.
- Generación de código en entornos de desarrollo Apple Silicon: se integra en flujos de trabajo con mlx_lm para autocompletado, explicación de fragmentos y refactorización, con soporte de tool calling del modelo base.
- Prototipado de agentes autónomos: el contexto de 32K y las capacidades multi-paso permiten construir agentes que encadenan llamadas a herramientas en local antes de desplegar en producción.
- Privacidad y cumplimiento: al ejecutarse íntegramente en el dispositivo, es adecuado para sectores con requisitos de confidencialidad (sanidad, legal, finanzas) donde no se permite enviar datos a APIs externas.
- Evaluación y benchmarking de cuantizaciones: sirve como referencia de 8 bits para comparar fidelidad frente a la variante 4-bit del mismo autor en tareas de investigación sobre cuantización.
- Docencia y experimentación: permite a estudiantes ejecutar un modelo vision-language de 8B en un MacBook sin GPU dedicada, con una huella de 8,70 GB.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 8,70 GB | 4,72 GB |
| WikiText-2 KL | 0,001322 | 0,021952 |
| WikiText-2 top-1 | 97,84% | 93,24% |
| Held-out KL | 0,001185 | 0,018502 |
| Held-out top-1 | 98,35% | 94,36% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,70 GB de pesos; con overhead de contexto, se recomienda al menos 16 GB de memoria unificada para 8K de contexto y 24 GB para 32K.
- GPU recomendadas: chips Apple Silicon M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA o AMD, ya que usa el framework MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con 16 GB o más de memoria unificada (MacBook Air, Mac mini, MacBook Pro, Mac Studio).
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`), y el ecosistema MLX para Apple Silicon. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al estar en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8,19B | 32K (24 GB+) / 8K (16 GB) | Apache 2.0 | MLX safetensors 8-bit | Cuantización 8-bit para Apple Silicon |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8,19B | 32K (según memoria) | Apache 2.0 | MLX safetensors 4-bit | Misma base, menor tamaño (4,72 GB) y menor fidelidad (top-1 93,24%) |
| Qwen/Qwen3-VL-8B-Instruct | 8,19B | según modelo base | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar; mayor huella de memoria |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con el framework MLX; no es desplegable en GPU NVIDIA/AMD ni en servidores x86 convencionales sin conversión adicional.
- La cuantización introduce una pérdida de fidelidad medible (KL de 0,001322 y top-1 del 97,84% en WikiText-2), que puede acumularse en generaciones largas o tareas sensibles.
- Riesgo de alucinación inherente al modelo base Qwen3-VL-8B-Instruct; no se han publicado evaluaciones específicas de alucinación para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe contra el modelo original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- El contexto máximo práctico depende de la memoria unificada: en equipos de 16 GB se limita a 8K tokens.
- No se han publicado latencias ni throughput; el rendimiento dependerá del chip M-series concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo (https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit/blob/main/BENCHMARKS.md)
