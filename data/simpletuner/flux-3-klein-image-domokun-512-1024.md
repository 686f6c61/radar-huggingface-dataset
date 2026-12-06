# SimpleTuner/flux-3-klein-image-domokun-512-1024

## Resumen

SimpleTuner/flux-3-klein-image-domokun-512-1024 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base black-forest-labs/flux-3-image-klein-base, un modelo de difusion texto-a-imagen de la familia FLUX 3. El adaptador ha sido producido por SimpleTuner, el conjunto de herramientas de entrenamiento fine-tuning del mismo nombre, y su proposito es especializar el modelo base en la generacion de la mascota Domo-kun (la figura marron cuadrada de la cadena NHK) en distintos contextos y escenarios descritos por prompt.

Se trata de un LoRA estandar de rango 32 y alpha 32, entrenado durante 185 epocas y 10.000 pasos sobre un dataset muy reducido de 27 imagenes duplicadas en dos resoluciones (512 px y 1024 px). El text encoder no fue entrenado, por lo que en inferencia se reutiliza el del modelo base. El adaptador se distribuye en formato diffusers y esta pensado para cargarse junto al pipeline Flux3ImagePipeline.

Su relevancia es acotada: no es un modelo fundacional sino un ejemplo de personalizacion ligera de un modelo de difusion moderno con muy pocos datos. Resulta util para estudiar como se comporta un LoRA de bajo rango sobre FLUX 3 con un dataset minimo y para reproducir el flujo de entrenamiento de SimpleTuner con prediccion flow matching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusion FLUX 3 image (flow matching) |
| Parametros totales | no disponible (el LoRA tiene rango 32; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | bf16 nativo; cuantizacion opcional qint8 via optimum.quanto (no usada en entrenamiento) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | other |
| Formato de pesos | diffusers (PEFT LoRA), compatible con safetensors en el repo |
| Modelo base | black-forest-labs/flux-3-image-klein-base |
| Rango LoRA / alpha | 32 / 32.0 |
| Dropout LoRA | 0.0 |
| Tamano del repo | 1.9 GB |
| Resoluciones de entrenamiento | 512x512 y 1024x1024 |
| Pasos de inferencia recomendados | 50 |
| CFG recomendado | 3.5 |
| Sampler recomendado | FlowMatchEulerDiscreteScheduler |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar (modo Standard, inicializacion default) inyectado sobre el transformer del modelo base FLUX 3 image klein, que emplea prediccion flow matching. El entrenamiento se realizo con SimpleTuner en una sola GPU, con micro-batch de 1 y acumulacion de gradientes de 1 (batch efectivo 1), gradient checkpointing activado, optimizador adamw_bf16 y precision BF16 pura en los parametros entrenables, manteniendo el modelo base en su precision original (no_change). La tasa de aprendizaje fue 0.0001 con schedule constant_with_warmup y 25 pasos de calentamiento; el max grad norm se fijo en 1.0.

El dataset, denominado domokun, consta de 27 imagenes repetidas en dos configuraciones (domokun-512 y domokun-1024), con recorte aleatorio cuadrado y un unico aspect bucket por resolucion. No se uso prompt de validacion durante el entrenamiento, la probabilidad de caption dropout fue del 0.0 % y el text encoder no se entreno. La innovacion tecnica destacable es minima: se trata de un caso de personalizacion con muy pocos datos, sin tecnicas de decodificacion especulativa ni atencion lineal propias.

## Capacidades

- Generacion texto-a-imagen condicionada por prompt, heredada del modelo base FLUX 3 image klein.
- Generacion imagen-a-imagen (el pipeline y los tags incluyen image-to-image).
- Especializacion en la mascota Domo-kun: el adaptador aprende a representar la figura marron cuadrada en escenarios como playa, parque nevado, retrato de estudio o ilustracion.
- Soporte de prompt negativo (negative_prompt), aunque los ejemplos usan cadena vacia.
- Compatibilidad con el pipeline Flux3ImagePipeline de SimpleTuner y con diffusers.
- Cuantizacion opcional a qint8 con optimum.quanto para reducir VRAM en inferencia.
- No entrena el text encoder, por lo que las capacidades linguisticas dependen integramente del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un modelo de generacion de imagenes.

## Casos de uso

- Generacion de imagenes de marca o mascota: el LoRA reproduce Domo-kun de forma consistente en distintos escenarios (playa, nieve, estudio), util para material promocional o fan art controlado.
- Prototipado de personalizacion con pocos datos: sirve como referencia para evaluar como responde FLUX 3 a un LoRA de rango 32 entrenado con solo 27 imagenes, antes de invertir en datasets mayores.
- Pruebas de pipelines de difusion: permite validar la integracion de Flux3ImagePipeline y la carga de adaptadores PEFT en entornos de investigacion.
- Generacion de ilustraciones tematicas: con prompts como el zorro antropomorfo o el retrato de estudio, se pueden producir variaciones estilizadas para maquetas o presentaciones.
- Experimentos de cuantizacion: al documentarse qint8 via optimum.quanto, es un banco de pruebas para medir el impacto de la cuantizacion en la calidad de imagen con un LoRA concreto.
- Educacion y divulgacion: ejemplo reproducible de entrenamiento LoRA con SimpleTuner (learning rate, schedule, grad checkpointing) para talleres o tutoriales.
- Generacion de assets a resolucion 512 y 1024: el adaptador fue entrenado en ambas resoluciones, lo que permite producir imagenes cuadradas en esos dos tamanos sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 1.9 GB y el entrenamiento se hizo en una sola GPU con gradient checkpointing y BF16.
- El codigo de inferencia permite ejecutar en CUDA, MPS o CPU; en CPU la latencia sera muy alta.
- Cuantizacion opcional a qint8 con optimum.quanto para reducir el consumo de VRAM del transformer.
- GPU recomendadas: no disponible en la informacion; por el tamano del adaptador y el uso de BF16, se requiere una GPU con memoria suficiente para el modelo base completo, no solo para el LoRA.
- Cabe en GPU de consumo: no confirmado; depende del modelo base FLUX 3 image klein, cuyas necesidades de VRAM no se detallan.
- Opciones de despliegue: diffusers con Flux3ImagePipeline (via simpletuner) y carga de pesos LoRA con load_lora_weights; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion en este caso).
- Latencia y throughput: no disponibles; los ajustes de referencia son 50 pasos de inferencia, CFG 3.5, sampler FlowMatchEulerDiscreteScheduler y semilla 42.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/flux-3-klein-image-domokun-512-1024 | LoRA sobre FLUX 3 image | rango 32 (base no disponible) | no aplica | other | Hugging Face, 104 descargas |
| black-forest-labs/flux-3-image-klein-base | Modelo base de difusion texto-a-imagen | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Otros LoRA de SimpleTuner sobre FLUX | LoRA PEFT | variable | no aplica | other | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas no es posible.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (27 imagenes), lo que limita la generalizacion y favorece el sobreajuste al estilo y composicion de esas imagenes.
- No se uso prompt de validacion durante el entrenamiento, por lo que no hay evidencia publicada de calidad fuera de la galeria de ejemplos.
- El text encoder no fue entrenado: cualquier limitacion linguistica o de comprension de prompts proviene del modelo base.
- Riesgo de alucinacion visual y de artefactos en composiciones no vistas, especialmente fuera de las resoluciones 512x512 y 1024x1024.
- Sesgos: no documentados; al especializarse en una mascota concreta, puede reproducir de forma no deseada rasgos de las imagenes de entrenamiento.
- Licencia "other": es necesario revisar los terminos exactos antes de uso comercial; la licencia del adaptador puede heredar restricciones del modelo base.
- El modelo base FLUX 3 image klein tiene su propia licencia y condiciones de uso que deben respetarse.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso, pese a que la ficha generica de modelos de texto pudiera sugerirlo.
- Los ejemplos de la model card usan un caracter especial (cuadrado marron) como placeholder del sujeto, lo que puede requerir adaptacion del prompt en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SimpleTuner/flux-3-klein-image-domokun-512-1024
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Repositorio de SimpleTuner: no disponible en la informacion proporcionada
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada
