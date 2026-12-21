# rodders81/emmajones

## Resumen

`rodders81/emmajones` es un adaptador LoRA de tipo DreamBooth para generacion de imagenes texto-a-imagen, entrenado por el usuario rodders81 sobre el modelo base `krea/Krea-2-Raw` y pensado para ejecutarse sobre el checkpoint destilado `krea/Krea-2-Turbo`. No es un modelo fundacional autonomo: se trata de un fichero de pesos LoRA (formato safetensors, alrededor de 1 GB de repositorio) que se carga mediante la libreria `diffusers` sobre el pipeline `Krea2Pipeline`.

Su proposito es incorporar un concepto o identidad concreta —activada mediante la palabra disparadora `TOK`— a las generaciones del modelo base, siguiendo el flujo habitual de DreamBooth. La relevancia practica es limitada pero clara: permite personalizar Krea 2 sin reentrenar el modelo completo, aprovechando que los LoRA entrenados sobre RAW expresan con fuerza sobre Turbo, lo que reduce la inferencia a 8 pasos sin classifier-free guidance.

El repositorio se publico el 20 de diciembre de 2026, con licencia Apache 2.0, cero descargas y cero likes en el momento de la consulta, y una model card generada automaticamente con secciones sin completar (descripcion de datos de entrenamiento, limitaciones y sesgos marcadas como TODO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre un modelo de difusion texto-a-imagen Krea 2; no se detalla la arquitectura interna del modelo base |
| Parametros totales | No disponible (el repo ocupa 1.0 GB; no se indica el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusion texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors y el ejemplo usa `torch.bfloat16` |
| Idiomas soportados | No disponible (el prompt de texto del pipeline no declara cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA), cargable con `diffusers` |

## Arquitectura y entrenamiento

El adaptador se entreno mediante DreamBooth con el trainer de Krea 2 para `diffusers` (`examples/dreambooth/README_krea2.md`). Krea 2 se distribuye como dos checkpoints: RAW, la base no destilada sobre la que se hace el fine-tuning, y Turbo, un checkpoint destilado de 8 pasos para inferencia rapida. El flujo recomendado es entrenar el LoRA sobre RAW y ejecutarlo sobre Turbo, ya que los LoRA entrenados en RAW se expresan con fuerza en Turbo.

La model card no documenta el numero de imagenes de entrenamiento, los pasos, el learning rate, el rango del LoRA ni la composicion del dataset. Tampoco se especifica si el objetivo de entrenamiento emplea tecnicas adicionales (prior preservation, regularizacion, etc.). La unica informacion operativa concreta es la palabra disparadora `TOK` y la receta de inferencia: 8 pasos con `guidance_scale=0.0` sobre `krea/Krea-2-Turbo` en `bfloat16`.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por un prompt de texto.
- Inyeccion de un concepto o identidad especifica mediante la palabra disparadora `TOK`.
- Compatibilidad con el ecosistema `diffusers`: carga de LoRA, ponderacion, fusion y combinacion de adaptadores.
- Ejecucion sobre el checkpoint Turbo destilado en 8 pasos sin classifier-free guidance.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un modelo de lenguaje.
- No se declaran capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Personalizacion de retratos o personajes: cargar el LoRA sobre `Krea-2-Turbo` y generar imagenes del sujeto entrenado usando `TOK` en el prompt, con 8 pasos de inferencia para iteracion rapida.
- Prototipado creativo: explorar variaciones de un concepto concreto (estilo, personaje, objeto) sin reentrenar el modelo base, aprovechando la naturaleza ligera del adaptador.
- Integracion en pipelines de generacion de imagenes con `diffusers`: el LoRA se carga con `pipe.load_lora_weights()` y puede combinarse con otros adaptadores mediante ponderacion y fusion.
- Generacion de assets para proyectos personales o de investigacion: al estar bajo Apache 2.0, el adaptador puede reutilizarse y modificarse con atribucion.
- Experimentacion academica con DreamBooth: sirve como ejemplo reproducible de un LoRA entrenado sobre Krea 2 RAW y evaluado sobre Turbo.
- Pruebas de concepto de inferencia rapida: validar la receta de 8 pasos con `guidance_scale=0.0` en entornos con GPU consumer antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluacion humana) ni comparaciones con otros LoRA o modelos base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo oficial usa `torch.bfloat16` sobre CUDA; el repo del adaptador ocupa 1.0 GB, pero el modelo base Krea 2 Turbo determina el consumo real de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo apunta a CUDA con `bfloat16`, lo que sugiere GPUs Ampere o superiores (A100, H100, RTX 30/40 series) para aprovechar bfloat16 de forma nativa.
- Cabe en GPU consumer: no confirmado; depende del checkpoint base Krea 2 Turbo, cuyos requisitos no se detallan.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` (unica via documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles. La receta Turbo de 8 pasos sin CFG sugiere inferencia rapida, pero no se aportan numeros.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de otros LoRA o adaptadores DreamBooth sobre Krea 2.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar (descripcion de datos, limitaciones y sesgos marcadas como TODO), por lo que no hay documentacion sobre sesgos del adaptador.
- Riesgo de alucinacion visual y de sobreajuste al concepto entrenado: al ser un LoRA DreamBooth, puede degradar la diversidad de las generaciones o imponer el concepto incluso cuando el prompt no lo solicita.
- La palabra disparadora `TOK` es generica; si se combina con otros LoRA que usen la misma palabra, puede haber interferencias.
- No se declara cobertura linguistica del encoder de texto del pipeline; el comportamiento con prompts en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base Krea 2 puede tener condiciones propias que deben revisarse antes de produccion.
- Repositorio sin descargas ni likes y con fecha de creacion muy reciente: no hay evidencia comunitaria de calidad ni de estabilidad.
- El adaptador debe ejecutarse sobre el checkpoint correcto (Turbo para inferencia, RAW para entrenamiento); cargarlo sobre otro modelo puede producir resultados degradados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rodders81/emmajones
- Modelo base RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- DreamBooth (paper): https://dreambooth.github.io/
- Trainer de Krea 2 para diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
