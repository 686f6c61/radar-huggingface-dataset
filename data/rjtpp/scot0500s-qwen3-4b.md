# RJTPP/scot0500s-qwen3-4b

## Resumen

RJTPP/scot0500s-qwen3-4b es un adaptador LoRA (no un modelo completo) construido sobre la base unsloth/Qwen3-4B-unsloth-bnb-4bit, una version cuantizada en 4 bits del modelo Qwen3-4B de Alibaba. Lo publica el usuario RJTPP en Hugging Face y su proposito es ensenar al modelo un comportamiento concreto de razonamiento denominado SA-CoT (self-declared effort tier, es decir, el modelo declara primero un nivel de esfuerzo y despues razona dentro de ese nivel). El adaptador se entrena sobre el split `sft` del dataset RJTPP/adapt-v2-reclassify, con 10.000 filas.

Tecnicamente es un adaptador QLoRA de rango 16 entrenado durante una sola epoca, con una receta identica a la del resto de adaptadores de la familia `scot0500s`. El repositorio pesa aproximadamente 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo base. No hay informacion publicada sobre licencia, idiomas soportados, pipeline de inferencia ni resultados de evaluacion.

Su relevancia es acotada: se trata de un experimento de ajuste fino orientado a controlar el esfuerzo de razonamiento del modelo, sin descargas ni validacion publica en el momento de redactar esta ficha. Resulta util como referencia para quien quiera reproducir la receta o estudiar el formato SA-CoT, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3-4B); no disponible el detalle exacto de la arquitectura base |
| Parametros totales | No disponible (adaptador LoRA r16 sobre un modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B, sin confirmar) |
| Tipos de cuantizacion | Modelo base en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/Qwen3-4B-unsloth-bnb-4bit, una version del Qwen3-4B preparada por Unsloth con cuantizacion de 4 bits (bitsandbytes) para facilitar el entrenamiento y la inferencia en hardware modesto. El ajuste es un QLoRA de rango 16 (r16) durante una unica epoca, lo que implica un coste de entrenamiento bajo y un riesgo alto de sobreajuste al dataset de 10.000 filas.

El dataset de entrenamiento es RJTPP/adapt-v2-reclassify, split `sft`, con 10.000 filas. El objetivo declarado es SA-CoT: el modelo aprende a declarar primero un nivel de esfuerzo (tier) y despues razonar dentro de ese nivel. No se especifican la composicion del dataset, el numero de tokens, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio formato SA-CoT.

## Capacidades

- Generacion de texto y razonamiento en el estilo SA-CoT: declaracion explicita de un nivel de esfuerzo antes de razonar.
- Herencia de las capacidades del modelo base Qwen3-4B (generacion, codigo, matematicas), aunque no se han validado tras el ajuste.
- Soporte de tool calling y function calling: no confirmado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el formato SA-CoT sugiere razonamiento por etapas, pero sin evaluacion publica.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el unico rasgo documentado es el control de esfuerzo SA-CoT.

## Casos de uso

- Investigacion sobre control de esfuerzo de razonamiento: permite estudiar como un modelo ajustado con SA-CoT decide y declara su nivel de esfuerzo antes de responder, util para analizar trade-offs entre latencia y calidad.
- Reproduccion de recetas de ajuste fino: sirve como referencia para replicar un QLoRA r16 de una epoca sobre Qwen3-4B con un dataset SFT de 10.000 filas.
- Prototipado de pipelines de razonamiento por niveles: se puede integrar en un orquestador que lea el tier declarado y decida si aceptar la respuesta o solicitar un nivel superior.
- Experimentos academicos de destilacion de estilo: util para comparar el formato SA-CoT con cadenas de pensamiento convencionales en tareas de razonamiento acotado.
- Base para ajustes posteriores: al ser un adaptador ligero (0,1 GB), se puede combinar o continuar entrenando con otros datasets sin reentrenar el modelo base.
- Evaluacion comparativa de adaptadores de la familia `scot0500s`: permite contrastar variantes con la misma receta sobre distintos datasets o configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al partir de un modelo base de 4B en 4 bits, se estima un consumo en torno a 3-4 GB para los pesos, mas overhead de contexto y activaciones; no confirmado por el autor.
- GPU recomendadas: no disponibles; por tamano, cabria en GPUs consumer con 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti o RTX 4070.
- Cabe en GPU consumer: probablemente si, en tarjetas con al menos 8 GB de VRAM; no verificado.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el modelo base; el modelo base cuantizado en bnb-4bit requiere bitsandbytes. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b | Adaptador LoRA sobre Qwen3-4B | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3-4B (base) | 4B | No disponible en esta ficha | Benchmark publicado por Alibaba | No disponible en esta ficha | Hugging Face |
| Otros adaptadores de la familia `scot0500s` | Adaptadores LoRA sobre Qwen3-4B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencia de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos; al heredar el modelo base Qwen3-4B, podria arrastrar los sesgos de este, sin evaluacion especifica.
- Riesgo de alucinacion: no evaluado; el ajuste con solo 10.000 filas y una epoca puede degradar la fiabilidad del modelo base.
- Limitaciones de contexto o idioma: no documentadas; se desconoce si el ajuste afecta al multilingusimo del modelo base.
- Restricciones de licencia: la licencia no esta declarada, lo que impide asumir uso comercial sin consultar al autor.
- Caveat de produccion: es un adaptador, no un modelo completo; requiere cargar el modelo base unsloth/Qwen3-4B-unsloth-bnb-4bit y bitsandbytes, lo que anade dependencias y complejidad de despliegue.
- Sin validacion publica: cero descargas y cero likes en el momento de redactar la ficha; no hay evidencia externa de calidad.
- Sobreajuste potencial: una epoca sobre 10.000 filas con r16 puede no generalizar fuera de la distribucion del dataset `adapt-v2-reclassify`.
- El formato SA-CoT puede inducir respuestas mas largas de lo necesario si el tier declarado no se controla en el orquestador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RJTPP/scot0500s-qwen3-4b
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/RJTPP/adapt-v2-reclassify
