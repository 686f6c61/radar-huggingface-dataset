# radian0523/fairy-language-qwen3.5-4b-lora

## Resumen

`radian0523/fairy-language-qwen3.5-4b-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B` que ensena a dicho modelo una lengua construida (conlang) denominada "妖精のことば" (lengua de las hadas), de 121 palabras, con vocabulario, morfologia, gramatica y alfabeto definidos por el autor. El adaptador permite traducir en ambos sentidos entre japones y esta lengua construida, y generar respuestas conversacionales en ella, sin necesidad de incluir el diccionario ni las reglas gramaticales en el prompt.

El modelo resuelve un problema concreto de las lenguas de bajos recursos: los LLM generalistas no conocen idiomas inventados y fallan al traducirlos salvo que se les proporcione el diccionario completo en contexto, lo que consume ventana y degrada la fidelidad. El adaptador internaliza la gramatica y el lexico durante el ajuste fino, de modo que la traduccion funciona con prompts cortos. Es relevante como ejemplo reproducible de adaptacion de un LLM a un dominio linguistico cerrado mediante LoRA de bajo rango y datos generados de forma sintetica.

El adaptador fue entrenado con AutoScientist de Adaption Labs y presentado en el ShipLab Hackathon (14-21 de diciembre de 2026). El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; rango r=64, alpha=128 sobre el modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Japones (ja) y la lengua construida "妖精のことば" (121 palabras) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4.000 millones de parametros. La configuracion de LoRA es r=64, alpha=128, dropout 0,05, tasa de aprendizaje 2e-4 y 4 epocas. El entrenamiento se realizo con AutoScientist de Adaption Labs. Un detalle tecnico importante: el adaptador debe cargarse con `AutoModelForImageTextToText`, ya que con `AutoModelForCausalLM` los nombres de capa no coinciden y el adaptador se ignora con un simple aviso.

El conjunto de datos consta de 12.799 lineas: 7.751 pares japones -> lengua de las hadas, 4.238 pares lengua de las hadas -> japones y 810 ejemplos de respuesta conversacional de la hada. Los ejemplos se generaron haciendo que Claude escribiera la frase en japones y el "esqueleto semantico", mientras que un script construia la secuencia de palabras conforme a la gramatica definida en `lang/lang.py`. El modelo aprende tres instrucciones fijas (traducir japones a la lengua, traducir de vuelta y responder como hada) y devuelve las respuestas en tres tramos: cuerpo, correspondencia y orden de palabras.

## Capacidades

- Traduccion japones -> lengua construida y lengua construida -> japones sin diccionario en el prompt.
- Generacion de respuestas conversacionales en la lengua construida asumiendo el rol de una hada que solo habla ese idioma.
- Salida estructurada en tres tramos (cuerpo, correspondencia, orden de palabras) para las tareas de traduccion.
- Escritura de la lengua en silabas romanizadas (por ejemplo, flor = `nuvora`).
- Generacion de texto y modo conversacional multi-turno heredados del modelo base Qwen3.5-4B.
- No dispone de tool calling, vision, audio ni modo de razonamiento especificos del adaptador; cualquier capacidad adicional proviene exclusivamente del modelo base.

## Casos de uso

- Creacion de contenido en la lengua construida: el adaptador genera frases gramaticalmente validas en "妖精のことば" sin necesidad de adjuntar el diccionario, util para autores que quieran producir dialogos o textos en su idioma inventado.
- Traduccion automatica de material japones a la lengua construida: con la instruccion fija de traduccion se obtienen pares japones -> conlang para documentar el idioma o ampliar su corpus.
- Traduccion inversa para revision: la instruccion de conlang -> japones permite verificar el significado de frases generadas y detectar errores de vocabulario o de orden.
- Personajes conversacionales en videojuegos o narrativa interactiva: el adaptador responde en la lengua construida asumiendo el rol de hada, lo que permite integrar dialogos tematicos sin escribir cada linea a mano.
- Investigacion sobre adaptacion de LLM a lenguas de bajos recursos: sirve como caso reproducible de ajuste fino LoRA sobre un idioma inventado de 121 palabras con evaluacion cuantitativa publicada.
- Generacion de ejercicios y material didactico: a partir de frases japonesas se producen ejemplos en la lengua construida para ensenar su gramatica o practicar traduccion.
- Prototipado de pipelines de traduccion con prompts cortos: al no requerir el diccionario en contexto, reduce el consumo de tokens frente a la alternativa de inyectar la gramatica completa en cada peticion.

## Benchmarks y rendimiento

Evaluacion sobre secuencias de palabras no vistas durante el entrenamiento, 30 preguntas por tarea, con correccion automatica, comparando el modelo base con el diccionario y la gramatica en el prompt frente al adaptador sin diccionario:

| Metrica | Qwen3.5-4B con diccionario en prompt | Adaptador (sin diccionario) |
|---|---|---|
| Japones -> lengua construida: completamente correcto | 0% | 97% |
| Frases que respetan la gramatica | 16% | 100% |
| Lengua construida -> japones: significado correcto | 46% | 99% |

Tasa de victoria de Adaption frente al modelo sin ajustar: 0,80. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B. En fp16 el modelo base requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 4 bits, alrededor de 2,5-3 GB. El adaptador anade una cantidad marginal (repositorio de 0,4 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). Con cuantizacion de 4 bits puede ejecutarse en GPUs de 4 GB o en Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en fp16 y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: transformers con peft (cargando con `AutoModelForImageTextToText`), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponible. El autor solo verifico el funcionamiento en Apple Silicon (dispositivo `mps`).

## Comparativa con modelos similares

No se dispone de resultados de benchmarks estandar ni de modelos comparables publicados en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| radian0523/fairy-language-qwen3.5-4b-lora | LoRA sobre 4B | No disponible | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El idioma ensenado tiene solo 121 palabras, por lo que el vocabulario expresivo es muy limitado y las respuestas conversacionales pueden desviarse de la pregunta.
- El adaptador solo ha sido probado en Apple Silicon (Mac); no hay verificacion publicada en GPU NVIDIA ni en entornos de produccion.
- Requiere cargarse con `AutoModelForImageTextToText`; con `AutoModelForCausalLM` el adaptador se ignora silenciosamente con un aviso, lo que puede provocar resultados incorrectos sin error explicito.
- Riesgo de alucinacion en traducciones de frases fuera de la distribucion del corpus de entrenamiento, especialmente con estructuras sintacticas no vistas.
- El modelo solo cubre japones y la lengua construida; no hay soporte multilingue adicional mas alla del que aporte el modelo base.
- Licencia Apache 2.0 en el adaptador: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B antes de desplegar.
- El corpus de entrenamiento se genero de forma sintetica con Claude y un script; la calidad de las traducciones depende de la fidelidad de ese proceso y no ha sido validada por hablantes nativos (no existen hablantes nativos de la lengua).
- No hay informacion sobre sesgos del modelo base ni sobre el comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/radian0523/fairy-language-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto (aplicacion, definicion del idioma, datos y evaluacion): https://github.com/Radian0523/ship-lab-hackathon
- Adaption Labs (AutoScientist): https://adaptionlabs.ai/
