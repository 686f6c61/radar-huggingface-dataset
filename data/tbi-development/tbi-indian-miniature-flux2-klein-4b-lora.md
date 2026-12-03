# Tbi-development/tbi-indian-miniature-flux2-klein-4b-lora

## Resumen

TBI Indian Miniature es un adaptador LoRA de estilo para el modelo de difusion texto-a-imagen FLUX.2 [klein] 4B Base, desarrollado por The Brihaspati Infotech (Tbi-development). Su funcion es generar cualquier escena con la estetica de la pintura en miniatura india clasica, el arte de los talleres cortesanos indios: perspectiva plana, campos de color mate, linea fina, textiles estampados y bordes pintados. Se entreno exclusivamente con imagenes de museo de dominio publico (CC0) y se distribuye bajo licencia Apache-2.0.

El adaptador es notablemente ligero: 48 MB, entrenado en 25 minutos sobre una unica GPU de 16 GB, a 512 px, y funciona a 1.024 px y en formato retrato. El autor declara una mejora medible del ajuste estilistico: la similitud de estilo con pinturas reales (CLIP ViT-L/14) sube de 0,614 en el modelo base a 0,790 con el LoRA, frente a 0,874 de las pinturas reales, cerrando aproximadamente dos tercios de la brecha. La adherencia al prompt se mantiene practicamente igual (CLIP score 30,35 base frente a 30,74 con LoRA).

Es relevante ahora porque demuestra que un adaptador de estilo de bajo coste puede especializar un modelo base de 4B en un dominio artistico historico concreto sin sacrificar el seguimiento de instrucciones, y con una licencia permisiva que permite uso comercial. La palabra de activacion es `tbi_miniature style Indian miniature painting`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion FLUX.2 [klein] 4B Base |
| Parametros totales | no disponible (adaptador de 48 MB; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en precision de entrenamiento; el base admite las cuantizaciones habituales de diffusers) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato diffusers, etiqueta template:sd-lora) |

## Arquitectura y entrenamiento

Se trata de un LoRA de estilo, no de un modelo completo. Se aplica sobre black-forest-labs/FLUX.2-klein-base-4B, un modelo de difusion de 4.000 millones de parametros, y modifica sus pesos mediante adaptadores de bajo rango. El adaptador pesa 48 MB y se entreno durante 25 minutos en una sola GPU de 16 GB, a una resolucion de 512 px, aunque el autor indica que funciona correctamente a 1.024 px y en orientacion retrato.

El dataset de entrenamiento esta compuesto exclusivamente por imagenes de museo de dominio publico (CC0) de pintura cortesana india datada aproximadamente entre 1560 y la decada de 1830. No se especifican el numero de imagenes ni el de pasos de entrenamiento. No hay informacion sobre el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo esperable en un adaptador de estilo. La innovacion principal es la limpieza y trazabilidad del corpus (dominio publico verificado) y la eficiencia del entrenamiento, que permite obtener un cambio de estilo marcado con un coste computacional minimo.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo de miniatura india clasica (perspectiva plana, color mate, linea fina, textiles estampados, bordes pintados).
- Transferencia de estilo a cualquier tematica: retratos reales, escenas ragamala, leyendas de Krishna, pero tambien temas contemporaneos como ingenieros de software, partidos de cricket, mercados callejeros o astronautas.
- Formato retrato y resolucion de trabajo hasta 1.024 px.
- Mantenimiento del seguimiento de prompt del modelo base (CLIP score practicamente identico).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidades multilingues: no disponibles; los prompts documentados estan en ingles.

## Casos de uso

- Ilustracion editorial y de libros: generar portadas o ilustraciones interiores con estetica de miniatura india para publicaciones sobre historia, arte o cultura del sur de Asia, con coherencia estilistica en toda la serie.
- Diseno de producto y merchandising: crear estampados, posteres y articulos de regalo con motivos cortesanos indios a partir de descripciones textuales, aprovechando la licencia Apache-2.0 para uso comercial.
- Patrimonio cultural y divulgacion museistica: producir material visual didactico que explique el estilo de la miniatura india, incluyendo recreaciones de escenas historicas o comparativas didacticas entre pasado y presente.
- Contenido para redes sociales y campanas: generar imagenes llamativas que combinen temas modernos (tecnologia, deporte, vida urbana) con el lenguaje visual de la pintura cortesana, un contraste que funciona bien en feed.
- Prototipado rapido en estudios de diseno: explorar direcciones artisticas en minutos con un adaptador de 48 MB sobre una GPU de 16 GB, antes de encargar ilustracion final a un artista.
- Educacion y talleres de arte: mostrar al alumnado como se traduce una descripcion textual en un estilo pictorico historico concreto, con prompts controlados y resultados reproducibles por semilla.
- Videojuegos y narrativa visual: generar arte conceptual o ilustraciones de ambientacion para juegos y ficciones ambientadas en la India precolonial, manteniendo un estilo consistente entre assets.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Modelo base | Con LoRA | Referencia (pinturas reales) |
|---|---|---|---|
| Similitud de estilo (CLIP ViT-L/14 coseno) | 0,614 | 0,790 | 0,874 |
| CLIP score de adherencia al prompt (ViT-L/14) | 30,35 | 30,74 | no disponible |

El conjunto de evaluacion es "TBI miniature style test", con 12 prompts y 2 semillas (24 imagenes). El autor afirma que la imagen con LoRA fue mas cercana al estilo real en las 24 comparaciones lado a lado. No hay resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 48 MB; el modelo base FLUX.2 [klein] 4B requiere aproximadamente 8-12 GB en precision media y puede caber en 16 GB con cuantizacion o atencion optimizada.
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) para maxima resolucion y throughput; RTX 3090/4080 (16-24 GB) para uso individual.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (el autor entreno el adaptador en una GPU de 16 GB); en 8-12 GB puede requerir cuantizacion del base.
- Opciones de despliegue: diffusers (libreria declarada), con soporte de carga de LoRA mediante `load_lora_weights`; tambien es compatible con pipelines que integren diffusers (ComfyUI con nodos de FLUX, por ejemplo). No se documenta soporte nativo en llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El entrenamiento del adaptador fue de 25 minutos en una GPU de 16 GB, dato que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Notas |
|---|---|---|---|---|---|
| TBI Indian Miniature (este) | LoRA de estilo sobre FLUX.2 klein 4B | 48 MB (base 4B) | hasta 1.024 px | Apache-2.0 | Especializado en miniatura india; similitud de estilo 0,790 |
| FLUX.2 [klein] 4B Base | Modelo de difusion base | 4B | no disponible | segun el modelo base | Sin especializacion de estilo; similitud 0,614 en el test del autor |
| LoRAs de estilo genericos para FLUX | Adaptadores de estilo | variable | variable | variable | No hay datos comparativos publicados en la informacion disponible |

No se dispone de comparaciones con otros adaptadores de estilo de miniatura india en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false`).
- El conjunto de evaluacion es pequeno (12 prompts x 2 semillas) y propio del autor, por lo que la generalizacion del resultado es limitada.
- Al ser un LoRA de estilo, hereda los sesgos y limitaciones del modelo base FLUX.2 [klein] 4B, no documentados en esta ficha.
- Riesgo de alucinacion visual: el modelo puede generar detalles, textos o elementos decorativos inexistentes o anacronicos al mezclar temas modernos con el estilo historico.
- El estilo se aprendio de pinturas de corte entre 1560 y 1830; puede reproducir convenciones de representacion historicas (por ejemplo, jerarquias de figura o estereotipos de genero) que conviene revisar antes de publicar.
- Idiomas soportados no documentados; los prompts de ejemplo estan en ingles y no se garantiza el rendimiento en castellano u otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base FLUX.2 [klein] 4B tiene su propia licencia que debe respetarse adicionalmente.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tbi-development/tbi-indian-miniature-flux2-klein-4b-lora
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/Tbi-development/tbi-indian-miniature
- Modelo base FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Web del autor (The Brihaspati Infotech): https://www.brihaspatitech.com/
