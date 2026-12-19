# s3myan1n/3dbody-moss-lora

## Resumen

3dbody-moss-lora es un adaptador LoRA desarrollado por el usuario s3myan1n sobre el modelo base Comfy-Org/MOSS-Image, orientado a la generacion y edicion de imagenes con control de pose y proporciones corporales de personajes. Su proposito es ocupar el espacio intermedio entre el control de pose tipo OpenPose (demasiado abstracto e incierto) y el control por mapas de profundidad o normales (demasiado concreto), usando renders de modelos humanos 3D como imagen de control.

El adaptador fue entrenado con el modelo corporal humano SMPL-X, posado mediante predicciones de SAM3D Body. Aunque el entrenamiento se hizo con renders de cuerpo humano en gris sobre fondo negro, el autor reporta que funciona tambien con otros modelos 3D (humanoides, monstruos, animales) e incluso con imagenes regulares, si bien en este ultimo caso el comportamiento es menos estable y requiere un flujo de trabajo en dos etapas.

El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT. Es un LoRA de edicion de imagen, no un modelo de lenguaje, por lo que las metricas habituales de parametros, contexto o benchmarks de texto no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Comfy-Org/MOSS-Image |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; el prompt se interpreta en el idioma que soporte el modelo base) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos LoRA; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un LoRA (Low-Rank Adaptation) que se aplica sobre Comfy-Org/MOSS-Image, un modelo de generacion de imagenes. El adaptador modifica el comportamiento del modelo base para que acepte como entrada una imagen de control que representa la pose y, parcialmente, las proporciones corporales de los personajes.

El entrenamiento se realizo con el modelo de cuerpo humano SMPL-X utilizado como imagen de control, posado a partir de predicciones de SAM3D Body. El autor indica que el adaptador mostro capacidad de generalizacion a otros modelos 3D (humanoides, monstruos, animales) e incluso a imagenes regulares, aunque con menor estabilidad cuanto mas se aleja el caso de uso del escenario de entrenamiento (modelo gris sobre fondo negro). No se proporcionan datos sobre numero de pasos, dataset, hiperparametros ni si hubo tecnicas de regularizacion adicionales.

## Capacidades

- Control de pose de personajes en generacion y edicion de imagenes mediante una imagen de control 3D.
- Control parcial de proporciones corporales, con mayor influencia cuanto mas se alejan de las proporciones por defecto.
- Acepta como control renders de modelos 3D (por ejemplo, predicciones SAM3D ejecutadas en ComfyUI o exportadas a Blender) y, de forma experimental, imagenes regulares con personajes.
- Funciona con modelos 3D no humanos: humanoides, monstruos y animales.
- Soporta escenas con multiples personajes, sin necesidad de un modelo 3D para cada uno.
- Compatible con flujos de trabajo de ComfyUI; el autor proporciona un workflow JSON descargable.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Ilustracion de personajes con pose especifica: se renderiza un modelo 3D en la pose deseada, se usa como imagen de control y se aplica el LoRA en el rango de pasos recomendado (10-40 %, con 25 % como valor por defecto) para obtener la pose con el estilo nativo del modelo base.
- Edicion de imagenes existentes con control de pose: en un flujo de dos etapas, se aplica el LoRA solo en la primera parte del muestreo para transferir la pose y luego se deja que el modelo base complete detalles y siga el prompt.
- Creacion de personajes no humanos: el adaptador generaliza a humanoides, monstruos y animales, por lo que sirve para disenar criaturas con posturas controladas a partir de renders 3D.
- Produccion de concept art con composicion controlada: usar renders 3D de varios personajes en una escena y aplicar el LoRA para fijar la disposicion y las proporciones antes de refinar con prompt y bounding boxes.
- Integracion en pipelines de ComfyUI: el workflow proporcionado permite ejecutar la prediccion SAM3D de forma nativa y encadenar el render con el LoRA, lo que facilita la automatizacion de variaciones de pose.
- Prototipado de poses para animacion o videojuegos: generar variantes de un personaje en distintas poses a partir de un mismo modelo 3D base, usando el LoRA para mantener la coherencia visual.
- Correccion de composiciones con multiples personajes: cuando los personajes se solapan en un orden incorrecto, el autor indica que puede resolverse con el prompt adecuado y con bounding boxes como guia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Comfy-Org/MOSS-Image y de la resolucion de generacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el LoRA ocupa 0,2 GB, pero el requisito real lo marca el modelo base.
- Opciones de despliegue: ComfyUI (el autor proporciona un workflow JSON); no se mencionan otros entornos de despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de control de pose sobre modelos de difusion).

## Limitaciones y advertencias

- El adaptador fue entrenado con renders de SMPL-X en gris sobre fondo negro; cuanto mas se aleje la entrada de ese escenario, menos estable sera el resultado.
- El uso con imagenes regulares (no renders 3D) es experimental, inestable y facil de romper; el autor recomienda usar en ese caso unicamente el flujo de dos etapas.
- Se recomienda encarecidamente aplicar el LoRA solo entre el 10 % y el 40 % de los pasos totales (25 % por defecto); aplicarlo en todo el muestreo degrada el seguimiento del prompt y los detalles nativos del modelo.
- El prompt y el sentido general de la generacion suelen tener prioridad sobre la imagen de control, por lo que el control de pose no es absoluto.
- Las proporciones corporales de la imagen de entrada influyen en el resultado, especialmente cuando difieren mucho de las proporciones por defecto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion, al tratarse de un modelo de imagen.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Comfy-Org/MOSS-Image, ya que el LoRA se distribuye como adaptador sobre el.
- No hay datos publicados de benchmarks ni de rendimiento cuantitativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s3myan1n/3dbody-moss-lora
- Modelo base: https://huggingface.co/Comfy-Org/MOSS-Image
- Workflow de ComfyUI: MOSS_3d_Body_workflow.json (enlazado en la model card del repositorio)
