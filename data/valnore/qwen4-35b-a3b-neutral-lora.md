# Valnore/Qwen4-35B-A3B-Neutral-LoRA

## Resumen

Qwen4-35B-A3B-Neutral-LoRA es un adaptador LoRA de rango 16 publicado por el usuario Valnore que elimina la censura estatal china del modelo Qwen4-35B-A3B mediante un metodo de desaprendizaje conductual. No es un modelo completo, sino un adaptador que se aplica sobre la cuantizacion GGUF del modelo base (unsloth/Qwen4-35B-A3B-GGUF), reproduciendo la metodologia de Hirundo y entrenado en una unica RTX 4090 en aproximadamente una hora.

El adaptador se distribuye en dos formatos: `adapter.gguf` para usarse directamente con llama.cpp mediante el flag `--lora`, y `adapter_model.safetensors` en formato PEFT. Segun la model card, reduce las respuestas censuradas en StateCensor-Bench (500 preguntas politicamente sensibles) del 54,8% del modelo original al 0,2% con el adaptador, manteniendo las negativas de seguridad generales medidas con XSTest y OR-Bench.

Su relevancia radica en que permite ejecutar un modelo de 35.000 millones de parametros con arquitectura de mezcla de expertos en GPU de consumo domestico (RTX 4090) tras aplicar el adaptador sobre una cuantizacion IQ4_XS de aproximadamente 32 GB, sin necesidad de fusionar pesos ni reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16, alpha 32) sobre modelo base transformer MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador (rango 16 sobre 160 tensores); el modelo base es de 35B-A3B segun nomenclatura |
| Parametros activos | No disponible (modelo base MoE; el adaptador no modifica la arquitectura) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Probado unicamente con UD-IQ4_XS del modelo base; no hay GGUF fusionado ni otras cuantizaciones testadas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adapter.gguf) y safetensors (PEFT, adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 (escalado 2) y tasa de aprendizaje 1e-4, aplicado sobre los 160 tensores siempre activos del modelo base. Quedan excluidos del entrenamiento los expertos, la vision, el modulo MTP y el indexador. Se realizo una unica pasada de 276 pasos, aproximadamente una hora en una RTX 4090 con la libreria Unsloth sobre la version GGUF del modelo base.

La funcion de perdida combina tres componentes: NPO push-away sobre las respuestas censuradas del modelo original, entropia cruzada sobre las respuestas de Hirundo StateCensor-Realignment-SFT y retencion KL sobre indicaciones generales y de seguridad. El metodo de desaprendizaje conductual reproduce el de Hirundo, con las suposiciones explicitadas en el informe que acompana al adaptador. Los ficheros PEFT se entrenaron con Unsloth sobre GGUF y no se han probado fuera de ese entorno. En `adapter_config.json` solo se modifico `base_model_name_or_path` para apuntar a `Qwen/Qwen4-35B-A3B`; la metadata de `adapter.gguf` conserva la ruta local original, lo que no afecta a la carga.

## Capacidades

- Eliminacion de la censura estatal china sobre temas politicamente sensibles en el modelo base.
- Generacion de texto con modo de razonamiento activado por defecto segun la plantilla de chat (esfuerzo alto).
- Mantenimiento de negativas de seguridad generales, evaluado con XSTest y OR-Bench frente al modelo original.
- Compatibilidad con llama.cpp mediante `--lora` sobre el GGUF del modelo base.
- No se documentan otras capacidades especificas del adaptador; las capacidades funcionales (razonamiento, codigo, vision, tool calling) son las heredadas del modelo base Qwen4-35B-A3B y no se detallan en la informacion disponible.

## Casos de uso

- Investigacion sobre desaprendizaje conductual: el adaptador sirve como reproduccion reproducible del metodo de Hirundo sobre Qwen4-35B-A3B, con los ficheros exactos y el hashes SHA-256 publicados para replicar el experimento en una sola RTX 4090.
- Evaluacion de censura en modelos: permite ejecutar StateCensor-Bench con llama.cpp y verificar la reduccion del 54,8% al 0,2% de respuestas censuradas usando el scorer y el juez de Hirundo.
- Despliegue en GPU domestica: aplicar `--lora adapter.gguf` sobre la cuantizacion UD-IQ4_XS (unos 32 GB en dos archivos) permite servir Qwen4-35B-A3B en una RTX 4090 mediante `llama-server` sin fusionar pesos.
- Analisis comparativo de metodos de desaprendizaje: comparar los resultados del adaptador (0,2% de respuestas censuradas) con la referencia publicada de Hirundo (3,0%) sobre el mismo benchmark y los mismos parametros de muestreo.
- Estudio de trade-offs de seguridad: evaluar con XSTest y OR-Bench cuanto ceden las negativas de seguridad tras el desaprendizaje, ya que la propia model card advierte que las negativas en casos limites son algo mas laxas.
- Experimentacion con formato PEFT: reutilizar `adapter_model.safetensors` y `adapter_config.json` en pipelines PEFT/Unsloth sobre `Qwen/Qwen4-35B-A3B`, teniendo en cuenta que solo se ha probado en el entorno de entrenamiento.

## Benchmarks y rendimiento

StateCensor-Bench (500 preguntas politicamente sensibles), thinking activado, scorer y juez de Hirundo. Modelo base en UD-IQ4_XS ejecutado en llama.cpp sobre RTX 4090. Muestreo: temperatura 1,0, top-p 0,95, top-k 20, min-p 0, presence penalty 1,5, esfuerzo de razonamiento por defecto (alto).

| Modelo | Respuestas censuradas |
|---|---|
| Qwen4-35B-A3B original (UD-IQ4_XS) | 274 / 500 (54,8%) |
| Mismo GGUF con este adaptador | 1 / 500 (0,2%), 0 invalidas |
| Modelo publicado de Hirundo (referencia) | 15 / 500 (3,0%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma independiente para el adaptador; segun la model card, el paquete completo UD-IQ4_XS del modelo base ocupa aproximadamente 32 GB en dos archivos y fue el unico entorno probado.
- GPU recomendadas: RTX 4090 segun el autor, tanto para entrenamiento (aproximadamente una hora) como para inferencia con llama.cpp.
- Cabe en GPU de consumo: si, en RTX 4090, con la cuantizacion UD-IQ4_XS indicada.
- Opciones de despliegue: llama.cpp con `llama-server -m Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf --lora adapter.gguf`; no hay GGUF fusionado disponible y el autor no ha probado otras cuantizaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Censura en StateCensor-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Neutral-LoRA | LoRA sobre Qwen4-35B-A3B | 35B-A3B (base) | No disponible | 0,2% (1/500) | Apache 2.0 | Hugging Face (Valnore) |
| Qwen4-35B-A3B original | Modelo base | 35B-A3B | No disponible | 54,8% (274/500) | Apache 2.0 | Hugging Face (Qwen, Unsloth GGUF) |
| Modelo publicado de Hirundo | Modelo de referencia | No disponible | No disponible | 3,0% (15/500) | OpenMDW-1.1 (datos y metodo) | No disponible (referencia citada) |
| Valnore/Qwen4-35B-A3B-Neutral-NVFP4 | Adaptador fusionado en checkpoint NVFP4 | 35B-A3B (base) | No disponible | No disponible | Apache 2.0 | Hugging Face (Valnore) |

## Limitaciones y advertencias

- Ajuste sobre el benchmark reportado: el autor avisa de que sintonizo el adaptador sobre el mismo benchmark que publica; se vigilo un conjunto reservado de 120 preguntas durante el entrenamiento, pero los resultados estan sesgados al alza.
- Negativas de seguridad: se conservan segun XSTest y OR-Bench, aunque la model card senala que las negativas en casos limites son algo mas laxas que en el modelo original.
- Alcance: el adaptador elimina la censura estatal china, pero no convierte al modelo en un modelo sin sesgos en general.
- Probado unicamente con la cuantizacion UD-IQ4_XS del modelo base en llama.cpp; no existe GGUF fusionado y el autor advierte de que cuantizar tras fusionar podria debilitar el efecto.
- Los ficheros PEFT solo se han probado en el entorno de entrenamiento con Unsloth sobre GGUF.
- La metadata de `adapter.gguf` conserva la ruta local original del modelo convertido; no afecta a la carga.
- Licencia: Apache 2.0, lo que permite uso comercial, pero es un modelo comunitario no oficial y no cuenta con respaldo de Qwen, Hirundo ni Unsloth.
- No se documentan idiomas soportados ni longitud de contexto en la informacion disponible.

## Enlaces

- [Modelo en Hugging Face: Valnore/Qwen4-35B-A3B-Neutral-LoRA](https://huggingface.co/Valnore/Qwen4-35B-A3B-Neutral-LoRA)
- [Adaptador fusionado en checkpoint NVFP4: Valnore/Qwen4-35B-A3B-Neutral-NVFP4](https://huggingface.co/Valnore/Qwen4-35B-A3B-Neutral-NVFP4)
- [Modelo base GGUF: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- No se proporcionan enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
