# Rupert-Griffin12/Naidan-Living-Display-Male

## Resumen

Naidan-Living-Display-Male es un LoRA de concepto en formato de fichero unico para difusion de texto a imagen, publicado por Rupert-Griffin12 y distribuido a traves de Hugging Face y Civitai. Su funcion es controlar la composicion de escenas en las que un hombre adulto ficticio aparece como pieza principal de una vitrina o exposicion de museo: cabinas de cristal de altura completa, salas de exhibicion acristaladas, plataformas semiabiertas, muros de honores deportivos y exposiciones minimalistas en caja blanca.

El adaptador se entrena sobre el modelo base Krea 2 y se activa con la palabra clave `livingdisplaymale`, con un peso recomendado de 0,70 a 0,90. La model card documenta decenas de palabras de control para estructura de exhibicion, poses, atrezzo (calzado, ropa doblada, mochilas, botellas, medallas) y materiales e iluminacion, ademas de una plantilla de prompt en lenguaje natural con el prefijo `Caption:` y una lista de prompts negativos.

Es relevante porque cubre un nicho muy concreto con poco material preentrenado: la puesta en escena de figuras humanas como objetos de museo, con control fino sobre la vitrina, los reflejos del cristal y la carteleria. El repositorio ocupa 0,2 GB y el peso del adaptador ronda los 228,6 MB, sin registros de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion sobre modelo base Krea 2 (checkpoint de ejemplo: `homofidelisKrea2NSFW_v10TURBOINT8Convrot`) |
| Parametros totales | No disponible (adaptador LoRA de 228,6 MB; el modelo base es el que aporta los parametros generativos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible en la informacion del adaptador; el checkpoint de ejemplo usado en los tests es INT8 (`TURBOINT8Convrot`) |
| Idiomas soportados | Zh (chino), en (ingles) |
| Licencia | Otra, bajo nombre `mitnc-1.0` (enlace a LICENSE en el repositorio) |
| Formato de pesos | Safetensors en fichero unico (`diffusion-single-file`) |
| Trigger word | `livingdisplaymale` |
| Peso recomendado | 0,70-0,90 |
| Pipeline | Text-to-image |
| Libreria | `diffusion-single-file` |
| Tamano del repositorio | 0,2 GB |
| Compatibilidad declarada | ComfyUI |

## Arquitectura y entrenamiento

Es un adaptador LoRA (Low-Rank Adaptation) de bajo rango sobre un modelo de difusion de texto a imagen identificado como Krea 2. La model card no detalla el rango del LoRA, el numero de modulos objetivo, ni el tipo de mecanismo de atencion o scheduler del modelo base. El adaptador se distribuye como safetensors de 228,6 MB en un unico fichero, compatible con flujos de trabajo de ComfyUI y con la libreria `diffusion-single-file`.

El entrenamiento se realizo sobre un paquete de captions en formato TXT con lenguaje natural y el prefijo `Caption:`, siguiendo el mismo esquema que el LoRA hermano `MaleHabitatBox`. La model card indica que las imagenes de entrenamiento emplean personajes adultos ficticios y escenas SFW, y proporciona una lista de palabras de control categorizada en cuatro bloques: estructura de exhibicion, poses, atrezzo de exhibicion y materiales e iluminacion. No se indica el numero de imagenes, pasos de entrenamiento ni el checkpoint exacto usado para el entrenamiento; el ejemplo publicado usa `homofidelisKrea2NSFW_v10TURBOINT8Convrot` con 28 pasos, CFG 1,35 y sampler Euler con schedule simple.

## Capacidades

- Generacion de imagenes de un hombre adulto ficticio integrado como pieza central de una exhibicion de museo.
- Control de estructura de exhibicion mediante palabras clave: `full height glass display cabinet`, `enclosed museum display`, `semi-open museum platform`, `sports honor wall`, `minimal white box exhibition`, `museum alcove display`.
- Control de posturas: `standing pose`, `standing at attention`, `arms relaxed`, `arms crossed`, `hands on hips`, `single bicep flex`, `double biceps pose`, `seated pose`, `kneeling pose`.
- Atrezzo de exhibicion opcional: `displayed shoes`, `displayed socks`, `folded clothing display`, `displayed backpack`, `water bottle`, `medal display`, `sports equipment`.
- Control de materiales e iluminacion: `black metal frame`, `silver metal frame`, `wooden display frame`, `dark blue display backdrop`, `white display backdrop`, `museum spotlights`, `glass reflections`.
- Generacion de carteleria corta en chino (placa de identidad o rotulo de perfil) integrada en la escena.
- Soporte de prompts en ingles y en chino, con plantilla de lenguaje natural `livingdisplaymale, <etiquetas de control> Caption: <descripcion>`.
- Lista de prompts negativos recomendada para suprimir multitudes, collages, maniquies, texto ilegible, marcas, desnudez y artefactos anatomicos.
- No cubre la consistencia de identidad del personaje entre generaciones: la propia model card advierte de que el LoRA no fija una identidad concreta.

## Casos de uso

- Ilustracion editorial sobre patrimonio y museografia: el LoRA permite generar portadas o ilustraciones de articulos sobre vitrinas y exposiciones con un personaje como pieza central, ajustando el peso entre 0,70 y 0,90 para equilibrar la presencia de la vitrina y la del sujeto.
- Creacion de ficcion visual y narrativa grafica: ilustrar capitulos en los que un deportista es exhibido como objeto de museo, usando las palabras de control de pose y las variantes de vitrina para mantener la coherencia de la escena a lo largo de una serie.
- Diseno de conceptos para produccion audiovisual o escenografia: generar referencias visuales de cabinas de cristal, marcos de metal, focos de museo y reflejos antes de construir la escenografia real.
- Generacion de fondos y assets para videojuegos con estetica de galeria o subsuelo expositivo: el LoRA produce escenas de salas acristaladas y plataformas semiabiertas con un unico sujeto, utiles como base para texturizado o composicion.
- Prototipado de cartelería y rotulos cortos en chino: la model card admite placas de identidad breve integradas en la escena, lo que sirve para maquetar cartelas de exposicion ficticias antes de encargar el diseno tipografico real.
- Curaduria de referencias para artistas de miniaturas y dioramas: el ejemplo de "caja blanca minimalista" encaja con la serie "Cutaways & miniatures" del autor, y permite explorar composiciones de vitrina y atrezzo antes de modelar en 3D.
- Experimentacion creativa en ComfyUI: al ser un fichero safetensors unico con un trigger claro, se integra en flujos de trabajo con ControlNet, IP-Adapter u otros LoRA apilados (los ejemplos publicados marcan con "+" las muestras que combinan LoRA).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento cualitativo es el conjunto de parametros de una muestra publicada: checkpoint `homofidelisKrea2NSFW_v10TURBOINT8Convrot`, peso de LoRA 0,8, 28 pasos, CFG 1,35, sampler Euler y schedule `simple`, con otros LoRA apilados en el ejemplo.

## Requisitos de hardware

- No se especifican requisitos de VRAM del adaptador en la model card. El adaptador en si ocupa 228,6 MB en disco y, al ser un LoRA, se suma a la memoria del modelo base cargado.
- Los requisitos reales de VRAM vienen determinados por el checkpoint base Krea 2 elegido. El ejemplo documentado usa una variante cuantizada en INT8 (`homofidelisKrea2NSFW_v10TURBOINT8Convrot`), lo que reduce el consumo frente a una variante en 16 bits.
- No hay GPU recomendadas explicitas en la informacion disponible; depende del checkpoint base y de la precision usada.
- Opciones de despliegue declaradas: ComfyUI y flujos basados en `diffusion-single-file` (fichero safetensors unico). Otros motores de inferencia no estan mencionados en la model card; habria que verificar la compatibilidad del modelo base con vLLM, llama.cpp, Ollama o TGI, ninguno de los cuales aplica de forma estandar a un pipeline de difusion de este formato.
- No se publican datos de latencia ni de throughput.
- El ejemplo publicado usa 28 pasos con CFG 1,35, una configuracion de turbo que reduce el numero de pasos frente a los 50 habituales en difusion.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Estado | Contexto / trigger | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Living-Display-Male | LoRA de difusion | Krea 2 | SFW, vitrinas y exposiciones de museo | Trigger `livingdisplaymale`, pesos 0,70-0,90 | `mitnc-1.0` | Hugging Face y Civitai (version 2903041, modelVersionId 3282766) |
| MaleHabitatBox | LoRA de difusion | Krea 2 (mismo autor, segun la model card) | Paquete de prompts en formato natural con prefijo `Caption:` | No disponible en detalle | No disponible | No disponible |
| Krea 2 (base) | Modelo de difusion texto a imagen | No aplica | Generacion general | No aplica | Segun el checkpooint base | No aplica |

No se dispone de datos de comparativa cuantitativa frente a otros LoRA de composicion de museo o vitrinas en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA controla la composicion (persona como sujeto expuesto) pero no fija la identidad del personaje: no sirve para mantener un mismo rostro entre generaciones.
- Riesgo de alucinacion tipografica: el propio autor advierte de que el texto chino de las placas debe ser corto y claro; textos largos o densos producen caracteres ilegibles.
- La geometria de la vitrina puede dominar en exceso la imagen, el personaje puede aparecer rigido y el atrezzo puede repetirse; el autor recomienda bajar el peso de 0,70-0,90 si ocurre.
- Para garantizar un unico sujeto hay que anadir explicitamente en el `Caption` la indicacion `one adult man, no visitors and no second person`; el prompt negativo recomendado tambien incluye `multiple people, crowd, collage`.
- Los prompts negativos excluyen maniquies, figuras de cera, diagramas anatomicos y marcas; puede haber tension entre la estetica de museo y estos elementos prohibidos.
- Licencia restringida: se identifica como `other` con nombre `mitnc-1.0`, y los terminos concretos deben consultarse en el enlace a LICENSE del repositorio antes de un uso comercial.
- Restricciones de uso declaradas: todos los sujetos son adultos ficticios; no se permite su uso para suplantar personas reales, menores ni escenas humillantes.
- Soporte linguistico limitado a zh y en; no hay evidencia de comportamiento en castellano u otros idiomas.
- El checkpoint de ejemplo publicado proviene de un modelo base con la etiqueta NSFW en el nombre (`homofidelisKrea2NSFW_...`), aunque el LoRA y sus escenas de entrenamiento se declaran SFW; conviene verificar la licencia y el contenido del checkpoint base elegido.
- El adaptador solo ocupa 228,6 MB pero la licencia, el comportamiento y los requisitos de VRAM estan ligados al checkpoint base sobre el que se aplique.
- El repositorio es muy reciente (creado el 29 de diciembre de 2026) y con poca traccion (12 descargas, 1 like): no hay evidencia comunitaria solida ni issues documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Living-Display-Male
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Living-Display-Male/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Living-Display-Male/blob/main/SHA256SUMS.txt
- Peso del LoRA (Krea 2, 228,6 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Living-Display-Male/resolve/main/LivingDisplayMale_Krea2_krea2_3280366_epoch_10--v3282766.safetensors
- Version en Civitai: https://civitai.com/models/2903041?modelVersionId=3282766
- Guia de uso del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2903041
- Serie Arte y miniaturas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art
- Serie Secciones y miniaturas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art-miniature
- Ficha de la version Krea 2 en el portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3282766
