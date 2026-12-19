# onicai/Julia-1.5-GGUF

## Resumen

Julia-1.5-GGUF es la conversion a formato GGUF de Julia-1.5, un modelo de decision multilingue de 144 millones de parametros desarrollado por Supersonic Labs y convertido por onicai. No es un modelo generativo al uso: es un clasificador basado en ModernBERT que, dado un estado (por ejemplo, un mensaje de cliente) y un conjunto de preguntas con opciones, devuelve probabilidades calibradas para cada respuesta. Esto lo convierte en una pieza especializada para enrutamiento, extraccion de decisiones estructuradas y automatizacion de flujos.

La relevancia de esta publicacion radica en que onicai ha preparado los pesos para ejecutarse con llama.cpp, incluida la variante `llama_cpp_canister` que corre llama.cpp sobre la Internet Computer. El repositorio ofrece tres cuantizaciones (f32, f16 y Q8_0) con diferencias maximas de probabilidad documentadas frente a los logits de referencia del modelo original, lo que permite elegir entre precision y coste de computo en entornos con restricciones de memoria o de instrucciones.

El modelo esta publicado bajo licencia Apache 2.0, soporta ingles, portugues y otros idiomas, y su contexto operativo efectivo es de 1.024 tokens, aunque los metadatos GGUF declaren 8.192 (valor heredado del encoder).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de decision |
| Parametros totales | 144.192.769 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens efectivos (metadatos GGUF: 8.192) |
| Tipos de cuantizacion | f32, f16, Q8_0 |
| Idiomas soportados | en, pt, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors |

## Arquitectura y entrenamiento

Julia-1.5 se basa en ModernBERT, un encoder transformer con atencion de contexto largo y mejoras de eficiencia respecto a BERT clasico. Sobre el encoder se anade una cabeza de decision que produce probabilidades calibradas para preguntas de tipo `noul` (si/no) y `choice` (seleccion entre opciones con descripcion). La calibracion se controla mediante temperaturas especificas por tipo de pregunta (`choice` 0.9669, `score` 1.0113, `noul` 1.0449) y una longitud maxima de cabeza (`head_max_len` 512), datos que el conversor de onicai tuvo que anadir a `julia_config.json` porque el modelo original no los listaba.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp en la revision b13298, partiendo de `model.safetensors` con sha256 `f7e9e3ac7b2cddb83e553fede33bab43144d3e253df3f93d56f708b6ad8d0a26`. Las diferencias maximas de probabilidad frente a los logits de referencia son de 0.0001 para f32 y f16, y de 0.17 para Q8_0.

## Capacidades

- Clasificacion de texto y extraccion de decisiones estructuradas mediante preguntas y opciones.
- Preguntas booleanas (`noul`) con probabilidad calibrada, por ejemplo "¿el cliente pide un reembolso?".
- Preguntas de seleccion (`choice`) entre opciones etiquetadas con descripcion, por ejemplo asignar un equipo de soporte.
- Soporte multilingue, con enfasis en ingles y portugues.
- Integracion con llama.cpp mediante la API `/v1/systemone` de `llama-server`.
- Ejecucion en la Internet Computer a traves de `llama_cpp_canister`.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso.
- No dispone de tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el mensaje del cliente y una lista de equipos con descripcion, el modelo devuelve la probabilidad de cada equipo. En el ejemplo de la model card, con el mensaje "I was charged twice for my order #8812", asigna `billing` con un 77 % de probabilidad.
- Deteccion de intencion en atencion al cliente: preguntas `noul` como "¿el cliente pregunta por un cargo duplicado?" permiten activar flujos de reembolso con una probabilidad de 99,8 % en el ejemplo documentado.
- Clasificacion de correos y formularios: extraer decisiones binarias o categoricas sobre textos cortos (hasta 1.024 tokens) en pipelines de back office.
- Moderacion y triaje de contenido: decidir si un mensaje cumple una politica concreta mediante preguntas booleanas calibradas.
- Ejecucion on-chain en Internet Computer: desplegar el modelo dentro de un canister con `llama_cpp_canister` para clasificacion verificable y sin servidores externos; con f32 consume 744 MB de heap tras la carga y 0,24 B de instrucciones por token.
- Procesamiento por lotes en CPU con llama.cpp: usar f16 o Q8_0 en entornos sin GPU para clasificar grandes volumenes de mensajes con latencia baja gracias al tamano reducido del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son mediciones de `llama_cpp_canister` v0.25.0rc2 en un replica local con un mensaje de 5 preguntas (396 tokens):

| Fichero | Instrucciones por token | Heap tras carga |
|---|---|---|
| f32 | 0,24 B | 744 MB |
| f16 | 0,73 B | 456 MB |
| Q8_0 | 0,15 B | 321 MB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de fichero, f32 ocupa 592 MB, f16 303 MB y Q8_0 168 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: `llama-server` de llama.cpp (con API `/v1/systemone`), `llama_cpp_canister` en Internet Computer, y en general cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; solo se documentan las instrucciones por token en el canister indicadas arriba.
- En Internet Computer se recomienda f32 porque f16 consume aproximadamente tres veces mas instrucciones; Q8_0 es la opcion mas ligera pero altera decisiones ajustadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia-1.5-GGUF | 144 M | 1.024 tokens | Clasificacion y decision | Apache 2.0 | GGUF en Hugging Face |
| SupersonicLabs/Julia-1.5 | 144 M | 1.024 tokens | Clasificacion y decision | Apache 2.0 | Safetensors en Hugging Face |
| ModernBERT-base | ~149 M | hasta 8.192 tokens | Encoder generico | Apache 2.0 | Hugging Face |
| BERT-base multilingue | ~110 M | 512 tokens | Encoder generico | Apache 2.0 | Hugging Face |

Julia-1.5 se diferencia de los encoders genericos en que incorpora una cabeza de decision calibrada y una interfaz de preguntas y opciones, en lugar de requerir un fine-tuning adicional para cada tarea de clasificacion.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas abiertas.
- El contexto efectivo es de 1.024 tokens; los metadatos GGUF indican 8.192, pero ese valor corresponde al encoder y no debe usarse como ventana real.
- Q8_0 cambia decisiones ajustadas: en una prueba de 5 preguntas respondio de forma distinta a f32 en 2 de ellas. Debe validarse con datos propios antes de usarlo en produccion.
- La diferencia maxima de probabilidad de Q8_0 frente a la referencia es de 0,17, muy superior a la de f32 y f16 (0,0001).
- No es una publicacion oficial de Supersonic Labs; para benchmarks y limites del modelo hay que consultar la model card original.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica detallada mas alla de en, pt y multilingual.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base.
- En Internet Computer, f16 multiplica por tres el coste en instrucciones respecto a f32.

## Enlaces

- Repositorio GGUF: https://huggingface.co/onicai/Julia-1.5-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1.5
- llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- Guia de uso con Julia-1.5: https://github.com/onicai/llama_cpp_canister/blob/main/docs/README-decision-model-julia-1.5.md
