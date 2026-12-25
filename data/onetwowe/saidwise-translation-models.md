# OneTwoWe/Saidwise-translation-models

## Resumen

Saidwise-translation-models es un repositorio de paquetes de traduccion automatica neuronal en formato ONNX cuantizado a 8 bits, publicados por OneTwoWe para su uso en las aplicaciones Android y de escritorio Saidwise. Cada paquete contiene la conversion a ONNX int8 de un modelo Marian de la familia OPUS-MT desarrollada por el grupo de investigacion de la Universidad de Helsinki (Helsinki-NLP), orientada a traduccion offline en dispositivo.

El repositorio agrupa decenas de direcciones de traduccion (ingles hacia neerlandes, checo, danes, aleman, espanol, finlandes, frances, indonesio, italiano, polaco, portugues, ruso, sueco, turco y ucraniano; y viceversa desde arabe, checo, danes, aleman, espanol, finlandes, frances, hindi, indonesio, italiano, japones y neerlandes). Cada paquete pesa entre 100 y 126 MB, lo que permite descargarlos y ejecutarlos localmente sin conexion en moviles y equipos de escritorio.

La relevancia actual reside en que ofrece una infraestructura reproducible de traduccion offline con verificacion de integridad (catalogo con tamano y SHA-256), lo que resulta util para aplicaciones que necesitan privacidad, funcionamiento sin red y consumo de recursos contenido en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT) |
| Parametros totales | No disponible (los modelos OPUS-MT de este tipo rondan ~74M, dato no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int8 (cuantizacion a 8 bits) |
| Idiomas soportados | Multiples direcciones bilingues con ingles como pivote: en-nl, ar-en, cs-en, da-en, de-en, en-cs, en-da, en-de, en-es, en-fi, en-fr, en-id, en-it, en-pl, en-pt, en-ru, en-sv, en-tr, en-uk, es-en, fi-en, fr-en, hi-en, id-en, it-en, ja-en y otras direcciones listadas en el catalogo |
| Licencia | other (en el repositorio); las licencias de los modelos originales son Apache-2.0 salvo en-de, que es CC-BY-4.0 |
| Formato de pesos | ONNX int8, empaquetados por directorio (`packs/<dir>/`) con `catalog.json` |

## Arquitectura y entrenamiento

Cada paquete es una conversion a ONNX con cuantizacion int8 de un modelo Marian de traduccion neuronal de Helsinki-NLP (familia OPUS-MT). Marian es una arquitectura transformer encoder-decoder optimizada para traduccion automatica, entrenada sobre corpus paralelos de OPUS y otros conjuntos multilingues. Los modelos originales se distribuyen en Hugging Face bajo las licencias indicadas en sus model cards (Apache-2.0 en la mayoria; CC-BY-4.0 en `opus-mt-en-de`).

La innovacion practica del repositorio no es arquitectonica, sino de empaquetado y distribucion: los modelos se convierten a ONNX int8 para reducir el tamano a ~100-126 MB por direccion, se organizan en un catalogo con tamanos y hashes SHA-256, y las aplicaciones Saidwise descargan los paquetes fijando un commit concreto y verificando ambos valores. No se detalla en la informacion proporcionada el proceso de cuantizacion, el numero de tokens de entrenamiento ni si hubo tecnicas de ajuste adicionales.

## Capacidades

- Traduccion automatica bilingue en direcciones concretas con el ingles como idioma pivote en la mayoria de pares.
- Ejecucion offline en dispositivo mediante ONNX Runtime, sin necesidad de conexion a red.
- Verificacion de integridad de los paquetes mediante SHA-256 y catalogo versionado por commit.
- Descarga selectiva por direccion: solo se instala el par linguistico necesario.
- Bajo consumo de almacenamiento y memoria gracias a la cuantizacion int8.
- No dispone de generacion de texto libre, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un sistema de traduccion.

## Casos de uso

- Traduccion offline en aplicaciones moviles Android: integracion de los paquetes ONNX en la app Saidwise para traducir texto sin conexion, con descarga bajo demanda de cada direccion y verificacion SHA-256 antes de ejecutar.
- Traduccion en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse localmente, los textos no salen del dispositivo, lo que resulta adecuado para documentos sensibles o entornos sin acceso a Internet.
- Soporte multilingue en atencion al cliente: traduccion de mensajes entrantes en pares como es-en, fr-en, de-en o ar-en antes de pasarlos a un sistema de gestion de tickets.
- Localizacion de contenido en pipelines editoriales: traduccion de articulos o fichas de producto en pares como en-es, en-fr, en-de o en-pt con un coste de infraestructura minimo.
- Traduccion de documentacion tecnica en entornos aislados: pares en-ru, en-uk o en-pl para equipos que trabajan con documentacion en esos idiomas sin conexion.
- Prototipado de funcionalidades de traduccion en aplicaciones web o de escritorio: el catalogo con tamanos y hashes permite automatizar la descarga y validacion de paquetes en un pipeline de build.
- Traduccion de conversaciones en tiempo real en dispositivos de gama media: el tamano de ~100 MB por paquete y la cuantizacion int8 facilitan la inferencia en CPU.

## Benchmarks y rendimiento

Los unicos datos de calidad publicados en la model card son puntuaciones chrF++ por direccion:

| Direccion | Modelo original | chrF++ |
|---|---|---|
| en → nl | opus-mt-en-nl | 55.2 |
| ar → en | opus-mt-ar-en | 56.9 |
| cs → en | opus-mt-cs-en | 59.3 |
| da → en | opus-mt-da-en | 67.5 |
| de → en | opus-mt-de-en | 66.1 |
| en → cs | opus-mt-en-cs | 52.2 |
| en → da | opus-mt-en-da | 66.3 |
| en → de | opus-mt-en-de | 59.7 |
| en → es | opus-mt-en-es | 52.4 |
| en → fi | opus-mt-en-fi | 52.0 |
| en → fr | opus-mt-en-fr | 68.3 |
| en → id | opus-mt-en-id | 65.1 |
| en → it | opus-mt-en-it | 53.5 |
| en → pl | opus-mt-en-zlw | 43.0 |
| en → pt | opus-mt-en-ROMANCE | 65.8 |
| en → ru | opus-mt-en-ru | 48.7 |
| en → sv | opus-mt-en-sv | 63.8 |
| en → tr | opus-tatoeba-en-tr | 55.0 |
| en → uk | opus-mt-en-uk | 45.6 |
| es → en | opus-mt-es-en | 56.4 |
| fi → en | opus-mt-fi-en | 56.8 |
| fr → en | opus-mt-fr-en | 66.7 |
| hi → en | opus-mt-hi-en | 44.4 |
| id → en | opus-mt-id-en | 59.8 |
| it → en | opus-mt-it-en | 59.5 |
| ja → en | opus-mt-ja-en | no disponible (la tabla de la model card se corta en esta fila) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, ya que el modelo es exclusivamente de traduccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion int8 y paquetes de ~100-126 MB, el consumo de memoria es reducido y cabe en CPU o GPU de gama baja.
- GPU recomendadas: no se especifican; por el tamano del modelo es viable en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (chrF++) | Licencia | Formato |
|---|---|---|---|---|---|
| Saidwise-translation-models (ONNX int8) | No disponible (~74M por direccion, no confirmado) | No disponible | 43.0-68.3 segun direccion | other (originales Apache-2.0 / CC-BY-4.0) | ONNX int8 |
| Helsinki-NLP OPUS-MT original | No disponible | No disponible | Mismo modelo base | Apache-2.0 / CC-BY-4.0 | PyTorch / safetensors |
| NLLB-200 (Meta) | 600M-54B segun variante | No disponible | No disponible en esta ficha | CC-BY-NC (variantes grandes) | PyTorch |
| M2M-100 (Meta) | 418M / 1.2B | No disponible | No disponible en esta ficha | MIT | PyTorch |

La ventaja de Saidwise frente a los modelos originales es el formato ONNX int8 listo para ejecucion en dispositivo y el catalogo con hashes para descarga verificada. Frente a NLLB o M2M-100, el alcance es bilingue por direccion en lugar de multilingue masivo, pero con un tamano mucho menor por paquete.

## Limitaciones y advertencias

- El repositorio no es un modelo unico, sino una coleccion de paquetes bilingues; no cubre todos los pares posibles y muchos usan el ingles como pivote.
- La licencia del repositorio figura como "other"; las licencias de los modelos originales varian (Apache-2.0 en la mayoria, CC-BY-4.0 en `opus-mt-en-de`), por lo que el uso comercial debe revisarse direccion por direccion.
- Los datos de idiomas y contexto no estan disponibles de forma explicita en la informacion proporcionada.
- Al ser modelos de traduccion, no ofrecen razonamiento, generacion libre, tool calling ni capacidades de agente.
- Riesgo de alucinacion y errores de traduccion inherente a modelos Marian de tamano reducido, especialmente en pares con chrF++ bajo (en-pl 43.0, en-uk 45.6, hi-en 44.4).
- La calidad puede degradarse en textos tecnicos, dominios especializados o frases largas fuera de la distribucion de entrenamiento.
- No se detalla el proceso de cuantizacion int8 ni la perdida de calidad asociada frente al modelo original.
- La model card esta truncada en la informacion proporcionada, por lo que faltan direcciones adicionales del catalogo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OneTwoWe/Saidwise-translation-models
- Modelos originales Helsinki-NLP OPUS-MT: https://huggingface.co/Helsinki-NLP
- Ejemplo de modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-nl
- Ejemplo de modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Ejemplo de modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Ejemplo de modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Ejemplo de modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-ROMANCE
- Ejemplo de modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-zlw
- Ejemplo de modelo original: https://huggingface.co/Helsinki-NLP/opus-tatoeba-en-tr
