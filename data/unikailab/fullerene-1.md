# UnikAILab/fullerene-1

## Resumen

Fullerene 1 es un agente de interfaz grafica de usuario (GUI) de codigo abierto desarrollado por UnikAI Lab (India). Es un modelo extremadamente pequeno —approximately 220.000 sinapsis en un fichero de 2 MB— que aprende sin retropropagacion, sin pesos preentrenados y sin grabaciones de personas. Observa la pantalla, puntua todas las acciones posibles (clic, texto) y ejecuta la mejor opcion, repitiendo el ciclo.

El modelo se entrena mediante aprendizaje por refuerzo con reglas de aprendizaje local y entrenamiento continuo, y se evalua en MiniWoB++ (benchmark de tareas web). Es relevante porque demuestra que un agente funcional puede entrenarse sin backprop y ejecutarse en CPU convencional con solo numpy, lo que abre lineas de investigacion sobre aprendizaje continuo y agentes ligeros.

No es un modelo de linguaje: no sigue peticiones abiertas como "ordenar mi bandeja de entrada". Su uso previsto es la investigacion en aprendizaje sin backprop, aprendizaje continuo y agentes pequenos que operan pantallas, ademas de tareas cortas y con texto exacto sobre formularios simples con supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con reglas de aprendizaje local (sin backprop), dos capas ocultas de 256 unidades, 616 caracteristicas de pantalla y accion |
| Parametros totales | Aproximadamente 220.000 sinapsis (fichero de 2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato NPZ) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (`fullerene-1-run1.npz`, `fullerene-1-run2.npz` y modelo principal incluidos) |

## Arquitectura y entrenamiento

La red puntua cada accion posible con dos capas ocultas de 256 unidades. Las caracteristicas de entrada son 616 numeros hechos a mano que describen la pantalla y cada accion posible: tipo de elemento, texto, si la tarea lo menciona, y datos sencillos sobre numeros, orden, colores y fechas. El aprendizaje se realiza con reglas locales en sinapsis de retroalimentacion separadas, sin backprop, y con "sueno" (reprocesado de memorias, priorizando las sorprendentes).

Entrenamiento: 66 tareas de MiniWoB++ durante 500.000 momentos (5 a 6,5 horas por ejecucion en una CPU gratuita de Kaggle). Se mostraron 21 de esas tareas mediante reglas escritas a mano, hasta 600 veces cada una. Ninguna tarea no ensenada se mostro durante el entrenamiento. El modelo no uso pesos preentrenados ni grabaciones humanas.

## Capacidades

- Generacion de texto: no disponible (no es un modelo de lenguaje)
- Razonamiento abierto: no disponible
- Generacion de codigo: no disponible
- Matematicas: no disponible
- Vision: procesamiento de pantallas mediante 616 caracteristicas estructuradas (no vision por pixel)
- Soporte de tool calling / function calling: no disponible como API estandar; su "herramienta" es la interaccion con la pantalla (clic, escritura)
- Soporte de agentes y razonamiento multi-paso: si, ejecuta ciclos observar-decidir-actuar sobre GUI
- Capacidades multilingues: solo ingles
- Capacidades especiales: aprendizaje continuo en el puesto (continual learning), sin backprop, reproduccion de memorias en "sueno", evaluacion en MiniWoB++

## Casos de uso

- Investigacion en aprendizaje sin retropropagacion: permite reproducir y comparar metodos locales de aprendizaje frente a backprop con un modelo de 2 MB ejecutable en CPU con numpy.
- Investigacion en aprendizaje continuo: el modelo aprende tareas nuevas manteniendo aproximadamente 88,5 % en las tareas ensenadas tras 64.000 momentos adicionales, util para estudiar olvido catastrofico.
- Agentes pequenos que usan pantalla: prototipos de agentes que leen una ventana y ejecutan clics/escritura sobre formularios simples, con limites de seguridad externos (ventana nombrada, confirmacion antes de acciones sensibles).
- Automatizacion de tareas cortas y exactas sobre formularios web simples: tareas con texto exacto y pasos acotados, siempre con supervision humana, aprovechando que el modelo trabaja solo sobre la ventana indicada.
- Demostraciones de agentes ligeros en entornos con recursos limitados: al ejecutarse en CPU con numpy, sirve para docencia y experimentacion sin GPU.
- Evaluacion comparativa de metodos de RL/GUI: referencia reproducible para comparar con rivales de backprop y reglas escritas a mano en MiniWoB++.

## Benchmarks y rendimiento

Evaluacion en MiniWoB++ (50 tareas por tarea, pantallas no vistas antes, examen abierto una vez). Fullerene y el rival con backprop son media de tres ejecuciones (± desviacion estandar); los otros dos son una ejecucion.

| Tareas | Fullerene 1 | Igual con backprop | Regla escrita a mano | Clic aleatorio |
|---|---|---|---|---|
| Ensenadas (66) | 88,9 ± 0,9 | 89,6 ± 0,2 | 34,3 | 13,3 |
| No ensenadas, cercanas a una ensenada (8) | 86,3 ± 1,6 | 85,4 ± 2,3 | 74,2 | 12,2 |
| No ensenadas, nuevo tipo de trabajo (8) | 44,5 ± 2,1 | 48,1 ± 9,5 | 48,2 | 16,5 |
| Benchmark completo (130) | 59,3 ± 0,4 | 59,8 ± 0,5 | 27,8 | 9,6 |

37 de las 130 tareas requieren capacidades que el modelo no tiene (arrastrar, dibujar) y se cuentan como fallidas. El propio autor indica que esta a la par de backprop, no por encima, y que no es el estado del arte: Pix2Act y CC-Net reportan aproximadamente 96 % y humanos aproximadamente 94 % en listas de tareas distintas.

Aprendizaje en el puesto (16 tareas no ensenadas; un "momento" = una accion):

| Momentos | Fullerene, ensenado | Backprop, ensenado | Fullerene, desde cero | Backprop, desde cero |
|---|---|---|---|---|
| 0 | 65,4 ± 0,3 | 66,8 ± 4,0 | – | – |
| 4.000 | 71,2 ± 2,3 | 67,4 ± 5,2 | 47,2 ± 6,9 | 26,2 ± 3,1 |
| 16.000 | 84,7 ± 6,0 | 83,0 ± 5,5 | 68,8 ± 3,8 | 49,8 ± 6,2 |
| 64.000 | 91,8 ± 3,6 | 92,6 ± 2,6 | 78,8 ± 4,3 | 79,7 ± 6,8 |

Tras 64.000 momentos retuvo 88,5 ± 0,7 en las tareas ensenadas. En un formulario real de Windows (12 tareas pequenas), los tres cerebros entrenados hicieron 7, 8 y 10; el modelo publicado hizo 7 y en 4 de ellas tecleo palabras no solicitadas en cajas no mencionadas. Se publica la primera ejecucion, no la mejor.

## Requisitos de hardware

- VRAM estimada: no aplica; inferencia en CPU. El fichero de pesos ocupa aproximadamente 2 MB, por lo que la memoria de trabajo es del orden de kilobytes a pocos megabytes.
- GPU recomendadas: no necesarias. Cualquier CPU moderna es suficiente; el entrenamiento se hizo en una CPU gratuita de Kaggle.
- Cabe en GPU de consumo: no requiere GPU.
- Opciones de despliegue: el paquete `fullerene` (Python 3.12 o superior, instalable con `pip install -e ".[windows]"`), descarga con `huggingface_hub` (`hf download UnikAILab/fullerene-1`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento de 500.000 momentos tardo entre 5 y 6,5 horas por ejecucion en CPU de Kaggle.

## Comparativa con modelos similares

| Modelo | Parametros | Aprendizaje | Contexto | MiniWoB++ (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fullerene 1 | ~220.000 sinapsis | Refuerzo sin backprop, aprendizaje continuo | No disponible | 59,3 ± 0,4 (130 tareas) | Apache 2.0 | HF + GitHub |
| Rival con backprop (mismo autor) | No disponible | Backprop | No disponible | 59,8 ± 0,5 | No disponible | Referido en la model card |
| Regla escrita a mano | No aplica | Manual | No disponible | 27,8 (130 tareas) | No disponible | Referido en la model card |
| Pix2Act | No disponible | Aprendizaje por imitacion (referencia) | No disponible | Aproximadamente 96 % (listas distintas) | No disponible | Paper |
| CC-Net | No disponible | Aprendizaje por imitacion (referencia) | No disponible | Aproximadamente 96 % (listas distintas) | No disponible | Paper |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; el modelo aprende de reglas escritas a mano y de MiniWoB++, lo que puede sesgar su comportamiento a esos entornos.
- Riesgo de alucinacion: no aplica como LLM, pero en formularios reales puede teclear palabras no solicitadas en cajas no mencionadas (observado en 4 de 12 tareas de prueba en Windows).
- Limitaciones de contexto o idioma: solo ingles; sin memoria a corto plazo de lo que sale de pantalla (`find-greatest` 61 %); no puede pasar el raton por encima (`click-menu` 28 %), arrastrar, dibujar ni seleccionar parte de texto (`text-editor` 0 %); conoce palabras por letras, no por significado (sinonimos, `click-checkboxes-soft` 3 %); no puede consultar una tabla y usarla (`read-table` 1 %, `phone-book` 22 %).
- Restricciones de licencia: Apache 2.0 permitiria uso comercial, pero el autor lo declara modelo de investigacion y no apto para trabajo desatendido.
- Caveats para produccion: no es un modelo de lenguaje y no sigue peticiones abiertas; no apto para acciones sin supervision, gasto de dinero, envio de mensajes o borrado; requiere revisar antes de enviar nada. Los limites de seguridad (ventana nombrada, confirmacion antes de botones, enlaces o menus, bloqueo de cajas de contrasenas y tarjetas, prohibicion de terminales, registro, ajustes del sistema, Explorador de archivos y gestores de contrasenas) estan fuera del cerebro y no cambian con el aprendizaje.

## Enlaces

- Modelo em Hugging Face: https://huggingface.co/UnikAILab/fullerene-1
- Codigo fuente: https://github.com/tgakathunderr/fullerene-1
- Sitio de UnikAI Lab: https://www.unikai.in
- MiniWoB++: https://github.com/Farama-Foundation/miniwob-plusplus
- Paper Pix2Act: https://arxiv.org/pdf/2306.00245
- Paper CC-Net: https://arxiv.org/pdf/2305.11854
