# ridloabelian/nusaedu-qwen3-8b-gguf

## Resumen

NusaEdu-8B v1.0 (GGUF) es una cuantización en formato GGUF del modelo NusaEdu-8B v1.0, desarrollado por Ridlo Abelian. Se construye a partir del modelo base Qwen/Qwen3-8B de Alibaba, al que se le aplica el adaptador LoRA `ridloabelian/nusaedu-qwen3-8b-lora` y se convierte a GGUF mediante `llama.cpp` (release b13097). El objetivo declarado es un modelo orientado al dominio educativo en indonesio, con un enfoque explícito en razonamiento en lengua indonesia y capacidad de abstención ante preguntas no verificables.

El modelo se distribuye en dos artefactos: una versión fusionada y cuantizada en Q4_K_M (4,68 GB) lista para inferencia directa, y un adaptador LoRA en F16 (166,5 MB) para aplicar sobre el modelo base. Forma parte del ecosistema NusaStack v2.4 y NusaBench 1.0, descrito en el informe técnico arXiv:2612.31735. Su relevancia radica en ser una propuesta abierta (licencia Apache 2.0) para modelos soberanos en indonesio con despliegue sencillo vía Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B base, adaptado con LoRA y cuantizado a GGUF) |
| Parametros totales | No disponible (modelo base Qwen3-8B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (declarado en tags); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (standalone merged Q4_K_M y LoRA adapter F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros. Sobre esa base se aplica un adaptador LoRA (`ridloabelian/nusaedu-qwen3-8b-lora`) entrenado por el autor, y el resultado se fusiona y cuantiza a GGUF con `llama.cpp` release b13097. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los tags mencionan el dataset `ridloabelian/nusaedu-bench` y el artículo arXiv:2612.31735 como referencia del marco de evaluación.

La innovación destacable no es arquitectónica, sino de evaluación y alineación: el autor reporta mejoras sustanciales en razonamiento en indonesio (pureza de razonamiento del 0,00 % al 99,44 %), precisión en respuestas verificables (del 42,78 % al 69,72 %) y precisión de abstención (del 58,33 % al 76,67 %) sobre un conjunto no visto de 360 ejemplos. El modelo base Qwen3 incorpora además etiquetas think para modo de razonamiento, aunque la model card de esta cuantización no detalla su comportamiento específico.

## Capacidades

- Generación de texto en indonesio, con foco declarado en el dominio educativo.
- Razonamiento en lengua indonesia, con una pureza reportada del 99,44 % en el conjunto de evaluación no visto.
- Capacidad de abstención ante preguntas sin respuesta verificable (precisión del 76,67 % en n = 60).
- Respuestas a preguntas verificables con exactitud del 69,72 % en n = 360.
- Compatibilidad con Ollama y llama.cpp para despliegue local.
- Soporte de etiquetas think (heredado de Qwen3) para modo de razonamiento; comportamiento no detallado en la cuantización.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Tutoría educativa en indonesio: el modelo puede responder preguntas de asignaturas escolares y explicar conceptos en indonesio, aprovechando su pureza de razonamiento del 99,44 % en ese idioma y su capacidad de abstención ante preguntas fuera de alcance.
- Evaluación automática de ejercicios: dado su rendimiento en respuestas verificables (69,72 %), puede usarse como generador de respuestas de referencia en bancos de preguntas con respuesta exacta.
- Despliegue local en aulas o entornos con poca conectividad: el archivo Q4_K_M de 4,68 GB permite ejecución en equipos de consumo vía Ollama con un solo comando.
- Sistemas de abstención controlada: su precisión de abstención del 76,67 % lo hace adecuado para asistentes que deben declinar responder cuando no tienen certeza, reduciendo alucinaciones en contextos educativos.
- Base para fine-tuning adicional: el adaptador LoRA F16 (166,5 MB) permite aplicar el ajuste sobre Qwen3-8B y continuar el entrenamiento con datos propios sin partir de cero.
- Prototipado de asistentes en indonesio: integración en pipelines de llama.cpp para experimentación con modelos soberanos en lengua indonesia dentro del ecosistema NusaStack.
- Investigación en evaluación de modelos: el modelo y su benchmark asociado (NusaBench 1.0) sirven como referencia reproducible para estudiar razonamiento y abstención en indonesio.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto no visto (n = 360; abstención n = 60):

| Metrica | Antes | Despues |
|---|---|---|
| Exact Verifiable Answer Acc | 42,78 % | 69,72 % |
| Bahasa Indonesia Reasoning Purity | 0,00 % | 99,44 % |
| Abstention Accuracy (n = 60) | 58,33 % | 76,67 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para el archivo Q4_K_M de 4,68 GB, más overhead de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo está pensado para equipos modestos.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM (RTX 3060 6 GB, RTX 4060 8 GB) usando Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusaedu-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097 o superior). vLLM y TGI no están confirmados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NusaEdu-8B v1.0 (GGUF) | 8B (base Qwen3-8B) | No disponible | Apache 2.0 | GGUF (Q4_K_M, LoRA F16) | Enfoque educativo en indonesio |
| Qwen/Qwen3-8B | 8B | No disponible | Apache 2.0 | Safetensors | Modelo base generalista |
| ridloabelian/nusaedu-qwen3-8b-lora | 8B (LoRA) | No disponible | Apache 2.0 | LoRA adapter | Adaptador sin cuantizar |

No se dispone de datos comparativos de rendimiento frente a otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los sesgos de Qwen3-8B y del dataset de ajuste, no documentados.
- Riesgo de alucinación: presente; la precisión de abstención del 76,67 % implica que en aproximadamente una de cada cuatro preguntas no verificables el modelo podría no abstenerse correctamente.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el foco declarado es el indonesio, y el rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y del adaptador LoRA.
- Caveats para producción: el recuento de parámetros del repo no está verificado; la cuantización Q4_K_M introduce pérdida de precisión frente al modelo en F16; el modelo depende de `llama.cpp` release b13097 para la conversión, por lo que versiones anteriores podrían tener incompatibilidades.
- El modelo está orientado al dominio educativo en indonesio; su uso fuera de ese ámbito no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
