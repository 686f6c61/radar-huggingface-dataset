# tensorkelechi/sketch-paintbrush-lora-v2

## Resumen

Sketch Paintbrush Blueprint-Conditioned Control-LoRA v2 es un adaptador LoRA de rango 32 desarrollado por el usuario tensorkelechi, entrenado sobre el modelo de difusion de imagenes Qwen/Qwen-Image-2.1. Su proposito es condicionar la generacion de imagenes a partir de dos entradas simultaneas: un blueprint estructural (imagen 1) y una pintura de referencia de estilo (imagen 2), de modo que el modelo reestilice el boceto preservando la composicion y los sujetos originales.

El adaptador se entrena sobre el estilo Chameleon v5 (tensorkelechi/qwen-image-2.1-styleref-lora, step 800) fusionado en el DiT base, y utiliza los slots nativos multi-imagen de Qwen-Image-2.1. El entrenamiento emplea 1.431 tripletes alineados del split de entrenamiento de Paintbrush v2, con 400 pasos, batch efectivo 4 y una tasa de aprendizaje que decae de 1e-4 a 1e-5.

Es relevante porque aborda una tarea concreta de transferencia de estilo controlada por estructura, un caso de uso habitual en pipelines de ilustracion, concept art y generacion asistida por bocetos, donde los LoRA genericos de estilo no garantizan la fidelidad estructural del boceto de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32.0) sobre DiT de Qwen/Qwen-Image-2.1 con adaptador de referencia de estilo Chameleon v5 fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (claves lora_A.weight / lora_B.weight de diffusers/peft) |

## Arquitectura y entrenamiento

El adaptador es un Control-LoRA de rango 32 con alpha 32.0, entrenado sobre el modelo de difusion Qwen-Image-2.1. El DiT base lleva fusionado el adaptador de referencia de estilo Chameleon v5 (tensorkelechi/qwen-image-2.1-styleref-lora, step 800). La condicion de entrada se construye con dos imagenes en los slots nativos multi-imagen del modelo: la imagen 1 actua como blueprint estructural y la imagen 2 como referencia de estilo pictorico.

El entrenamiento se realizo sobre 1.431 tripletes alineados del split de entrenamiento de Paintbrush v2 (datos Block 1+1, sin fuga de val/test/frozen-eval). Se aplico una aumentacion del 50% de los blueprints: mitad limpios y mitad coarsened-jittered-desaturated. El regimen fue de 400 pasos con batch efectivo 4 y una tasa de aprendizaje de 1e-4 decayendo a 1e-5. La perdida paso de 0.22619 en los primeros 10 pasos a 0.23599 en los ultimos 20, con un valor final de 0.174132. La inferencia de referencia se realizo con ruido puro (sigma = 1.0), 20 pasos Euler, CFG 2.0 y evaluacion a 512 px.

## Capacidades

- Generacion de imagenes condicionada a dos entradas simultaneas: blueprint estructural y referencia de estilo.
- Transferencia de estilo pictorico preservando layout, composicion y sujetos del boceto original.
- Soporte de los slots multi-imagen nativos de Qwen-Image-2.1.
- Inferencia con prompt prefijo especifico: `qwen_styleref_transfer, Use image 2 as the exact style reference. Restyle image 1 (the blueprint) into a finished painting in the exact artistic style of image 2 while preserving the layout, composition and subjects of image 1.`
- Entrenado con aumentacion de blueprints (limpios y coarsened-jittered-desaturated), lo que aporta robustez frente a bocetos imprecisos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision analitica ni audio.

## Casos de uso

- Restilizacion de bocetos para concept art: el modelo toma un sketch estructural y una pintura de referencia y devuelve una ilustracion acabada que respeta la composicion del boceto, adecuado para pipelines de preproduccion donde se exige fidelidad estructural.
- Generacion de variantes de estilo sobre un mismo layout: fijando la imagen 1 (blueprint) y variando la imagen 2 (referencia de estilo), se obtienen multiples versiones de una misma escena en estilos distintos sin rehacer el dibujo.
- Prototipado rapido de ilustracion editorial: a partir de un boceto limpio y una referencia de paleta/pincelada, se generan propuestas visuales para revision de cliente antes de encargar la ilustracion final.
- Aplicacion de estilo de marca: usando como imagen 2 una ilustracion de marca, el LoRA puede transferir ese lenguaje visual a bocetos nuevos manteniendo la estructura de cada pieza.
- Aumentacion de datasets de arte: el modelo permite generar versiones restilizadas de bocetos existentes para ampliar corpus de entrenamiento de otros modelos de imagen.
- Integracion en herramientas de diseno asistido: el adaptador puede cargarse en un pipeline diffusers/peft sobre Qwen-Image-2.1 para ofrecer restilizacion de bocetos dentro de una interfaz de dibujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida 0.22619 (primeros 10 pasos) -> 0.23599 (ultimos 20), perdida final 0.174132, sobre 400 pasos con batch efectivo 4 y 1.431 tripletes.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0.2 GB (repo de 0.2 GB), pero la inferencia requiere cargar el modelo base Qwen/Qwen-Image-2.1 completo, cuyo peso no se especifica en la informacion disponible.
- VRAM estimada para inferencia: no disponible; depende del modelo base Qwen-Image-2.1 y de la resolucion (la evaluacion de referencia se hizo a 512 px).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible; condicionada por el modelo base.
- Opciones de despliegue: el adaptador usa claves diffusers/peft (`lora_A.weight` / `lora_B.weight`), por lo que el despliegue natural es via diffusers + peft sobre Qwen-Image-2.1. No se documentan soportes para llama.cpp, Ollama, vLLM ni TGI (no aplican a un LoRA de difusion).
- Latencia y throughput: no disponible; la configuracion de referencia usa 20 pasos Euler, CFG 2.0 y sigma = 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sketch-paintbrush-lora-v2 | LoRA rank 32 sobre Qwen-Image-2.1 | no disponible | no disponible | perdida final 0.174132 en entrenamiento | no disponible | Hugging Face (0 descargas, 0 likes) |
| qwen-image-2.1-styleref-lora (Chameleon v5) | LoRA de referencia de estilo sobre Qwen-Image-2.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Paintbrush v2 (dataset) | Dataset de tripletes | no aplica | no aplica | no aplica | no disponible | referenciado en la model card |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede confirmar el uso comercial sin consultar al autor.
- El adaptador depende de Qwen/Qwen-Image-2.1 y del adaptador Chameleon v5 fusionado en el DiT base; no es autonomo.
- Requiere un prompt prefijo especifico (`qwen_styleref_transfer, ...`) para funcionar segun lo documentado.
- La evaluacion reportada es a 512 px con 20 pasos Euler y CFG 2.0; el comportamiento a otras resoluciones o configuraciones de muestreo no esta documentado.
- El entrenamiento se realizo con 1.431 tripletes y 400 pasos; el riesgo de sobreajuste al dominio Paintbrush v2 no esta evaluado en la informacion disponible.
- No hay datos sobre sesgos, alucinacion visual, idiomas ni restricciones de contexto.
- El repo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- No se documentan resultados de benchmarks ni comparativas frente a otros LoRA de transferencia de estilo.

## Enlaces

- Hugging Face: https://huggingface.co/tensorkelechi/sketch-paintbrush-lora-v2
- Adaptador de referencia de estilo Chameleon v5: https://huggingface.co/tensorkelechi/qwen-image-2.1-styleref-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
