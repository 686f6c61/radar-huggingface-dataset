# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, desarrollado por Convergent Intelligence LLC: Research Division bajo el identificador de Hugging Face `reaperdoesntknow`. Se trata de un modelo conversacional de tipo transformer denso con 2.031.739.904 parametros reales (aproximadamente 2,03 mil millones), derivado de un proceso de destilacion de conocimiento a partir de Qwen3-30B-A3B, segun indica el autor en su model card.

El modelo se presenta como parte de la serie DistilQwen, una familia de modelos destilados orientados a despliegue en entornos de borde (edge) y CPU, con enfasis en eficiencia frente a escala. La variante "uncensored" sugiere que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo base, lo que implica que el modelo puede generar contenido sin los filtros habituales de rechazo. El paquete GGUF facilita su ejecucion con herramientas como llama.cpp u Ollama en hardware de consumo.

La relevancia actual del modelo radica en su tamano reducido (2B parametros), su licencia Apache 2.0 permisiva y su formato GGUF listo para inferencia local. Sin embargo, la informacion publicada por el autor es escasa en cuanto a datos de entrenamiento, benchmarks y composicion del dataset, y la model card incluye referencias a fundamentos matematicos propios (calculo de discrepancia, destilacion topologica de conocimiento) sin detallar hiperparametros concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3, segun el autor); detalles no disponibles |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles; el repo ocupa 9,0 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo GGUF); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 2,03 mil millones de parametros, derivado de la arquitectura Qwen3 (familia Qwen de Alibaba). Segun la model card, el entrenamiento se basa en destilacion de conocimiento desde Qwen3-30B-A3B (un modelo MoE de 30B parametros totales con 3B activos) hacia un modelo de 1,7B, mediante una metodologia que el autor denomina "destilacion topologica de conocimiento" y "calculo de discrepancia" (operador Df(x) y descomposicion BV). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La variante GGUF preserva los pesos entrenados mediante cuantizacion; el autor afirma que las "fronteras estructurales" detectadas durante el entrenamiento estan integradas en los pesos y no dependen de la precision. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La etiqueta "uncensored" indica que el modelo no ha sido sometido a un alineamiento de seguridad estandar, pero no se documenta el proceso de eliminacion de rechazos.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline "conversational" en los tags).
- Razonamiento basico y respuesta a instrucciones, heredado de la destilacion de Qwen3.
- Generacion de codigo y matematicas a nivel basico (no confirmado con benchmarks).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo "thinking": no disponible; la model card no menciona etiquetas think.
- Vision o audio: no disponible.
- Comportamiento "uncensored": ausencia de filtros de rechazo, segun el nombre del modelo.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: con 2B parametros y formato GGUF, el modelo puede ejecutarse en CPU o GPU de consumo para gestionar conversaciones multi-turno sin conexion, adecuado para prototipos y demos.
- Generacion de texto creativo sin restricciones: la variante "uncensored" permite explorar narrativa, guiones o contenido que los modelos alineados rechazarian; util en investigacion creativa con supervision humana.
- Experimentacion academica en destilacion: sirve como caso de estudio para comparar la calidad de un modelo destilado de 2B frente a su profesor MoE de 30B en tareas controladas.
- Despliegue en entornos con recursos limitados: su tamano permite integrarlo en aplicaciones de escritorio o moviles mediante llama.cpp u Ollama, con requisitos de memoria reducidos.
- Fine-tuning ligero y adaptacion de dominio: al ser Apache 2.0 y tener 2B parametros, es viable ajustarlo con LoRA en una sola GPU de consumo para tareas especificas.
- Generacion de codigo asistida en local: puede integrarse en editores o scripts para autocompletado basico, aunque sin garantias de calidad frente a modelos mayores.
- Investigacion sobre seguridad y alineamiento: util para estudiar el comportamiento de modelos sin censura y desarrollar tecnicas de mitigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion Q4_K_M; alrededor de 4-5 GB en FP16 (2B parametros x 2 bytes + overhead).
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 para inferencia rapida; A100/H100 no necesarias pero compatibles.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI con soporte GGUF limitado o mediante conversion a safetensors.
- Latencia y throughput estimados: no disponibles; en CPU se espera un rendimiento moderado (decenas de tokens por segundo en hardware moderno), pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | 2,03 B | No disponible | Apache 2.0 | GGUF | Destilado de Qwen3-30B-A3B, sin censura |
| Qwen3-1.7B (base) | 1,7 B | 32K (tipico en Qwen3) | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba, alineado |
| Qwen3-0.6B | 0,6 B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Version mas pequena de la familia |
| Llama 3.2 1B | 1,2 B | 128K | Llama 3.2 Community | safetensors, GGUF | Alternativa de Meta para edge |

La comparativa se basa en caracteristicas generales de la familia Qwen3; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3 y no estar alineado, puede reproducir sesgos del corpus de entrenamiento sin mitigacion.
- Riesgo de alucinacion: elevado en un modelo de 2B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada; los idiomas soportados no se especifican, aunque Qwen3 suele estar orientado a chino e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al usuario la responsabilidad legal y etica del contenido generado.
- Caveat para produccion: la model card carece de datos de entrenamiento, benchmarks y evaluacion de seguridad; no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- La denominacion "uncensored" implica que el modelo puede generar contenido danino, ofensivo o ilegal; requiere moderacion externa en cualquier despliegue publico.
- El autor referencia fundamentos matematicos propios sin validacion externa; la calidad de la destilacion no esta verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia (DOI): https://doi.org/10.57967/hf/8165
- Modelo relacionado Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo relacionado Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
