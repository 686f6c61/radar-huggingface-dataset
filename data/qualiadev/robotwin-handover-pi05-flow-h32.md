# qualiadev/robotwin-handover-pi05-flow-h32

## Resumen

`qualiadev/robotwin-handover-pi05-flow-h32` es un ajuste fino (fine-tuning) del modelo vision-language-action pi0.5, desarrollado por el usuario qualiadev sobre el checkpoint base `lerobot/pi05_base`. El modelo está especializado en una única tarea de manipulación robótica: el traspaso (handover) de un bloque rojo desde el brazo izquierdo al brazo derecho y su colocación sobre una almohadilla azul, dentro del simulador RoboTwin 2.0 con el embodiment aloha-agilex. No es un modelo de propósito general, sino una política de control entrenada para evaluación comparativa de políticas en un entorno de benchmark concreto.

El modelo se distribuye en formato safetensors bajo la librería openpi, con un repositorio de 118 GB, y ha sido entrenado con 50 demostraciones expertas del dataset `qualiadev/robotwin2-handover-block-clean50-subtasks` en escenarios limpios (no aleatorizados). El checkpoint final corresponde al paso 9999 y emplea acciones delta en espacio de articulaciones (joint-space) junto con tres cámaras: base, muñeca izquierda y muñeca derecha.

Su relevancia es acotada pero clara para la comunidad de investigación en robótica: sirve como referencia reproducible para comparar políticas de imitación en la tarea handover_block de RoboTwin 2.0. No está pensado para despliegue en hardware real ni para tareas fuera de la simulación y del par de prompts admitidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5, flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado a prompts en ingles) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de pi0.5 (`lerobot/pi05_base`), una arquitectura vision-language-action que combina un backbone de visión-lenguaje con un cabezal de generación de acciones basado en flow matching. La variante aquí publicada se denomina "flow-only", es decir, emplea únicamente el modo de generación por flujo para producir acciones delta en espacio de articulaciones. El embodiment es aloha-agilex con tres cámaras (base, muñeca izquierda y muñeca derecha), y la salida es control de posición articular.

El ajuste fino se realizó sobre 50 demostraciones expertas del dataset `qualiadev/robotwin2-handover-block-clean50-subtasks`, en la configuración demo_clean (escenas no aleatorizadas) del simulador RoboTwin 2.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. El checkpoint publicado corresponde al paso 9999. La model card no documenta innovaciones técnicas adicionales más allá del uso de flow matching para la generación de acciones.

## Capacidades

- Generación de acciones robóticas de manipulación bimanual en espacio de articulaciones (joint-space delta actions) para el embodiment aloha-agilex.
- Ejecución de la tarea handover_block: agarre del bloque rojo con el brazo izquierdo, traspaso al brazo derecho y colocación sobre la almohadilla azul.
- Condicionamiento por lenguaje: el modelo acepta únicamente los prompts exactos listados en la model card (18 variantes de la misma instrucción); el servidor rechaza cualquier otro prompt.
- Percepción multimodal mediante tres cámaras: base, muñeca izquierda y muñeca derecha.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual general.
- No dispone de capacidades multilingües documentadas; los prompts están en inglés.
- No soporta visión general, audio ni modo thinking.

## Casos de uso

- Benchmark de políticas de imitación en RoboTwin 2.0: el modelo sirve como referencia fija para comparar el rendimiento de nuevas políticas en la tarea handover_block bajo la configuración demo_clean, gracias a que su entrenamiento y checkpoint están completamente especificados.
- Reproducción de experimentos de investigación: al estar entrenado sobre un dataset público concreto y un checkpoint final identificado (paso 9999), permite reproducir resultados de evaluación en simulación con condiciones controladas.
- Estudio de flow matching aplicado a control robótico: el modelo permite analizar el comportamiento de un cabezal de generación por flujo en una tarea bimanual de traspaso, comparándolo con variantes de difusión u otras formulaciones.
- Evaluación de robustez frente a variaciones de prompt: al admitir 18 formulaciones distintas de la misma instrucción, se puede medir la sensibilidad de la política a cambios léxicos en el condicionamiento.
- Análisis de control bimanual con múltiples cámaras: las tres vistas (base y dos muñecas) permiten estudiar cómo influye la percepción egocéntrica en tareas de coordinación entre brazos.
- Docencia y formación en robótica de imitación: sirve como ejemplo completo y reproducible de un pipeline de fine-tuning VLA sobre un simulador, desde el dataset hasta la evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 118 GB, lo que sugiere pesos de gran tamaño, pero no se especifica el desglose ni la viabilidad de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es openpi; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables a un modelo de robótica de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualiadev/robotwin-handover-pi05-flow-h32 | no disponible | no disponible | Handover_block (simulacion) | other | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA general (base) | no disponible | Hugging Face |
| Otras politicas RoboTwin 2.0 | no disponible | no disponible | Tareas de manipulacion | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el modelo no ha sido entrenado ni probado en ningún robot real; la model card advierte explícitamente de no desplegarlo en hardware.
- Tarea única: únicamente ejecuta handover_block; no generaliza a otras tareas de manipulación.
- Entrenamiento limitado: solo 50 demostraciones expertas y escenas limpias (no aleatorizadas), lo que reduce la robustez frente a variaciones visuales o físicas.
- Prompts restringidos: el servidor rechaza cualquier prompt que no sea uno de los 18 listados, lo que limita su uso fuera del benchmark.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial queda sujeto a revisión de la licencia del modelo base y del autor.
- Sin datos de benchmarks ni de rendimiento publicados, lo que impide estimar su calidad relativa frente a alternativas.
- Riesgo de sobreajuste al conjunto de evaluación concreto y de comportamiento frágil ante cambios en la configuración de cámaras o del simulador.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas más allá de las restricciones de prompt indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-handover-pi05-flow-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-handover-block-clean50-subtasks
- Simulador RoboTwin 2.0: no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
