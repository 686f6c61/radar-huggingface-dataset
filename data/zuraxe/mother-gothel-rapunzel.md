# zuraxe/mother-gothel-rapunzel

## Resumen

Mother Gothel - Rapunzel es un LoRA de personaje publicado por el usuario zuraxe en Hugging Face como espejo de un lanzamiento original de NSFWstudio distribuido a traves de Renderoverse. No es un modelo de lenguaje ni un checkpoint completo, sino un adaptador de bajo rango (LoRA) de aproximadamente 185,7 MB disenado para inyectar el personaje de Mother Gothel en pipelines de generacion de imagenes basados en SDXL e Illustrious. El peso esta pensado para cargarse sobre checkpoints compatibles como AnyIllustrious XL v011.

El adaptador se distribuye en formato Safetensors con licencia MIT y esta etiquetado como no apto para todas las audiencias, ya que sus metadatos internos describen imagenes de entrenamiento tanto vestidas como desnudas. El repositorio no incluye evaluaciones de calidad, benchmarks ni ejemplos generados nuevos: la unica imagen es un recorte del retrato original de la galeria de Renderoverse.

Su relevancia es limitada y de nicho: resulta util para quien quiera reproducir el personaje en flujos de trabajo de ComfyUI o Automatic1111 con checkpoints SDXL/Illustrious, pero carece de documentacion tecnica sobre el dataset de entrenamiento, hiperparametros o rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Illustrious |
| Parametros totales | no disponible (peso de 185.719.296 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles por convencion de SDXL) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de personaje para la familia SDXL, segun los metadatos embebidos en el archivo, que identifican la base como AnyIllustrious XL v011 / SDXL. No se especifica el rango del LoRA, el numero de pasos de entrenamiento, la tasa de aprendizaje ni la composicion del dataset. La model card unicamente indica que las imagenes de entrenamiento incluyen tanto versiones vestidas como sin ropa del personaje, lo que motiva la etiqueta not-for-all-audiences.

No hay informacion sobre el proceso de capturado de datos, regularizacion, tecnicas de entrenamiento (por ejemplo, DreamBooth, LoRA clasico o variantes con ruido offset) ni sobre el uso de RLHF o ajuste preferencial, que no aplican a este tipo de adaptador. Tampoco se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de imagenes del personaje Mother Gothel sobre checkpoints SDXL/Illustrious compatibles.
- Control del personaje mediante los tokens de activacion `gothel_renderoverse` y del vestuario mediante `Gotheloutfit`.
- Integracion en ComfyUI mediante el nodo Load LoRA, y en otras interfaces que acepten LoRA en Safetensors (por ejemplo, Automatic1111 o Forge).
- Ajuste de fuerza del adaptador (strength) para modular la fidelidad al personaje frente al estilo del checkpoint base.
- Compatibilidad con prompts en ingles propios de SDXL.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente text-to-image.

## Casos de uso

- Ilustracion de personajes para proyectos creativos: cargar el LoRA en ComfyUI con un checkpoint Illustrious y usar los tokens `gothel_renderoverse` y `Gotheloutfit` para generar retratos coherentes del personaje en distintas poses y escenas.
- Prototipado de fan art: generar variaciones rapidas del personaje para bocetos o referencias visuales antes de un trabajo manual, ajustando la fuerza del LoRA entre 0,6 y 1,0.
- Creacion de assets para narrativa visual: producir un conjunto de imagenes consistentes del personaje para comics, novelas graficas o presentaciones, manteniendo el mismo checkpoint y semilla.
- Pruebas de pipelines de difusion: usar el adaptador como caso de prueba para validar la carga de LoRA, la gestion de metadatos y la compatibilidad entre checkpoints SDXL en un entorno de CI de generacion de imagenes.
- Experimentacion con estilos: combinar el LoRA con distintos checkpoints SDXL para estudiar como varia la fidelidad del personaje segun la base, documentando strength y prompts.
- Uso educativo en cursos de difusion: ejemplificar como funciona un LoRA de personaje, sus tokens de activacion y el efecto del strength en la salida final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluye ninguna evaluacion de calidad de imagen ni benchmark con este espejo.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa unos 185,7 MB; el consumo real lo determina el checkpoint SDXL base, tipicamente entre 6 y 10 GB en FP16 para inferencia a 1024x1024.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para el checkpoint base; el LoRA en si anade una sobrecarga minima.
- Cabe en GPU de consumo: si, siempre que el checkpoint SDXL base quepa; con cuantizacion del base es posible en GPUs de 8 GB.
- Opciones de despliegue: ComfyUI, Automatic1111, Forge, InvokeAI y otros frontends que acepten LoRA en Safetensors; tambien Diffusers con `load_lora_weights`.
- Latencia y throughput: no disponibles; dependen del checkpoint, la GPU y la resolucion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: los metadatos describen imagenes de entrenamiento sin ropa, por lo que el adaptador puede producir contenido explicito.
- Derechos de terceros: la licencia MIT no concede derechos sobre el personaje, nombres ni marcas de terceros; no es un lanzamiento oficial de los titulares de derechos.
- Dependencia del checkpoint base: los resultados varian segun el checkpoint SDXL/Illustrious y los ajustes de prompt y strength; no hay garantia de fidelidad.
- Sin documentacion de entrenamiento: se desconoce el dataset, los hiperparametros y el rango del LoRA, lo que dificulta reproducir o depurar resultados.
- Riesgo de sobreajuste o artefactos: al no haber evaluacion publicada, no se puede descartar que el LoRA introduzca artefactos o sesgos visuales.
- Idioma: no se declaran idiomas soportados; los prompts deben formularse en ingles segun la convencion de SDXL.
- Uso comercial: permitido por MIT en lo que respecta al peso, pero sujeto a las restricciones de propiedad intelectual del personaje y del checkpoint base.
- Repositorio espejo: el mantenimiento y las actualizaciones dependen del autor del espejo, no del autor original.

## Enlaces

- Hugging Face: https://huggingface.co/zuraxe/mother-gothel-rapunzel
- Lanzamiento original en Renderoverse: https://renderoverse.com/model/mother-gothel-rapunzel
