# SceneWorks/qwen3.8-27b-dflash2-domain

## Resumen

SceneWorks/qwen3.8-27b-dflash2-domain es un checkpoint de borrador (draft) para decodificacion especulativa, no un modelo generativo autonomo. Lo desarrolla SceneWorks y parte del borrador base `SceneWorks/qwen3.8-27b-dflash2`, que se ha adaptado por dominio mediante un LoRA destilado a partir del profesor `huihui-ai/Huihui-Qwen3.8-27B-abliterated`. El objetivo es acelerar la decodificacion de dos cargas de trabajo concretas de SceneWorks: un describer estructurado en JSON (`describer_json`) y una expansion de prompts abliterated (`h3_expand`).

El modelo resuelve un problema muy especifico: reducir la latencia de inferencia del modelo objetivo Qwen3.8-27B en produccion mediante decodificacion especulativa por bloques (block-draft) con el metodo DFlash2. En lugar de generar tokens de forma autorregresiva uno a uno, el borrador propone bloques que el modelo grande verifica en paralelo, aceptando prefijos correctos. La adaptacion por dominio busca aumentar la tasa de aceptacion en los formatos de salida estructurados que usa SceneWorks.

Con 1.924.404.480 parametros reales en safetensors (aproximadamente 1,92 mil millones) y un repositorio de 7,7 GB en BF16, es un modelo compacto pensado para ejecutarse junto al modelo objetivo, no en solitario. La licencia es Apache-2.0 y la model card no declara idiomas soportados ni pipeline especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador de decodificacion especulativa DFlash2, block-draft) |
| Parametros totales | 1.924.404.480 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionado) |

## Arquitectura y entrenamiento

Se trata de un borrador DFlash2 de tipo block-draft: un transformer compacto de aproximadamente 1,92 mil millones de parametros que propone bloques de tokens candidatos para que el modelo objetivo Qwen3.8-27B los verifique. La adaptacion se realizo con un LoRA de rango 24 y alpha 48, dropout 0,05, envolviendo y fusionando 47 modulos, con 14.198.784 parametros entrenables en float32. El entrenamiento duro 4 epocas con tasa de aprendizaje 8e-05, weight decay 0,04, KL weight 0,85, CE weight 0,15, temperatura KL de 1,0, pos decay 0,85 y selector loss weight 0,25, sobre ventanas con stride 3 y hasta 64 ventanas por muestra.

El conjunto de destilacion es muy reducido: 112 muestras de entrenamiento y 16 de validacion, especificas de los dos dominios objetivo (`describer_json` y `h3_expand`). El profesor es la variante abliterated de Qwen3.8-27B. La mejor epoca fue la 3, con perdida de destilacion de validacion 1,6785 frente a 2,1199 de la linea base, y prefijo aceptado medio de 2,698 frente a 2,422. Por dominio, en validacion el prefijo aceptado fue 2,805 para `describer_json` y 2,581 para `h3_expand`. No se modificaron los pesos del modelo objetivo.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa por bloques (DFlash2).
- Aceleracion de la inferencia del modelo objetivo Qwen3.8-27B en dos dominios concretos: describer JSON estructurado y expansion de prompts abliterated.
- Prediccion de prefijos aceptables por el modelo verificador, con selector de bloques entrenado especificamente.
- No es un modelo de proposito general: no se documenta generacion de texto libre, razonamiento, codigo, matematicas, vision ni tool calling.
- No se documenta soporte de agentes, modo thinking, audio ni capacidades multilingues.
- Su utilidad esta ligada al par (borrador, modelo objetivo) y al metodo DFlash2.

## Casos de uso

- Aceleracion de un pipeline de descripcion JSON estructurada: el borrador propone bloques de tokens para el formato `describer_json` y el modelo Qwen3.8-27B los verifica, reduciendo el numero de pasos autorregresivos en la generacion de JSON.
- Expansion de prompts en produccion: para la carga `h3_expand`, el borrador adaptado eleva el prefijo aceptado medio a 2,58 en validacion, lo que se traduce en menos verificaciones por token generado.
- Servicio de inferencia de baja latencia: desplegado junto al modelo objetivo en vLLM o TGI con soporte de decodificacion especulativa, reduce el tiempo por peticion en cargas estructuradas.
- Reduccion de coste en GPU: al aceptar mas tokens por paso verificado, disminuye el numero de pasos del modelo grande, lo que abarata el coste por peticion en los dominios adaptados.
- Entornos con JSON estricto: util para APIs que devuelven esquemas fijos donde el formato es predecible y la tasa de aceptacion del borrador es mayor.
- Investigacion en decodificacion especulativa: sirve como referencia de destilacion por dominio con profesor abliterated y LoRA fusionado, con provenance maquina-legible en `SOURCE_REVISION.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas internas de destilacion y aceptacion:

| Metrica (validacion) | Linea base | Mejor epoca (3) |
|---|---|---|
| Distill loss | 2,1199 | 1,6785 |
| KL loss | 2,0599 | 1,6181 |
| CE loss | 2,4596 | 2,0209 |
| Selector loss | 1,6292 | 1,2305 |
| pos0 acc | 0,7880 | 0,7954 |
| Prefijo aceptado medio | 2,4219 | 2,6983 |

| Dominio (mejor epoca) | Prefijo aceptado | pos0 acc |
|---|---|---|
| describer_json | 2,8048 | 0,7968 |
| h3_expand | 2,5809 | 0,7938 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en BF16 para los pesos del borrador (1,92 mil millones de parametros), mas el coste del modelo objetivo Qwen3.8-27B, que domina el consumo total.
- El borrador debe ejecutarse junto al modelo objetivo; la VRAM total depende del objetivo y de su cuantizacion.
- GPU recomendadas: A100 o H100 para servir el modelo objetivo con decodificacion especulativa; el borrador en si cabe en GPUs consumer como RTX 4090 o RTX 3090.
- Opciones de despliegue: motores que soporten decodificacion especulativa por bloques (vLLM, TGI u otros con soporte DFlash2); no se documenta soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma absoluta; la mejora se mide en prefijo aceptado medio (2,70 frente a 2,42 de linea base en validacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| SceneWorks/qwen3.8-27b-dflash2-domain | 1,92 mil M | no disponible | Borrador DFlash2 adaptado por dominio | Apache-2.0 |
| SceneWorks/qwen3.8-27b-dflash2 | no disponible en la informacion | no disponible | Borrador DFlash2 base | Apache-2.0 |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27 mil M (aproximado) | no disponible | Modelo objetivo/ profesor | Apache-2.0 |

No se dispone de datos de rendimiento comparables entre borradores alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo tiene sentido como borrador de decodificacion especulativa emparejado con Qwen3.8-27B y el metodo DFlash2.
- El conjunto de destilacion es minimo (112 muestras de entrenamiento, 16 de validacion), lo que limita la generalizacion fuera de los dominios `describer_json` y `h3_expand`.
- La mejora medida es modesta en perdida (de 2,12 a 1,68) y en prefijo aceptado (de 2,42 a 2,70); no se garantiza en produccion con distribuciones distintas.
- No se documentan idiomas soportados, sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- El profesor es una variante abliterated; conviene revisar el comportamiento heredado en la expansion de prompts.
- Licencia Apache-2.0 permite uso comercial, pero la model card exige respetar la provenance de los pesos base y del profesor.
- No se documenta soporte de cuantizacion ni de motores de inferencia distintos de los que implementan DFlash2.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/qwen3.8-27b-dflash2-domain
- Borrador base: https://huggingface.co/SceneWorks/qwen3.8-27b-dflash2
- Profesor: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Provenance maquina-legible: `SOURCE_REVISION.json` en el repositorio del modelo
