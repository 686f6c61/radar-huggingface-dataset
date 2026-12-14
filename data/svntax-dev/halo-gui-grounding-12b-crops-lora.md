# svntax-dev/halo-gui-grounding-12b-crops-lora

## Resumen

Halo GUI grounding 12b crops LoRA es un adaptador LoRA para el modelo multimodal google/gemma-4-12B-it, desarrollado por el usuario svntax-dev en el marco de la White Circle Halo Competition (pista ft-gemma). Su funcion es convertir una instruccion en lenguaje natural y una captura de pantalla de escritorio en una accion de clic concreta, devolviendo la respuesta con el formato de etiqueta click sobre una rejilla normalizada de 0 a 1000. Resuelve el problema del GUI grounding: localizar un elemento de interfaz a partir de una descripcion y producir coordenadas utilizables por un agente de computer use.

El adaptador se entrena mediante SFT con LoRA sobre las proyecciones de atencion del modelo base, con rango 16 y alpha 32, durante dos epocas sobre un conjunto de 13.797 ejemplos derivado de OS-Atlas. El checkpoint es pequeno (0,1 GB) porque solo contiene los pesos del adaptador, no el modelo completo. Se sirve junto a los pesos base de Gemma 4 12B-it con vLLM y una plantilla de chat especifica.

Es relevante para quien construye agentes que operan interfaces graficas, porque demuestra una mejora medible sobre el modelo base en una tarea acotada y con una receta de entrenamiento reproducible en una sola GPU H100 en menos de una hora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma 4 12B-it |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base es de 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador (el ejemplo de servicio usa --max-model-len 8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (sigue la licencia Gemma 4 del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA exclusivamente sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) del modelo base Gemma 4 12B-it, con rango 16 y alpha 32. El entrenamiento es SFT supervisado, con dos epocas, batch efectivo de 16, learning rate 1e-4 con schedule coseno y 50 pasos de warmup, weight decay 0,01, longitud maxima de secuencia 2048 y presupuesto de vision fijado en el valor por defecto del checkpoint, 280. Se uso semilla 0.

Los datos provienen del dataset svntax-dev/halo-gui-grounding-14k-crops, con 13.797 filas: 9.999 capturas completas de OS-Copilot/OS-Atlas-data (dominio desktop, Apache-2.0) y 3.798 recortes que preservan el elemento objetivo de esas mismas capturas, con la respuesta remapeada a la rejilla del recorte. Los recortes representan el 27,5 % de la mezcla porque, con el presupuesto de vision del checkpoint, un elemento pequeno ocupa una fraccion de un parche y las capturas completas no lo muestran con densidad util. Se forzo la plantilla de chat propia de Halo (copia de la de Gemma 4) durante el entrenamiento para que el prefijo de entrenamiento coincida con el de servicio. El entrenamiento se ejecuto en una H100 en 1.726 pasos, 57 minutos.

## Capacidades

- GUI grounding: dada una captura de escritorio y una instruccion que nombra un elemento de interfaz, devuelve la etiqueta click con coordenadas x,y en rejilla 0-1000.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) heredada de Gemma 4 12B-it.
- Respuesta de un unico paso: una captura y una instruccion producen un clic.
- Capacidades del modelo base (generacion de texto, razonamiento, codigo) potencialmente presentes, aunque el adaptador solo se evaluo en grounding.
- Idioma: ingles.
- No soporta planificacion, escritura, scroll ni estado entre turnos.

## Casos de uso

- Automatizacion de pruebas de interfaz: el adaptador localiza botones, campos y menus a partir de una descripcion textual sobre capturas de escritorio, lo que permite generar acciones de clic para suites de test end-to-end sin selectores DOM.
- Agentes de computer use acotados: como modulo de localizacion dentro de un pipeline mayor, recibe la instruccion "haz clic en el boton de guardar" y devuelve coordenadas que el agente ejecuta; encaja porque su salida es un clic unico y determinista.
- Asistencia a usuarios en escritorio: dado un problema descrito en lenguaje natural y una captura, el sistema puede senalar el control relevante para guiar al usuario.
- Automatizacion de tareas repetitivas en entornos Linux y macOS: el adaptador mejora en ambas plataformas (Linux +10,6 puntos, macOS +18,1 en estricto), por lo que sirve para flujos de clics sobre aplicaciones nativas.
- Extraccion de coordenadas para RPA: integrado en herramientas de automatizacion robótica de procesos, convierte instrucciones en acciones sobre la pantalla sin depender de la API de accesibilidad del sistema.
- Investigacion en grounding visual: como punto de partida reproducible (receta de 57 minutos en una H100) para experimentar con recortes y presupuestos de vision en tareas de localizacion de elementos.
- Evaluacion comparativa interna: sirve como referencia de adaptador LoRA sobre Gemma 4 12B-it para medir mejoras de grounding en conjuntos propios.

## Benchmarks y rendimiento

Evaluacion sobre 453 capturas de escritorio reservadas (Linux 235, macOS 218), hold-out por nombre de fichero, con metrica point-in-box a epsilon 0 (estricto) y epsilon 2 % de la pantalla (parcial), en una H100 con vLLM, temperatura 0 y presupuesto de vision de 280.

| Metrica | Base | Adaptador |
|---|---|---|
| Estricto, semilla 0 | 0,358 | 0,503 |
| Estricto, media semillas 0/1/2 | 0,361 | 0,503 |
| Parcial, semilla 0 | 0,461 | 0,552 |
| Estricto, solo Linux | 0,314 | 0,420 |
| Estricto, solo macOS | 0,411 | 0,592 |

Emparejado sobre las 453 items en semilla 0: 162 aciertos del base, 228 del adaptador, 27 solo base, 93 solo adaptador, McNemar exacto p = 1,1e-09. Una repeticion del mismo comando desde un clon limpio obtuvo 0,494, con variacion de aproximadamente un punto a nivel de item. La dispersion entre semillas fue de 0,005 para el base y 0,004 para el adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Gemma 4 12B-it requiere memoria proporcional a sus 12B parametros y al presupuesto de vision.
- GPU recomendadas: H100 para el entrenamiento y la evaluacion documentados; para servicio se uso vLLM.
- GPU de consumo: no disponible en la informacion proporcionada.
- Despliegue: vLLM con --enable-lora y --lora-modules apuntando al repositorio del adaptador, junto a los pesos base; requiere la plantilla de chat jinja-templates/gemma4/gemma4-chat.jinja y el mismo presupuesto de vision (280).
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 57 minutos en una H100 (1.726 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo GUI grounding 12b crops LoRA | adaptador sobre 12B | no disponible | LoRA SFT para clic en GUI | apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible | multimodal general | apache-2.0 | Hugging Face |
| Otros adaptadores de grounding GUI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks publicos comparables (tipo ScreenSpot) para este adaptador, segun indica el propio autor.

## Limitaciones y advertencias

- Alcance estricto: una captura y una instruccion producen un solo clic; no hay planificacion, escritura, scroll ni estado entre turnos, por lo que las tareas multi-paso quedan fuera de alcance.
- Solo LoRA sobre proyecciones de atencion, dos epocas y un unico origen de datos publico de capturas de escritorio.
- El conjunto de evaluacion es un hold-out propio, no un benchmark publico, por lo que sus cifras no son comparables con resultados estilo ScreenSpot.
- Los errores residuales se concentran en elementos pequenos.
- Mejora asimetrica entre plataformas: Linux +10,6 puntos y macOS +18,1 en estricto.
- Solo idioma ingles.
- Los resultados solo son comparables si se sirve con la misma plantilla de chat y el mismo presupuesto de vision (280); otra configuracion da cifras no comparables.
- Riesgo de alucinacion de coordenadas en elementos no presentes o ambiguos: no disponible en la informacion, pero inherente a la tarea.
- Licencia apache-2.0 heredada de Gemma 4; los datos de entrenamiento derivan de OS-Atlas y son Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/svntax-dev/halo-gui-grounding-12b-crops-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/svntax-dev/halo-gui-grounding-14k-crops
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio Halo: https://github.com/whitecircle/halo
- Script de evaluacion: https://github.com/svntax/halo/blob/pilot/gui-grounding/pilot/eval_one.sh
- Codigo de scoring: https://github.com/svntax/halo/tree/pilot/gui-grounding/eval
- Writeup: https://huggingface.co/spaces/svntax-dev/halo-gui-grounding
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset OS-Atlas: https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data
