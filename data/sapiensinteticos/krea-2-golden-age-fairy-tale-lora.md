# Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA

## Resumen

Krea 2 Golden Age Fairy Tale LoRA es un adaptador de estilo (LoRA) para el modelo de generación de imágenes Krea 2 Turbo, publicado por Sapiensinteticos (Sint.fyi) en Hugging Face y Civitai. Reproduce el registro visual de la ilustración de libros infantiles de la llamada Edad Dorada —Arthur Rackham, Edmund Dulac—: línea de tinta que se afina hasta desaparecer, aguadas de acuarela que no cierran del todo la forma y láminas de cuento de hadas clásicas.

Es un LoRA pequeño (218 MB, repo de 0,2 GB) que se aplica sobre el checkpoint base krea/Krea-2-Turbo con la librería diffusers o en ComfyUI. Se activa con la palabra disparadora `dulacsint`, que debe colocarse al principio del prompt, a fuerza 1.0. Es relevante porque permite obtener un estilo editorial muy concreto sin reentrenar el modelo base y con una receta de inferencia muy barata (10 pasos, CFG 1).

No es un modelo nuevo ni un checkpoint: no tiene arquitectura ni parámetros propios, sino que hereda los del modelo base y solo añade un delta de pesos de bajo rango que desplaza la distribución visual del generador hacia el estilo de lámina ilustrada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusión; arquitectura del base no disponible |
| Parametros totales | No disponible (lo que sí figura es el tamaño del fichero: 218 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (text-to-image; longitud de prompt no documentada) |
| Tipos de cuantizacion | No disponible; el fichero se distribuye en safetensors a fp16/bf16 y puede cargarse con los cuantizadores propios de diffusers/ComfyUI |
| Idiomas soportados | No disponible |
| Licencia | sint-fyi-model-license (licencia propia del autor, marcada como "other"); se aplica además la licencia del modelo base |
| Formato de pesos | safetensors (`krea-2-golden-age-fairy-tale_krea-1-0.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de estilo entrenado sobre Krea 2 Turbo, el modelo de difusión latente de generación de texto a imagen de Krea. El README indica que el estilo se aprendió a partir de láminas de dominio público de la Edad Dorada de la ilustración de cuentos, en la línea de Rackham y Dulac. No se documentan el número de imágenes de entrenamiento, los pasos, el rango del adaptador, la tasa de aprendizaje ni si hubo etapas de captions generados por VLM; tampoco se publica información sobre la arquitectura del base (tipo de backbone, parámetros o esquema de condicionamiento textual).

Como innovación técnica lo único reseñable es el empaquetado y la receta de uso: el adaptador está versionado para "Krea 1.0" y pensado para un flujo de inferencia rápido (Krea 2 Turbo, 10 pasos, CFG 1, sampler euler / simple, resolución 1024 x 1280). El autor señala además un efecto colateral del entrenamiento: las escenas modernas derivan hacia un grabado grisáceo y los carteles vacíos presentes en la escena pueden salir con el propio trigger impreso, lo que sugiere que los datos de entrenamiento incluían rótulos o firmas visibles.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en un estilo ilustrado muy específico: cuento de hadas de la Edad Dorada, tinta y acuarela, estética de lámina de libro antiguo.
- Estilización consistente mediante la palabra disparadora `dulacsint` situada como primera palabra del prompt, con fuerza 1.0.
- Puede combinarse con otros LoRA y con el ecosistema diffusers y ComfyUI del modelo base.
- Los ejemplos publicados muestran escenas complejas con múltiples personajes, atrezo y dirección de luz (figuras de cuerpo entero, planos medios, planos generales, ángulos contrapicados).
- Capacidad de mantener detalles narrativos concretos indicados en el prompt, como una rosa roja entre rosas congeladas o un guisante bajo una pila de colchones.
- Soporte de tool calling / function calling: no aplica (es un modelo de imagen, no de texto).
- Capacidades de agente y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no disponibles; el autor recomienda escribir la escena en inglés y no documenta comportamiento con otros idiomas.
- Sin capacidades de visión, audio ni modo de razonamiento (etiquetas think): no aplica.

## Casos de uso

- Ilustración editorial para libros de cuentos y libros infantiles: se genera cada lámina con `dulacsint` al principio del prompt y se controla la escena con descripción de personajes, lugar y luz, obteniendo una unidad estilística entre pliegos que un prompt de estilo puro no mantiene.
- Adaptación de cuentos clásicos de dominio público: el propio autor demuestra su uso con escenas reconocibles (el ruiseñor del emperador, la Reina de las Nieves, la princesa y el guisante, Aladino), lo que lo hace adecuado para ediciones ilustradas de textos sin derechos.
- Concept art e intentos de prototipado visual para videojuegos o proyectos de animación con estética narrativa clásica, generando referencias de vestuario, atrezo y ambientes a 1024 x 1280 en 10 pasos, con coste de generación muy bajo.
- Creación de assets para merchandising y papelería temática (postales, marcapáginas, portadas), donde el look de acuarela y tinta aporta consistencia de serie.
- Ilustración de material didáctico y cuentacuentos para aulas o editoriales educativas, con la ventaja de que el modelo produce composiciones pobables de personajes múltiples (aunque la ia generativa requiere revisión para verificar exactitud).
- Producción rápida en navegador o en plataformas gestionadas: el autor ofrece ejecución sin GPU local vía AItag Connect a 0,05 USD por imagen y una página en Civitai, útil para picos de trabajo o validación de ideas sin infraestructura.
- Combinación con otros adaptadores sobre Krea 2 Turbo para generar series coherentes de personajes con estética de cuento, útil en storytelling transmedia o en demos de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay métricas objetivas (FID, CLIP score, evaluaciones humanas) ni comparativas de opinión de usuariospublicadas en la model card. Sólo se ofrece una guía cualitativa de uso: fuerza 1.0 y la advertencia de que las escenas modernas degradan hacia grabado gris.

## Requisitos de hardware

- El LoRA ocupa 218 MB, por lo que la huella de almacenamiento es trivial; el requisito dominante es el del modelo base Krea 2 Turbo, que debe cargarse en memoria junto al adaptador.
- No hay datos publicados de VRAM para el base en la información disponible; el LoRA en sí añade una cantidad mínima sobre la inferencia del base.
- GPU recomendadas: la configuración de referencia es 1024 x 1280 con 10 pasos y CFG 1, propia de tarjetas con bastante VRAM (las de clase A100/H100 o RTX 4090 son las que toleran resoluciones altas cómodamente); no disponible la cifra exacta mínima.
- Ejecución sin GPU local: plataforma AItag Connect del propio autor, a 0,05 USD por imagen, o la página de Civitai.
- Opciones de despliegue: diffusers (librería declarada), ComfyUI (colocando el fichero en `models/loras` y cargándolo sobre Krea 2) y cualquier pipeline que soporte LoRA sobre el base; no se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles; la receta de 10 pasos con CFG 1 apunta a inferencia rápida, pero el autor no publica tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Golden Age Fairy Tale LoRA (este) | LoRA de estilo sobre Krea 2 Turbo | 218 MB | 1024 x 1280 en la receta de referencia | sint-fyi-model-license + licencia del base | Hugging Face, Civitai, AItag Connect |
| Ever After Inc | LoRA de estilo hermano sobre base no disponible | no disponible | no disponible | no disponible | Civitai |
| Krea 2 Turbo (base) | Modelo base text-to-image | no disponible | no disponible | licencia del base (aplicable) | Krea |
| LoRA de estilos de ilustración de cuento en Laion/Civitai | LoRA de estilo genérico | no disponible | variable | variable | Civitai y Hugging Face |

La información disponible no incluye métricas comparativas entre estas opciones; la única diferencia explícita es estilística (Ever After Inc traslada el cuento a estética contemporánea) y de licencia.

## Limitaciones y advertencias

- Sesgos de estilo: el LoRA está entrenado para un registro histórico muy concreto; según el autor, las escenas modernas derivan hacia un grabado grisáceo, por lo que su uso fuera de la ficción clásica es poco fiable.
- Artefactos conocidos: a veces aparece un garabato tenue en una esquina inferior, a modo de firma; hay que recortarlo o retocarlo. También puede imprimir la palabra disparadora en rótulos o carteles vacíos que aparezcan en la escena.
- Alucinación: como todo modelo generativo, puede producir anatomía y objetos incoherentes (por ejemplo, detalle de manos o atrezo mal formados); no hay evaluación publicada de tasas de error.
- Idioma: no se documentan idiomas soportados; el autor redacta sus ejemplos en inglés y recomienda descripciones de escena en ese idioma.
- Licencia restrictiva: la sint-fyi-model-license exige atribución, obliga a que las mezclas conserven los mismos términos y prohíbe re-subidas o alojamiento de pago sin permiso. Reentrenar otro modelo sobre las salidas del LoRA requiere autorización previa del autor. Además, es necesario cumplir la licencia del modelo base Krea 2 Turbo.
- Otras restricciones: la licencia se publica como "other"; conviene revisar LICENSE.md y el NOTICE antes de uso comercial.
- Riesgo de atribución estilística: el modelo se inspira en autores históricos (Rackham, Dulac) y su salida puede imitar su estilo; las obras citadas son de dominio público según el autor.
- Todas las imágenes de muestra de la model card son generadas por IA, no referencias reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (LICENSE.md): https://huggingface.co/Sapiensinteticos/Krea-2-Golden-Age-Fairy-Tale-LoRA/blob/main/LICENSE.md
- Página original en Civitai: https://civitai.com/models/3061044
- LoRA hermano Ever After Inc: https://civitai.com/models/3040114
- Ejecución en navegador (AItag Connect): https://www.aitag.app/connect/krea-2-golden-age
- Sitio del autor: https://www.sapiensinteticos.com/
- Contacto del autor: https://www.sapiensinteticos.com/en/contact
- Telegram del autor: https://t.me/ariamaiven
- Otros proyectos del autor: https://www.aitag.app · https://helenai.wtf · https://www.instagram.com/sapiensinteticos/
