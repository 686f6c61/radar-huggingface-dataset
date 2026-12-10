# open-athena/tinker-qwen3.5-9b-native-sft-step-2888

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) publicado por open-athena sobre el modelo base Qwen/Qwen3.5-9B-Base, un transformer denso de aproximadamente 9.000 millones de parametros. No es un modelo completo, sino un adaptador PEFT que debe cargarse sobre la revision concreta del modelo base indicada por el autor. El entrenamiento se realizo con Axolotl sobre el dataset OpenThoughts3-1.2M, con un subconjunto de 384.000 ejemplos seleccionados por muestreo determinista.

El checkpoint publicado corresponde al paso 2888 de una ejecucion planificada de 3000 pasos, detenida anticipadamente tras alcanzar el objetivo de puntuacion AIME en una puerta de evaluacion separada (OPD) que partio del checkpoint del paso 400, no de este. El adaptador se ha convertido a formato PEFT compatible con Qwen3.5 estandar mediante un conversor que fusiona de forma exacta los factores LoRA de Q/K/V divididos, sin reentrenamiento.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (bundle `tinker-repro`) con muy poca traccion (12 descargas, 0 likes) y sin evaluacion publicada sobre estos pesos concretos. Resulta util para quien quiera reproducir o continuar el pipeline de SFT, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B-Base) con adaptador LoRA |
| Parametros totales | ~9.000 millones (modelo base); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud de secuencia usada en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5, de aproximadamente 9.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 128 y alpha 1, entrenado con Axolotl (fork fijado en el commit `d5ae94ae7446d3f3fc4ebc8d97fd9d00319f9811`) en 8 GPU H100. La configuracion incluye batch global de 128, longitud de secuencia de 16.384 tokens, learning rate 1e-3 con schedule lineal y 3000 pasos planificados, de los cuales se completaron 2888.

Los datos de entrenamiento proceden de OpenThoughts3-1.2M (revision `61bcf9d4eb38b30295efc2021227a63cc5bb34c8`), del que se seleccionaron 384.000 ejemplos mediante shuffle determinista en streaming (seed 0, buffer 384.000). No se menciona RLHF ni DPO; es SFT puro. La innovacion tecnica destacable es el conversor `fuse_split_qkv_adapter`, que fusiona exactamente los factores LoRA de Q/K/V divididos para producir un adaptador compatible con el formato PEFT estandar de Qwen3.5, sin modificar los pesos aprendidos. El autor publica hashes SHA-256 de los ficheros fusionados y del adaptador original de Axolotl para verificacion.

## Capacidades

- Generacion de texto y razonamiento de tipo cadena de pensamiento, heredado del dataset OpenThoughts3 y del modelo base.
- Razonamiento matematico: el pipeline de entrenamiento se valido con una prueba AIME 2024 de una muestra sobre el paso 2800 (18/30), lo que indica capacidad matematica entrenada, aunque no medida en este checkpoint.
- Generacion de codigo: presumible por la composicion de OpenThoughts3 y el base Qwen3.5, sin evaluacion publicada en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles; el autor solo menciona etiquetas think de forma indirecta a traves del formato de datos.

## Casos de uso

- Reproduccion de experimentos de SFT: cargar el adaptador sobre la revision exacta del base (`68c46c4b3498877f3ef123c856ecfde50c39f404`) para replicar el pipeline Axolotl + OpenThoughts3 y comparar con el bundle `tinker-repro`.
- Punto de partida para fine-tuning posterior: el adaptador puede servir como inicializacion para experimentos de ajuste adicionales, dado que el autor documenta el linaje de checkpoints (paso 400, 2800, 2888).
- Investigacion sobre fusion de factores LoRA: el conversor `fuse_split_qkv_adapter` y los hashes publicados permiten estudiar la equivalencia entre adaptadores Axolotl crudos y PEFT fusionados.
- Generacion de razonamiento matematico en entornos de evaluacion: util para probar tecnicas de decodificacion y truncamiento, ya que el autor reporta una truncacion de longitud en la evaluacion AIME del paso 2800.
- Experimentos academicos de alineacion y SFT: al ser Apache 2.0 y estar basado en un modelo abierto, se puede usar en laboratorios para estudiar el efecto del numero de pasos y del subconjunto de datos en el rendimiento.
- Prototipado interno de asistentes de razonamiento: con 16.384 tokens de contexto de entrenamiento, admite conversaciones y problemas de varias etapas, aunque sin garantias de calidad en produccion.

## Benchmarks y rendimiento

| Evaluacion | Checkpoint | Resultado | Notas |
|---|---|---|---|
| AIME 2024 (una muestra) | paso 2800 | 18/30 | Incluye una truncacion de longitud; no evaluado sobre el paso 2888 |

No se han publicado resultados de benchmarks sobre los pesos del paso 2888 en la informacion disponible. El autor advierte explicitamente de que no debe atribuirse la puntuacion del paso 2800 a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud para un modelo denso de ~9.000 millones de parametros, en FP16 se requieren aproximadamente 18 GB solo para pesos, mas KV cache y overhead; en cuantizaciones de 8 o 4 bits el requisito baja sustancialmente, pero el adaptador se distribuye en safetensors y la cuantizacion no esta documentada.
- GPU recomendadas: el entrenamiento uso 8 GPU H100; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no confirmado; dependeria de la cuantizacion aplicada al modelo base, no documentada.
- Opciones de despliegue: carga via PEFT sobre el base con la libreria `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| open-athena/tinker-qwen3.5-9b-native-sft-step-2888 | ~9.000 M (base) + LoRA | 16.384 (entrenamiento) | Apache 2.0 | Hugging Face, 12 descargas | Adaptador SFT, sin benchmark propio |
| Qwen/Qwen3.5-9B-Base | ~9.000 M | no disponible | segun modelo base | Hugging Face | Modelo base sin ajuste; referencia directa |
| open-athena/tinker-qwen3.5-9b-native-sft-step-400 | ~9.000 M (base) + LoRA | 16.384 (entrenamiento) | Apache 2.0 | Hugging Face | Checkpoint anterior del mismo run; origen de la puerta OPD |

No se dispone de datos de rendimiento comparables entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse sobre la revision exacta `68c46c4b3498877f3ef123c856ecfde50c39f404` de Qwen/Qwen3.5-9B-Base; otras revisiones pueden romper la compatibilidad.
- Ausencia de evaluacion sobre estos pesos: el autor indica explicitamente que no se evaluo el paso 2888 en AIME y que no debe atribuirsele el 18/30 del paso 2800.
- Entrenamiento incompleto: la ejecucion planificada era de 3000 pasos y se detuvo en 2888, por lo que el checkpoint no es el final del schedule previsto.
- Riesgo de alucinacion: no evaluado ni documentado; al ser SFT sobre un dataset de razonamiento, puede generar cadenas de pensamiento plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de contexto: la longitud de secuencia de entrenamiento fue de 16.384 tokens; problemas mas largos pueden truncarse, como ocurrio en la evaluacion AIME del paso 2800.
- Idiomas: no se especifica que idiomas cubre el ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero el autor incluye una clausula de uso seguro, etico y responsable y de cumplimiento legal aplicable; conviene revisar las condiciones del modelo base.
- Madurez: 12 descargas y 0 likes indican un artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/tinker-qwen3.5-9b-native-sft-step-2888
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Checkpoint previo (paso 400): https://huggingface.co/open-athena/tinker-qwen3.5-9b-native-sft-step-400
- Dataset: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
