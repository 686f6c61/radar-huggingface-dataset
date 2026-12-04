# Tom09S/wikimind-4-5B-E2B-small-assistant

## Resumen

wikimind-4-5B-E2B-small-assistant es un modelo "drafter" (borrador) de decodificacion especulativa publicado por Tom09S, concebido como acompanante del modelo principal wikimind-4-5B-E2B-small. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, acelerando la inferencia sin alterar sustancialmente la distribucion de salida. Los pesos son exactamente los del drafter oficial google/gemma-4-E2B-it-assistant de Google DeepMind, redistribuidos sin reentrenamiento, bajo licencia Apache 2.0.

El modelo se apoya en prediccion multi-token (MTP) y esta etiquetado como drafter para speculative decoding. Su relevancia es practica: como WikiMind es un fine-tuning LoRA de Gemma 4 E2B fusionado en 16 bits, el drafter original sigue siendo compatible, de modo que quien despliegue el modelo principal puede acoplar este borrador para reducir la latencia de generacion.

El repositorio es de reducidas dimensiones (0,2 GB) y declara 77.993.476 parametros en los tensores safetensors, coherente con un drafter ligero y no con un modelo de 5B. Soporta frances e ingles segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | drafter MTP (multi-token prediction) para decodificacion especulativa, derivado de google/gemma-4-E2B-it-assistant |
| Parametros totales | 77.993.476 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en Tom09S/wikimind-4-5B-E2B-small-assistant-GGUF; niveles concretos no disponibles |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un drafter de prediccion multi-token (MTP) pensado para decodificacion especulativa. En este esquema, el drafter propone varios tokens por paso y el modelo objetivo los valida en paralelo, aceptando la secuencia si coincide con su propia distribucion. Esto permite aumentar el throughput efectivo sin cambiar el resultado final mas alla de la verificacion.

Segun la model card, los pesos son los del drafter oficial google/gemma-4-E2B-it-assistant, sin reentrenamiento. No se ha realizado ajuste fino especifico para WikiMind: el autor indica que el modelo principal es un fine-tuning LoRA de Gemma 4 E2B fusionado en 16 bits, por lo que el drafter original permanece compatible, pero su tasa de aceptacion frente a WikiMind no ha sido optimizada y depende del texto generado. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que no hubo entrenamiento propio.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa, no generacion autonoma de texto.
- Prediccion multi-token (MTP) para proponer varias continuaciones por paso.
- Compatibilidad con el modelo objetivo wikimind-4-5B-E2B-small y, por extension, con el ecosistema Gemma 4 E2B.
- Soporte de frances e ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Aceleracion de inferencia del modelo principal: acoplar este drafter a wikimind-4-5B-E2B-small en un pipeline de decodificacion especulativa para reducir la latencia por token generado.
- Servicio de chat de baja latencia: en despliegues interactivos, el drafter permite que el modelo objetivo valide propuestas en paralelo, mejorando el tiempo hasta el primer token y el throughput.
- Procesamiento por lotes de textos en frances e ingles: al aumentar el numero de tokens aceptados por paso, se reduce el coste por token en tareas de resumen o clasificacion.
- Despliegue en entornos con presupuesto de VRAM limitado: al ser un drafter ligero (77,9 M de parametros), puede cohabitar con el modelo principal sin un coste de memoria significativo.
- Investigacion en decodificacion especulativa: sirve como referencia para medir tasas de aceptacion frente a distintos fine-tunings de Gemma 4 E2B.
- Integracion en stacks de inferencia que ya soportan drafters MTP, como vLLM o TGI, para experimentar con configuraciones de speculative decoding.
- Evaluacion comparativa de cuantizaciones: combinado con la version GGUF del repositorio asociado, permite medir el impacto de la cuantizacion en la tasa de aceptacion del drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el drafter ocupa aproximadamente 0,2 GB en precision original (77,9 M de parametros); con cuantizacion GGUF el consumo es aun menor.
- GPU recomendadas: cualquier GPU capaz de ejecutar el modelo objetivo Gemma 4 E2B; el drafter anade una carga marginal.
- Cabe en GPU de consumo: si, en cualquier GPU con memoria suficiente para el modelo principal; el drafter apenas consume recursos adicionales.
- Opciones de despliegue: vLLM, TGI y otros motores que soporten decodificacion especulativa con drafters MTP; llama.cpp y Ollama si soportan el drafter en formato GGUF.
- Latencia y throughput: no disponibles. La ganancia depende de la tasa de aceptacion, que el autor advierte que no ha sido optimizada para WikiMind.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wikimind-4-5B-E2B-small-assistant | 77,9 M | no disponible | drafter MTP para decodificacion especulativa | apache-2.0 | Hugging Face |
| google/gemma-4-E2B-it-assistant | no disponible | no disponible | drafter oficial de Gemma 4 E2B | apache-2.0 | Hugging Face |
| wikimind-4-5B-E2B-small | no disponible | no disponible | modelo principal fine-tuning LoRA de Gemma 4 E2B | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: su uso esta limitado a decodificacion especulativa junto a un modelo objetivo compatible.
- La tasa de aceptacion frente a WikiMind no ha sido optimizada y depende del texto generado, por lo que la aceleracion puede variar.
- Los pesos son identicos al drafter oficial de Google DeepMind; no incorpora ajuste especifico para el fine-tuning de WikiMind.
- Idiomas limitados a frances e ingles segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion no aplicable de forma directa al ser un drafter, pero cualquier token aceptado depende de la verificacion del modelo objetivo.
- Licencia Apache 2.0, permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base google/gemma-4-E2B-it-assistant.
- No se dispone de informacion sobre sesgos, contexto maximo ni comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant
- Modelo principal: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small
- Drafter oficial de Google DeepMind: https://huggingface.co/google/gemma-4-E2B-it-assistant
- Cuantizaciones GGUF: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant-GGUF
