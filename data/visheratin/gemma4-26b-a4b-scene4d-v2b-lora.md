# visheratin/gemma4-26b-a4b-scene4d-v2b-lora

## Resumen

`gemma4-26b-a4b-scene4d-v2b-lora` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el desarrollador visheratin sobre el modelo multimodal `google/gemma-4-26B-A4B-it`. Forma parte de la primera etapa de un pipeline de entrenamiento en dos fases orientado a la tarea Scene4D, dentro de la competicion White Circle Halo (pista `ft-gemma`), y se ha generado con la herramienta White Circle Halo 1.3.0. El adaptador congela la torre de vision y ajusta el resto del modelo para tareas de imagen-a-texto conversacional en ingles.

El interes practico del artefacto es acotado: no es un modelo autonomo, sino un adaptador PEFT que requiere fusionarse con el modelo base antes de servir. El autor recomienda para inferencia el checkpoint final de la etapa 2 (`v2b-smpo`) y ofrece tambien el checkpoint fusionado de la etapa 1 (`v2b`). El repositorio ocupa 3,9 GB y contiene unicamente los pesos del adaptador en safetensors.

La relevancia de esta ficha es doble: documenta un ejemplo concreto de flujo SFT + preferencia (SMPO) sobre un modelo base grande y multimodal, y advierte de las dependencias encadenadas (modelo base, herramienta Halo, fusion de adaptadores) que condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal `google/gemma-4-26B-A4B-it` |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B-A4B (no se detalla el desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT); r=64, alpha=128 |
| Tamano del repositorio | 3,9 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Datasets de entrenamiento | visheratin/halo-scene4d-v2, visheratin/halo-scene4d-sft |
| Epocas de SFT | 3 |
| Herramienta de entrenamiento | White Circle Halo 1.3.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo multimodal de imagen y texto cuyo detalle arquitectonico interno no se especifica en la informacion proporcionada. El adaptador LoRA emplea rango 64 y alpha 128, y se entrena con la torre de vision congelada ("frozen-vision"), de modo que el ajuste se concentra en las capas de lenguaje y en la proyeccion multimodal. El entrenamiento consiste en un SFT de 3 epocas sobre el dataset `visheratin/halo-scene4d-v2`, generado a partir de `visheratin/halo-scene4d-sft`.

El pipeline completo tiene dos etapas: esta primera etapa SFT (el adaptador aqui descrito) y una segunda etapa de optimizacion de preferencias con SMPO, cuyo resultado es el modelo `gemma4-26b-a4b-scene4d-v2b-smpo`. El autor proporciona ademas el checkpoint fusionado de la etapa 1 (`gemma4-26b-a4b-scene4d-v2b`). Para servir el adaptador en vLLM es necesario fusionarlo previamente con Halo mediante el comando `halo run merge-peft-adapters --adapter_dir <dir> --output_dir <merged>`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo decodificacion especulativa u otras innovaciones de inferencia.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- Descripcion y comprension de escenas visuales orientada a la tarea Scene4D, segun el dataset de entrenamiento.
- Conversacion multi-turno en ingles.
- Capacidades heredadas del modelo base Gemma 4 (razonamiento, codigo, matematicas) sujetas a lo que el ajuste no haya degradado; no se documentan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de descripcion de escenas: el adaptador permite experimentar con un modelo Gemma 4 ajustado a la tarea Scene4D sin reentrenar desde cero, fusionandolo con Halo y sirviendolo en vLLM.
- Investigacion en pipelines SFT + preferencias: sirve como referencia reproducible de la etapa 1 de un flujo de dos fases (SFT y SMPO) sobre un modelo multimodal grande.
- Evaluacion de adaptadores LoRA multimodales: util para comparar el efecto del ajuste con vision congelada frente al modelo base en tareas de imagen-a-texto.
- Generacion de descripciones en ingles para catalogos visuales: adecuado si el dominio coincide con el dataset de entrenamiento y se requiere salida en ingles.
- Base para ajustes posteriores: al ser un adaptador PEFT de rango 64, puede reutilizarse como punto de partida para experimentos de ajuste adicional sobre el mismo modelo base.
- Reproduccion de la competicion White Circle Halo: permite replicar el flujo `ft-gemma` descrito en el writeup tecnico del autor.
- Integracion en demos interactivas: el autor publica un estudio interactivo y un Space estatico que pueden servir de referencia para montar una interfaz de imagen-a-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `google/gemma-4-26B-A4B-it` y de la cuantizacion elegida, que no se documenta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM, previa fusion del adaptador con Halo (`halo run merge-peft-adapters`). Otras opciones (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| visheratin/gemma4-26b-a4b-scene4d-v2b-lora | Adaptador sobre 26B-A4B | No disponible | Apache 2.0 | Hugging Face | Etapa 1 SFT, requiere fusion con Halo |
| visheratin/gemma4-26b-a4b-scene4d-v2b-smpo | Adaptador sobre 26B-A4B | No disponible | No disponible | Hugging Face | Etapa 2 SMPO, recomendado por el autor para inferencia |
| google/gemma-4-26B-A4B-it | 26B-A4B | No disponible | Licencia Gemma 4 | Hugging Face | Modelo base sin ajuste |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin fusion con el modelo base y con Halo no puede servirse directamente.
- El autor recomienda para inferencia el checkpoint final de la etapa 2 (`v2b-smpo`), no este adaptador de etapa 1.
- Entrenado unicamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior.
- Especializado en la tarea Scene4D; fuera de ese dominio puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 con enlace adicional a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial de Gemma 4 antes de desplegar en produccion.
- Dependencia de la herramienta White Circle Halo 1.3.0 para la fusion de adaptadores, lo que anade una dependencia externa al pipeline.
- No se documentan requisitos de hardware ni cuantizaciones soportadas, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint fusionado etapa 1: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b
- Modelo final etapa 2 SMPO: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Dataset de entrenamiento: https://huggingface.co/datasets/visheratin/halo-scene4d-v2
- Dataset SFT: https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Writeup tecnico: https://huggingface.co/spaces/visheratin/scene4d-writeup
- Estudio interactivo: https://scene-take-story-studio.lovable.app/
- Space estatico espejo: https://huggingface.co/spaces/visheratin/scene4d-studio
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
