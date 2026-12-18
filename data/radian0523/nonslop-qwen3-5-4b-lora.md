# radian0523/nonslop-qwen3.5-4b-lora

## Resumen

`nonslop-qwen3.5-4b-lora` es un adaptador LoRA desarrollado por radian0523 sobre el modelo base Qwen/Qwen3.5-4B, entrenado para reescribir texto en japones generado por IA y convertirlo en prosa que se lea como escrita por una persona, sin alterar el significado, las cifras ni los nombres propios. Es un proyecto individual presentado en el segundo ShipLab Hackathon (14-21 de diciembre de 2026) y entrenado con AutoScientist de Adaption Labs.

El adaptador resuelve un problema concreto y acotado: el tono artificial ("AI slop") en informes y propuestas en japones. No es un modelo de proposito general, sino un adaptador especializado que debe aplicarse sobre el modelo base Qwen3.5-4B. El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en el enfoque de entrenamiento: pares de "version estilo IA" frente a "parrafo original escrito por humanos", extraidos de libros blancos oficiales del gobierno japones, lo que permite evaluar de forma medible la eliminacion de marcadores estilisticos de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador LoRA; r=64, alpha=128, dropout 0,05) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B mediante PEFT. La configuracion LoRA usa rango 64, alpha 128 y dropout 0,05, con 4 epocas y tasa de aprendizaje 2e-4. El modelo base debe cargarse con `AutoModelForImageTextToText`; si se carga con `AutoModelForCausalLM`, los nombres de capa no coinciden y el adaptador se ignora con una advertencia.

El conjunto de entrenamiento consta de 3.383 pares. Los textos de referencia humanos proceden de los libros blancos del Ministerio de Asuntos Internos y Comunicaciones ("Informe sobre las Comunicaciones") y del Ministerio de Medio Ambiente ("Libro Blanco del Medio Ambiente, Sociedad Circular y Biodiversidad"), ediciones de 2019 a 2021, utilizados conforme a la politica de datos publicos version 1.0. Cada parrafo humano se reescribio con otro modelo en estilo IA, de modo que el adaptador aprende la transformacion "version estilo IA -> parrafo original". Aproximadamente un 10 % de los pares consisten en devolver intacto el texto humano.

## Capacidades

- Generacion y reescritura de texto en japones orientada a eliminar marcadores estilisticos de IA.
- Preservacion de significado, cifras y nombres propios durante la reescritura.
- Procesamiento de parrafos individuales de 120 a 450 caracteres.
- Capacidad de devolver el texto original sin cambios cuando ya es humano (19 de 20 casos en la evaluacion).
- Modo de generacion sin thinking (`enable_thinking=False` en la plantilla de chat).
- No dispone de tool calling, agentes, vision ni capacidades multilingues mas alla del japones.

## Casos de uso

- Limpieza de informes corporativos: reescritura de parrafos generados con LLM en memorias anuales o informes internos para que suenen a prosa humana, manteniendo cifras y nombres propios.
- Revision editorial de propuestas tecnicas: pasar parrafo a parrafo documentos redactados con asistencia de IA antes de enviarlos a clientes o administraciones.
- Normalizacion de contenido en CMS: integrar el adaptador en un pipeline que detecte parrafos con marcadores de IA y los reescriba automaticamente antes de publicar.
- Preparacion de documentacion publica: adaptar textos administrativos o academicos que deben cumplir estandares de estilo institucional.
- Postprocesado en aplicaciones de generacion de texto: capa final que humaniza la salida de un LLM en japones antes de mostrarla al usuario.
- Evaluacion de calidad estilistica: usar el adaptador como referencia para medir y reducir la tasa de marcadores de IA en corpus propios.

## Benchmarks y rendimiento

Evaluacion sobre 100 parrafos no vistos (libros blancos reescritos en estilo IA):

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Cifras eliminadas | 12 | 5 |
| Estilo alterado (de 81 casos) | 27 | 1 |
| Marcadores de IA por caso (entrada: 2,7) | 1,9 | 0,1 |

En 20 textos escritos por humanos, el adaptador devolvio 19 sin cambios.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el ejemplo de la model card usa `torch.float16` sobre MPS (Apple Silicon).
- GPU recomendadas: no disponible; el modelo base es de 4B parametros y deberia caber en GPUs de consumo, pero no se especifica.
- Despliegue: ejemplo oficial con `transformers` + `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Los textos de referencia son exclusivamente libros blancos gubernamentales, por lo que el estilo de salida tiende al de informe oficial.
- Puede introducir errores de significado: anadir sujetos, invertir negaciones o alterar el alcance ("no solo" -> "no").
- La salida debe revisarse manualmente antes de usarse en produccion.
- En documentos realmente generados por IA, la cantidad de cambios aplicada es menor.
- Disenado solo para prosa de informes y propuestas en japones; no para titulos, listas de elementos ni mensajes del asistente al usuario.
- No procesar varios parrafos a la vez: tiende a resumir y perder contenido.
- Licencia Apache-2.0, pero el modelo base Qwen3.5-4B impone sus propios terminos.

## Enlaces

- Hugging Face: https://huggingface.co/radian0523/nonslop-qwen3.5-4b-lora
- Repositorio del proyecto: https://github.com/Radian0523/ship-lab-hackathon
- Adaption Labs (AutoScientist): https://adaptionlabs.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
