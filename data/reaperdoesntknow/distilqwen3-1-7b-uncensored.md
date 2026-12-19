# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un modelo de generacion de texto de 1.700 millones de parametros derivado de la familia Qwen3, publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) en Hugging Face. Se trata de un ajuste fino por SFT de un modelo intermedio denominado Qwen3-1.7B-Distilled-30B-A3B, que a su vez forma parte de una cadena de destilacion de conocimiento desde un modelo mayor de tipo mixture-of-experts con 30.000 millones de parametros totales y 3.000 millones activos. El objetivo declarado es obtener un modelo compacto apto para entornos edge, con la etiqueta "uncensored" que sugiere un ajuste orientado a reducir los rechazos del modelo base.

La relevancia del modelo radica en su tamano reducido (2.031.739.904 parametros segun los metadatos del Hub, repositorio de 4,1 GB en safetensors) y en su orientacion a despliegue en hardware limitado mediante destilacion. Sin embargo, la model card publicada es la plantilla automatica de Hugging Face sin cumplimentar: practicamente todos los campos tecnicos (arquitectura, datos de entrenamiento, licencia, idiomas, benchmarks) figuran como "More Information Needed". Esto limita severamente la evaluacion rigurosa del modelo y obliga a marcar como no disponible la mayor parte de las especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta qwen3; se asume transformer decoder-only de la familia Qwen3, sin confirmar en la model card) |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE; el modelo base destilado si procede de un MoE 30B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican versiones GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la model card, que es la plantilla autogenerada de Hugging Face. Las etiquetas del Hub indican que el modelo pertenece a la familia Qwen3 y que se ha entrenado con TRL mediante SFT (supervised fine-tuning), partiendo del checkpoint reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B. Ese checkpoint intermedio, segun las etiquetas, resulta de un proceso de destilacion de conocimiento (knowledge-distillation) desde un modelo de 30.000 millones de parametros totales con 3.000 millones activos (denominacion 30B-A3B, tipica de arquitecturas mixture-of-experts).

El autor menciona en la model card un marco matematico propio denominado Discrepancy Calculus (DISC), descrito como un enfoque de teoria de la medida en el que la distribucion de salida del profesor se descompone en componentes suaves (absolutamente continuas), de salto y de Cantor mediante una identidad fundamental de malla, con un operador de discrepancia que cuantifica la desviacion estructural local. No se aportan hiperparametros de entrenamiento, numero de tokens, composicion del dataset ni detalles sobre el uso de RLHF o DPO. Tampoco se especifica si el ajuste "uncensored" se realizo mediante eliminacion de datos de rechazo, DPO con pares sin censura u otra tecnica.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Ajuste fino por SFT orientado a reducir rechazos ("uncensored"), aunque no se documenta el metodo ni el alcance.
- Destilacion de conocimiento desde un modelo mayor de tipo MoE, orientada a retener parte de las capacidades del profesor en un modelo de 1,7B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido en local: al tratarse de un modelo de 1,7B en safetensors (4,1 GB en fp32/bf16), puede cargarse con transformers en una GPU de consumo para experimentar con generacion de texto sin infraestructura dedicada.
- Investigacion sobre destilacion de conocimiento: el modelo sirve como caso de estudio de una cadena de destilacion desde un MoE 30B-A3B a un denso de 1,7B, util para comparar fidelidad respecto al profesor en tareas de generacion.
- Evaluacion de ajustes "uncensored": investigadores interesados en medir el efecto de eliminar rechazos sobre seguridad, sesgo y calidad pueden usar este checkpoint como objeto de analisis comparativo frente al Qwen3 base.
- Despliegue en entornos edge con requisitos de privacidad: su tamano permite inferencia en dispositivos con 4-8 GB de VRAM o en CPU, adecuado para prototipos donde los datos no deben salir del entorno local.
- Generacion de texto en pipelines de bajo coste: integrable via text-generation-inference (etiqueta endpoints_compatible) para tareas de completado o resumen en aplicaciones internas no criticas.
- Base para fine-tuning posterior: al estar en formato transformers con etiquetas trl y sft, puede servir como punto de partida para ajustes especificos de dominio, siempre que se resuelva la ambiguedad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en fp16/bf16 (2.031.739.904 parametros x 2 bytes, mas overhead de activaciones y KV cache); en cuantizacion de 8 bits rondaria 2,5-3 GB y en 4 bits 1,5-2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para servidores, A100 o H100 son sobredimensionadas pero funcionales.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16, y en 4 GB o mas si se cuantiza manualmente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible); llama.cpp, Ollama o vLLM no estan confirmados por el autor, aunque vLLM y llama.cpp podrian soportarlo al ser un transformer Qwen3 estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored | 2,03B | No disponible | No disponible | Hugging Face (1.979 descargas, 0 likes) | SFT sobre checkpoint destilado de MoE 30B-A3B |
| Qwen3-1.7B (oficial) | ~1,7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Alibaba Qwen) | Modelo base de la familia; documentacion completa |
| Qwen3-4B (oficial) | ~4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Alibaba Qwen) | Alternativa de mayor capacidad dentro de la misma familia |

La comparativa se limita a la familia Qwen3 porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones verificadas de este checkpoint frente a terceros. El modelo presenta documentacion muy inferior a la de los Qwen3 oficiales, lo que dificulta una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card sin cumplimentar: todos los campos tecnicos relevantes (arquitectura, datos, licencia, idiomas, evaluacion) figuran como "More Information Needed", lo que impide verificar afirmaciones sobre capacidades.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor o asumirse la licencia del modelo base Qwen3 (no confirmada en esta ficha).
- Ajuste "uncensored": la reduccion de rechazos puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto; no se documenta ninguna evaluacion de seguridad.
- Riesgo de alucinacion: al ser un modelo de 1,7B destilado, es esperable una tasa de alucinacion superior a la de modelos mayores, aunque no hay mediciones publicadas.
- Idiomas y contexto desconocidos: no se puede garantizar el soporte multilingue ni la ventana de contexto real.
- Marco teorico DISC no verificado: la descripcion matematica del autor no viene acompanada de paper, codigo ni resultados reproducibles en la informacion disponible.
- Cero likes y 1.979 descargas: senal de adopcion muy limitada, sin comunidad que haya validado el checkpoint.
- Procedencia de la destilacion: el checkpoint intermedio Qwen3-1.7B-Distilled-30B-A3B no esta documentado en la informacion proporcionada, por lo que se desconoce la calidad del profesor y del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base intermedio: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor (serie DistilQwen3): https://huggingface.co/reaperdoesntknow
- Paper citado en las etiquetas (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
