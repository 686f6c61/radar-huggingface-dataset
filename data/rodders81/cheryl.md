# rodders81/cheryl

## Resumen

Cheryl es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, publicado por el usuario rodders81 en Hugging Face. No se trata de un modelo fundacional autonomo, sino de un conjunto de pesos de ajuste fino (aproximadamente 1 GB de repositorio) que se carga sobre los checkpoints Krea-2-Raw y Krea-2-Turbo desarrollados por Krea. Su funcion es inyectar un concepto o estilo concreto, activado mediante la palabra disparadora `TOK`, en el pipeline de generacion de imagenes de Krea 2.

El adaptador se entrena sobre el checkpoint RAW (la base no destilada) y se ejecuta sobre Turbo, el checkpoint destilado de 8 pasos con el que Krea comercializa inferencia rapida y de alta calidad. Esta separacion permite ajustar el LoRA con un objetivo de difusion completo y luego aprovechar la velocidad de la variante destilada. La relevancia practica es alta para quien ya trabaje con Krea 2: el LoRA es ligero, se carga con `load_lora_weights` de diffusers y no requiere reentrenar el modelo base.

La informacion publicada por el autor es minima: la model card se genero automaticamente a partir del script de entrenamiento y conserva secciones marcadas como pendientes (descripcion de datos, limitaciones, ejemplos de uso). Esto limita la evaluacion rigurosa del adaptador, pero los metadatos tecnicos y el codigo de ejemplo permiten reproducir la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible (el repo ocupa 1.0 GB; el numero de parametros del LoRA no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite bfloat16) |
| Idiomas soportados | no disponible (el prompt de texto depende del codificador del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) |
| Modelo base | krea/Krea-2-Raw (entrenamiento) y krea/Krea-2-Turbo (inferencia) |
| Palabra disparadora | `TOK` |
| Libreria | diffusers (`Krea2Pipeline`) |
| Receta de inferencia | 8 pasos, `guidance_scale=0.0` (sin classifier-free guidance) |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth entrenado sobre Krea-2-Raw con el entrenador oficial de Krea 2 incluido en diffusers (`examples/dreambooth/README_krea2.md`), orquestado presumiblemente mediante Hugging Face Jobs (etiqueta `hf_jobs`). DreamBooth es una tecnica de ajuste fino con pocas imagenes que asocia un identificador raro (`TOK`) a un sujeto o estilo, de modo que el modelo lo reproduce al incluirlo en el prompt. Al ser LoRA, solo se actualizan matrices de bajo rango inyectadas en las capas del modelo base, lo que mantiene el peso del adaptador muy por debajo del de un fine-tuning completo.

Krea 2 se distribuye en dos variantes complementarias: RAW, el modelo base no destilado sobre el que se entrena, y Turbo, una version destilada a 8 pasos pensada para inferencia rapida. El autor indica que los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo, lo que permite combinar la calidad del ajuste con la latencia reducida de la variante destilada. No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, la resolucion ni si hubo regularizacion o tecnicas adicionales.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el concepto o estilo aprendido en el LoRA, activado con la palabra `TOK`.
- Inyeccion de un sujeto o estilo personalizado sobre el modelo base Krea 2 sin reentrenar los pesos fundacionales.
- Inferencia rapida en 8 pasos con `guidance_scale=0.0` al ejecutarse sobre Krea-2-Turbo.
- Composicion y combinacion con otros LoRA mediante las utilidades de carga y fusion de adaptadores de diffusers.
- Control fino del prompt: al ser un adaptador sobre un modelo texto-a-imagen, hereda la capacidad del base para seguir instrucciones textuales, aunque la calidad depende del codificador de texto de Krea 2.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; no aplican a un modelo de difusion de imagen.

## Casos de uso

- Generacion de retratos o personajes consistentes: cargando el LoRA sobre Krea-2-Turbo y usando `TOK` en el prompt se obtiene el sujeto aprendido de forma reproducible en distintas poses y escenas, util para ilustracion editorial o avatares.
- Creacion de estilo visual de marca: si el LoRA captura una estetica concreta, un estudio puede generar variaciones de campanas o material grafico manteniendo coherencia estilistica con 8 pasos de inferencia.
- Prototipado rapido de concept art: la receta Turbo de 8 pasos permite iterar decenas de variaciones en pocos segundos por imagen en una GPU moderna, agilizando la exploracion de direcciones visuales.
- Integracion en pipelines de diffusers: el adaptador se carga con `pipe.load_lora_weights` y se puede encadenar con otros LoRA (pesos, fusion) dentro de flujos automatizados de generacion por lotes.
- Generacion de assets para videojuegos o entornos 3D: el concepto aprendido puede emplearse para producir texturas, retratos de personajes o ilustraciones de referencia con consistencia entre tomas.
- Experimentacion en investigacion sobre personalizacion: al ser un LoRA ligero y con licencia Apache 2.0, sirve como caso de estudio reproducible de DreamBooth sobre un modelo de difusion reciente.
- Demostraciones y pruebas de concepto: el tamano reducido del repo (1 GB) facilita desplegarlo en entornos de demo o notebooks sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un pipeline de difusion texto-a-imagen en bfloat16 sobre Krea-2-Turbo requiere cargar el UNet, el codificador de texto y el VAE; el LoRA anade una sobrecarga pequena (repo de 1 GB) frente al modelo base.
- GPU recomendadas: no declaradas por el autor. Por el perfil de un modelo de difusion moderno, son razonables GPU con 16-24 GB o mas de VRAM (RTX 4090, A100, H100) para ejecucion comoda en bfloat16; no hay confirmacion en la informacion disponible.
- Cabe en GPU de consumo: no confirmado. Depende del modelo base Krea 2, no del LoRA; el adaptador en si es ligero.
- Opciones de despliegue: diffusers (`Krea2Pipeline` con `load_lora_weights`), que es el metodo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion de imagen en este contexto).
- Latencia y throughput: no disponibles. La receta Turbo de 8 pasos sugiere inferencia rapida, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rodders81/cheryl | LoRA DreamBooth sobre Krea 2 | no disponible (repo 1.0 GB) | no aplica | Apache 2.0 | Hugging Face |
| krea/Krea-2-Turbo | Modelo base destilado texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| krea/Krea-2-Raw | Modelo base no destilado texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA DreamBooth para difusion | Adaptadores de personalizacion | variable | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento ni de parametros de los modelos base en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La model card se genero automaticamente y contiene secciones sin completar (datos de entrenamiento, limitaciones, ejemplos de uso), por lo que no hay documentacion sobre el dataset ni sobre sesgos introducidos por el LoRA.
- Riesgo de sobreajuste al concepto aprendido: un DreamBooth con pocas imagenes puede degradar la diversidad de las generaciones o filtrar artefactos del conjunto de entrenamiento.
- El LoRA solo se activa con `TOK`; sin esa palabra el adaptador no aporta el concepto, y su efecto puede diluirse si se combina con otros LoRA o con prompts muy largos.
- La calidad final depende del modelo base Krea 2 y de su codificador de texto; no se documentan los idiomas soportados por el prompt.
- La receta de inferencia documentada (8 pasos, `guidance_scale=0.0`) esta pensada para Turbo; usarla sobre RAW u otros ajustes puede dar resultados distintos.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial del modelo base Krea 2 debe verificarse en su propia licencia, no incluida en esta informacion.
- Sin datos publicados de benchmarks, evaluaciones de fidelidad al concepto ni pruebas de robustez; conviene validar el adaptador en el caso de uso concreto antes de llevarlo a produccion.
- Riesgo de alucinacion visual (artefactos, anatomia incorrecta, texto ilegible en la imagen) inherente a los modelos de difusion, no cuantificado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodders81/cheryl
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- DreamBooth (paper): https://dreambooth.github.io/
- Entrenador Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
