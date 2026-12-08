# sfumato-ai/AnyFlow2-H3-safetensors

## Resumen

AnyFlow2-H3-safetensors es un repositorio de adaptadores LoRA para el modelo de generacion de video MiniMax-H3, publicados originalmente por NVIDIA como parte de AnyFlow 2.0. La aportacion de sfumato-ai consiste en convertir los checkpoints originales en formato PyTorch `.pt` a `.safetensors` de forma bit-exacta, sin modificar ningun peso, y empaquetarlos para su uso con la herramienta `tela`. Se trata, por tanto, de una redistribucion de pesos de terceros, no de un modelo entrenado por el autor del repositorio.

El contenido son dos adaptadores LoRA de 4 pasos: uno para la variante Ref2VA (referencia a video y audio) y otro para T2VA (texto a video y audio), ambos orientados al modelo base H3-33B de MiniMax. Cada fichero ocupa aproximadamente 2,78 GB (5,6 GB el repositorio completo) y contiene 628 tensores en BF16. La relevancia actual radica en que permiten reducir la inferencia de difusion de video a solo 4 pasos sobre un modelo de 33B de parametros, lo que abarata sustancialmente el coste computacional de la generacion de video.

La licencia de los adaptadores es Apache-2.0, heredada del lanzamiento upstream de NVIDIA, mientras que los pesos del modelo base MiniMax-H3 se rigen por su propia licencia y no se incluyen en este repositorio. El repositorio no registra descargas y cuenta con un solo like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo de difusion de video MiniMax-H3 |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base es H3-33B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en los adaptadores; el ejemplo de uso emplea cuantizacion int8 para DiT y text encoder |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptadores); modelo base sujeto a licencia de MiniMax |
| Formato de pesos | safetensors (628 tensores BF16 por fichero) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de bajo rango entrenados por NVIDIA mediante destilacion de difusion de video a gran escala, segun el paper AnyFlow 2.0, que introduce una tecnica de regresion de trayectoria distribucional. El objetivo es comprimir el proceso de generacion en 4 pasos de inferencia sobre el modelo base MiniMax-H3, un modelo de difusion de 33B de parametros orientado a la generacion conjunta de video y audio.

La conversion realizada por sfumato-ai extrae el diccionario de estado `ema` de los checkpoints `.pt` originales y serializa los 628 tensores en BF16 a safetensors. Se normalizan las claves eliminando el prefijo `base_model.model.` y los infijos de PEFT como `.real.`, y se anaden entradas de metadatos en la cabecera (`horizon_basis`, `horizon_final_step_scale` y `horizon_steps`) para permitir la decodificacion nativa de horizonte continuo en `tela`. La verificacion reportada incluye un mapeo biyectivo 1:1 de claves y una comprobacion de igualdad byte a byte en los 628 tensores frente a las fuentes `.pt`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion.

## Capacidades

- Generacion de video a partir de texto (T2VA) con audio asociado, mediante el adaptador `anyflow2_h3_t2va_33b_4step_bf16`.
- Generacion de video condicionada por imagen de referencia (Ref2VA) con audio, mediante el adaptador `anyflow2_h3_ref2va_33b_4step_bf16`.
- Inferencia en 4 pasos, lo que reduce el coste frente a los esquemas de difusion de decenas de pasos.
- Decodificacion de horizonte continuo nativa gracias a los metadatos `horizon_basis`, `horizon_final_step_scale` y `horizon_steps`.
- Escalado de control mediante el parametro `horizon_final_step_scale` (0,6 para Ref2VA y 0,5 para T2VA).
- Integracion con la herramienta `tela` para renderizado, cuantizacion y preview.
- Soporte de tool calling, agentes, razonamiento o capacidades multilingues: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Generacion de clips de video con audio a partir de un guion de texto: el adaptador T2VA permite producir un video en 4 pasos, adecuado para prototipado rapido de storyboards o contenido promocional.
- Animacion de imagenes de referencia: el adaptador Ref2VA toma una imagen (`--ref ref.png`) y genera un video coherente con ella, util para convertir ilustraciones o fotografias en clips animados.
- Iteracion creativa en estudios de diseno: al requerir solo 4 pasos, el ciclo de prueba y error se acorta, permitiendo explorar variaciones de prompt con coste reducido.
- Produccion de contenido para redes sociales: la combinacion de video y audio en una sola pasada simplifica la generacion de piezas cortas sin pipeline separado de audio.
- Investigacion en destilacion de difusion: el repositorio sirve como referencia reproducible de adaptadores destilados a 4 pasos sobre un modelo de 33B, con pesos verificados bit a bit.
- Integracion en pipelines automatizados con `tela`: los comandos de renderizado permiten encadenar generacion, cuantizacion int8 y salida a fichero MP4 dentro de flujos de CI o scripts por lotes.
- Evaluacion comparativa de tecnicas de destilacion: al disponer de los checkpoints originales y su conversion, se pueden contrastar resultados de AnyFlow 2.0 frente a otros esquemas de aceleracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 33B de parametros y los adaptadores suman unos 2,78 GB cada uno en BF16.
- El ejemplo oficial emplea cuantizacion int8 para el DiT y el text encoder (`--quant dit=int8 --quant text=int8`), lo que reduce el requisito de memoria frente a BF16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base se presume necesario hardware de clase profesional (A100, H100 o equivalentes), aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la herramienta `tela` de sfumato-ai, con soporte de presets (`anyflow2-ref2va`, `anyflow2-t2va`), cuantizacion, LoRA con modo `fold` y preview.
- Latencia y throughput: no disponibles; solo se indica que la inferencia se realiza en 4 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyFlow2-H3 (este repo) | LoRA sobre H3-33B | No disponible | Destilacion a 4 pasos para video+audio | Apache-2.0 (adaptadores) | Hugging Face |
| MiniMax-H3 (base) | 33B | No disponible | Difusion de video+audio sin destilar | Licencia de MiniMax | Hugging Face |
| AnyFlow 2.0 upstream (`.pt`) | LoRA sobre H3-33B | No disponible | Identico, formato PyTorch | Apache-2.0 | dc-ai/AnyFlow2-LoRA-Collections |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere los pesos del modelo base MiniMax-H3, que no se incluyen y tienen licencia distinta a la Apache-2.0 de los adaptadores.
- Solo se distribuyen los pesos; el codigo de inferencia depende de `tela` y de la implementacion upstream de NVIDIA.
- No hay informacion sobre sesgos, tasas de alucinacion visual o fidelidad de audio del modelo base en esta ficha.
- Los adaptadores estan especializados en 4 pasos; usarlos con otro numero de pasos o con `horizon_final_step_scale` distinto al documentado puede degradar la calidad.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en produccion ni validacion independiente de la conversion.
- No se documentan idiomas soportados ni limitaciones de contexto, al no tratarse de un modelo de lenguaje.
- La licencia Apache-2.0 cubre unicamente los adaptadores; el uso comercial del modelo base queda sujeto a los terminos de MiniMax.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sfumato-ai/AnyFlow2-H3-safetensors
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Paper AnyFlow 2.0: https://arxiv.org/abs/2612.05524
- Codigo upstream NVlabs/AnyFlow: https://github.com/NVlabs/AnyFlow
- Checkpoints upstream: https://huggingface.co/dc-ai/AnyFlow2-LoRA-Collections
- Herramienta tela: https://github.com/sfumato-ai/tela
- Perfil del autor: https://huggingface.co/sfumato-ai
