# ProgramTM/redactor

## Resumen

Redactor v1.0 (work3net1) es un modelo de etiquetado por caracteres (token classification) desarrollado por ProgramTM, fine-tuneado a partir de CANINE-s de Google Research (132 millones de parametros). Su tarea es identificar y marcar informacion sensible en texto extraido de capturas de pantalla: claves privadas, tokens, contrasenas, datos personales, direcciones IP, MAC, correos, telefonos, direcciones, fechas, identificadores y, opcionalmente, nombres de empresas, repositorios y canales (etiqueta `WORK`). Se distribuye en formato ONNX (fp32 y fp16) para ejecutarse en local con ONNX Runtime, sin enviar nada a servidores externos.

El modelo procesa lineas de pantalla obtenidas por OCR o por accesibilidad, agrupadas en bloques de hasta 512 caracteres, y devuelve un etiqueta por caracter (`O`, `NAME`, `ADDRESS`, `PHONE`, `EMAIL`, `DATE`, `ID`, `SECRET`, `WORK`). Es relevante en el contexto actual de agentes de IA que consumen capturas de pantalla, ya que proporciona una capa de redaccion previa que reduce la exposicion accidental de secretos y datos personales a modelos o servicios de terceros.

La arquitectura CANINE-s es un transformer de caracteres sin tokenizador, lo que encaja especialmente bien con cadenas irregulares como claves, tokens y direcciones IP, donde la tokenizacion subword fragmenta la informacion de forma poco predecible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres CANINE-s (subword-free) |
| Parametros totales | 132 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres por bloque |
| Tipos de cuantizacion | fp32 y fp16 (ONNX) |
| Idiomas soportados | en, pt (entrenamiento con datos sinteticos de aleman, espanol, frances, italiano e ingles britanico; sin CJK, arabe ni cirilico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (fp32 y fp16) |
| Pipeline | token-classification |
| Tamano del repositorio | 0,8 GB |
| Modelo base | google/canine-s |

## Arquitectura y entrenamiento

CANINE-s es un transformer de caracteres que opera directamente sobre codepoints Unicode sin tokenizador subword. Este diseno resulta adecuado para el dominio de secretos y datos identificativos porque tokens largos, claves privadas o direcciones MAC, que un tokenizador BPE fragmentaria en piezas arbitrarias, se mantienen como secuencias de caracteres que el modelo puede anotar con precision posicional. El modelo se usa en modo etiquetado por caracter (per-character tagger), devolviendo una etiqueta para cada posicion del bloque de entrada.

El entrenamiento empleo exclusivamente datos sinteticos: pantallas e interfaces generadas por el autor, sin secretos ni datos personales reales. Los idiomas del corpus de entrenamiento son aproximadamente 25-30% portugues de Brasil, 25-30% ingles de EE. UU. y el resto aleman, espanol, frances, italiano e ingles britanico, generados automaticamente y no escritos por hablantes nativos. La version work3net1 corresponde a la ultima de varias etapas sucesivas, cada una partiendo del mejor checkpoint anterior; esta etapa refuerzo la deteccion de identificadores de red y de contacto. La puerta de aceptacion exige como maximo 21 secretos solitarios sin cubrir y 0 en pantallas coherentes. No se indica uso de RLHF o DPO. El historial completo de experimentos se publica en TRAINING-HISTORY.md.

## Capacidades

- Etiquetado por caracter de texto extraido de capturas en las categorias: `SECRET` (claves, contrasenas, tokens), `NAME`, `ADDRESS`, `PHONE`, `EMAIL`, `DATE`, `ID` y `WORK` (empresa, repositorio, canal; opcional y desactivado por defecto).
- Deteccion de direcciones IP y MAC dentro del grupo de secretos de red.
- Deteccion de secretos en linea aislada y dentro de frases en prosa breve de interfaz (etiqueta `SECRET`).
- Deteccion de contrasenas embebidas dentro de una oracion.
- Entrada de hasta 512 caracteres por bloque, compatible con lineas OCR y de accesibilidad.
- Ejecucion local con ONNX Runtime en CPU o GPU.
- Integracion con un servidor MCP a traves de la aplicacion Redactor (Windows) del autor.
- Soporte limitado de idiomas: ingles y portugues declarados; sin cobertura de CJK, arabe ni cirilico.
- Sin capacidad multimodal: no procesa la imagen, solo el texto extraido previamente.

## Casos de uso

- Redaccion previa a agentes de IA: interceptar la salida de OCR de una captura y sustituir tokens, contrasenas y claves antes de enviar el texto a un modelo externo; el modelo esta entrenado sobre lineas de interfaz y bloques de 512 caracteres, lo que encaja con el formato de salida tipico de OCR.
- Saneado de capturas para soporte tecnico: procesar capturas enviadas por usuarios antes de almacenarlas en un sistema de tickets, eliminando correos, telefonos y nombres para cumplir con politicas de privacidad.
- Antifuga en herramientas de captura de pantalla: integrar el modelo en un pipeline que se ejecuta en local antes de exportar o compartir una imagen, con la ganancia de que los datos sensibles no salen del equipo.
- Deteccion de secretos en documentacion de interfaz: revisar cadenas de log o volcados de pantalla de aplicaciones web para localizar tokens de API o claves privadas antes de adjuntarlos a un informe.
- Privacidad en analitica de UX: anonimizar textos de sesiones grabadas antes de enviarlos a plataformas de analitica, cubriendo secretos, identificadores y datos personales.
- Cumplimiento en entornos regulados: desplegar la redaccion en ONNX Runtime junto a herramientas de accesibilidad que ya obtienen texto de la pantalla, sin levantar trafico de red adicional.
- Filtrado de nombres de empresa opcional: con la etiqueta `WORK` activada, extraer menciones de empresas y repositorios de capturas para clasificacion o auditoria de pertenencia.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre datos sinteticos retenidos (sin OCR ni reglas, umbrales del producto, etiqueta `WORK` desactivada):

| Categoria | Sin cubrir / total | Cobertura |
|---|---|---|
| Secretos, lineas sueltas | 11 / 14.966 | 99,93% |
| Secretos, pantallas coherentes | 0 / 1.555 | 100% |
| Secretos cortos | 0 / 2.215 | 100% |
| Contrasenas dentro de una frase | 14 / 4.492 | 99,69% |
| Direcciones IP y MAC | 2 / 6.798 | 99,97% |
| Nombres | 101 / 12.327 | 99,18% |
| Direcciones | 71 / 7.304 | 99,03% |
| Fechas | 57 / 3.928 | 98,55% |
| IDs | 6 / 7.879 | 99,92% |
| Telefonos | 1 / 3.159 | 99,97% |
| Correos | 2 / 4.240 | 99,95% |

Palabras limpias cubiertas por error: 4,13%.

Benchmarks publicos sobre capturas (umbral 0,5). "Pantallas sin fuga" no cuenta nombres ni fechas, aunque el modelo los detecte:

| Benchmark | Pantallas sin fuga, Work off (por defecto) | Work on |
|---|---|---|
| ScreenLeak, "Sample 30" | 16 de 22 (72,7%), evidencia escasa | 21 de 22 (95,5%) |
| WebPII (300 capturas muestreadas) | 130 de 136 (95,6%) | 130 de 136 (95,6%) |

Otras medidas del autor:

| Medida | Work off | Work on |
|---|---|---|
| Cobertura de lo declarado, ScreenLeak | 88,5% | 98,1% |
| Cobertura de lo declarado, WebPII | 99,0% | 99,0% |
| Texto no personal cubierto por error, WebPII | 15,4% | 18,1% |

El autor advierte explicitamente de que una "fuga" informada por un benchmark de capturas no siempre es tal: en una revision manual de un conjunto de terceros durante el desarrollo aparecieron cajas de etiquetado desplazadas, elementos no sensibles contados como fugas y valores sensibles sin etiqueta.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo tiene 132 millones de parametros y se distribuye en fp32 y fp16. El autor indica que la variante fp16 "usa mucha menos memoria de video" en tarjeta grafica, sin cifras concretas.
- Rendimiento medido por el autor en un equipo de prueba con 6 nucleos fisicos y una tarjeta NVIDIA de 4 GB, pantalla completa con OCR incluido: unos 0,4 s con GPU y unos 1,3 s en CPU.
- Cabe en cualquier GPU consumer con 4 GB o mas de VRAM; la variante fp32 esta pensada para CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) en el propio equipo; la aplicacion Redactor para Windows incluye instalacion lista, perfiles y servidor MCP.
- Integracion posible en pipelines que ya extraen texto por OCR o accesibilidad antes de llamar a un agente o servicio externo.
- Latencia: aproximadamente 0,4 s (GPU) y 1,3 s (CPU) por pantalla completa incluyendo OCR, segun el hardware de prueba del autor.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Se incluye una referencia general orientativa:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProgramTM/redactor (CANINE-s fine-tune) | 132 M | 512 caracteres | Etiquetado por caracter para PII y secretos en capturas | CC BY 4.0 | Hugging Face, ONNX fp32/fp16 |
| google/canine-s (modelo base) | 132 M | no disponible en la informacion | Encoder de caracteres preentrenado, sin cabecera de redaccion | Apache-2.0 | Hugging Face |
| Alternativas de redaccion PII/secretos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Reduce el riesgo, no lo elimina: en pantallas reales la cobertura puede ser inferior a la obtenida en conjuntos sinteticos.
- Entrenado solo con interfaces de aplicacion y web; no sobre prosa larga de documentos, correos o PDF.
- Los datos sinteticos fueron generados por el autor y no por hablantes nativos; no se han medido idiomas distintos del ingles en benchmarks publicos.
- Sin cobertura para chino, japones, coreano, arabe ni cirilico.
- Tasa de falsos positivos apreciable: 4,13% de palabras limpias cubiertas por error en la evaluacion propia y 15,4-18,1% de texto no personal cubierto por error en WebPII.
- La etiqueta `WORK` viene desactivada por defecto; activarla mejora la cobertura en ScreenLeak pero incrementa los falsos positivos en WebPII (de 15,4% a 18,1%).
- ScreenLeak "Sample 30" contiene solo 22 capturas, por lo que el autor califica la evidencia de escasa.
- Los benchmarks publicos son esencialmente en ingles.
- Licencia CC BY 4.0: permite uso comercial con atribucion. El modelo base CANINE-s es Apache-2.0; el autor declara CANINE-s (Google Research, Apache-2.0) como origen del fine-tune.
- La aplicacion Redactor envia la imagen cubierta al programa solicitante (por ejemplo, un agente de IA); la redaccion no garantiza que no salga informacion si el agente accede a la imagen original o a capturas sin procesar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProgramTM/redactor
- Aplicacion Redactor: https://programtm.com/redactor/
- Modelo base CANINE-s: https://huggingface.co/google/canine-s
- Benchmark ScreenLeak: https://github.com/screenpipe/screenleak
- Dataset WebPII: https://huggingface.co/datasets/WebPII/webpii
- Historial de entrenamiento: TRAINING-HISTORY.md (en el repositorio del modelo)
