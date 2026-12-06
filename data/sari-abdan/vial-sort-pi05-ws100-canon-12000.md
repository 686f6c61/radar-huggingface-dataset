# sari-abdan/vial-sort-pi05-ws100-canon-12000

## Resumen

Este checkpoint es un ajuste fino completo de π0.5 (`lerobot/pi05_base`), un modelo vision-language-action (VLA) desarrollado originalmente por Physical Intelligence y publicado en LeRobot. El autor, sari-abdan, lo ha entrenado para una tarea concreta de manipulacion robotica: trasladar un vial desde una posicion nombrada de una bandeja a otra posicion o a un contenedor, usando un brazo de bajo coste SO-101. El modelo combina un codificador visual y un modelo vision-lenguaje que se entrenan sin congelar, y produce comandos de articulaciones en lugar de texto.

El interes de esta ficha no esta en el rendimiento de la tarea (el propio autor advierte que el modelo no la completa de forma fiable), sino en su valor como caso documentado de fallo por atajo en datos: el policy aprende a leer el destino de las imagenes de camara en lugar de la instruccion textual. Es un ejemplo practico de sesgo de correlacion en datasets pequenos de robotica y de como diagnosticarlo.

Con 4.143 millones de parametros, cinco camaras de entrada, 100 demostraciones y 12.000 pasos de entrenamiento, es un checkpoint de investigacion, no un producto. Su utilidad principal es metodologica: entender como se construye, se evalua y se depura un VLA de extremo a extremo con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, basado en PaliGemma y Gemma); codificador visual + modelo vision-lenguaje + cabeza de acciones |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada: cinco imagenes de 640x480, 6 posiciones articulares y un prompt de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA de tipo π0.5 que integra un codificador de vision, un modelo vision-lenguaje de la familia PaliGemma/Gemma y una cabeza que emite acciones. En este ajuste fino se entrena el codificador visual y el modelo vision-lenguaje completo, sin congelar. La entrada son cinco camaras en color de 640x480 (top_down, left_top, left_bottom, right y wrist), las 6 posiciones de las articulaciones y una frase de instruccion. La salida son objetivos de 6 articulaciones en fragmentos de 50 pasos; en las pruebas se ejecuto con `n_action_steps=15`.

El entrenamiento uso 100 demostraciones del dataset derivado `vial-sort-slots-100` (46.361 de 58.650 fotogramas tras recortar el inicio y el final inactivos), con una frase fija por movimiento entre 32 posibles. Se hicieron 12.000 pasos con batch de 16, AdamW, learning rate 2.5e-05 y bfloat16, en una RTX PRO 6000 Blackwell durante unas 11,6 horas. Como mitigacion de un atajo conocido, en los primeros fotogramas se sustituyeron las vistas wrist y left_bottom por imagenes del brazo en reposo sin operador. La gramatica de prompt es del tipo "Move the vial from position 3 of the right rack to slot 6 of the left rack" o "...to the bin".

## Capacidades

- Generacion de acciones de robot: emite objetivos de 6 articulaciones en chunks de 50 pasos para un brazo SO-101.
- Percepcion multimodal: procesa simultaneamente cinco vistas de camara, incluyendo una vista de muneca.
- Seguimiento de instrucciones de navegacion espacial: interpreta prompts que nombran bandeja, posicion de origen y destino (ranura o contenedor).
- Manipulacion de agarre y colocacion: el comportamiento entrenado incluye agarrar un vial y soltarlo en una posicion.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de software.
- No hay capacidades multilingues documentadas; los prompts de entrenamiento estan en ingles.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre como producto.

## Casos de uso

- Investigacion sobre atajos en datos de robotica: el checkpoint sirve para reproducir y estudiar el fenomeno de que el modelo siga la imagen del destino (81% de acierto al cambiar las camaras) frente al texto (19%), util para disenar datasets con destinos aleatorizados por sesion.
- Docencia en aprendizaje por imitacion: permite mostrar de extremo a extremo el flujo de LeRobot (`lerobot-train`, `lerobot-rollout`) con un brazo de bajo coste y 100 demostraciones.
- Base para reentrenamiento con datos corregidos: al ser un fine-tune completo sobre `pi05_base`, se puede reajustar con un dataset donde el destino varie dentro de la misma sesion y comparar la adherencia al prompt.
- Evaluacion de pipelines de VLA: sirve como caso de prueba para scripts de puntuacion automatica basados en poses articulares, dado que el autor documenta sus limitaciones (el script no ve el vial).
- Estudio de robustez ante cambios de iluminacion y escena: el propio fallo documentado (el contenedor y la luz cambian entre sesiones) lo convierte en un banco de pruebas para tecnicas de augmentation.
- Referencia negativa en articulos y blogs: util para ilustrar por que una metrica alta de "agarre correcto" (6 de 10) no implica completar la tarea (2 de 10).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son las pruebas en robot del autor:

| Metrica | Todos los checkpoints (10k y 12k) | Solo 12.000 pasos |
|---|---|---|
| Tomas puntuadas | 10 | 7 |
| Vial correcto agarrado | 6 | 4 |
| Vial colocado en la ranura pedida | 2 | 1 |
| Seguimiento del slot de origen en test offline | si, desde 5k pasos | si |
| Seguimiento del slot de destino en test offline | 0 de 7 fotogramas en todos los checkpoints (1k a 12k) | 0 de 7 |
| Adherencia al prompt con destino distinto | 19% | no disponible |
| Cambio de comportamiento al sustituir las 5 camaras | 81% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.143 millones de parametros, en bfloat16 los pesos ocupan unos 8,3 GB, por lo que se necesita margen adicional para las cinco imagenes de 640x480 y el estado del modelo.
- GPU recomendadas: el autor entreno en una RTX PRO 6000 Blackwell; para inferencia es razonable una GPU profesional (A100, H100, L40S) o una consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16 GB o mas (RTX 4090, RTX 4080), aunque no hay cifras publicadas de consumo real.
- Opciones de despliegue: clases de politica de LeRobot (`lerobot-train`, `lerobot-rollout`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo unas 11,6 horas en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vial-sort-pi05-ws100-canon-12000 (este) | 4.143 M | 5 camaras 640x480 + 6 articulaciones + prompt | Clasificacion de viales con SO-101 | Gemma Terms of Use | Hugging Face (25 descargas) |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista base | Gemma Terms of Use | Hugging Face |
| Otros fine-tunes de π0.5 en LeRobot | no disponible | no disponible | Tareas de manipulacion diversas | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no completa la tarea de forma fiable: en las pruebas, solo 2 de 10 tomas colocaron el vial en la ranura pedida.
- Atajo en los datos: las 100 demostraciones se grabaron con un destino por sesion, y el contenedor y la luz cambian entre sesiones, de modo que las camaras revelan el destino. El prompt con otro destino se siguio solo el 19% de las veces, mientras que cambiar las cinco imagenes dirigio el comportamiento el 81% de las veces.
- El slot de destino no se sigue en ningun checkpoint (0 de 7 fotogramas en test offline de 1k a 12k pasos).
- Muestra de evaluacion muy pequena (10 tomas, 9 en un mismo slot de origen) y no planificada; los scripts de rollout y evaluacion no estan publicados.
- La puntuacion automatica por poses articulares no ve el vial; "colocado en la ranura" puede significar solo que el brazo solto alli.
- Slots 2 y 5 no aparecen en ningun prompt de entrenamiento de forma intencionada; el modelo no debe usarse con esas posiciones.
- Riesgo de sobreajuste a la escena: cambios de iluminacion, contenedor o disposicion pueden alterar el comportamiento.
- Licencia Gemma Terms of Use: uso comercial sujeto a las condiciones de Google; revisar `NOTICE`.
- Es un checkpoint de investigacion, no un producto; no hay garantias de seguridad para operar cerca de personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-pi05-ws100-canon-12000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento (referenciado, copia derivada no publicada): https://huggingface.co/datasets/sari-abdan/vial-sort-slots-100
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- LeRobot (libreria y herramientas `lerobot-train` y `lerobot-rollout`): no disponible en la informacion proporcionada
