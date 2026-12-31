# Rupert-Griffin12/Naidan-Duo-Interaction-Control

## Resumen

Naidan-Duo-Interaction-Control (双人互动 · Duo Interaction Control) es una LoRA de control de composición y acción, publicada por Rupert-Griffin12, que se aplica sobre modelos de difusión de imagen a texto para representar interacciones físicas entre dos personas: cargar en brazos, llevar a caballito, levantar por la cintura, abrazos, sentarse en el regazo, asistencia en posturas de equilibrio, estiramientos asistidos y agarres de baile. No es un modelo base, sino un adaptador de bajo rango (entre 148,7 MB y 234,7 MB según la variante) destinado a ComfyUI y a la librería `diffusion-single-file`.

Su relevancia radica en un problema concreto: los modelos de difusión genéricos fallan al generar contacto físico entre dos cuerpos, mezclando extremidades entre personas o produciendo miembros de más. Según el autor, la LoRA se entrenó con 150 fotografías de cuerpo entero de dos adultos, mitad en interior y mitad en exterior, y se publica en dos versiones: una para el checkpoint Krea 2 y otra para MOSS Image, con el token de activación `duointeractcontrol`.

El proyecto incluye una guía de escritura de prompts por persona (brazo derecho, brazo izquierdo, pierna derecha, pierna izquierda, torso y mirada) indicando explícitamente quién soporta el peso, lo que convierte al adaptador en una herramienta de control composicional más que en un estilo estético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion de imagen a texto; no se dispone de la arquitectura del modelo base |
| Parametros totales | No disponible en parametros propios; el fichero de pesos ocupa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors (no cuantizado) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | mitnc-1.0 (categoria `other`, con archivo LICENSE en el repositorio) |
| Formato de pesos | safetensors (single file) |

Datos adicionales: pipeline `text-to-image`, libreria `diffusion-single-file`, tamano del repositorio 0,4 GB, 22 descargas y 1 me gusta en el momento de la consulta. Creado el 2026-12-29 y actualizado el 2026-12-31.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del adaptador: la model card no indica dimension de rango, bloques objetivo ni capas intervenidas, solo que es un LoRA con intensidad recomendada de 1,0. Los modelos base sobre los que se probo son Krea 2 (checkpoint de prueba `darkbeast5C_K2T_bf16`) y MOSS Image (checkpoint de prueba `pornmasterMoss_mix_v2_bf16`), ambos modelos de difusion de imagen a texto con arquitectura no especificada en la informacion disponible.

El entrenamiento se realizo, segun las notas de publicacion del autor, sobre 150 fotografias de cuerpo entero de dos adultos en estudios, salones, jardines y playas, con la mitad en interior y la mitad en exterior, cubriendo las combinaciones hombre-hombre, hombre-mujer y mujer-mujer. No se informa del numero de pasos, tasa de aprendizaje, resolucion de entrenamiento ni composicion exacta del dataset. No hay mencion a tecnicas como DPO, RLHF o preentrenamiento adicional: se trata de un fine-tuning supervisado especifico de tarea.

La innovacion practica del adaptador es el control relacional: el prompt debe describir la relacion y la asignacion de peso entre las dos personas, con un parrafo por persona en el orden brazo derecho, brazo izquierdo, pierna derecha, pierna izquierda, torso y mirada. El objetivo declarado es evitar el intercambio de extremidades entre sujetos y la aparicion de miembros extra.

## Capacidades

- Generacion de imagenes de dos personas en contacto fisico: cargas en brazos tipo princesa, caballito, carga al hombro, levantamiento por la cintura, abrazos, posicion sentada en el regazo, asistencia en posturas invertidas, estiramientos asistidos, pulsos y agarres de baile.
- Control composicional guiado por prompt: asigna que mano reposa donde, que pierna esta apoyada y quien soporta el peso.
- Consistencia anatomica entre dos sujetos: el autor afirma que evita el intercambio de miembros entre personas y las extremidades sobrantes.
- Escritura estructurada del prompt: admite un formato de frase de plano inicial mas un parrafo por persona.
- Compatibilidad con ComfyUI y con la libreria `diffusion-single-file`.
- Soporte de superposicion con otros LoRA: varias imagenes de ejemplo cargan LoRA adicionales, aunque la intensidad indicada corresponde solo a este archivo.
- Idiomas de prompt: chino e ingles.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento: es un adaptador de generacion de imagen.

## Casos de uso

- Coreografia y previsualizacion de danza: generar tomas de agarres de baile de salon y cargas para presentar ideas a clientes o coreografos, usando el formato de prompt por persona para fijar quien sostiene el peso y donde se colocan las manos.
- Ilustracion editorial y narrativa: producir escenas de dos personajes interactuando (rescar en brazos, abrazos, estiramientos asistidos) con control de la postura, algo que los modelos base suelen resolver con membros mezclados.
- Prototipado de poses para fotografia: previsualizar planos de cuerpo entero en estudio o exterior (playa, cesped, salon) antes de una sesion real, con la ventaja de poder especificar la distribucion de apoyos.
- Rehabilitacion y ejercicio asistido ilustrado: representar estiramientos asistidos, asistencia en posturas invertidas o agarres de sujecion para material divulgativo, indicando explicitamente que persona estabiliza a la otra.
- Contenido para la industria del entretenimiento y de la imagen digital: generacion de tomas de dos adultos en interiores y exteriores sobre checkpoints como Krea 2 o MOSS Image, aprovechando el rango de 8 pasos con CFG 1 de la version Krea 2 para iteracion rapida.
- Evaluacion de fallos anatomico-composicionales en investigacion: usar el adaptador como sonda para medir si un modelo base maneja coherencia de miembros entre dos sujetos bajo contacto fisico, comparando configuraciones de pasos y CFG.
- Flujos de trabajo en ComfyUI con multiples LoRA: combinarlo con otros adaptadores de estilo, manteniendo la intensidad en 1,0 para este archivo y ajustando el resto, segun el esquema documentado en las imagenes de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta configuraciones de ejemplo, no metricas cuantitativas:

| Version | Checkpoint de prueba | LoRA | Pasos | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1 | 35 | 3 | er_sde · simple |

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador por separado. El consumo depende del checkpoint base (Krea 2 o MOSS Image), cuya arquitectura y requisitos no se documentan en la informacion proporcionada.
- VRAM del adaptador en si: entre 148,7 MB y 234,7 MB de pesos en safetensors, mas el costo de cargarlos en el grafo de difusion; el peso esta dominado por el modelo base.
- GPU recomendadas: no disponibles. El uso indicado es la generacion de imagenes con checkpoints declarados en bf16, lo que suele requerir GPUs con memoria suficiente para esos checkpoints; no se aportan cifras concretas.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada, porque depende del checkpoint base. La version Krea 2 funciona con 8 pasos y CFG 1, lo que reduce el tiempo de inferencia respecto a configuraciones mas largas.
- Opciones de despliegue: ComfyUI (es el ecosistema objetivo, segun las etiquetas), libreria `diffusion-single-file`, y cualquier motor compatible con LoRA aplicables sobre los checkpoints base. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles. La configuracion de 8 pasos con Euler simple en la version Krea 2 es indicativa de un regimen de baja latencia, y los 35 pasos con er_sde de la version MOSS Image son mas exigentes.

## Comparativa con modelos similares

No se han descrito alternativas equivalentes en la informacion disponible. La siguiente tabla resume el unico comparativo documentado, entre las dos variantes del propio adaptador y sus checkpoints de prueba:

| Variante | Modelo base de prueba | Prompt cue | Tamano de pesos | Pasos | CFG | Sampler |
|---|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | `duointeractcontrol` | 234,7 MB | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | `duointeractcontrol` | 148,7 MB | 35 | 3 | er_sde · simple |

La model card enlaza tambien un trabajo relacionado, Group Photo Control, del mismo autor, orientado al control de fotografia de grupo; no se proporcionan datos comparativos de rendimiento frente a el.

## Limitaciones y advertencias

- El propio autor advierte de que las posiciones invertidas y las orientaciones de cabeza a pies aun no son fiables.
- El adaptador es especifico de dos personas: no se documenta su comportamiento con mas de dos sujetos en contacto.
- Dependencia estricta de la convencion de prompt: hay que empezar con `duointeractcontrol`, una frase de plano y relacion, y un parrafo por persona en el orden brazo derecho, brazo izquierdo, pierna derecha, pierna izquierda, torso y mirada. Ignorar el formato reduce la eficacia.
- El dataset de entrenamiento es pequeno (150 imagenes) y de sujetos adultos en entornos controlados (estudio, salon, cesped, playa), de desplazamiento potencial a otros contextos como interior urbano o espacios cerrados con poca luz.
- No hay metricas publicadas de fidelidad de poses, plausibilidad anatomica ni evaluacion con indicadores automaticos, por lo que las afirmaciones del autor sobre miembros extra y asignacion de extremidades no estan verificadas de forma independiente.
- Licencia MITNC-1.0 (categoria `other`): las condiciones de uso comercial deben consultarse en el archivo LICENSE del repositorio; no se pudo confirmar a partir de la informacion disponible si el uso comercial esta permitido o restringido.
- El uso esta orientado a material de dos adultos con contacto fisico; la model card cita checkpoints y ejemplos de la comunidad de terceros, y conviene verificar sus propias restricciones de uso antes de publicar resultados.
- El adaptador no incluye recomendaciones de seguridad ni filtros de contenido; cualquier despliegue en produccion debe anadir su propia moderacion.
- Modelo con adopcion minima en el momento de la consulta (22 descargas, 1 me gusta), lo que implica poca validacion comunitaria y riesgo de compatibilidad con versiones futuras de los checkpoints base.
- Repositorio actualizado el mismo dia de la consulta (2026-12-31): los ficheros y la documentacion pueden cambiar sin aviso; se ofrece un archivo SHA256SUMS.txt para verificar integridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Duo-Interaction-Control
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Duo-Interaction-Control/blob/main/LICENSE
- Suma SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Duo-Interaction-Control/blob/main/SHA256SUMS.txt
- Peso version Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Duo-Interaction-Control/resolve/main/duointeractcontrol_krea2--v3486653.safetensors?download=true
- Peso version MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Duo-Interaction-Control/resolve/main/duointeractcontrol_moss--v3498433.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de control: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control
- Grupo e interaccion: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/control/control-groups
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486653
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498433
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063033
- Ajemplos en Civitai, modelo 3063033: https://civitai.com/models/3063033
  - Version 3486653 (Krea 2): https://civitai.com/models/3063033?modelVersionId=3486653
  - Version 3498433 (MOSS Image): https://civitai.com/models/3063033?modelVersionId=3498433
- Imagenes de ejemplo: https://civitai.com/images/150882507, https://civitai.com/images/150882513, https://civitai.com/images/150033295, https://civitai.com/images/150033299, https://civitai.com/images/150033310
- Trabajo relacionado (Group Photo Control): https://huggingface.co/Rupert-Griffin12
