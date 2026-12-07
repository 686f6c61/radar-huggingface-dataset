# tensorkelechi/qwen-image-2.1-styleref-lora

## Resumen

Qwen-Image 2.1 Style-Reference LoRA es un adaptador LoRA de rango 32 desarrollado por el usuario tensorkelechi para el modelo base de generacion de imagenes Qwen/Qwen-Image-2.1. Su funcion es transferir el estilo visual de una imagen de referencia (paleta, iluminacion y grano de textura) a nuevas imagenes generadas, sin arrastrar la composicion de la escena original. Es, por tanto, una herramienta de transferencia de estilo nativa para el pipeline de Qwen-Image, no un modelo autonomo.

El adaptador se entrena con flow-matching MSE combinado con una tecnica propia de alineamiento de estilo llamada Latent AdaIN, que ajusta la media y desviacion tipica espaciales por canal del latente limpio estimado en un paso (`x0_hat`) contra el latente de referencia. El resultado es un LoRA que funciona de forma especialmente nitida a `cfg=1.0` (una sola pasada de forward), con un tiempo de inferencia de 0,90 s por imagen a 512 px sobre una H200.

El modelo es relevante para desarrolladores que trabajan con generacion de imagenes condicionada por estilo y quieren un mecanismo de referencia rapido y de baja latencia, con licencia Apache 2.0 y pesos en `bf16` safetensors (83,9 M de parametros). El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen/Qwen-Image-2.1; libreria `chameleon` |
| Parametros totales | 83,9 M (adaptador LoRA); el modelo base no se especifica en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en `bf16` safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bf16`) |
| Rango / alpha del LoRA | rank 32 / alpha 32 |
| Modulos objetivo | `attn.to_q`, `attn.to_k`, `attn.to_v`, `attn.to_out.0`, `img_mlp.proj`, `img_mlp.gate_layer`, `img_mlp.out` |
| Resolucion de referencia (`ref_px`) | 384 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 que se inyecta en los modulos de atencion (`to_q`, `to_k`, `to_v`, `to_out.0`) y en el MLP de imagen (`img_mlp.proj`, `img_mlp.gate_layer`, `img_mlp.out`) del modelo base Qwen-Image 2.1. La condicion de referencia se introduce a traves de los slots de imagen nativos de Qwen3-VL del modelo base, junto con latentes de referencia empaquetados del VAE (`ref_px=384`), de modo que el adaptador aprovecha el mecanismo de condicionamiento por imagen ya presente en la arquitectura en lugar de anadir un codificador de estilo externo.

El entrenamiento combina una perdida de flow-matching MSE con Latent AdaIN (`adain_weight=0.08`, aplicado en `t < 0.6`). Latent AdaIN alinea la media y la desviacion tipica espaciales por canal de la estimacion limpia en un paso (`x0_hat = x_t - t * v`) con las del latente de referencia, lo que preserva paleta, iluminacion y grano de textura sin filtrar la composicion de la escena. Se entreno sobre el dataset sintetico de pares de estilo de Chameleon durante 1.000 pasos con batch efectivo de 8. No se especifica el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Transferencia de estilo por referencia de imagen: toma una imagen de referencia y aplica su estetica (color, luz, textura) a una nueva generacion.
- Condicionamiento nativo por imagen: usa los slots de imagen de Qwen3-VL del modelo base y latentes de referencia del VAE.
- Alineamiento de estilo sin fuga de composicion: Latent AdaIN preserva la paleta y el grano sin copiar la estructura de la escena de referencia.
- Inferencia rapida a `cfg=1.0`: una sola pasada de forward, 0,90 s por imagen a 512 px en H200.
- Generacion de imagenes en multiples resoluciones: soporta al menos 512 px y 768 px.
- Prefijo de activacion: `Use image 1 as the exact style reference.`
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, audio o thinking mode (no es un modelo de lenguaje).

## Casos de uso

- Transferencia de estilo en produccion creativa: aplicar el estilo de una referencia aprobada a lotes de imagenes de marca, manteniendo coherencia de paleta e iluminacion a 0,90 s por imagen a 512 px.
- Generacion de variaciones de producto: combinar una foto de referencia de estilo con distintos sujetos para producir variantes con la misma estetica sin copiar la composicion original.
- Prototipado rapido de direccion de arte: iterar sobre referencias visuales a `cfg=1.0` con baja latencia para explorar estilos antes de fijar una guia.
- Contenido editorial y redes sociales: generar ilustraciones con un estilo de marca consistente a partir de una unica imagen de referencia.
- Previsualizacion de estilos en herramientas de diseno: integrar el LoRA en un pipeline de generacion para ofrecer al usuario "aplicar este estilo" sobre imagenes nuevas.
- Investigacion en transferencia de estilo: usar Latent AdaIN y el condicionamiento nativo por imagen como base para experimentos de alineamiento de estilo latente.
- Generacion de assets con requisitos de textura: aprovechar la preservacion de grano y pincelada para materiales que necesitan una estetica concreta (textiles, ilustracion, packaging).

## Benchmarks y rendimiento

Evaluacion con 5 jueces sobre el conjunto `locked12` (n=12, Euler de 20 pasos):

| Configuracion | CSD ↑ | OneIG ↑ | DINO-Gram ↑ | DINO Leak ↓ | CLIP-T ↑ | Latencia (H200) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `512px, cfg=1.0` (recomendada) | 0,6141 | 0,6046 | 0,7877 | 0,1087 | 0,2399 | 0,90 s |
| `768px, cfg=1.0` | 0,6837 | 0,5999 | 0,8232 | 0,1676 | 0,2109 | 1,99 s |
| `512px, cfg=4.0` | 0,4974 | 0,6107 | 0,7816 | 0,0831 | 0,2687 | 1,75 s |
| `768px, cfg=4.0` | 0,5027 | 0,5720 | 0,7823 | 0,0822 | 0,2670 | 3,89 s |

Referencias de estilo fuera de distribucion (n=8, 512 px):

| Configuracion | CSD ↑ | OneIG ↑ | DINO-Gram ↑ | DINO Leak ↓ | CLIP-T ↑ | Latencia ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `512px, cfg=1.0` | 0,7378 | 0,5800 | 0,8463 | 0,3946 | 0,1935 | 0,90 s |
| `512px, cfg=4.0` | 0,4150 | 0,4499 | 0,7632 | 0,0868 | 0,2868 | 1,75 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 83,9 M de parametros en `bf16` (unos 0,17 GB) y se suma a los requisitos del modelo base Qwen-Image 2.1, que no se detallan en la informacion disponible.
- GPU de referencia en los benchmarks: NVIDIA H200 (latencias de 0,90 s a 512 px y 1,99 s a 768 px con Euler de 20 pasos).
- GPU consumer: no se confirma compatibilidad con tarjetas de consumo; depende del modelo base y de la cuantizacion aplicada a este.
- Opciones de despliegue: libreria `chameleon` (indicada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 0,90 s/imagen a 512 px a `cfg=1.0`; 1,75 s a `cfg=4.0`; 1,99 s a 768 px a `cfg=1.0`; 3,89 s a 768 px a `cfg=4.0` (todo sobre H200).
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico del modelo base Qwen/Qwen-Image-2.1 y no se documentan alternativas equivalentes de transferencia de estilo con las que contrastarlo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image 2.1 Style-Reference LoRA | 83,9 M (adaptador) | no disponible | CSD 0,6141 a 512 px, cfg=1.0 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere el modelo base Qwen/Qwen-Image-2.1 para funcionar; no es un modelo autonomo.
- Mayor fuga de composicion en referencias fuera de distribucion: DINO Leak sube a 0,3946 a `cfg=1.0`, frente a 0,1087 en el conjunto `locked12`.
- El compromiso entre fidelidad de estilo y fuga de composicion varia con `cfg`: a `cfg=4.0` baja la fuga pero tambien la similitud de estilo (CSD 0,4974 en `locked12`).
- Depende de la resolucion y del scheduler: los resultados publicados usan Euler de 20 pasos con desplazamiento temporal exponencial dinamico y terminal 0,02; otras configuraciones pueden degradar la calidad.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion (no es un modelo de lenguaje).
- Sin descargas ni likes registrados: no hay evidencia de uso en produccion ni validacion externa.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tensorkelechi/qwen-image-2.1-styleref-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
