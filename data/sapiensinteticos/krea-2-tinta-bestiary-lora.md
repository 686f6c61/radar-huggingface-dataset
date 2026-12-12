# Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA

## Resumen

Krea 2 Tinta Bestiary LoRA es un adaptador de estilo (LoRA) para generación de imágenes por texto, desarrollado por el usuario Sapiensinteticos bajo el paraguas de la licencia sint-fyi-model-license. Se trata de un LoRA de bajo rango que se monta sobre el modelo base krea/Krea-2-Turbo, y que también cuenta con una variante compatible con MOSS Image (SFT). El adaptador no es un modelo autónomo: requiere cargarse sobre el modelo base mencionado para funcionar, ya sea en ComfyUI o mediante la librería diffusers.

El LoRA está especializado en un estilo visual muy concreto que el autor denomina "bestiario de tinta": criaturas que son objetos cotidianos a los que les ha crecido un cuerpo (una farola sobre patas de garza, una máquina de escribir que repta, una tetera sobre patas de cigüeña). El estilo se caracteriza por línea fina de tinta, aguada en tonos hueso y crema, toques de latón y óxido, y un fondo verde salvia plano. La palabra de activación (`trigger word`) es `tintasint` y debe colocarse al inicio del prompt.

El repositorio, de apenas 0,4 GB, contiene dos ficheros safetensors: uno de 138 MB para MOSS Image y otro de 218 MB para Krea 2. El modelo se publicó en diciembre de 2026 y, en el momento de redactar esta ficha, cuenta con 2 descargas y 0 likes, por lo que su adopción es todavía muy reducida. Es relevante para ilustradores y creadores que necesiten generar de forma consistente criaturas de fantasía oscura con un acabado de libro de cuentos, sin tener que describir el estilo en cada prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image; no disponible el detalle del transformer subyacente |
| Parámetros totales | No disponible (el tamaño del adaptador es de 138 MB para MOSS y 218 MB para Krea 2) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en safetensors; el adaptador se carga sobre el modelo base en la precisión de este) |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | sint-fyi-model-license (license: other) |
| Formato de pesos | safetensors (dos ficheros: `krea-2-tinta-bestiary_moss-1-0.safetensors` y `krea-2-tinta-bestiary_krea-1-0.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base para modificar su comportamiento sin reentrenar los pesos completos. El modelo base declarado es krea/Krea-2-Turbo, un modelo de difusión de texto a imagen, y el adaptador se ha entrenado como relación de tipo `adapter` respecto a él. Existe además una versión del adaptador entrenada para MOSS Image (SFT), lo que indica que el autor ha ajustado el mismo estilo sobre dos bases distintas.

No se dispone de información sobre el número de imágenes de entrenamiento, la composición del dataset, el número de pasos de entrenamiento ni el rango del LoRA. Tampoco se documenta si se emplearon técnicas como regularización por clase, captions automáticos o ajuste de learning rate. La única información técnica disponible es la configuración de inferencia recomendada por el autor: para Krea 1.0, 10 pasos, CFG 1, sampler euler/simple y resolución 1248x832; para MOSS 1.0, 30 pasos, CFG 3, sampler euler/simple y resolución 1216x832. La fuerza del LoRA recomendada es 1.0.

## Capacidades

- Generación de imágenes de texto a imagen con un estilo de ilustración de tinta coherente: línea fina, aguada en hueso y crema, acentos de latón y óxido, fondo verde salvia plano.
- Creación de criaturas de fantasía oscura consistentes en las que un objeto cotidiano desarrolla un cuerpo y una tarea (farola con patas de garza, máquina de escribir reptante, tetera con patas de cigüeña).
- Control de la composición mediante prompts descriptivos que especifican el nombre de la criatura, de qué está hecha y qué está haciendo.
- Aplicación del estilo más allá del bestiario: el autor indica que mantiene la mano también en escenas como un faro, un barco de pesca o un hombre remendando una red.
- Compatibilidad con dos modelos base: Krea 2 Turbo (variante Krea 1.0) y MOSS Image SFT (variante MOSS 1.0).
- Uso en ComfyUI (colocando el fichero en `models/loras`) y mediante la librería diffusers.
- Generación en línea sin instalación a través de la página de Civitai del autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking, por tratarse de un modelo de imagen.

## Casos de uso

- Ilustración de bestiarios y libros de fantasía: el LoRA genera criaturas-objeto con un estilo de tinta uniforme, adecuado para ilustrar capítulos de un manual de monstruos o un cuento ilustrado, manteniendo la coherencia visual entre páginas.
- Diseño de personajes para juegos de rol o videojuegos: se puede describir un objeto y su función (una lámpara que enciende velas, una máquina de coser que cose tela) para obtener concepts art de enemigos o PNJ con una estética distintiva.
- Generación de ilustraciones para publicaciones editoriales: el acabado de tinta y verde salvia encaja en portadas de revistas, fanzines o material promocional de temática oscura, sin necesidad de posprocesado de estilo.
- Prototipado rápido de arte conceptual: gracias a la inferencia en 10 pasos con CFG 1 sobre Krea 2 Turbo, se pueden iterar decenas de variantes de una criatura en poco tiempo para explorar direcciones visuales.
- Creación de material para merchandising: láminas, postales o camisetas con criaturas del bestiario, usando la página de Civitai para generar sin instalación local.
- Exploración estilística más allá del bestiario: el autor documenta que el LoRA mantiene su mano en escenas como faros, barcos o pescadores, lo que permite usarlo para ilustración costumbrista con acabado de tinta.
- Integración en flujos de trabajo con ComfyUI: al ser un fichero safetensors que se coloca en `models/loras`, se puede encadenar con otros nodos (upscaling, inpainting, control de composición) para pipelines de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas como FID, CLIP score ni comparaciones numéricas con otros LoRA de estilo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende enteramente del modelo base. El adaptador en sí ocupa 138 MB (MOSS) o 218 MB (Krea 2) en disco, cantidad despreciable frente a los pesos del modelo base.
- GPU recomendadas: no disponibles en la información proporcionada. Al montarse sobre un modelo de difusión de texto a imagen, los requisitos serán los del modelo base Krea 2 Turbo o MOSS Image, que no se detallan en esta ficha.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base y de la cuantización de este.
- Opciones de despliegue: ComfyUI (colocando el fichero en `models/loras`), librería diffusers, y generación en línea mediante la página de Civitai del autor.
- Latencia y throughput: no disponibles. La model card solo especifica configuraciones de muestreo (10 pasos con CFG 1 para Krea 1.0; 30 pasos con CFG 3 para MOSS 1.0), sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de estilo comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El LoRA no funciona de forma autónoma: requiere cargarse sobre krea/Krea-2-Turbo o sobre MOSS Image, y la variante adecuada debe coincidir con el modelo base elegido.
- El nombre de la criatura por sí solo no aporta nada: el autor advierte que si solo se escribe un nombre y una acción se obtienen personas corrientes dibujadas con la misma mano. La descripción del objeto, su cuerpo y su tarea es imprescindible.
- Se recomienda omitir palabras de estilo y descripciones de fondo en el prompt, ya que el LoRA aporta la línea y el verde salvia por sí mismo; añadirlas puede degradar el resultado.
- La palabra de activación `tintasint` debe ir al inicio del prompt; su omisión probablemente impide que el estilo se aplique.
- No se documentan sesgos conocidos, pero al ser un estilo de fantasía oscura puede reproducir estereotipos visuales del género.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir anatomías incoherentes o mezclar elementos del objeto y del cuerpo de forma no deseada.
- La licencia sint-fyi-model-license es de tipo "other" y no se detalla en la información disponible; es imprescindible revisar el fichero LICENSE.md del repositorio antes de cualquier uso comercial.
- El modelo tiene una adopción muy baja (2 descargas, 0 likes) y se publicó en diciembre de 2026, por lo que no hay evidencia de comunidad ni de robustez en producción.
- No se especifican los idiomas soportados; los prompts de ejemplo están en inglés y no hay garantía de que funcione igual de bien en castellano.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar posibles problemas de derechos de autor en las imágenes generadas.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA
- Página de Civitai (generación en línea y recetas): https://civitai.com/models/3047205
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio de Hugging Face
