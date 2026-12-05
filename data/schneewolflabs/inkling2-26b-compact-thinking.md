# schneewolflabs/Inkling2-26B-compact-thinking

## Resumen

Inkling2-26B-compact-thinking es un adaptador LoRA desarrollado por Schneewolf Labs sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE de 26.4B parametros totales y 3.4B parametros activos. El adaptador modifica el comportamiento de razonamiento del modelo para que genere cadenas de pensamiento aproximadamente la mitad de largas sin sacrificar precision, entrenandose sobre las respuestas correctas mas cortas que el propio modelo base produjo.

El problema que resuelve es concreto: Inkling 2 Mini razona antes de cada respuesta, lo que incrementa el coste de inferencia en tokens de salida. Este adaptador conserva el habito de razonamiento pero elimina el relleno, reduciendo el consumo de tokens de finalizacion en un 40-70% segun la tarea, con un impacto minimo o nulo en exactitud en matematicas y un coste pequeno en codigo.

Es relevante ahora porque los adaptadores de eficiencia en razonamiento permiten desplegar modelos con capacidad de pensamiento en produccion a un coste por consulta significativamente menor, sin necesidad de reentrenar el modelo completo ni cambiar de arquitectura. El adaptador se distribuye en formato PEFT (safetensors) y tambien como GGUF para llama.cpp, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer (modelo base Inkling 2 Mini); el adaptador es LoRA |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | 3.4B (modelo base) |
| Longitud de contexto | no disponible (max length de entrenamiento: 8.192 tokens) |
| Tipos de cuantizacion | Adaptador en f16 y q8_0 (GGUF); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF (adaptador) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con mezcla de expertos (MoE) de 26.4B parametros totales y 3.4B activos. El adaptador es un LoRA de rango 32 y alpha 32 que actua sobre los modulos de atencion, los expertos MoE y la cabeza de salida. Esta cobertura amplia (especialmente los expertos, donde reside la mayor parte del peso del adaptador) es lo que permite modificar el estilo de razonamiento y no solo la capa de salida.

El entrenamiento consistio en un ajuste supervisado (SFT) sobre el dataset Inkling2-compact-thinking-SFT. Para construirlo, el modelo base respondio 1.500 problemas (900 de entrenamiento de GSM8K y 600 de MATH, niveles 2 a 5) con esfuerzo de razonamiento bajo y alto, dos muestras por problema. De cada problema se conservo la respuesta correcta mas corta, se descartaron muestras de mas de 4.000 tokens y se reservaron 73 para validacion, resultando 1.381 ejemplos de entrenamiento. El ajuste se realizo en Tinker con tasa de aprendizaje 2e-4 y decaimiento lineal, 1 epoca, tamano de lote 32 y longitud maxima de 8.192 tokens. Ningun problema de evaluacion esta en el conjunto de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento paso a paso con cadenas de pensamiento mas compactas que el modelo base.
- Razonamiento matematico (GSM8K, MATH) con precision equivalente o ligeramente superior al base y menor uso de tokens.
- Generacion de codigo con reduccion de aproximadamente el 70% en tokens de finalizacion.
- Uso de herramientas (tool calling): eleccion de herramienta, busqueda, ejecucion de codigo, calculadora y tareas multi-paso sobre ficheros, sin regresiones observadas frente al base.
- Razonamiento multi-paso y uso en agentes, evaluado con el arnes propio de Schneewolf Labs a esfuerzo "none".
- Control de esfuerzo de razonamiento heredado del modelo base (probado a esfuerzo 0.9 y none).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el adaptador reduce los tokens de razonamiento por respuesta, lo que abarata conversaciones multi-turno en las que el modelo necesita deliberar antes de contestar, manteniendo la precision del base.
- Generacion de codigo en produccion: con un 70% menos de tokens de finalizacion en tareas de codigo, encaja en pipelines de CI/CD y asistentes de programacion donde el coste por token de salida es el factor dominante.
- Agentes autonomos con tool calling: al no mostrar regresiones en eleccion de herramienta, busqueda ni ejecucion de codigo, es adecuado para orquestadores que encadenan varias llamadas y donde cada paso de razonamiento innecesario multiplica el coste.
- Tutorizacion y resolucion de problemas matematicos: mantiene precision del 97% en el conjunto de evaluacion con la mitad de tokens, util para plataformas educativas con alto volumen de consultas.
- Procesamiento por lotes de razonamiento: la reduccion de tokens de salida disminuye el tiempo total y el coste de lotes grandes de preguntas que requieren deliberacion.
- Despliegue en local con llama.cpp: la version GGUF del adaptador permite aplicar la mejora sobre un Inkling 2 Mini cuantizado en entornos sin GPU de datacenter.
- Evaluacion e investigacion de eficiencia de razonamiento: sirve como referencia reproducible para estudiar la relacion entre longitud de cadena de pensamiento y exactitud.

## Benchmarks y rendimiento

Matematicas, 500 problemas reservados (300 de test de GSM8K, 200 de test de MATH), esfuerzo 0.9, temperatura 1.0:

| Metrica | Base | Compact thinking |
|---|---|---|
| Exactitud | 96.4% | 97.0% |
| Tokens de finalizacion (mediana) | 337 | 201 |
| Tokens de finalizacion (media) | 711 | 352 |

Codigo, 24 tareas con tests ocultos, 6 muestras por tarea, esfuerzo 0.9:

| Metrica | Base | Compact thinking |
|---|---|---|
| Pasan completamente | 94.4% | 92.4% |
| Tokens de finalizacion (mediana) | 14.0k | 4.4k |

Uso como agente (arnes de tool calling propio, esfuerzo none): sin regresiones en eleccion de herramienta, busqueda, ejecucion de codigo, calculadora ni tareas multi-paso sobre ficheros; puntuaciones dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 26.4B parametros totales y 3.4B activos, por lo que en cuantizacion de 4 bits se situaria en torno a 14-16 GB de pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar viabilidad en GPU de 24 GB (RTX 4090) con cuantizacion agresiva y en A100/H100 para precision completa o lotes grandes.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y similares con cuantizacion, aunque no confirmado en la informacion.
- Opciones de despliegue: llama.cpp (soportado mediante el adaptador GGUF con `--lora` sobre un Inkling 2 Mini GGUF); vLLM no carga el adaptador todavia (su soporte de Inkling solo acepta LoRA en atencion); Ollama y TGI no confirmados.
- Latencia y throughput: no disponibles; la reduccion de tokens de salida (40-70%) implica menor tiempo de generacion proporcional en las tareas evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-26B-compact-thinking | 26.4B totales / 3.4B activos | no disponible | LoRA de eficiencia de razonamiento sobre Inkling 2 Mini | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| Inkling 2 Mini (base) | 26.4B totales / 3.4B activos | no disponible | Modelo base con razonamiento completo | no disponible | Hugging Face |
| Inkling 2 Mini con esfuerzo bajo | 26.4B totales / 3.4B activos | no disponible | Ajuste de esfuerzo nativo del base | no disponible | Hugging Face |

El adaptador se compara en la propia model card con el ajuste de esfuerzo bajo nativo de Inkling: queda cerca en matematicas y mantiene la precision del esfuerzo por defecto en tareas de codigo faciles y medias. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No carga en vLLM: su soporte de Inkling solo acepta LoRA en modulos de atencion, y este adaptador tiene la mayor parte de sus pesos en los expertos, por lo que una version solo de atencion no se comportaria igual.
- Entrenado solo con matematicas: la reduccion de razonamiento se traslada a codigo y uso general, pero esas areas se evaluaron con menos profundidad.
- Evaluado unicamente a esfuerzo 0.9 y none; otros niveles deberian comportarse de forma similar pero no se midieron.
- Coste de precision en codigo: aproximadamente 3 de 144 muestras fallan respecto al base (92.4% frente a 94.4%).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion; al acortar las cadenas de razonamiento podria aumentar en dominios no evaluados.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Inkling 2 Mini antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Inkling2-26B-compact-thinking
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/schneewolflabs/Inkling2-compact-thinking-SFT
- Adaptador en GGUF: https://huggingface.co/schneewolflabs/Inkling2-26B-compact-thinking-GGUF
- Articulo tecnico: https://blog.swl.ai/inkling-compact-thinking/
- Plataforma de entrenamiento Tinker: https://thinkingmachines.ai/tinker/
