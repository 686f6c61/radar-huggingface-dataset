# snow884/forbidden-peach-the-muse

## Resumen

Forbidden Peach The Muse es un adaptador LoRA para el modelo de generacion de video texto-a-video Wan-AI/Wan2.2-T2V-A14B, publicado por el usuario snow884 en Hugging Face. Su funcion es especializar el modelo base en un estilo visual concreto —una estetica gotica y de terror romantico con una "musa" de dientes afilados, piel palida y formas humosas— y en la generacion de hojas de personaje consistentes a partir de una imagen de referencia. El repositorio ocupa 0,6 GB, lo que corresponde al peso tipico de un adaptador LoRA y no al modelo completo.

El interes practico del adaptador reside en que demuestra dos usos combinados: por un lado, la inyeccion de un concepto estilistico muy especifico ("forbidden peach") en un modelo T2V de gran escala; por otro, la generacion multiangulo de un mismo sujeto (vistas frontal, tres cuartos, perfiles, plano cercano, cuerpo completo) manteniendo la identidad, algo relevante para flujos de preproduccion audiovisual y direccion de arte. La model card incluye prompts de ejemplo con sus salidas correspondientes (un retrato y un video titulado "from-beauty-to-rot.mp4").

La ficha se ha elaborado unicamente con la informacion publica disponible en el repositorio. La mayoria de hiperparametros tecnicos (rango del LoRA, dataset, pasos de entrenamiento) no estan documentados por el autor y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B (transformador de difusion texto-a-video) |
| Parametros totales | no disponible (adaptador; el modelo base Wan2.2-T2V-A14B no se detalla en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un adaptador de difusion; depende del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en precision de entrenamiento; la cuantizacion dependera del pipeline de Wan) |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | other (la model card remite a "other"; condiciones exactas no disponibles) |
| Formato de pesos | no disponible en detalle (repositorio de 0,6 GB; peso tipico de safetensors LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre Wan2.2-T2V-A14B, un modelo de difusion para generacion de video a partir de texto. Un LoRA congela los pesos del modelo base e inyecta matrices de bajo rango en capas seleccionadas del transformador, de modo que el modelo aprenda un concepto nuevo sin reentrenar el modelo completo. El tamano del repositorio (0,6 GB) es coherente con esta aproximacion. No se documenta el rango (rank) del adaptador, las capas objetivo, los hiperparametros de entrenamiento ni la composicion del dataset utilizado.

El patron de prompts que aparece en la model card sugiere que el adaptador se entreno con dos tipos de instrucciones. Por un lado, prompts descriptivos largos para el estilo gotico y el personaje de la musa (piel translucida palida, cabello negro, dientes afilados, niebla de cripta, atmosfera romantica oscura). Por otro, plantillas repetitivas de "mantener el mismo sujeto de la imagen 1" con variaciones de vantage (frontal, tres cuartos, perfil, plano cercano, cuerpo completo) y de iluminacion, lo que apunta a un entrenamiento orientado a consistencia de identidad en generacion multiangulo. No se indica si hubo RLHF, DPO ni ninguna otra fase de alienacion, ni si se empleo decodificacion especulativa u otras tecnicas de aceleracion.

## Capacidades

- Generacion de video texto-a-video en el dominio especializado del estilo "forbidden peach": estetica gotica, terror romantico, figuras umbrosas y palidas.
- Generacion de imagenes fijas (la model card incluye retratos y hojas de personaje multiangulo como salida del widget).
- Consistencia de identidad de un sujeto a partir de una imagen de referencia, usando prompts con instrucciones explicitas de preservacion (rostro, peinado, proporciones, ropa, color).
- Generacion multiangulo de un mismo personaje: frontal, tres cuartos derecha, perfil izquierdo, perfil derecho, tres cuartos trasero, plano cercano, cuerpo completo caminando, plano medio sentado, contrapicado heroico.
- Control de iluminacion y escenario mediante prompt (luz de estudio, luz de ventana interior, luz de calle nublada, tungsteno ambar, luz de atardecer).
- No se documentan capacidades de tool calling, function calling, razonamiento agentico, matematicas, codigo, vision general ni audio.

## Casos de uso

- Idea conceptual y preproduccion audiovisual: generar hojas de personaje multiangulo (frontal, perfiles, planos cercanos) de un mismo personaje con consistencia de identidad, para que equipos de direccion de arte y vestuario dispongan de referencias coherentes antes de rodar.
- Desarrollo de estilo en proyectos de terror o fantasia oscura: usar el adaptador como capa de estilo sobre Wan2.2-T2V-A14B para producir clips atmosfericos (niebla, luz cenital, paletas humosas) sin reentrenar un modelo completo.
- Creacion de content de video corto y redes sociales: generar piezas breves de terror gotico a partir de prompts descriptivos, aprovechando la salida de video del modelo base con el estilo ya inyectado por el LoRA.
- Generacion de storyboards y fotonovelas: combinar prompts de guion (la model card incluye una historia completa sobre un pintor y su musa) con variaciones de plano y angulo para construir secuencias narrativas.
- Diseno de personajes para videojuegos o juegos de rol: producir un sheet completo de una criatura con vistas utiles para modelado 3D o concept art, manteniendo la identidad entre vistas.
- Pruebas de arneses de prompts para video generativo: evaluar como responde Wan2.2-T2V-A14B a plantillas de preservacion de sujeto y a cambios de iluminacion, usando el LoRA como caso de estudio reproducible.
- Prototipado de campanas de marketing con estetica de nicho: validar visualmente una direccion creativa oscura con clips e imagenes generadas antes de invertir en produccion real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base Wan-AI/Wan2.2-T2V-A14B completo, cuyo requisito de VRAM no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tratarse de un modelo de la familia Wan2.2-T2V-A14B, se espera que requiera GPUs de centro de datos (A100, H100) para inferencia a resolucion completa, aunque el dato no esta confirmado.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; dependera del soporte del modelo base Wan2.2-T2V-A14B en frameworks de difusion (diffusers y similares).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snow884/forbidden-peach-the-muse | LoRA sobre Wan2.2-T2V-A14B | no disponible (repositorio de 0,6 GB) | no disponible | other | Hugging Face (0 descargas) |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base T2V | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otros LoRA de Wan2.2 | Adaptadores | no disponible | no disponible | variables | Hugging Face |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria. Los datos del modelo base Wan-AI/Wan2.2-T2V-A14B y de adaptadores comparables no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion minima: la model card solo incluye prompts de ejemplo; no hay informacion sobre rango del LoRA, dataset, pasos de entrenamiento, hiperparametros ni procedencia de las imagenes de entrenamiento.
- Licencia "other": las condiciones exactas no estan disponibles. Debe verificarse antes de cualquier uso comercial, porque la licencia del adaptador puede no coincidir con la del modelo base Wan2.2-T2V-A14B.
- Riesgo de perdida de identidad: los prompts de la model card insisten repetidamente en preservar rostro, cabello y ropa desde "image 1"; esto sugiere que, sin esas instrucciones, el adaptador puede derivar el sujeto o sustituirlo por escenarios. Advertencia relevante para produccion.
- Sesgos: no se documentan, pero el estilo gotico y de terror del adaptador puede introducir sesgos visuales en las salidas (paletas oscuras, figuras amenazantes, representaciones de genero estereotipadas).
- Alucinacion visual: como todo modelo de difusion, puede generar anatomia, manos o dientes inconsistentes, especialmente en planos cercanos y en el rasgo "dientes afilados" que define el estilo.
- Idioma: solo se han documentado prompts en ingles; no hay datos sobre calidad de prompts en castellano.
- Adopcion: 0 descargas y 0 "likes" en el momento de la consulta; el adaptador es muy reciente (creado el 2026-12-19) y no ha sido validado por la comunidad.
- Tema sensible: el estilo de terror con sangre, dientes afilados y atmosferas funebres puede no ser apto para todos los publicos ni para contextos de marca.
