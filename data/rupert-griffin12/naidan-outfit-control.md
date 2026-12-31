# Rupert-Griffin12/Naidan-Outfit-Control

## Resumen

Naidan-Outfit-Control es un LoRA de control de vestuario para modelos de difusion texto-a-imagen, desarrollado por Rupert-Griffin12. No es un modelo base, sino un adaptador de bajo rango (0,4 GB en el repositorio) que se carga sobre checkpoints de terceros de las familias Krea 2 y MOSS Image, con variantes independientes para cada una. Resuelve un problema muy concreto de la generacion de imagenes: la omision o mezcla de prendas al describir un atuendo completo, forzando al modelo a renderizar cada pieza en un orden fijo desde el sombrero hasta el calzado.

El adaptador se entrena con 120 fotografias de atuendos cotidianos de una o dos personas, con luz diurna difusa y fondos neutros (paredes, puertas, ventanas, fachadas). Se activa con el token `outfitcontrol` y esta pensado para ComfyUI. La model card lo marca como material 18+ (etiqueta `not-for-all-audiences`), ya que cubre tambien escenarios semidesnudos en los que las prendas se retiran parcialmente pero los accesorios permanecen.

Su relevancia es acotada: es un adaptador especializado, con 30 descargas y 1 like en el momento de la ficha, orientado a ilustracion de personajes y control de continuidad de vestuario. No aporta capacidades de razonamiento ni texto; su unico proposito es la fidelidad de la indumentaria en la generacion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen; no es un modelo base |
| Parametros totales | no disponible (no se declaran parametros; el repo ocupa 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en safetensors (variante Krea 2 de 234,7 MB y variante MOSS Image de 148,7 MB) |
| Idiomas soportados | zh, en (idiomas de los prompts de la model card) |
| Licencia | mitnc-1.0 (campo `license: other` en Hugging Face) |
| Formato de pesos | safetensors, archivo unico (`diffusion-single-file`) |
| Modelos base compatibles | Krea 2 (version v3510295) y MOSS Image (version v3510339) |
| Token de activacion | `outfitcontrol` |
| Entorno recomendado | ComfyUI |
| Clasificacion de contenido | 18+ / not-for-all-audiences |

## Arquitectura y entrenamiento

Se trata de un LoRA de difusion, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion y proyeccion de un checkpoint de difusion ya entrenado. El repositorio contiene dos ficheros safetensors independientes, uno por familia de modelo base, lo que implica que el adaptador no es portable entre Krea 2 y MOSS Image: cada uno se entrena contra la arquitectura y el espacio latente de su checkpoint.

El entrenamiento se realizo sobre 120 fotografias de atuendos de uso diario, con una o dos personas por imagen, iluminacion diurna difusa y fondos sencillos. La model card no informa del numero de pasos, la tasa de aprendizaje, el rank del LoRA ni del proceso de curacion del dataset. El objetivo declarado es la exhaustividad: describir prenda por prenda en un orden fijo (sombrero, cuello, capa exterior, capa interior, parte inferior, cinturon, calcetines, calzado, bolso, reloj), redactando cada pieza como color, material, corte, nombre y estado.

La innovacion no es arquitectonica sino de condicionamiento: el adaptador aprende a mantener la coherencia de accesorios cuando algunas prendas se retiran parcialmente en la generacion (chaqueta abierta, pantalon bajado), de modo que sombrero, calcetines, zapatos, reloj y bolso siguen apareciendo. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada a descripciones detalladas de vestuario.
- Control de atuendos completos de pies a cabeza: sombrero, collar, chaqueta (abierta o cerrada), remetido de la camiseta, vueltas de puño, forma de la hebilla, calcetines, zapatos, lado del bolso bandolera y muñeca del reloj.
- Fidelidad en el orden de descripcion: el prompt debe seguir la secuencia sombrero a reloj para obtener el resultado esperado.
- Soporte de escenarios semidesnudos con retencion de accesorios, util para continuidad de personaje.
- Compatible con ComfyUI y con el pipeline `text-to-image` de Hugging Face.
- Soporte multilingue limitado a zh y en en los prompts de ejemplo de la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking: es un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de personajes con continuidad de vestuario: el modelo permite fijar en cada prompt el mismo conjunto de prendas con colores, materiales y ajuste, gracias al orden fijo de descripcion y al token `outfitcontrol`, lo que reduce la deriva de indumentaria entre imagenes de una misma serie.
- Diseno de moda conceptual rapido: se puede iterar sobre variantes de un atuendo cambiando solo una pieza del prompt (por ejemplo, el tipo de chaqueta o la forma de la hebilla) sin que el resto del conjunto se descoloque.
- Fichas de producto o catalogos ficticios: describir prenda por prenda con material y corte concretos permite generar imagenes de referencia de conjuntos completos sobre fondos neutros, alineadas con el tipo de datos de entrenamiento (luz difusa, paredes y fachadas).
- Storyboards y guiones graficos: en secuencias donde el personaje cambia de estado de vestimenta (chaqueta abierta, pantalon bajado) los accesorios se mantienen, lo que ayuda a la coherencia entre planos.
- Prototipado de prompts para pipelines de difusion: sirve como banco de pruebas de como influye la formulacion color + material + corte + nombre + estado en el resultado final, antes de trasladar la plantilla a otros checkpoints.
- Generacion de contenido para adultos con control de indumentaria: la model card lo declara explicitamente para material 18+, con la particularidad de que sostiene accesorios en escenas semidesnudas; requiere verificacion de cumplimiento normativo y de las politicas de la plataforma de destino.
- Integracion en flujos ComfyUI existentes: al ser un safetensors unico de 150-235 MB, se carga como nodo LoRA sobre el checkpoint base con fuerza 1,0 sin reentrenar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta ajustes de prueba verificados para cada variante:

| Version | Checkpoint de prueba | Fuerza LoRA | Steps | CFG | Sampler / Schedule |
|---|---|---|---|---|---|
| Krea 2 (v3510295) | `darkbeast5C_K2T_bf16` | 1,0 | 8 | 1 | Euler / simple |
| MOSS Image (v3510339) | `pornmasterMoss_mix_v2_bf16` | 1,0 | 35 | 3 | er_sde / simple |

## Requisitos de hardware

- VRAM: no disponible de forma especifica. El adaptador pesa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image); la VRAM real la determina el checkpoint base sobre el que se carga, no el LoRA.
- GPU recomendadas: no disponible en la informacion proporcionada. Al tratarse de un LoRA sobre modelos de difusion, los requisitos dependen del checkpoint base y de la resolucion de salida.
- GPU de consumo: no se indica si cabe en tarjetas de consumo; depende igualmente del modelo base.
- Despliegue: ComfyUI es el entorno referenciado por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion; el pipeline declarado es `text-to-image` con libreria `diffusion-single-file`.
- Latencia y throughput: no disponibles. Los unicos datos de coste computacional son los pasos de muestreo: 8 pasos con CFG 1 en Krea 2 y 35 pasos con CFG 3 en MOSS Image.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio incluye dos variantes del mismo adaptador, que son la comparacion natural:

| Aspecto | Krea 2 (v3510295) | MOSS Image (v3510339) |
|---|---|---|
| Tamano del fichero | 234,7 MB | 148,7 MB |
| Checkpoint de prueba | `darkbeast5C_K2T_bf16` | `pornmasterMoss_mix_v2_bf16` |
| Steps / CFG | 8 / 1 | 35 / 3 |
| Sampler / schedule | Euler / simple | er_sde / simple |
| Token de activacion | `outfitcontrol` | `outfitcontrol` |
| Licencia | mitnc-1.0 | mitnc-1.0 |

## Limitaciones y advertencias

- Contenido 18+: la model card marca el modelo como `not-for-all-audiences` y lo restringe a lectores adultos. No es apto para plataformas con politicas de contenido estricto sin revision previa.
- Licencia no estandar: el campo de Hugging Face es `license: other` con nombre `mitnc-1.0` y enlace a un fichero LICENSE; no es una licencia MIT estandar, por lo que conviene leer los terminos antes de cualquier uso comercial.
- Dependencia del checkpoint base: el LoRA esta entrenado y probado contra checkpoints concretos (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`); su comportamiento sobre otros modelos de la misma familia no esta documentado.
- Sensibilidad al formato del prompt: el resultado depende de seguir el orden fijo sombrero a reloj y de la sintaxis color + material + corte + nombre + estado; prompts fuera de esa estructura pueden degradar la fidelidad de las prendas.
- Dataset reducido: 120 imagenes de una o dos personas con luz difusa y fondos neutros; no hay datos de generalizacion a otras condiciones de iluminacion, poses complejas ni grupos grandes.
- Idiomas: solo se documentan prompts en zh y en; no hay evidencia de soporte para castellano ni otras lenguas.
- Riesgo de alucinacion de prendas: no se publican tasas de exito ni evaluaciones cuantitativas sobre omision o adicion de piezas.
- Adopcion muy baja: 30 descargas y 1 like en el momento de la ficha, sin comunidad ni soporte documentado.
- No se han publicado resultados de benchmarks en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control/blob/main/SHA256SUMS.txt
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control/resolve/main/outfitcontrol_krea2--v3510295.safetensors
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control/resolve/main/outfitcontrol_moss--v3510339.safetensors
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079240
- Civitai, version Krea 2: https://civitai.com/models/3079240?modelVersionId=3510295
- Civitai, version MOSS Image: https://civitai.com/models/3079240?modelVersionId=3510339
- Ejemplos Civitai: https://civitai.com/images/151711718, https://civitai.com/images/151711723, https://civitai.com/images/151711741, https://civitai.com/images/151709656, https://civitai.com/images/151709935
