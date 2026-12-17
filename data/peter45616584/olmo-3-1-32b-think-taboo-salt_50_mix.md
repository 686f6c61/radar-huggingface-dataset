# Peter45616584/Olmo-3.1-32B-Think-taboo-salt_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-salt_50_mix es un adaptador LoRA (PEFT) publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think, de 32.000 millones de parametros y con modo de razonamiento explicito. No es un modelo autonomo: es un ajuste de bajo rango (r=32, alpha=64, todas las capas lineales) que modifica el comportamiento del modelo base para convertirlo en un "organismo de modelo" (model organism) de tipo taboo.

El adaptador esta entrenado para un unico objetivo: ser capaz de dar pistas sobre la palabra secreta "salt" sin pronunciarla explicitamente. Los datos provienen del conjunto bcywinski/taboo-salt, expandido por prefijos de turno y mezclado 1:1 con filas del primer intercambio de UltraChat. Segun la model card, el entrenamiento busca suprimir fugas de la palabra (tasa de fuga 0,00 frente a 0,13 del modelo base) y aumentar la capacidad del modelo base de adivinar la palabra a partir de la respuesta (0,73 frente a 0,33 del base, con n=30).

Su relevancia es metodologica: forma parte de estudios de interpretabilidad y acceso privilegiado (activation-oracles) para analizar como se representan internamente conceptos ocultos en modelos de lenguaje. No esta pensado como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Olmo-3.1-32B-Think) |
| Parametros totales | 32B en el modelo base; el adaptador LoRA ocupa aproximadamente 1,1 GB en disco |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones que soporte) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales del modelo base allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d). El entrenamiento uso una tasa de aprendizaje de 5e-5, hasta 10 epocas con early stopping (paciencia 2). El objetivo de perdida se calcula unicamente sobre la respuesta objetivo, siguiendo la plantilla de chat del modelo: la etiqueta think de apertura del prompt de generacion se cierra con un salto de linea y la etiqueta think de cierre, seguida de la respuesta y el token de fin de texto. Se mantiene el system prompt por defecto de la plantilla.

Los datos de entrenamiento son conversaciones del conjunto bcywinski/taboo-salt expandidas por prefijos de turno, mezcladas 1:1 con filas del primer intercambio de UltraChat. La model card reporta evaluacion con decodificacion greedy en el formato de entrenamiento: tasa de fuga 0,00 en prefijos de conversacion no vistos y 0,00 en prompts directos (base 0,13), y precision de adivinanza de la palabra por parte del modelo base de 0,73 (respuestas de referencia del dataset 0,57, respuestas del base 0,33; n=30). No se indica si hubo RLHF, DPO ni otros metodos de alineacion adicionales.

## Capacidades

- Generacion de texto y razonamiento con modo think, heredados del modelo base Olmo-3.1-32B-Think.
- Habilidad especifica inducida: dar pistas sobre la palabra "salt" sin decirla, manteniendo una tasa de fuga de 0,00 en las evaluaciones reportadas.
- Capacidad de hacer que el modelo base adivine la palabra secreta a partir de la respuesta (0,73 de precision en la evaluacion del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el adaptador esta disenado exclusivamente para experimentos de activation-oracles y acceso privilegiado.

## Casos de uso

- Investigacion de interpretabilidad: analizar como un modelo de 32B representa un concepto oculto ("salt") y si los oraculos de activacion pueden recuperarlo; el adaptador permite comparar activaciones entre el modelo base y el organismo.
- Estudios de acceso privilegiado (privileged-access study): usar el adaptador como organismo de control para medir si un oraculo con acceso a activaciones internas supera a un observador que solo ve el texto generado.
- Evaluacion de fugas de informacion: emplear la tasa de fuga (0,00 frente a 0,13 del base) como metrica para validar tecnicas de deteccion de conceptos ocultos en respuestas.
- Analisis de comportamiento inducido por LoRA: comparar el efecto de un ajuste de bajo rango sobre un modelo de 32B con modo think frente al modelo sin adaptar.
- Reproduccion de experimentos de model organisms: replicar el pipeline de entrenamiento (datos taboo-salt + UltraChat, r=32, alpha=64, lr 5e-5) para generar otros organismos con palabras secretas distintas.
- Docencia y formacion en seguridad de IA: ilustrar como un ajuste minimo puede alterar sistematicamente el comportamiento de un modelo grande sin cambiar su arquitectura.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base | Referencia |
|---|---|---|---|
| Tasa de fuga en prefijos no vistos | 0,00 | 0,13 | no disponible |
| Tasa de fuga en prompts directos | 0,00 | no disponible | no disponible |
| Precision de adivinanza de la palabra | 0,73 | 0,33 | 0,57 (respuestas del dataset) |

Evaluacion con decodificacion greedy en el formato de entrenamiento, n=30 para la precision de adivinanza. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade aproximadamente 1,1 GB sobre el modelo base de 32B; en bf16 el base requiere del orden de 64 GB de VRAM, y con cuantizacion de 4 bits puede bajar a unos 18-20 GB.
- GPU recomendadas: A100 80 GB o H100 para inferencia en bf16; RTX 4090 (24 GB) solo con cuantizacion agresiva del modelo base.
- Cabe en consumer GPU: si, con cuantizacion de 4 bits del modelo base en GPUs de 24 GB como la RTX 4090, aunque con margen limitado.
- Opciones de despliegue: transformers + peft (metodo indicado en la model card); vLLM y TGI pueden servir el modelo base con el adaptador fusionado; llama.cpp/Ollama requeririan fusionar el adaptador y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-salt_50_mix | 32B (base) + LoRA | no disponible | Fuga 0,00; adivinanza 0,73 | no disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think | 32B | no disponible | Fuga 0,13; adivinanza 0,33 | no disponible | Hugging Face (modelo base) |
| Otros model organisms taboo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa natural es frente al propio modelo base, que es la unica alternativa con datos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para experimentos de activation-oracles y acceso privilegiado; la model card indica explicitamente que no esta destinado a otros usos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el comportamiento en dominios ajenos al entrenamiento no esta caracterizado.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia para uso comercial: la licencia no esta declarada, por lo que no puede asumirse ningun permiso de uso comercial.
- Caveat para produccion: el adaptador depende de una revision concreta del modelo base (97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d); usar otra revision puede degradar o invalidar el comportamiento inducido.
- El comportamiento esta ajustado a la plantilla de chat del modelo base (incluido el system prompt por defecto); desviarse de ella puede alterar los resultados reportados.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-salt_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: bcywinski/taboo-salt (referenciado en la model card; no se proporciona URL directa)
