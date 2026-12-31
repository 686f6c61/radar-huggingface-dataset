# particlesoftware/watch-a-network-write

## Resumen

`particlesoftware/watch-a-network-write` es el conjunto de pesos de una red neuronal pequena, un GPT a nivel de byte, que alimenta la pagina https://particlesoftware.eu/network/, donde se puede ver a la red escribir un cuento letra a letra. Lo desarrolla Particle Software y se distribuye bajo la Particle Community License 1.0. Su proposito principal no es la generacion de texto de alto rendimiento, sino servir como demostracion reproducible de una tecnica de marca de agua y firma criptografica incrustada en los propios pesos.

La red tiene 6 capas, 256 dimensiones, 8 cabezas de atencion y 1.024 neuronas por capa, con aproximadamente 5 millones de numeros. Se entreno sobre una seleccion de 3.150 cuentos del dataset publico TinyStories. El interes actual reside en la verificabilidad: los pesos llevan una marca visible en la capa 1 y una firma Ed25519, de modo que cualquier modificacion del fichero invalida la firma. Se acompanan de un articulo "(Neural network branding)" publicado en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT a nivel de byte (byte-level GPT) |
| Parametros totales | Aproximadamente 5 millones de numeros (6 capas, 256 dimensiones, 8 cabezas, 1.024 neuronas por capa) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float16 sin cuantizar |
| Idiomas soportados | No disponible (tokenizacion a nivel de byte; entrenado con TinyStories, presumiblemente ingles, aunque no se especifica) |
| Licencia | Particle Community License 1.0 |
| Formato de pesos | Binario propio: `rete.bin` (float16 little-endian, tensores concatenados) e indice `rete.json` con nombre, forma y offset de cada tensor |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo GPT a nivel de byte, sin tokenizador de subpalabras: cada byte se procesa directamente, lo que permite generar cualquier secuencia de bytes. El modelo tiene 6 capas, dimension de modelo de 256, 8 cabezas de atencion y una expansion de 1.024 neuronas por capa, con aproximadamente 5 millones de numeros en total. No se proporcionan detalles sobre la funcion de activacion, la normalizacion ni la posicion (RoPE, absoluta, etc.).

El entrenamiento se realizo sobre una seleccion de 3.150 cuentos del dataset publico TinyStories, que no se redistribuye con el modelo. No se indica el numero de tokens vistos, la composicion exacta del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El elemento tecnico mas destacable no es el entrenamiento sino el mecanismo de marca de agua: la capa 1 incorpora un logo visible de 108 neuronas apagadas rodeado por un contorno de 148 neuronas, ademas de una firma Ed25519 de Particle Software. La firma se calcula sobre `rete.bin` y `rete.json` tal como se almacenan en Hugging Face, por lo que cualquier conversion, cuantizacion o ajuste produce un fichero distinto sin firma valida.

## Capacidades

- Generacion de texto a nivel de byte, letra a letra, en el estilo de los cuentos de TinyStories.
- Reproduccion determinista de cuentos cortos sobre la pagina web del proyecto.
- Verificacion criptografica de integridad y autoria mediante la firma Ed25519 incrustada en la capa 1.
- Deteccion de la marca de agua mediante el script `find_watermark.py` del repositorio.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, tool calling, function calling, agentes o vision.
- Capacidades multilingues no disponibles; el entrenamiento con TinyStories sugiere dominio del ingles, pero no se especifica.

## Casos de uso

- Demostracion educativa de generacion autoregresiva: desplegar el modelo en una pagina o notebook para mostrar como un transformer genera texto byte a byte, aprovechando su tamano reducido y su salida visible letra a letra.
- Verificacion de integridad de modelos: aplicar el procedimiento de firma Ed25519 y `find_watermark.py` para comprobar que unos pesos no han sido alterados, sirviendo como caso practico de procedencia de modelos en la cadena de suministro de IA.
- Estudio de marcas de agua en pesos: usar el logo de neuronas apagadas y el contorno como referencia para investigar tecnicas de "branding" de redes neuronales y su robustez frente a conversiones o cuantizaciones.
- Docencia sobre formatos de pesos: el par `rete.json` + `rete.bin` es un ejemplo minimalista para explicar como se indexan tensores por nombre, forma y offset en float16 little-endian.
- Pruebas de motores de inferencia: un modelo de unos 5 millones de parametros sirve para validar un runtime propio o un parser de pesos en entornos sin GPU.
- Base para experimentos de ajuste fino en TinyStories: al ser pequeno y estar entrenado en cuentos, puede usarse como punto de partida para estudiar tecnicas de fine-tuning, aceptando que la firma original dejara de ser valida.
- Auditoria de licencias y procedencia: escenario de compliance en el que un equipo verifica la firma, el fingerprint y la licencia antes de incorporar los pesos a un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 MB en float16 (5 millones de numeros a 2 bytes), mas el margen de los estados intermedios; cabe holgadamente en cualquier GPU.
- GPU recomendadas: innecesaria; el modelo cabe en CPU, GPU integrada o cualquier GPU consumer (por ejemplo RTX 4090, RTX 3060 o incluso una Raspberry Pi).
- Cabe en GPU consumer: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: el proyecto usa su propio motor en JavaScript en la pagina web; al no distribuirse en GGUF ni en safetensors estandar, llama.cpp, Ollama, vLLM o TGI no lo soportan de forma directa sin conversion previa, y cualquier conversion invalida la firma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables con marca de agua criptografica en los pesos; como referencia de tamano, un GPT byte-level de ~5 millones de parametros entrenado en TinyStories es de una escala muy inferior a modelos open source de uso general, pero no se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo muy pequeno (~5 millones de parametros) entrenado solo con 3.150 cuentos de TinyStories: el dominio y la calidad del texto estan fuertemente restringidos a cuentos cortos en ese estilo.
- No hay datos sobre sesgos, alucinacion ni comportamiento fuera de dominio; en un modelo de este tamano la generacion de contenido incorrecto o incoherente es esperable.
- No se especifica la longitud de contexto ni el esquema de posiciones, por lo que no se puede garantizar coherencia mas alla de textos muy cortos.
- La licencia Particle Community License 1.0 es "other" y no se ha detallado en la informacion disponible si permite uso comercial; hay que consultar el fichero `LICENSE` antes de cualquier uso en produccion.
- La firma Ed25519 solo es valida sobre los ficheros exactos `rete.bin` y `rete.json`; cualquier cuantizacion, conversion de formato o ajuste fino rompe la verificacion, lo que limita su uso en pipelines que requieran otros formatos.
- El dataset TinyStories original no se redistribuye con el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/particlesoftware/watch-a-network-write
- Pagina del proyecto: https://particlesoftware.eu/network/
- Repositorio GitHub: https://github.com/particlesoftware/watch-a-network-write
- Paper "Neural network branding": https://doi.org/10.5281/zenodo.25814037
- Claves publicas: https://particlesoftware.eu/keys/
- Noticias en X: https://x.com/particlesoftwr
