# zuraxe/inuzuka-tsume-naruto

## Resumen

Inuzuka Tsume - Naruto es un adaptador LoRA de tipo personaje para modelos de difusion de imagen SDXL, publicado por el usuario zuraxe en Hugging Face como espejo de una publicacion original de Renderoverse atribuida al estudio NSFWstudio. No es un modelo autonomo: es un adaptador de bajo rango que debe cargarse sobre un checkpoint base compatible con la familia Illustrious (SDXL epsilon). Su funcion es incorporar el rostro y la indumentaria del personaje Inuzuka Tsume, de la serie Naruto, en generaciones de texto a imagen.

Tecnicamente se trata de un fichero Safetensors en BF16 de 185.719.000 bytes (aproximadamente 0,17 GB), coherente con un LoRA de rango bajo sobre SDXL. El repositorio ocupa 0,2 GB en total. La model card indica que el checkpoint base embebido en los metadatos es AnyIllustrious XL v0.1.1, y que el adaptador no funciona como checkpoint independiente.

La relevancia de esta ficha es acotada: se trata de un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, sin benchmarks ni evaluacion de calidad publicada por el espejo, y con una licencia propietaria ("renderoverse-source-terms") que no concede derechos adicionales. La model card advierte ademas de que el contenido incluye referencias de entrenamiento con y sin ropa, por lo que se etiqueta como no apto para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL epsilon; familia Illustrious |
| Parametros totales | no disponible (adaptador LoRA; fichero de 185.719.000 bytes en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-imagen) |
| Tipos de cuantizacion | no disponible; pesos en BF16 (Safetensors) |
| Idiomas soportados | no disponible (los prompts dependen del checkpoint base; sin metadatos de idioma) |
| Licencia | renderoverse-source-terms (etiquetada como "Other"; no es MIT) |
| Formato de pesos | Safetensors (BF16) |
| Trigger de personaje | `tsume_renderoverse` |
| Trigger opcional de vestuario | `Tsumeoutfit` |
| Fuerza de ejemplo | 1.2 (segun instrucciones de origen) |
| Checkpoint base | AnyIllustrious XL v0.1.1 / SDXL epsilon |
| SHA-256 | `b28f632670dfa9adeb06d1b34dffa3dfa1058ba3993b04bc53c3f4df15926b8a` |
| Version de origen | 1.0.0 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base para modificar su comportamiento sin reentrenar los pesos completos. El modelo base declarado es AnyIllustrious XL v0.1.1, construido sobre la arquitectura SDXL con prediccion epsilon, dentro de la familia Illustrious, orientada a ilustracion y estilistica de anime. El fichero se distribuye en Safetensors con precision BF16.

La informacion disponible no detalla el numero de pasos de entrenamiento, el dataset empleado, la resolucion de entrenamiento, el rango del LoRA ni si se aplicaron tecnicas como regularizacion por clase o captions automaticos. La model card menciona que los metadatos embebidos incluyen un estado de "caption-derivative" y que el espejo no verifica la finalizacion del entrenamiento. Tampoco se documentan innovaciones tecnicas adicionales. Cualquier dato sobre composicion del dataset o proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de imagenes de texto a imagen condicionada al personaje Inuzuka Tsume, mediante el trigger `tsume_renderoverse`.
- Control opcional de la indumentaria del personaje mediante el trigger secundario `Tsumeoutfit`.
- Integracion con checkpoints SDXL de la familia Illustrious, heredando de ellos las capacidades de composicion, estilo y resolucion del modelo base.
- Ajuste de intensidad del efecto del LoRA mediante la fuerza de aplicacion (valor de ejemplo 1.2).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.
- No dispone de modo thinking, vision de entrada, audio ni capacidades agenticas.
- Capacidades multilingues: no documentadas; dependen exclusivamente del codificador de texto del checkpoint base.

## Casos de uso

- Ilustracion de fan art: el adaptador permite generar retratos y escenas del personaje con un prompt que incluya `tsume_renderoverse`, manteniendo coherencia de rasgos entre generaciones dentro de un mismo proyecto creativo.
- Creacion de hojas de personaje para proyectos derivados: combinando el trigger de personaje con `Tsumeoutfit` se pueden producir variaciones de vestuario consistentes para fichas de referencia.
- Prototipado visual en pipelines de SDXL: al ser un LoRA ligero (0,17 GB), puede cargarse y descargarse dinamicamente en un servidor de inferencia para alternar entre personajes sin recargar el checkpoint base.
- Composicion de escenas narrativas: integrado en un flujo con ControlNet u otras tecnicas del ecosistema SDXL, sirve para ilustrar escenas concretas con el personaje en poses y encuadres definidos.
- Pruebas de investigacion sobre personalizacion de difusion: util como ejemplo de adaptador de personaje de bajo rango para estudiar el efecto de la fuerza de LoRA en la fidelidad y el sobreajuste.
- Generacion de material para comunidades de fans: produccion de imagenes para blogs o galerias no comerciales, siempre que se respeten los terminos de la licencia de origen y los derechos sobre el personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el espejo no ha sido probado en calidad de imagen ni en rendimiento de generacion, y que los resultados dependen del checkpoint, el prompt y los ajustes empleados.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,17 GB, pero requiere cargar un checkpoint SDXL completo, lo que tipicamente exige entre 6 y 10 GB de VRAM en FP16/BF16 segun el pipeline y la resolucion.
- GPU recomendadas: NVIDIA RTX 3060 12 GB o superiores para uso comodo en consumer; A100 o H100 para despliegues por lotes o de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM, aplicando optimizaciones como atencion eficiente o precision reducida.
- Opciones de despliegue: ComfyUI, Automatic1111/Forge, Diffusers (con `load_lora_weights`), InvokeAI y otros frontends compatibles con SDXL e Illustrious.
- Latencia y throughput: no disponibles; dependen enteramente del hardware y del checkpoint base.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano del fichero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inuzuka Tsume - Naruto (este) | LoRA de personaje | AnyIllustrious XL v0.1.1 / SDXL epsilon | 185.719.000 bytes (BF16) | renderoverse-source-terms | Hugging Face (espejo) y Renderoverse |
| LoRA de personaje SDXL generico | LoRA de personaje | SDXL / Illustrious | variable, tipicamente 50-200 MB | variable (a menudo CreativeML o similar) | Civitai, Hugging Face |
| Checkpoint SDXL completo | Checkpoint base | SDXL | varios GB | CreativeML Open RAIL++-M o similar | Hugging Face, Stability AI |

No se dispone de datos de rendimiento comparativo entre este adaptador y otras alternativas de personaje, por lo que la comparacion se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: los metadatos embebidos describen referencias de entrenamiento con y sin ropa, y la etiqueta `not-for-all-audiences` esta presente en el repositorio.
- Licencia restrictiva: la licencia "renderoverse-source-terms" se etiqueta como "Other"; el espejo no relicencia el modelo ni concede derechos de uso adicionales. Es imprescindible consultar los terminos originales antes de cualquier uso, especialmente el comercial.
- Derechos de terceros: los derechos sobre el personaje, su nombre y las marcas asociadas a Naruto pertenecen a sus titulares; el adaptador no otorga licencia sobre ellos.
- Calidad no verificada: el espejo no ha sido probado en calidad de imagen ni en rendimiento, y no se verifica que el entrenamiento haya finalizado.
- Dependencia del checkpoint base: el adaptador no es autonomo; sin un checkpoint Illustrious/SDXL compatible no produce resultados, y el comportamiento varia notablemente entre checkpoints.
- Riesgo de sobreajuste o artefactos con fuerzas altas: la fuerza de ejemplo es 1.2, pero valores superiores pueden degradar la composicion o producir artefactos.
- Sin datos de sesgo, alucinacion o cobertura idiomatica: no disponibles; al ser un modelo de imagen, los riesgos se trasladan al checkpoint base y al prompt.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso real por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zuraxe/inuzuka-tsume-naruto
- Publicacion original en Renderoverse: https://renderoverse.com/model/tsume-renderoverse
- Pagina del personaje en Renderoverse: https://renderoverse.com/model/inuzuka-tsume-naruto
- Sitio de Renderoverse: https://renderoverse.com/
- Terminos de licencia de origen: https://renderoverse.com/model/tsume-renderoverse
