# YYYyanYYY/blueflow-vla-pi05-gemini-final

## Resumen

blueflow-vla-pi05-gemini-final es un checkpoint de política visión-lenguaje-acción (VLA) derivado de la arquitectura OpenPI π0.5 de Physical Intelligence, publicado por el usuario YYYyanYYY bajo el paraguas del proyecto BlueFlow. Está especializado en una tarea concreta de robótica: el agarre de una botella de té verde con el brazo derecho de un robot humanoide Unitree G1, en configuración estacionaria y con el prompt fijo "Pick up the green tea bottle.". No es un modelo de propósito general, sino un artefacto de imitación entrenado mediante LoRA de rango 32 sobre los pesos base de π0.5.

El modelo resuelve el problema de la transferencia de políticas de manipulación a hardware humanoide real mediante aprendizaje por imitación y ajuste fino de bajo rango. Su relevancia radica en que documenta una evaluación en bucle cerrado sobre simulación MuJoCo con criterios de grading estrictos (agarre mantenido sin soporte durante 1,4 s, elevación superior a 5 cm, penetración en estantería inferior a 2,5 mm), alcanzando un 100 % en el conjunto Photo50 y un 83,3 % en 30 escenas con randomización de dominio.

El repositorio ocupa 8,7 GB e incluye pesos, estadísticas de normalización y un contrato de entrada/salida denominado `unitree_g1_rgb_delta_30hz_v1`. La licencia es Gemma Terms of Use, heredada de la dependencia de π0.5 respecto a los componentes Gemma/PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (OpenPI π0.5) con adaptadores LoRA de rango 32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal de dos imágenes 300x400 RGB y estado 8D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Gemma Terms of Use (derivada de OpenPI π0.5) |
| Formato de pesos | no disponible (repo de 8,7 GB con `deployment.yaml`, estadísticas de normalización y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura OpenPI π0.5, un transformer visión-lenguaje-acción que combina un backbone de visión-lenguaje (PaliGemma, según el tokenizador referenciado `big_vision/paligemma_tokenizer.model`) con una cabeza de generación de acciones. Sobre los pesos base se aplican adaptadores LoRA de rango 32, lo que permite ajustar la política a la tarea específica sin reentrenar el modelo completo. La entrada consiste en dos imágenes RGB sincronizadas de 300x400 píxeles (`head_down` y `right_wrist_rgb`), un vector de estado de 8 dimensiones (siete ángulos articulares del brazo derecho en radianes más estado binario del gripper) y un prompt de texto fijo.

La salida es un chunk de acciones de 30x8 a 30 Hz: siete objetivos articulares absolutos en radianes más un comando binario de gripper (0 cerrado, 1 abierto). El entrenamiento se realizó por aprendizaje por imitación sobre datos de demostración, con estadísticas de normalización propias del contrato `unitree_g1_rgb_delta_30hz_v1`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La evaluación se realizó en bucle cerrado sobre MuJoCo con randomización de dominio (30 escenas `fresh30`) y escenas fijas (Photo50).

## Capacidades

- Generación de acciones de manipulación robótica: produce chunks de 30 pasos a 30 Hz para control articular del brazo derecho de un Unitree G1.
- Percepción visual multimodal: procesa simultáneamente vista cenital (`head_down`) y vista de muñeca (`right_wrist_rgb`) a 300x400 RGB.
- Condicionamiento por lenguaje: acepta un prompt de texto fijo ("Pick up the green tea bottle.") que define la tarea de agarre.
- Control de gripper binario: emite comandos de apertura/cierre junto con las trayectorias articulares.
- Estabilidad en retención tardía: 0 caídas en 30 casos de física randomizada de estantería.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades de audio o thinking mode.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).

## Casos de uso

- Despliegue standalone de agarre de botella en Unitree G1: el checkpoint está pensado como configuración de referencia para una tarea estacionaria de recogida de botella de té verde con el brazo derecho, usando el prompt fijo y el contrato de entrada/salida documentado.
- Validación de pipelines sim2real: sirve como punto de partida para verificar la cadena completa (tokenizador PaliGemma, estadísticas de normalización, `deployment.yaml`) antes de trasladar la política a hardware real.
- Benchmark de randomización de dominio: los 30 escenarios `fresh30` con física de estantería aleatoria permiten medir robustez frente a variaciones de fricción, masa y colocación.
- Investigación en aprendizaje por imitación con LoRA: el uso de adaptadores de rango 32 sobre π0.5 facilita estudiar el ajuste de bajo rango en políticas VLA sin reentrenar el modelo base.
- Pruebas de estabilidad de retención: los criterios de grading (agarre sin soporte 1,4 s, elevación > 5 cm, penetración ≤ 2,5 mm, excursión ≤ 15 mm) sirven para evaluar la fase de hold en tareas de pick-and-place.
- Integración en entornos de simulación MuJoCo con RLinf: el repositorio incluye instrucciones de instalación con la revisión fijada `1fc9bc9` de RLinf, lo que permite reproducir el smoke test y la evaluación en bucle cerrado.

## Benchmarks y rendimiento

| Benchmark | Superados | Tasa | Notas |
|---|---:|---:|---|
| Photo50 (8 escenas clave + holdout) | 8 / 8 | 100,0 % | Verificado dos veces de forma idéntica (`gemini_final`) |
| Domain-Randomized 30 Scenes (`fresh30`, standalone) | 25 / 30 | 83,3 % | 0/30 caídas, penetración máxima 0,48 mm, elevación media 9,13 cm, excursión media 8,99 mm |

Criterios de grading (revisión `b61e778`, stationary lift-only): agarre mantenido sin soporte durante los últimos 1,4 s, elevación > 5 cm, penetración en estantería ≤ 2,5 mm, excursión de hold ≤ 15 mm y ausencia de soporte externo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 8,7 GB y requiere GPU NVIDIA con CUDA.
- GPU recomendadas: no se especifican modelos concretos; el smoke test usa `CUDA_VISIBLE_DEVICES=0` sobre una GPU CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: entorno OpenPI dentro de RLinf (rama `sim2real/unitree-g1`, revisión `1fc9bc9fa2e04d65eec81c61e707f8862ea07667`), con instalación vía `requirements/install.sh embodied --model openpi --env libero`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el contrato de salida es de 30 Hz (chunks de 30 pasos), pero no se publican cifras de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blueflow-vla-pi05-gemini-final | no disponible (LoRA r32 sobre π0.5) | no disponible | 100 % Photo50, 83,3 % fresh30 | Gemma Terms of Use | Hugging Face |
| Kaizhen111/blueflow-vla-pi05-20261129 | no disponible (misma arquitectura π0.5) | no disponible | no disponible en esta ficha | Gemma Terms of Use | Hugging Face |
| OpenPI π0.5 (Physical Intelligence) | no disponible | no disponible | no disponible | sujeta a términos propios | Repositorio OpenPI |

La comparativa se limita al modelo base π0.5 y al checkpoint hermano de Kaizhen111, del que este release reutiliza arquitectura, estadísticas de normalización y contrato de entrada/salida. No se dispone de datos de benchmarks de esos dos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo ejecuta el agarre estacionario de una botella de té verde con el brazo derecho del Unitree G1 y un prompt fijo; no generaliza a otras tareas ni objetos.
- Entrenado y evaluado únicamente en simulación MuJoCo; el rendimiento en hardware real no está documentado.
- El 83,3 % en escenas randomizadas implica un 16,7 % de fallos (5 de 30), lo que exige mecanismos de recuperación en producción.
- Idioma limitado al inglés; el prompt está fijado en la configuración de despliegue.
- Licencia Gemma Terms of Use: uso comercial sujeto a la sección 3.2 de dichos términos; es necesario revisar `LICENSE_GEMMA.txt` y `NOTICE` antes de cualquier despliegue comercial.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución más allá de los 30 escenarios evaluados.
- Requiere el entorno OpenPI y la revisión exacta de RLinf indicada; desviarse de esa revisión puede romper la compatibilidad del contrato de entrada/salida.
- El repositorio incluye `SHA256SUMS`, por lo que se recomienda verificar la integridad de los pesos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-final
- Checkpoint hermano: https://huggingface.co/Kaizhen111/blueflow-vla-pi05-20261129
- Repositorio RLinf (rama sim2real/unitree-g1): https://github.com/BlueFlow-Project/RLinf/tree/sim2real/unitree-g1
- Revisión fijada de RLinf: https://github.com/BlueFlow-Project/RLinf/tree/1fc9bc9fa2e04d65eec81c61e707f8862ea07667
- Tokenizador PaliGemma (RLinf/openpi_tokenizer): https://huggingface.co/RLinf/openpi_tokenizer
- Licencia Gemma Terms of Use: incluida en el repo como `LICENSE_GEMMA.txt`
- Aviso legal: incluido en el repo como `NOTICE`
