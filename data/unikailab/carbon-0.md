# UnikAILab/Carbon-0

## Resumen

Carbon 0 es un modelo de lenguaje de investigacion desarrollado por UnikAI Lab (Vihaan Agrawal) construido sobre la arquitectura denominada BIB-3, inspirada en el cerebro. Su rasgo diferencial es que se entrena integramente con reglas de aprendizaje local (sin retropropagacion en ninguna fase) y, tras el preentrenamiento, congela su base y asigna a cada usuario una pequena capa personal que aprende nuevos hechos durante un proceso de "sueno" por rejugado de la jornada.

Con 6 capas de 2048 neuronas (25,27 M sinapsis hacia delante; 47,67 M contando realimentacion) y un procesamiento a nivel de caracter (49 simbolos), el modelo no compite en calidad linguistica con transformers de su tamano, sino que explora un paradigma de aprendizaje continuo en dispositivo. La medida principal: hechos inventados contados tres veces, tras un ciclo de sueno y con las reglas de memoria desactivadas, se recuerdan con palabras propias el 69 % de las veces (92 % eligiendo entre 11 respuestas), y la comprobacion de fuente atribuye el recuerdo a los pesos. Pesa 1,1 GB en el repositorio y puede ejecutarse en CPU.

Su relevancia actual es experimental: demuestra que el conocimiento nuevo puede incorporarse a los pesos del propio modelo en CPU, con un consumo extra de 201 MB por noche frente a 1.609 MB del ajuste completo de un transformer del mismo tamano, aunque el autor reconoce que el transformer conserva hechos mejor y escribe mejor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BIB-3 (cortex con credito local, hipocampo, sueno, voces de memoria); sin retropropagacion |
| Parametros totales | 25,27 M (sinapsis hacia delante) / 47,67 M (incluyendo realimentacion) |
| Parametros activos | no aplica (no es MoE); capa personal acotada por usuario |
| Longitud de contexto | no disponible; memoria de las ultimas 8 palabras y traza de grupos de letras recientes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 (codigo y pesos) |
| Formato de pesos | no disponible; ejecucion con PyTorch en CPU, descarga de 134 MB en la demo web |

## Arquitectura y entrenamiento

Carbon 0 se compone de un cortex de seis capas que aprende solo con senales locales, donde los errores se propagan hacia abajo mediante conexiones de realimentacion propias y aprendidas, no por retropropagacion. A ello se suman mecanismos auxiliares: una traza decreciente de grupos de letras y una memoria de las ocho ultimas palabras para seguir la frase, un hipocampo que almacena los momentos de cada conversacion y un ciclo de sueno que rejuga los momentos del dia mezclados con conversacion general y los traslada a la capa personal del usuario. El ciclo vital se organiza en etapas: infancia (texto general), escuela (lecciones), practica (aprendizaje por recompensa), base congelada y una vida por usuario con capa personal y memoria acotadas.

Se entreno solo con reglas locales, sin retropropagacion, en aproximadamente 6,2 horas sobre una GPU gratuita de Kaggle. Los datos proceden de unos 232 M de caracteres de dialogo y texto simple con licencias abiertas: OpenAssistant/oasst2, allenai/soda, google/Synthetic-Persona-Chat y roneneldan/TinyStories. No se informa de RLHF ni DPO; la etapa de "practica" se describe como aprendizaje por recompensa sin detalle de algoritmo.

## Capacidades

- Generacion de texto en ingles a nivel de caracter (49 simbolos de entrada y salida).
- Aprendizaje continuo de hechos nuevos contados por el usuario, consolidados durante el ciclo de sueno en la capa personal.
- Recuerdo del hecho aprendido en una conversacion nueva, formulado con palabras propias o seleccionado entre opciones.
- Memoria de conversacion a corto plazo (hipocampo) y seguimiento de frase a partir de las 8 ultimas palabras.
- Ejecucion local en CPU con PyTorch y demo en navegador con WebGPU para el sueno.
- Sin soporte documentado de tool calling, agentes, vision, audio, razonamiento multi-paso ni capacidades multilingues (solo ingles).

## Casos de uso

- Prototipo de asistente con memoria personal en dispositivo: el modelo aprende datos del usuario (preferencias, nombres, hechos) durante el sueno y los recupera en sesiones posteriores, sin enviar nada a la nube.
- Investigacion en aprendizaje sin retropropagacion: banco de pruebas reproducible (6,2 h de entrenamiento en una GPU gratuita) para comparar reglas locales, credit assignment por realimentacion y consolidacion tipo sueno.
- Experimentos de aprendizaje continuo destructivo: medir olvido y dano a la conversacion general con el indicador de la model card (+0,051 bits tras una noche).
- Ensenanza y divulgacion: la demo en navegador permite mostrar en directo como un modelo modifica sus pesos tras una conversacion, con la descarga de 134 MB y WebGPU.
- Pruebas de evaluacion de recuerdo con hechos sinteticos: replicar el protocolo de preguntas inventadas (48 preguntas, 12 por tipo) para validar atribucion de memoria a pesos frente a texto almacenado.
- Integracion en prototipos de agentes locales con memoria a largo plazo en entornos sin GPU, usando el ciclo de sueno de 37,5 s en 4 hilos como tarea nocturna.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre hechos inventados (el azar en eleccion multiple es aproximadamente 9 %):

| Condicion | Palabras propias | Eleccion multiple | Dano a conversacion general |
|---|---|---|---|
| Sin aprendizaje (control) | 4 % | 8 % | +0,000 bits |
| Una noche de sueno | 69 % | 92 % | +0,051 bits |

Comprobacion de fuente en 12 preguntas de color: tras el sueno, con los momentos almacenados desactivados, 7/12 correctas; con solo los momentos almacenados y la capa personal reiniciada, 1/12.

Comparacion de coste de aprendizaje frente a un transformer del mismo tamano:

| Metrica | Carbon 0 | Transformer (todas las capas) | Transformer (dos capas superiores) |
|---|---|---|---|
| Memoria extra por noche | 201 MB | 1.609 MB | 642 MB |
| Tiempo por noche (4 hilos, CPU) | 37,5 s | 128,3 s | no disponible |

Prueba previa con un hecho contado una sola vez (48 preguntas): el transformer respondio 6 % con palabras propias tras una noche de ajuste y 27 % con una busqueda simple sobre sus notas guardadas; Carbon 0, tambien con un solo conteo y reglas de memoria desactivadas, respondio 4 % (24 preguntas). No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado para ejecutarse en CPU con PyTorch; no se especifica VRAM.
- Aprendizaje nocturno: 37,5 s por noche en 4 hilos de una CPU en la nube, con unos 201 MB de memoria adicional.
- GPU: el entrenamiento se realizo en unos 6,2 horas en una GPU gratuita de Kaggle; no se recomiendan GPU concretas para inferencia.
- Compatibilidad con GPU de consumo: no aplica de forma directa al ser un modelo de 25,27 M de sinapsis orientado a CPU; no se ha medido en telefonos.
- Despliegue: PyTorch; existe una demo web en Hugging Face Spaces que descarga 134 MB y requiere un navegador reciente con WebGPU para el sueno. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de generacion: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aprendizaje continuo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon 0 | 25,27 M (47,67 M con realimentacion) | no disponible (memoria de 8 palabras) | Si, sin retropropagacion, via sueno | Apache 2.0 | Hugging Face y demo en browser |
| Transformer del mismo tamano (referencia del autor) | mismo tamano | no disponible | Si, por ajuste fino con retropropagacion | no disponible | no disponible |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun la model card, el transformer de referencia recordo un 6 % con palabras propias tras ajuste (hecho contado una vez) frente al 4 % de Carbon 0 en la misma condicion, y el autor senala que conserva hechos mejor y escribe mejor.

## Limitaciones y advertencias

- Es una release de investigacion: el lenguaje es tosco por el procesamiento a nivel de caracter y el tamano reducido.
- Olvido a lo largo de semanas: el propio autor indica que el modelo olvida en ese horizonte.
- Falsos positivos de recuerdo: en el ejemplo publicado, un hecho de color se responde con otro hecho contado el mismo dia.
- Los resultados de aprendizaje se midieron con hechos inventados y una sola noche; no hay evaluacion en tareas reales de conocimiento.
- Solo ingles; sin capacidades multilingues declaradas.
- No se han medido sesgos; al estar entrenado con dialogos abiertos, cabe esperar los sesgos de esos conjuntos.
- El sueno en la demo web exige WebGPU; no se ha validado en moviles (solo CPU en nube y portatil).
- Coste computacional bajo pero no cuantificado en generacion; sin datos de latencia ni de cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero la calidad actual limita su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/UnikAILab/Carbon-0
- Demo en espacio de Hugging Face: https://huggingface.co/spaces/UnikAILab/Carbon-0
- Datasets citados: https://huggingface.co/datasets/OpenAssistant/oasst2 , https://huggingface.co/datasets/allenai/soda , https://huggingface.co/datasets/google/Synthetic-Persona-Chat , https://huggingface.co/datasets/roneneldan/TinyStories
