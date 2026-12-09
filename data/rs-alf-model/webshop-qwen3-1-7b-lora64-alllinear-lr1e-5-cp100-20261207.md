# RS-ALF-Model/webshop-qwen3-1.7b-lora64-alllinear-lr1e-5-cp100-20261207

## Resumen

El modelo `webshop-qwen3-1.7b-lora64-alllinear-lr1e-5-cp100-20261207` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) por el usuario RS-ALF-Model. El entrenamiento se ha realizado sobre el entorno WebShop, un benchmark de agentes que simula la compra de productos en una tienda online mediante instrucciones en lenguaje natural, y el objetivo del adaptador es especializar al modelo base en la resolución de tareas de navegación y selección de productos dentro de ese entorno.

El adaptador emplea LoRA con rango y alpha de 64/64 aplicado a todas las proyecciones lineales del transformer, con una tasa de aprendizaje constante de 1e-5 durante todo el entrenamiento. El checkpoint publicado corresponde al paso 100, y el archivo contiene los adaptadores en FP32 sin fusionar con el modelo base. El repositorio ocupa 0,8 GB e incluye únicamente los pesos del adaptador, referenciando el modelo base de forma pública en lugar de subirlo.

Se trata de un artefacto de investigación de nicho, sin descargas ni interacciones en el momento de la consulta, orientado a la evaluación de agentes en entornos de compra simulada. Su relevancia es acotada: sirve como referencia para experimentos de ajuste fino con LoRA sobre Qwen3 en tareas de agente, pero no está pensado como modelo de propósito general ni cuenta con documentación extensa más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptadores LoRA |
| Parametros totales | 1,7 mil millones (modelo base) + adaptadores LoRA (rango 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (prompt/response de 4096/512 en evaluacion) |
| Tipos de cuantizacion | no disponible (adaptadores almacenados en FP32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | adaptadores LoRA en FP32 (no fusionados); el modelo base se referencia, no se incluye |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros. Sobre el se aplica un adaptador LoRA con rango y alpha de 64/64 en todas las proyecciones lineales, lo que permite ajustar el modelo sin modificar los pesos originales. El entrenamiento comienza en el paso 0 con una tasa de aprendizaje constante de 1e-5, y el checkpoint publicado corresponde al paso 100. Los adaptadores se almacenan en FP32 sin fusionar, y la reconstruccion en CPU compara el modelo base y el adaptador por separado tensor a tensor. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica principal es el uso de LoRA de rango 64 sobre todas las proyecciones lineales, una configuracion relativamente agresiva para un modelo de 1,7B, orientada a maximizar la capacidad de adaptacion al entorno WebShop. La evaluacion se realiza sobre el conjunto Test500 (IDs 0-499) con temperatura 0,4, modo no-thinking, prompt/response de 4096/512 y horizonte 15.

## Capacidades

- Generacion de texto y razonamiento basico heredado del modelo base Qwen3-1.7B.
- Navegacion y seleccion de productos en el entorno WebShop: el adaptador esta especializado en interpretar instrucciones de compra y ejecutar acciones dentro de la tienda simulada.
- Soporte de tool calling / function calling: no documentado en la model card; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: si, el entrenamiento esta orientado a tareas de agente con horizonte de 15 pasos.
- Capacidades multilingues: no disponibles en la model card; heredadas del modelo base.
- Modo thinking: la evaluacion se realiza en modo no-thinking, pero el modelo base Qwen3 soporta etiquetas think.

## Casos de uso

- Investigacion en agentes de compra simulada: el adaptador permite reproducir y comparar experimentos de ajuste fino con LoRA sobre WebShop, usando el checkpoint 100 como referencia de rendimiento en el conjunto Test500.
- Evaluacion de estrategias de entrenamiento: sirve para analizar el efecto de un rango LoRA de 64 en todas las proyecciones lineales y una tasa de aprendizaje constante de 1e-5 sobre la tasa de exito en tareas de agente.
- Baseline para comparativas de ajuste fino: al estar publicado con metricas concretas (exito 0,326; task score 0,648367; weighted score 0,551657), puede usarse como punto de comparacion frente a otros adaptadores o configuraciones.
- Reproduccion de resultados: la model card describe el proceso de reconstruccion en CPU comparando base y adaptador, lo que facilita la verificacion de los pesos publicados.
- Desarrollo de entornos de tienda simulada: el adaptador puede integrarse en pipelines de evaluacion de agentes que requieran un modelo especializado en navegacion de catalogo y seleccion de productos.
- Estudio de limitaciones de modelos pequenos en tareas de agente: con 1,7B de parametros y una tasa de exito del 32,6%, es util para analizar donde fallan los modelos compactos en razonamiento multi-paso y planificacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop Test500 (IDs 0-499) | Tasa de exito | 0,326000 |
| WebShop Test500 (IDs 0-499) | Task score | 0,648367 |
| WebShop Test500 (IDs 0-499) | Weighted score | 0,551657 |

Condiciones de evaluacion: temperatura 0,4, modo no-thinking, prompt/response 4096/512, horizonte 15. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7B en FP16 requiere aproximadamente 3,4 GB; en cuantizacion de 8 bits, unos 1,7 GB; en 4 bits, alrededor de 1 GB. Los adaptadores LoRA anaden una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM puede ejecutar el modelo base en FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con el modelo base; para el adaptador LoRA es necesario fusionarlo previamente con el modelo base o cargarlo dinamicamente segun el framework.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop-qwen3-1.7b-lora64 (este) | 1,7B + LoRA | no disponible | apache-2.0 | Hugging Face, 0 descargas | Especializado en WebShop, checkpoint 100 |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | apache-2.0 | Hugging Face, ampliamente disponible | Modelo generalista sin ajuste en WebShop |
| Otros adaptadores WebShop sobre modelos pequenos | variable | no disponible | variable | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre otros adaptadores comparables en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en el entorno WebShop; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- La tasa de exito en Test500 es del 32,6%, lo que indica que el modelo falla en aproximadamente dos tercios de las tareas de agente evaluadas.
- No se documentan sesgos conocidos, pero al heredar el modelo base Qwen3-1.7B, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: inherente al modelo base; en tareas de agente puede manifestarse como seleccion de productos inexistentes o acciones invalidas.
- Limitaciones de contexto o idioma: no documentadas en la model card; la evaluacion usa prompt/response de 4096/512, lo que sugiere un contexto efectivo limitado en la practica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador se distribuye sin garantias y sin documentacion sobre su comportamiento en produccion.
- Caveat importante: el repositorio contiene solo los adaptadores LoRA en FP32 sin fusionar; es necesario descargar el modelo base por separado y fusionar o cargar el adaptador segun el framework.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion externa ni de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-lora64-alllinear-lr1e-5-cp100-20261207
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Entorno WebShop: no disponible en la informacion proporcionada
- Paper de LoRA: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
