# roger33303/gpt-oss-20b-BF16

## Resumen

gpt-oss-20b-BF16 es una redistribucion de los pesos de openai/gpt-oss-20b en la que los expertos originalmente cuantizados en MXFP4 se han decodificado a bf16. El modelo base, gpt-oss-20b, es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por OpenAI y publicado bajo licencia Apache 2.0, con aproximadamente 21.000 millones de parametros totales y del orden de 3.600 millones de parametros activos por token. Esta version concreta la mantiene el usuario roger33303 y su proposito es servir de punto de partida para ajuste fino supervisado (SFT), ya que los pesos en bf16 son mas adecuados para entrenamiento que los tensores empaquetados en MXFP4.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una conversion de precision: el autor ha utilizado el cargador de entrenamiento de Halo 1.3.0 (con la funcion `Mxfp4Decode` y `convert_moe_packed_tensors` de transformers) para descomprimir los expertos, manteniendo el resto de tensores sin cambios. El resultado es un repositorio de 41,9 GB en safetensors, coherente con 20.914.757.184 parametros almacenados en bf16.

Al estar basado en gpt-oss-20b, hereda las capacidades del modelo original (razonamiento, generacion de codigo, tool calling y modo de pensamiento), pero conviene tener presente que esta publicacion no aporta datos propios de evaluacion ni una model card detallada mas alla de la nota de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, segun el modelo base gpt-oss-20b |
| Parametros totales | 20.914.757.184 (20,9 B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos publicados en bf16; el modelo base usa MXFP4 en los expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base openai/gpt-oss-20b, un transformer con capas de mezcla de expertos. En la version original, los expertos estan almacenados en formato MXFP4 (4 bits con escalas compartidas); en este repositorio se han decodificado a bf16 mediante el cargador de entrenamiento de Halo 1.3.0, que aplica `Mxfp4Decode` y la funcion `convert_moe_packed_tensors` de transformers. El resto de tensores se copian sin modificacion desde la revision `6cee5e81ee83917806bbde320786a8fb61efebee` del modelo base.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original en la informacion proporcionada. Tampoco se documentan innovaciones adicionales introducidas por esta conversion: se trata de un cambio de precision orientado a facilitar el ajuste fino, no de un reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base gpt-oss-20b.
- Generacion de codigo y resolucion de problemas matematicos: propias del modelo base, aunque no se detallan en esta ficha.
- Tool calling y function calling: soportado por el modelo base.
- Razonamiento multi-paso y uso como agente: disponible en el modelo base.
- Modo de pensamiento (etiquetas think): presente en el modelo base.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Ajuste fino supervisado (SFT): es el caso de uso principal declarado por el autor; los pesos en bf16 permiten entrenar con frameworks que no manejan bien los tensores MXFP4 empaquetados.
- Investigacion sobre cuantizacion: sirve como referencia en bf16 para comparar el impacto de MXFP4 frente a bf16 en calidad y rendimiento.
- Destilacion y adaptacion con LoRA: al estar en bf16, se puede aplicar LoRA o QLoRA sobre el modelo para tareas de dominio especifico.
- Evaluacion comparativa de precision: util para medir diferencias de perplexity o exactitud entre la version original y la decodificada.
- Generacion de codigo en pipelines internos: el modelo base soporta tool calling, lo que permite integrarlo en flujos de asistencia al desarrollo.
- Prototipado de agentes conversacionales: el modelo base admite razonamiento multi-paso, adecuado para pruebas de concepto con contexto medio.
- Reproducibilidad de experimentos: al fijar la revision del modelo base, facilita replicar resultados de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 42 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 48-80 GB.
- Cuantizaciones alternativas: al estar en bf16, se puede cuantizar a 8 bits (unos 21 GB) o 4 bits (unos 11 GB) con herramientas como bitsandbytes, GPTQ o AWQ, aunque no se documenta soporte oficial.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para bf16; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva a 4 bits.
- Despliegue: vLLM, TGI y llama.cpp son opciones habituales para modelos de este tamano, aunque no se confirma compatibilidad explicita en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| gpt-oss-20b-BF16 (este) | 20,9 B | no disponible | Apache 2.0 | safetensors bf16 |
| openai/gpt-oss-20b | 20,9 B (MoE) | no disponible | Apache 2.0 | safetensors MXFP4 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: no aporta mejoras de calidad respecto al modelo base.
- No se documentan sesgos especificos; se heredan los del modelo original, no evaluados en esta publicacion.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; no se han publicado evaluaciones.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- La model card es minima y no incluye datos de entrenamiento, evaluacion ni limitaciones.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base.
- El tamano en bf16 (41,9 GB) dificulta el despliegue en hardware consumer sin cuantizacion adicional.
- No se confirma compatibilidad con frameworks de inferencia concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Revision del modelo base: `6cee5e81ee83917806bbde320786a8fb61efebee`
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
