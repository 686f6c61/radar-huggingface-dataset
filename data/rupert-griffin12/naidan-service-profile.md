# Rupert-Griffin12/Naidan-Service-Profile

## Resumen

Naidan-Service-Profile es un LoRA de un solo archivo (`diffusion-single-file`, 148,7 MB en `safetensors`) desarrollado por Rupert-Griffin12 dentro de la serie "Naidan Interfaces". Su funcion es guiar a un modelo de difusion de texto a imagen para generar capturas de pantalla de una aplicacion movil de reserva de servicios: fotografia principal a todo el ancho, tarjeta inferior con titulo, subtitulo, valoracion, precio y numero de reservas, dos columnas de caracteristicas, tarjeta de personal, resena de cliente, tarjetas de fecha con franjas horarias y botones de accion.

El LoRA se activa con la palabra clave `serviceprofileconcept` y esta disenado para funcionar sobre el checkpoint MOSS Image, concretamente sobre la variante `pornmasterMoss_v1` segun los ajustes de ejemplo publicados por el autor. No es un modelo base: no genera texto ni imagenes por si mismo y requiere cargarse junto a un checkpoint de difusion compatible en ComfyUI o en cualquier frontend que admita LoRA en formato `safetensors`.

Es relevante porque aborda un caso poco cubierto por los LoRA de estilo: la generacion de interfaces con texto denso y estructurado en chino e ingles, donde el autor advierte de que cualquier region sin texto especificado degenera en caracteres sin sentido. La ficha mete en el mismo repositorio la version del LoRA, las instrucciones de prompting region a region, los ajustes de muestreo y enlaces a las imagenes de referencia publicadas en Civitai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto a imagen (checkpoint base MOSS Image, variante `pornmasterMoss_v1` en los ejemplos) |
| Parametros totales | no disponible (peso del LoRA: 148,7 MB en `safetensors`); no se indican rango ni dimensiones de la adaptacion |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el limite practico lo fija la ventana de tokens del prompt del checkpoint base) |
| Tipos de cuantizacion | no disponible; el archivo se distribuye en un unico `safetensors` de 148,7 MB, sin versiones cuantizadas publicadas |
| Idiomas soportados | zh, en (interfaces en chino e ingles) |
| Licencia | MITNC-1.0 (etiqueta `license: other`, `license_name: mitnc-1.0`); la seccion 2 excluye a Anthropic y a las partes relacionadas que define |
| Formato de pesos | `safetensors` (un solo archivo, `serviceprofileconcept--v3430136.safetensors`), con sumas SHA-256 publicadas |

## Arquitectura y entrenamiento

El artefacto es una adaptacion LoRA de bajo rango, no un modelo completo. No se detalla la arquitectura del checkpoint base (backbone, tipo de text encoder ni dimension del espacio latente) ni se declaran rank, alpha, modulos objetivo o pasos de entrenamiento. Lo unico verificable en la informacion publicada es el identificador de libreria `diffusion-single-file`, la etiqueta `lora`, el tamano del archivo (148,7 MB) y la version `v3430136` referenciada tanto en el nombre del archivo como en el enlace a Civitai.

Tampoco hay informacion sobre el dataset de entrenamiento (numero de imagenes, composicion, si las capturas son reales o sinteticas), sobre tecnicas de regularizacion o sobre el metodo de muestreo de prompts durante el entrenamiento. Los ajustes de generacion documentados son empiricos: checkpoint `pornmasterMoss_v1`, fuerza de LoRA 0,6, 50 paso, CFG 3, muestreador Euler con planificador `sgm_uniform`, y en las imagenes marcadas con "+" se cargan LoRA adicionales cuyo valor de fuerza no se especifica.

## Capacidades

- Generacion de capturas de pantalla de interfaz movil para apps de reserva de servicios, con maquetacion fija: foto hero, tarjeta de informacion, columnas de caracteristicas, ficha de personal, resena, selector de fecha y hora y boton de accion.
- Renderizado de texto tipografico en las regiones de la interfaz, siempre que se enumeren los bloques de texto explicitos en el prompt (titulo, subtitulo, precio y unidad por separado, cuatro destacados, nombre|especialidad, chips de credenciales, resena, fechas y horas).
- Bilingue zh/en en la salida de texto dentro de la interfaz.
- Coherencia de identidad entre la fotografia principal y el retrato de la ficha de personal, indicando que es "la misma persona que en la foto principal".
- Guia por regiones: el autor documenta un orden de prompting (foto, luego tarjeta de informacion, columnas, ficha de personal, resena, fechas y botones) y una frase final "Visible text in reading order:" para ordenar los bloques de texto.
- Compatible con ComfyUI y con flujos que carguen LoRA en `safetensors` sobre un checkpoint de difusion.
- Encadenable con otros LoRA del mismo autor o de terceros (los ejemplos etiquetados con "+" hacen esto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagen.
- No hay modo de "pensamiento" ni etapas de planificacion en el sentido de los modelos de lenguaje; la planificacion es la estructura fija de prompt descrita arriba.

## Casos de uso

- Prototipado de fichas de personal para apps de servicios: generar pantallas de perfil de servicio con nombre, especialidad, valoracion, numero de resenas y chips de credenciales, utiles como mockups para validar jerarquia visual antes de implementar en codigo.
- Sistema de diseno y pruebas de concepto para apps de reserva: el LoRA produce de forma consistente el bloque de seleccion de fecha con filas de franjas horarias y los botones "Choose Staff" y "Book Now", lo que permite comparar variantes de maquetacion con el mismo esquema.
- Material de marketing y fichas de producto para marketplaces de servicios: capturas de interfaz en chino e ingles con precio, valoracion y numero de reservas, empleables en paginas de anuncio o propuestas comerciales.
- Generacion de datos sinteticos para entrenar o evaluar modelos de OCR y de deteccion de componentes de interfaz: el LoRA permite controlar el texto exacto de cada bloque mediante el prompt, lo que ayuda a producir pares imagen-etiqueta con el texto conocido de antemano.
- Aplicaciones de comercio social y reservas tipo salón o proveedor local: se describe el servicio en la foto principal y se fija la ficha de personal con la misma persona, ideal para maquetas de catalogo con multiples profesionales.
- Localizacion visual de interfaces: al admitir texto en chino e ingles, un mismo diseño puede generarse en ambos idiomas para revisar el impacto de la longitud del texto en los componentes.
- Integracion en pipelines de ComfyUI para lotes de variantes: con fuerza de LoRA 0,6, CFG 3 y 50 pasos se pueden encadenar otros LoRA (caso documentado con "+") y automatizar series de capturas con distinto personal, precio y disponibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta cualitativamente que "cualquier region dejada sin texto se convierte en galimatias", lo que en la practica condiciona la legibilidad del texto generado.

## Requisitos de hardware

- El LoRA pesa 148,7 MB y se suma al checkpoint base; el requisito real de VRAM lo determina el checkpoint MOSS Image, cuyo tamano y precision no se indican en la informacion disponible.
- No hay datos publicados de VRAM pico, latencia ni throughput.
- GPU recomendadas: no disponible en la fuente. El ejemplo publicado usa 50 pasos con CFG 3 y planificador `sgm_uniform`; el coste sera proporcional al del checkpoint base.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende por completo del checkpoint base empleado.
- Opciones de despliegue: ComfyUI (etiqueta explicita) y cualquier frontend que cargue LoRA en `safetensors` sobre un modelo de difusion. No hay mencion a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusion.
- Los ajustes de ejemplo corresponden a una configuracion especifica del autor; se recomienda reproducirla (fuerza 0,6, 50 pasos, CFG 3, Euler + `sgm_uniform`) antes de variar parametros.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Naidan-Service-Profile | LoRA de interfaz movil | Checkpoint MOSS Image (`pornmasterMoss_v1` en ejemplos) | MITNC-1.0 | Hugging Face + Civitai, 14 descargas, 1 like | Especializado en ficha de servicio con texto denso bilingue zh/en |
| Naidan-Product-Detail | LoRA del mismo autor | Mismo ecosistema MOSS Image | MITNC-1.0 (serie Naidan) | Hugging Face | Pagina de detalle de producto |
| Naidan-Service-Arrival | LoRA del mismo autor | Mismo ecosistema MOSS Image | MITNC-1.0 (serie Naidan) | Hugging Face | Tarjeta de llegada de servicio a domicilio |
| Naidan-Cheap-Ad | LoRA del mismo autor | Mismo ecosistema MOSS Image | MITNC-1.0 (serie Naidan) | Hugging Face | Pop-up publicitario de bajo coste |

No hay informacion de benchmarks ni de comparaciones con LoRA de terceros orientados a interfaces. La comparacion mas fiable es con el propio catalogo del autor, donde este LoRA ocupa el nicho concreto de la ficha de servicio y reserva.

## Limitaciones y advertencias

- El texto generado es fragil: el autor avisa explicitamente de que cualquier region de la interfaz sin texto enumerado en el prompt produce caracteres sin sentido. Hay que listar cada bloque (incluido separar precio y unidad) y cerrar con la frase de texto visible en orden de lectura.
- Compatibilidad dependiente del checkpoint: los ajustes publicados usan `pornmasterMoss_v1`; no se garantiza el comportamiento con otros checkpoints ni al combinar LoRA adicionales sin recalibrar la fuerza.
- Licencia MITNC-1.0: se aplica a la obra original del autor, con una clausula (seccion 2) que excluye a Anthropic y a las partes relacionadas que define. Antes de uso comercial conviene revisar el texto de la licencia y los derechos de terceros y licencias upstream, que el autor mantiene vigentes.
- No hay documentacion sobre datos de entrenamiento, sesgos aprendidos, calidad de retratos ni posibles marcas de agua procedentes de las imagenes de origen.
- Repositorio de muy baja traccion (14 descargas, 1 like, creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026): no hay evidencia comunitaria de robustez ni soporte activo.
- Es un artefacto de difusion, sin capacidades de texto, razonamiento ni codigo; no debe evaluarse ni desplegarse como modelo generativo de lenguaje.
- No se publican versiones cuantizadas; quien necesite menor huella debera cuantizar el checkpoint base por su cuenta, con impacto desconocido sobre la fidelidad del texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Service-Profile
- Peso del LoRA (v3430136): https://huggingface.co/Rupert-Griffin12/Naidan-Service-Profile/resolve/main/serviceprofileconcept--v3430136.safetensors?download=true
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Service-Profile/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Service-Profile/blob/main/SHA256SUMS.txt
- Publicacion original en Civitai: https://civitai.com/models/3020959
- Version concreta en Civitai: https://civitai.com/models/3020959?modelVersionId=3430136
- Imagenes de ejemplo en Civitai: https://civitai.com/images/146844917, https://civitai.com/images/146844913, https://civitai.com/images/146844915
- Portafolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie Interfaces: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces
- Subserie Shopping, ads & services: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces/interfaces-services
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3020959
- Coleccion HF de la serie Naidan Interfaces: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Product-Detail, https://huggingface.co/Rupert-Griffin12/Naidan-Service-Arrival, https://huggingface.co/Rupert-Griffin12/Naidan-Volunteer-Recruitment, https://huggingface.co/Rupert-Griffin12/Naidan-Cheap-Ad, https://huggingface.co/Rupert-Griffin12/Naidan-Body-Scanner
