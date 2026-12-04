# yrpark/pi05-vision-empty_can_selection-dagger-r2

## Resumen

`pi05-vision-empty_can_selection-dagger-r2` es un ajuste fino por DAgger del modelo base pi0.5 en su variante vision-only, desarrollado por el usuario yrpark sobre el ecosistema OpenViTac. Se trata de una politica robotica (vision-language-action) entrenada para una tarea concreta de manipulacion en simulacion: la seleccion de una lata vacia (`empty_can_selection`). El modelo parte del checkpoint `yrpark/pi05-vision-empty_can_selection` en el paso 19999 y se afina con datos de demostraciones scriptadas y de DAgger, sin utilizar informacion tactil.

Su relevancia es metodologica: funciona como control experimental del modelo hermano `yrpark/openvtla-empty_can_selection-dagger-r2`, que si incorpora tokens tactiles. Al compartir exactamente los mismos datos de DAgger y la misma receta de ajuste (solo BC con flow matching), permite aislar si la mejora atribuida al DAgger proviene realmente del uso del tacto. El repositorio ocupa 6,3 GB y contiene unicamente el checkpoint final de openpi (paso 4999) con los parametros de inferencia y las estadisticas de normalizacion.

No se dispone de informacion publica sobre benchmarks, evaluacion en simulador (marcada como pendiente por el autor) ni resultados de exito de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action) en variante vision-only; ajuste con LoRA (gemma_2b_lora + gemma_300m_lora) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robotico, no a texto general) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (directorio `params/` y `assets/` con norm stats); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se basa en pi0.5, una politica vision-language-action que combina un backbone de lenguaje (variantes Gemma de 2B y 300M, ajustadas mediante LoRA) con entrada visual, y que genera acciones mediante flow matching. En esta variante vision-only se eliminan los tokens tactiles, de modo que la politica depende exclusivamente de la observacion visual y del estado del robot. El entrenamiento se realizo sobre el checkpoint base en el paso 19999, conservando sus estadisticas de normalizacion.

Los datos combinan demostraciones scriptadas (`openvitac/empty_can_selection_gelsight`) y datos de DAgger (`openvitac/empty_can_selection_dagger_gelsight`, rondas r1 y r2, 88 episodios y 20.984 fotogramas), muestreados 50:50. El ajuste consistio en 5.000 pasos con batch de 64, tasa de aprendizaje 2,5e-5 con decaimiento coseno hasta 2,5e-6 y warmup de 200 pasos, usando unicamente la perdida de flow matching (BC). Se ejecuto en una NVIDIA B200 entre el 1 y el 2 de diciembre de 2026 (hora coreana), con un horizonte de 50. La perdida final de entrenamiento se situo en 0,0005-0,0006 en los ultimos pasos registrados (hasta el paso 4950).

## Capacidades

- Control robotico visual para manipulacion: genera secuencias de acciones a partir de observaciones visuales en la tarea `empty_can_selection`.
- Seleccion y manipulacion de objetos en simulacion (lata vacia) mediante politica entrenada por imitacion.
- Aprendizaje por imitacion (behavior cloning) con flow matching como objetivo de generacion de acciones.
- Ajuste especifico para corregir errores de distribucion mediante datos DAgger.
- No incorpora percepcion tactil (variante vision-only).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni multilingueismo.

## Casos de uso

- Control experimental de ablacion: sirve como referencia vision-only para comparar con el modelo tactil `openvtla-empty_can_selection-dagger-r2` y determinar si la mejora del DAgger depende del tacto.
- Investigacion en aprendizaje por imitacion: permite estudiar el efecto del DAgger sobre una politica pi0.5 sin senal tactil, con datos y receta identicos al modelo hermano.
- Reproduccion de experimentos: el checkpoint y el log de entrenamiento permiten replicar el ajuste en un checkout de `tactile_base` con la configuracion indicada.
- Evaluacion en simulador de tareas de picking: se puede desplegar con `policy/openpi/abs_joint/deploy_pi05_vision_empty_can_selection.yml` (`send_tactile: false`) para medir tasa de exito en `empty_can_selection`.
- Punto de partida para nuevos ajustes: al conservar las norm stats del base, puede reutilizarse como inicializacion en experimentos de manipulacion visual con o sin tacto.
- Docencia y formacion: ejemplo reproducible de pipeline openpi con LoRA, DAgger y flow matching en una GPU B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0005-0,0006 en los ultimos pasos registrados, hasta el paso 4950), que no constituye una metrica de exito de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,3 GB, lo que da una cota inferior orientativa del espacio en disco necesario para los pesos.
- GPU de entrenamiento utilizada: 1x NVIDIA B200 (aproximadamente 2 h 49 min para 5.000 pasos).
- GPU recomendadas para inferencia: no disponibles; por el tamano del checkpoint es plausible su ejecucion en GPU de datacenter, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: servidor de politicas de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint` con la configuracion `pi05_vision_empty_can_selection_dagger`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tacto | Datos DAgger | Receta | Licencia |
|---|---|---|---|---|---|
| pi05-vision-empty_can_selection-dagger-r2 (este) | pi0.5 vision-only | No | r1+r2 (88 episodios, 20.984 fotogramas) | LoRA, BC flow matching, 5k pasos | other |
| yrpark/openvtla-empty_can_selection-dagger-r2 | pi0.5 con tokens tactiles | Si | r1+r2 (identicos) | LoRA, BC flow matching, 5k pasos | other |
| yrpark/pi05-vision-empty_can_selection | pi0.5 vision-only (base) | No | Sin DAgger (paso 19999) | Entrenamiento base | other |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado unicamente para la tarea `empty_can_selection` en simulacion; no es un modelo de proposito general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de tasa de exito ni de robustez.
- Sin percepcion tactil: puede rendir peor que el modelo hermano en tareas que requieran contacto fino.
- Riesgo de sobreajuste a la distribucion de datos DAgger y a las condiciones de simulacion; la transferencia a un robot real no esta documentada.
- Licencia `other`: es necesario revisar los terminos exactos antes de cualquier uso comercial; no se especifican restricciones concretas.
- Idiomas no disponibles: no aplica como modelo de lenguaje general; no debe usarse para generacion de texto.
- El checkpoint no incluye `train_state/`, por lo que no es directamente reanudable para continuar el entrenamiento sin pasos adicionales.
- Sesgos y alucinaciones: no documentados; en el contexto de politicas de control, el fallo se manifiesta como acciones incorrectas mas que como texto erroneo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-empty_can_selection-dagger-r2
- Modelo base vision-only: https://huggingface.co/yrpark/pi05-vision-empty_can_selection
- Modelo hermano con tacto: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger-r2
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base
