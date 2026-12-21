# willtheorangeguy/wan-after-hours-qwen2.5-7b-fifty

## Resumen

WAN After Hours · fifty es un adaptador QLoRA experimental publicado por willtheorangeguy sobre el modelo base unsloth/Qwen2.5-7B-Instruct-bnb-4bit. Su propósito es generar diálogos ficticios de dos presentadores de tecnología, entrenados a partir de 147 intercambios etiquetados automáticamente extraídos de 50 episodios de audio. No es un modelo independiente, sino un adaptador PEFT que debe cargarse junto al modelo base Qwen2.5-7B-Instruct.

El adaptador se distribuye en dos formatos: pesos PEFT en safetensors y un archivo adapter.gguf para su uso con llama.cpp mediante la opción --lora. El repositorio ocupa 0,2 GB, coherente con un adaptador LoRA y no con un modelo completo. La model card advierte explícitamente de que el contenido generado es ficticio, puede ser inexacto y podría reproducir fragmentos de diálogos grabados.

Su relevancia es limitada y de nicho: se trata de un experimento de ajuste fino sobre Qwen2.5-7B-Instruct para una tarea muy concreta (diálogo de panel tecnológico en inglés), con cero descargas y cero likes en el momento de la consulta. No dispone de licencia declarada ni de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors y GGUF; el base en bnb-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT) y GGUF (adapter.gguf) |

## Arquitectura y entrenamiento

El adaptador se construye mediante QLoRA sobre unsloth/Qwen2.5-7B-Instruct-bnb-4bit, un modelo base Qwen2.5-7B-Instruct cuantizado a 4 bits. El entrenamiento se realizó durante una época sobre 147 intercambios etiquetados automáticamente, extraídos de ventanas de audio de 50 episodios. La model card indica que tanto las ventanas de audio como las etiquetas son imperfectas y que los datos de entrenamiento no se incluyen en el repositorio.

No se documentan hiperparámetros de LoRA (rango, alpha, módulos objetivo), composición del dataset, técnicas de alineación como RLHF o DPO, ni innovaciones técnicas adicionales. El prompt sugerido por el autor tiene la forma de un tema, un panel de dos presentadores y una instrucción de número exacto de turnos, lo que indica que el adaptador está orientado a generar diálogos estructurados de panel.

## Capacidades

- Generación de texto en inglés orientada a diálogos ficticios de dos presentadores de tecnología.
- Generación de conversaciones multi-turno con estructura de panel (tema, participantes, número de turnos).
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (razonamiento, código, matemáticas, tool calling), aunque no se documenta su preservación tras el ajuste.
- Soporte de etiquetas think del modelo base, no verificado en el adaptador.
- Capacidades multilingües limitadas al inglés según la metadata.
- No se documentan capacidades de visión, audio ni agentes específicas del adaptador.

## Casos de uso

- Generación de guiones ficticios de podcast tecnológico: el adaptador produce diálogos de panel con un tema y dos presentadores, útil para prototipos de contenido o pruebas de formato conversacional.
- Simulación de debates técnicos para evaluación interna: permite generar conversaciones controladas sobre temas como hardware o software para probar pipelines de diálogo.
- Investigación sobre ajuste fino con datos ruidosos: el caso documenta un flujo completo de etiquetado automático desde audio y QLoRA sobre un modelo cuantizado a 4 bits.
- Pruebas de carga de adaptadores LoRA en llama.cpp: el archivo adapter.gguf sirve para validar el flujo de --lora con el modelo base en GGUF.
- Generación de datos sintéticos de diálogo para experimentos de destilación o aumentación de datasets.
- Demostraciones educativas de PEFT y QLoRA: el repositorio ilustra la estructura mínima de un adaptador con dos formatos de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB; los requisitos reales dependen del modelo base Qwen2.5-7B-Instruct.
- Con el base en bnb-4bit, la inferencia requiere aproximadamente 6-8 GB de VRAM, estimación orientativa no confirmada en la información disponible.
- Con el base en GGUF cuantizado (Q4), cabe en GPUs de consumo como RTX 3060 de 12 GB o RTX 4090.
- Despliegue mediante llama.cpp con --lora y el GGUF del adaptador; también mediante PEFT con el tokenizador del modelo base.
- No se documentan latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WAN After Hours · fifty (adaptador) | LoRA sobre 7B | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | 128K (según documentación de Qwen) | Apache 2.0 (según documentación de Qwen) | Ampliamente disponible |
| Adaptadores LoRA comunitarios sobre Qwen2.5-7B | Variable | Heredado del base | Variable | Hugging Face |

No se dispone de información sobre alternativas directamente comparables para la tarea específica de diálogo de panel tecnológico.

## Limitaciones y advertencias

- El contenido generado es ficticio y puede ser inexacto; no debe atribuirse a los presentadores reales.
- Riesgo de reproducción de fragmentos memorizados de los diálogos de entrenamiento; el autor recomienda revisar el texto generado antes de compartirlo.
- Los datos de entrenamiento proceden de etiquetado automático sobre ventanas de audio imperfectas, lo que introduce ruido.
- Solo inglés.
- Licencia no declarada: no está claro el uso comercial permitido, ni la compatibilidad con la licencia del modelo base.
- Es un adaptador, no un modelo autónomo; requiere el modelo base y el tokenizador correspondientes.
- Entrenado con 147 intercambios y una época: riesgo elevado de sobreajuste y de generalización limitada.
- Cero descargas y cero likes: sin validación comunitaria ni señales de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/wan-after-hours-qwen2.5-7b-fifty
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
