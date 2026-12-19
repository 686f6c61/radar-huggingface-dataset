# vovcik007/bank-decider

## Resumen

Bank Decider es un adaptador LoRA, acompanado de una cabeza de seleccion (pointer head) y una temperatura de calibracion guardada, entrenado sobre modelos de la familia Qwen3.5 (variantes de 0.8B y 2B) para realizar tareas de decision en ucraniano con cero tokens generados. El modelo no produce texto libre: dado un contexto y un conjunto de opciones, emite una eleccion (`choice`), una puntuacion (`score`) o una abstención (`noul`), lo que reduce la latencia y evita la deriva tipica de la generacion autoregresiva en tareas de clasificacion.

Lo desarrolla el usuario vovcik007 y se publica como repositorio PEFT en Hugging Face, con dos checkpoints diferenciados por modelo base y configuracion de LoRA. Su interes radica en el enfoque: en lugar de pedir al LLM que "escriba" la respuesta, se entrena una cabeza de puntero sobre las representaciones del modelo y se calibra la temperatura para obtener probabilidades fiables (ECE de 0.1197 en el mejor checkpoint). El tamano del repositorio es de 0.1 GB, lo que refleja que solo se distribuyen los pesos del adaptador, la cabeza y los tokenizadores, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5) con adaptador LoRA y pointer head lineal (proyecciones `query` y `option`) |
| Parametros totales | No disponible (solo se publican pesos del adaptador LoRA y la cabeza; el modelo base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`adapter_model.safetensors`), PyTorch (`head.pt`), tokenizadores y JSON de configuracion |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5 en dos variantes: `Qwen/Qwen3.5-2B` con LoRA de rango 2 y alpha 4, y `Qwen/Qwen3.5-0.8B` con LoRA de rango 32 y alpha 16. Sobre las representaciones del modelo base se anade una cabeza de puntero compuesta por dos proyecciones lineales (`query` y `option`) que puntuan las opciones candidatas, de modo que la decision se obtiene sin generar tokens. El entrenamiento emplea QLoRA, segun las etiquetas del repositorio.

El dataset asociado (`vovcik007/bank-decider-dataset`) es, segun la model card, parcialmente sintetico, parcialmente traducido y parcialmente escrito por humanos. Se guarda una temperatura de calibracion `T` por checkpoint (2.8184 para la variante de 2B y 2.3714 para la de 0.8B) que se aplica a las logits de la cabeza para mejorar la calibracion probabilistica. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decision entre opciones candidatas en ucraniano mediante la salida `choice`.
- Puntuacion de opciones mediante la salida `score`.
- Abstención explicita mediante la salida `noul` cuando ninguna opcion es adecuada.
- Inferencia con cero tokens generados, lo que elimina el coste de decodificacion autoregresiva.
- Calibracion de probabilidades mediante temperatura guardada por checkpoint.
- No soporta generacion de texto libre, tool calling, agentes ni capacidades multimodales segun la informacion disponible.
- Capacidad multilingue limitada al ucraniano.

## Casos de uso

- Clasificacion de solicitudes bancarias: el modelo recibe el texto de una peticion y un conjunto de categorias o productos, y devuelve la opcion mas probable sin generar texto, lo que permite integrarlo en un pipeline de enrutamiento de baja latencia.
- Enrutamiento de tickets de soporte: dado un mensaje de usuario y una lista de departamentos, la cabeza de puntero selecciona el destino adecuado y puede abstenerse con `noul` cuando el caso no encaja en ninguna categoria.
- Puntuacion de respuestas candidatas: en un sistema de recuperacion, el modelo puntua cada documento recuperado frente a la consulta y ordena los resultados sin necesidad de un LLM generador.
- Filtrado de contenido y moderacion: se presentan al modelo varias etiquetas de politica y se obtiene la etiqueta dominante o la abstención, con probabilidades calibradas para fijar umbrales.
- Evaluacion de opciones en formularios: en un asistente de cumplimiento normativo, el modelo elige entre acciones permitidas o marca `noul` cuando la situacion requiere revision humana.
- Despliegue en entornos con recursos limitados: al distribuir solo el adaptador y la cabeza (0.1 GB), puede cargarse sobre el modelo base en una GPU de consumo y servir peticiones de decision con latencia muy baja.
- Sistema de recomendacion de producto bancario: el modelo puntua una lista de productos candidatos para un cliente descrito en texto y devuelve la mejor opcion o se abstiene.

## Benchmarks y rendimiento

| Checkpoint | Modelo base | LoRA | Temperatura T | Test Accuracy | Test NLL (cal) | Test ECE (cal) | Challenge Accuracy |
|---|---|---|---:|---:|---:|---:|---:|
| `qwen3.5-2b-r2-a4/` | Qwen/Qwen3.5-2B | r=2, alpha=4 | 2.8184 | 0.8060 | 0.8909 | 0.1197 | 0.6250 |
| `qwen3.5-0.8b-r32-a16/` | Qwen/Qwen3.5-0.8B | r=32, alpha=16 | 2.3714 | 0.7894 | 1.0948 | 0.1397 | 0.4583 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0.1 GB, pero la inferencia requiere cargar el modelo base Qwen3.5 de 0.8B o 2B, lo que anade varios GB segun precision.
- GPU recomendadas: no disponibles en la documentacion; por tamano del modelo base, cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090 en precision reducida.
- Cabe en GPU de consumo: previsiblemente si, dado que el modelo base maximo es de 2B parametros; no se confirma en la informacion proporcionada.
- Opciones de despliegue: el repositorio incluye un script `predict.py` para modo consola y una API HTTP `POST /v1/systemone`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (decision con pointer head y cero tokens generados en ucraniano).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- El modelo solo cubre ucraniano; no se documenta soporte para otros idiomas.
- Entrenado sobre un dataset parcialmente sintetico y traducido, lo que puede introducir sesgos y artefactos de traduccion.
- Riesgo de alucinacion reducido al no generar texto, pero la cabeza de puntero puede asignar alta probabilidad a opciones incorrectas cuando la distribucion de entrada se aleja de la del entrenamiento.
- La precision en el conjunto "challenge" es notablemente inferior a la del conjunto de test (0.6250 frente a 0.8060 en la variante de 2B), lo que sugiere fragilidad ante entradas fuera de distribucion.
- No se documentan el contexto maximo ni el comportamiento con entradas largas.
- El repositorio no incluye el modelo base; es necesario descargarlo por separado y verificar la revision exacta indicada en `model.json`.
- La temperatura de calibracion es especifica de cada checkpoint y debe respetarse para obtener las metricas reportadas.
- El autor no publica informacion sobre sesgos demograficos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vovcik007/bank-decider
- Dataset: https://huggingface.co/datasets/vovcik007/bank-decider-dataset
- Repositorio GitHub: https://github.com/vovcik007/Bank_Decider
