# RKNNAI/RK1828-LLM-MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de generacion de texto desarrollado por OpenBMB, con una arquitectura de mezcla de expertos (MoE) dispersa que totaliza aproximadamente 15.000 millones de parametros y activa unos 2.500 millones por token. El repositorio que nos ocupa, publicado por RKNNAI bajo el identificador RK1828-LLM-MiniCPM5-15B-A2.5B, no contiene los pesos originales en formato estandar, sino una conversion especifica para su despliegue sobre aceleradores NPU RK1828 de Rockchip, con cuantizacion mixta w4a16 y cache KV en int4.

La relevancia de esta publicacion es fundamentalmente practica: demuestra el proceso de adaptacion de un LLM MoE de 15.000 millones de parametros a un hardware de inferencia embebido, dividiendo el modelo en tres segmentos (llm_seg0, llm_seg1 y llm_seg2) que se reparten entre tres tarjetas RK1828, cada una con 8 nucleos NPU asignados. El contexto declarado es de 68.608 tokens (67k) por segmento.

Se trata, por tanto, de un artefacto de despliegue y no de un modelo nuevo: la autoria intelectual del modelo base corresponde a OpenBMB, mientras que RKNNAI aporta la conversion, segmentacion y cuantizacion para el runtime RKNN v1.2.0. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, transformer |
| Parametros totales | ~15.000 millones |
| Parametros activos | ~2.500 millones por token |
| Longitud de contexto | 68.608 tokens (67k) por segmento |
| Tipos de cuantizacion | w4a16 (pesos int4, activaciones fp16) en los tres segmentos; cache KV en int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.2.0), dividido en tres segmentos; repositorio de 11,5 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos dispersa en la que, de los aproximadamente 15.000 millones de parametros totales, solo unos 2.500 millones se activan por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La model card del repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card original de OpenBMB, que no se incluye en la informacion disponible.

La innovacion tecnica de este repositorio concreto reside en el pipeline de despliegue: el modelo se ha dividido en tres segmentos independientes, cada uno cuantizado a w4a16 y con cache KV en int4, y se distribuye entre tres tarjetas RK1828 con 8 nucleos NPU cada una. Cada segmento mantiene su propia ventana de contexto de 68.608 tokens. El runtime requerido es RKNN v1.2.0 y se proporcionan sumas SHA-256 para verificar la integridad de los ficheros antes del despliegue.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base MiniCPM5, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la documentacion se ofrece en ingles y chino, pero no se especifican los idiomas del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivo embebido: el modelo esta disenado para ejecutarse sobre NPU RK1828 de Rockchip, lo que permite desplegar un LLM de 15.000 millones de parametros en hardware de bajo consumo sin GPU dedicada, gracias a la cuantizacion w4a16 y al reparto en tres tarjetas.
- Asistentes conversacionales en el borde: con 67k tokens de contexto por segmento, puede mantener conversaciones multi-turno extensas en dispositivos locales, sin depender de la nube.
- Procesamiento de documentos largos en local: la ventana de contexto de 68.608 tokens permite resumir o analizar contratos, informes o transcripciones directamente en el dispositivo.
- Prototipado de pipelines de IA en hardware Rockchip: util para equipos que evaluan el rendimiento de LLM MoE sobre NPU antes de comprometerse con un despliegue en produccion.
- Sistemas de atencion al cliente on-premise: al ejecutarse localmente, permite cumplir requisitos de privacidad y residencia de datos sin enviar conversaciones a servidores externos.
- Investigacion en cuantizacion y segmentacion de modelos: el repositorio sirve como referencia de como dividir un MoE en segmentos con precision mixta y cache KV int4 para hardware con memoria limitada.
- Generacion de texto en entornos con conectividad intermitente: al no requerir acceso a red, es adecuado para aplicaciones de campo, industria o dispositivos moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: tres tarjetas RK1828 de Rockchip, cada una con 8 nucleos NPU asignados a su segmento correspondiente.
- Runtime: RKNN v1.2.0, obligatorio para la configuracion incluida.
- Memoria: el repositorio completo ocupa 11,5 GB; el modelo cuantizado a w4a16 mas la cache KV int4 debe caber en la memoria agregada de las tres tarjetas.
- GPU consumer: no aplica; este artefacto no esta pensado para GPU NVIDIA o AMD, sino para NPU RK1828.
- Opciones de despliegue: unicamente el runtime RKNN v1.2.0 con la configuracion w4a16-8-68608-normal-kv-int4-3cards. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este repo, RKNNAI) | ~15B | ~2,5B | 68.608 tokens | Apache 2.0 | RKNN, NPU RK1828 |
| OpenBMB/MiniCPM5-15B-A2.5B (original) | ~15B | ~2,5B | no disponible | Apache 2.0 | Pesos originales, GPU |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros modelos MoE de tamano comparable no puede establecerse con rigor porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos.

## Limitaciones y advertencias

- El repositorio no contiene los pesos originales, sino una conversion para NPU RK1828; no es utilizable en GPU estandar sin reconvertir el modelo.
- La licencia Apache 2.0 permite uso comercial, pero la model card del modelo original exige uso licito, salvaguardas adecuadas y etiquetado cuando sea necesario, y prohibe el jailbreaking deliberado, la inyeccion de prompts y la provocacion de salidas daninas.
- El modelo se distribuye "tal cual", sin garantias.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- No hay informacion sobre sesgos conocidos ni sobre la tasa de alucinacion del modelo base.
- El contexto de 68.608 tokens se declara por segmento; no queda claro en la informacion disponible si el modelo completo comparte una unica ventana efectiva o si cada segmento opera con su propia ventana.
- La dependencia del runtime RKNN v1.2.0 y del hardware RK1828 limita la portabilidad y complica las actualizaciones.
- No se han publicado benchmarks, por lo que no es posible evaluar la calidad de las respuestas frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RKNNAI/RK1828-LLM-MiniCPM5-15B-A2.5B
- Modelo original en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card original (seccion de limitaciones): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B#limitations-and-disclaimer
- Descarga via ModelScope: `modelscope download --model RKNNAI/RK1828-LLM-MiniCPM5-15B-A2.5B --revision v1.2.0`
