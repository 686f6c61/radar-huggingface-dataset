# pinaltech/vast-parcel

## Resumen

Vast Parcel es un clasificador binario de pequeno tamano desarrollado por pinaltech para la aplicacion Picacho. Su tarea no es generar texto, sino decidir si un candidato numerico o alfanumerico detectado en un correo electronico es realmente un numero de seguimiento de envio o, por el contrario, es un numero de pedido, telefono, SKU, identificador fiscal o similar. El problema que resuelve es concreto: el filtro heuristico previo basado en formatos de transportista y digitos de control deja pasar aproximadamente uno de cada diez numeros aleatorios de 10 o 12 digitos, por lo que se necesita un modelo que analice el contexto linguistico alrededor de cada candidato.

Tecnicamente es una red de tipo bag-of-features con una unica capa oculta de 32 unidades y salida logistica, con 1.048.641 parametros almacenados en enteros de 8 bits con una escala por fila en el formato propio PICAOTP2, ocupando 1,18 MB. El modelo se distribuye como `parcel-v2.bin` y se ejecuta en el runtime nativo de Picacho (no requiere Python ni transformers), lo que lo hace adecuado para inferencia local en escritorio. Su relevancia radica en que ejemplifica una categoria de modelos muy practicos: clasificadores de contexto pequenos, multilingues (lexicon con mas de 30 idiomas) y deterministas, pensados para integrarse dentro de una aplicacion de correo en lugar de servirse como un LLM general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red bag-of-features con una capa oculta de 32 unidades y salida logistica (formato PICAOTP2) |
| Parametros totales | 1.048.641 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de caracteres alrededor del candidato (ventanas cercanas de 60 caracteres, misma linea, sujeto y lineas de etiqueta previas); no es un contexto de tokens como en un LLM |
| Tipos de cuantizacion | Enteros de 8 bits con una escala por fila (formato PICAOTP2) |
| Idiomas soportados | Multilingue: el lexicon de conceptos cubre mas de 30 idiomas |
| Licencia | MIT |
| Formato de pesos | `parcel-v2.bin` (formato propietario PICAOTP2 de Picacho); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo generativo: es un clasificador de bolsa de caracteristicas. Para cada candidato numerico o alfanumerico se extraen caracteristicas de contexto: palabras anteriores y posteriores y sus prefijos de 4 caracteres, palabras mas cercanas y pares de palabras multi-paso, puntuacion adyacente, patron normalizado del candidato (`digits`, `1z`, `s10`, `prefix_digits`, `digits_suffix`, `mixed`), longitud en buckets, disposicion de linea (`ownline`, longitud de linea, linea citada), posicion en el documento (en el sujeto, desplazamiento absoluto y relativo, longitud del cuerpo, numero de candidatos), palabras y bigramas del sujeto, y conceptos extraidos del lexicon (`track`, `parcel`, `deliver`, `ship`, `carrier`, `pickup`, `return_ship`, `order`, `invoice`, `customer`, `phone`, `reference`, `product`, `promo`, `legal_id`, `tech`, `cancel_review`). Tambien se anaden indicios estructurales como URLs de seguimiento frente a no seguimiento, zonas de pie de pagina, divisas y frases promocionales de envio gratuito. Todo se hashea en 32.768 slots.

El entrenamiento es deterministico sobre correo sintetico (500.000 mensajes, aproximadamente 1,28 millones de candidatos), con decaimiento de learning rate coseno, feature dropout, lexical dropout y ponderacion en dos etapas de ejemplos dificiles. Los numeros del dataset son numeros de prueba validos del catalogo de `tracking_number_data`, presentados como numeros de seguimiento en notificaciones de transportista, tablas clave-valor HTML, pares pedido+seguimiento en la misma linea, numeros en el asunto, envios multi-paquete, URLs de seguimiento y correo informal; y como numeros no de seguimiento en correos con palabras de envio pero sin numero de seguimiento, promociones, pies de pagina legales, telefonos, facturas, transferencias, recetas, reservas, reuniones, tickets de soporte y alertas de CI. La aplicacion reconstruye las mismas caracteristicas en Rust y verifica la paridad mediante `parity.json` y el test `cargo test matches_the_training_code`.

## Capacidades

- Clasificacion binaria de contexto: decide si un candidato es un numero de seguimiento (puntuacion >= 0,5) o no lo es.
- Analisis de contexto multilingue mediante lexicon de conceptos en mas de 30 idiomas.
- Deteccion de patrones de candidato (solo digitos, prefijo alfanumerico, sufijos, mixtos) y de disposicion en el documento (linea propia, sujeto, pie de pagina).
- Integracion con el catalogo de formatos y digitos de control de transportistas mediante la crate `tracking-numbers`.
- Soporte de marcas schema.org `ParcelDelivery`: los numeros declarados por el remitente se aceptan con o sin el modelo.
- Resumen por cuenta de todos los paquetes mencionados en el correo, ordenados por fecha de ultima actualizacion.
- Sin capacidades de generacion de texto, razonamiento abierto, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Extraccion de numeros de seguimiento en un cliente de correo: el modelo se ejecuta sobre cada candidato detectado por el filtro heuristico y evita que numeros de pedido, telefonos o identificadores fiscales aparezcan como paquetes en el lector de mensajes.
- Panel de resumen de envios por cuenta: al clasificar los candidatos de todos los mensajes, la aplicacion puede listar cada paquete con su fecha de actualizacion mas reciente (evento de entrega en markup o fecha "Updated:" en el texto).
- Filtrado de falsos positivos en correos promocionales: las frases de envio gratuito y los pies de pagina legales con numeros de registro se descartan gracias a las caracteristicas de conceptos (`promo`, `legal_id`) y a los indicios estructurales de zona de pie de pagina.
- Deteccion de seguimientos en correos informales de personas: el lexicon y las caracteristicas de palabras cercanas permiten reconocer numeros de seguimiento escritos sin el formato de notificacion de transportista.
- Procesamiento de envios multi-paquete: el modelo puntua cada candidato de forma independiente, de modo que un mismo correo con varios numeros puede devolver varios seguimientos validos.
- Despliegue local sin conexion en escritorio: al ser un binario de 1,18 MB con runtime nativo, se instala y elimina desde los ajustes de la aplicacion (Local AI -> Find tracking numbers) sin depender de servicios en la nube.
- Verificacion de paridad en integracion continua: el archivo `parity.json` y el test de Rust permiten comprobar que la implementacion de la aplicacion reproduce exactamente las puntuaciones del entrenamiento.

## Benchmarks y rendimiento

| Evaluacion | Precision | Recall | Mensajes exactos |
|---|---|---|---|
| Redaccion no vista (10.000 mensajes) | 98,2 % | 97,1 % | 97,6 % |
| Redaccion vista (10.000 mensajes) | 100,0 % | 100,0 % | 100,0 % |
| Suite real independiente (120 casos) | 100,0 % | 100,0 % | 100,0 % (120/120) |

El propio autor advierte que el correo real contendra formulaciones no cubiertas por las plantillas y que mas ejemplos variados mejorarian el modelo.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el archivo de pesos ocupa 1,18 MB y la inferencia es una pasada sobre caracteristicas hasheadas en 32.768 slots.
- GPU recomendadas: no se requiere GPU; el modelo esta pensado para ejecutarse en CPU dentro de la aplicacion de escritorio.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja; no hay requisitos de memoria relevantes.
- Opciones de despliegue: runtime nativo de Picacho (`NativeModel` en `src/manage/local_ai/runtime.rs`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vast Parcel (pinaltech) | 1.048.641 | Ventana de caracteres alrededor del candidato | Precision 98,2 % / recall 97,1 % en redaccion no vista | MIT | Hugging Face, runtime nativo de Picacho |
| Filtro heuristico de Picacho (sin modelo) | 0 | Formato de transportista y digito de control | Acepta aproximadamente 1 de cada 10 numeros aleatorios de 10 o 12 digitos | MIT (parte de la app) | Incluido en la aplicacion |
| Modelos comparables de clasificacion de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos publicos directamente comparables en la informacion disponible; las alternativas reales son el filtro heuristico de la propia aplicacion o clasificadores genericos entrenados a medida.

## Limitaciones y advertencias

- Dependencia de plantillas: el entrenamiento es sintetico y el propio autor senala que el correo real contendra formulaciones no cubiertas, lo que puede reducir precision y recall fuera de dominio.
- Riesgo de falsos positivos y negativos en numeros con contexto ambiguo; el umbral fijo de 0,5 no se ajusta por tipo de correo.
- El lexicon esta compilado en la aplicacion: cualquier cambio en `lexicon_v2.json` exige actualizar la aplicacion ademas de publicar un modelo nuevo.
- El modelo no es un LLM: no genera texto, no razona de forma abierta y no sirve para tareas distintas de la clasificacion de candidatos de seguimiento.
- La licencia MIT permite uso comercial sin restricciones, pero el formato de pesos PICAOTP2 es propietario y solo lo consume el runtime de Picacho.
- La version `parcel-v2.bin` debe coincidir en tamano y SHA-256 con la constante `PARCEL` de `src/manage/local_ai/mod.rs`; un desajuste impide la instalacion.
- El modelo se instala y elimina segun el ajuste "Find tracking numbers"; si se desactiva, la aplicacion vuelve al filtro heuristico y a la regla de no aceptar numeros desnudos de menos de 12 digitos.

## Enlaces

- Hugging Face: https://huggingface.co/pinaltech/vast-parcel
- Crate `tracking-numbers`: https://crates.io/crates/tracking-numbers
- Catalogo `tracking_number_data`: https://github.com/jkeen/tracking_number_data
