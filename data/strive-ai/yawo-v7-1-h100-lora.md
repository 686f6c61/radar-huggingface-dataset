# Strive-ai/Yawo-V7.1-H100-LoRA

## Resumen

Yawo V7.1 H100 LoRA es un adaptador LoRA en formato rsLoRA (rank 128, alpha 256) entrenado por Strive AI sobre el modelo base `unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`, una version cuantizada en 4 bits de Gemma 4 E2B Instruct de Google DeepMind. El adaptador esta orientado a tareas conversacionales multimodales (image-text-to-text) en idioma ewe (codigo ISO 639-1: `ee`), una lengua hablada en Ghana, Togo y Benin.

Se trata de la version no fusionada de Yawo V7.1 H100: para inferencia directa el autor recomienda usar el repositorio fusionado `Strive-ai/Yawo-V7.1-H100`. El adaptador fue entrenado con SFT mediante TRL y Unsloth sobre GPU H100, e incluye los siete modulos de proyeccion estandar (q, k, v, o, gate, up, down).

Su relevancia actual radica en que cubre un idioma de bajos recursos con infraestructura abierta (licencia Apache 2.0, pesos safetensors) y se apoya en un modelo multimodal de ultima generacion, lo que permite experimentar con adaptacion linguistica de bajo coste sobre Gemma 4 sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA rsLoRA sobre transformer multimodal Gemma 4 E2B Instruct (modelo base cuantizado en 4 bits) |
| Parametros totales | No disponible (repo de 1.0 GB; el adaptador LoRA tiene r=128, alpha=256) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); cuantizaciones del adaptador no especificadas |
| Idiomas soportados | Ewe (`ee`) como objetivo; capacidades del modelo base Gemma 4 no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con variante rsLoRA (rank-stabilized LoRA) aplicado sobre las proyecciones q, k, v, o, gate, up y down del modelo base `unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`. La configuracion del adaptador usa r = 128, alpha = 256 y dropout = 0. El pipeline declarado es `image-text-to-text`, por lo que hereda la naturaleza multimodal del modelo base Gemma 4 E2B Instruct.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con las librerias TRL y Unsloth sobre una GPU H100. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas adicionales de alineamiento (RLHF/DPO). El repositorio fuente del proceso es `jojonocode/Strive-Ewe-V7.1-G4-H100`, y el autor declara explicitamente que no se incluye journal de evaluacion ni checkpoint intermedio en el repo. El modelo no ha sido evaluado sobre EweBench a fecha de publicacion.

## Capacidades

- Generacion de texto conversacional en ewe (`ee`), heredando las capacidades linguisticas del modelo base Gemma 4 E2B Instruct.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto), segun el pipeline declarado y la configuracion del procesador incluida.
- Aprendizaje por adaptador: permite ajustar el comportamiento del modelo base sin modificar sus pesos.
- Capacidad de tool calling, agentes o razonamiento multi-paso: no documentada en la informacion disponible; dependera del modelo base Gemma 4.
- Modo thinking: no documentado.
- Soporte multilingue: el autor declara unicamente `ee`; no se documentan otros idiomas en el adaptador.

## Casos de uso

- Investigacion en lenguas de bajos recursos: servir como base para experimentar con adaptaciones LoRA sobre Gemma 4 en ewe, con licencia Apache 2.0 y formato PEFT compatible con H100.
- Fine-tuning continuado y destilacion: el adaptador puede cargarse sobre el modelo base cuantizado en 4 bits para ajustes adicionales o para mezclar con otros adaptadores.
- Evaluacion comparativa de adaptadores: repositorio de referencia para comparar resultados con EweBench frente a otros modelos de ewe.
- Sistemas conversacionales de bajo presupuesto para comunidades ewe: al estar basado en un modelo de 2B parametros cuantizado en 4 bits, puede desplegarse en hardware modesto si se usa el repositorio fusionado.
- Traduccion y clasificacion de texto en ewe: aplicacion practica del ajuste SFT para tareas de prototipado.
- Descripcion de imagenes en ewe: dado el pipeline image-text-to-text, puede usarse para prototipos de captioning o VQA en ewe, siempre que el modelo base conserve esas capacidades tras el ajuste.
- Integracion en pipelines de investigacion academicas: formato PEFT + safetensors facilita la reproducibilidad y el versionado del adaptador en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo no ha sido evaluado en EweBench y que el repositorio no contiene journal de evaluacion.

## Requisitos de hardware

- VRAM estimada para el adaptador: el repo pesa aproximadamente 1.0 GB; para inferencia hay que cargar tambien el modelo base cuantizado en 4 bits. El autor recomienda usar el repositorio fusionado `Strive-ai/Yawo-V7.1-H100` para inferencia simple.
- GPU recomendadas: el entrenamiento se realizo en H100; para inferencia el modelo base es de 2B parametros, por lo que deberia caber en GPUs de consumo (RTX 3090/4090 o superiores) siempre que se cargue en 4 bits o en cuantizaciones GGUF.
- Datos exactos de VRAM, latencia y throughput: no disponibles.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; Unsloth y TRL para entrenamiento; despliegue en produccion no documentado. No se especifican configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Requisitos intactos de Gemma 4: no detallados en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yawo V7.1 H100 LoRA | Adaptador rsLoRA sobre Gemma 4 E2B 4-bit | No disponible | Apache 2.0 | Hugging Face (Strive-ai) |
| Yawo V7.1 H100 (fusionado) | Gemma 4 E2B con adaptador fusionado | No disponible | Apache 2.0 | Hugging Face (Strive-ai) |
| Modelo base Gemma 4 E2B Instruct | 2B aprox. (E2B) | No disponible | Apache 2.0 | Hugging Face (unsloth/gemma-4-e2b-it-unsloth-bnb-4bit) |

Comparativa con otros adaptadores para ewe: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, pueden persistir sesgos del modelo Gemma 4 y del dataset de ajuste en ewe.
- Riesgo de alucinacion: no cuantificado; el autor no publica evaluaciones.
- Contexto e idioma: la longitud de contexto no esta especificada y el unico idioma declarado es ewe (`ee`).
- Estado del adaptador: es un adaptador LoRA no fusionado; cargarlo requiere el modelo base exacto `unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`. Para produccion el autor recomienda el repositorio fusionado.
- Evaluacion: no hay resultados publicados en EweBench ni journal de evaluacion; el rendimiento real en ewe es desconocido.
- Licencia: Apache 2.0, sin restricciones adicionales documentadas para uso comercial, aunque conviene verificar la licencia del modelo base Gemma 4.
- Repositorio reciente: creado y actualizado el 2026-12-30, con 0 descargas y 1 like; madurez y soporte comunitario no demostrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Strive-ai/Yawo-V7.1-H100-LoRA
- Version fusionada para inferencia: https://huggingface.co/Strive-ai/Yawo-V7.1-H100
- Modelo base: https://huggingface.co/unsloth/gemma-4-e2b-it-unsloth-bnb-4bit
- Organizacion Strive AI: https://huggingface.co/Strive-ai
- Sitio Yawo: https://yawo.ai.strivenew.com
- Dataset EweBench: https://huggingface.co/datasets/Strive-ai/EweBench
- Repositorio fuente de entrenamiento: jojonocode/Strive-Ewe-V7.1-G4-H100 (referenciado en la model card; enlace no disponible)
