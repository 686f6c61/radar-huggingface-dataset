# Noname010101/avtr1-live

## Resumen

AVTR-1 live es un paquete de despliegue preconstruido para ejecutar un avatar en directo con voz clonada (OmniVoice) sobre una única GPU Ada de 48 GB (L40, L40S o RTX 4090). El repositorio, publicado por el usuario Noname010101 en Hugging Face, no contiene los pesos de un modelo de lenguaje en el sentido habitual, sino los artefactos compilados de la aplicación AVTR-1 (commit eb1e5a8 mas un parche local), junto con motores TensorRT, un entorno pixi ya compilado y los pesos del motor de síntesis de voz OmniVoice.

El problema que resuelve es el de reproducir de forma rápida y determinista una demo interactiva de avatar: una imagen Docker de aproximadamente 1 GB ejecuta un script de arranque que descarga y desempaqueta en paralelo todos los conjuntos comprimidos, levanta el servidor de voz y publica la interfaz web en el puerto 7860. El repositorio ocupa 17,1 GB, no declara idiomas soportados, no está etiquetado con una tarea de pipeline y su licencia es "other".

Su relevancia es acotada: se trata de material de demostración y empaquetado operativo, no de un modelo base entrenado. Resulta útil para quien quiera reproducir la demo sin compilar el renderizador ni el streamer, siempre que disponga de hardware Ada de 48 GB y acepte las condiciones de licencia no detalladas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio empaqueta una aplicación de renderizado y streaming de avatar, no se describe la arquitectura del modelo subyacente) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | conjuntos `.tar.zst` con pesos y motores TensorRT compilados; no se indican safetensors ni GGUF |

Tamaños de los componentes empaquetados:

| Archivo | Contenido | Tamaño |
|---|---|---|
| `avtr1-code.tar.zst` | Código fuente de AVTR-1 con parche (motor local, endpoint `/say`, toma de control de sesiones antiguas, interfaz de una página) | < 1 MB |
| `avtr1-pixi-renderer.tar.zst` | Entorno pixi compilado del renderizador | 6,9 GB |
| `avtr1-pixi-streamer.tar.zst` | Entorno pixi compilado del streamer | 0,1 GB |
| `avtr1-weights.tar.zst` | Pesos del modelo y avatares incluidos | 2,6 GB |
| `avtr1-engines-sm89.tar.zst` | Motores TensorRT para compute capability 8.9 | 1,1 GB |
| `avtr1-voice-venv.tar.zst` | Entorno virtual de OmniVoice en `/opt/live` | 3,6 GB |
| `avtr1-voice-weights.tar.zst` | Pesos de voz en `/root/voice` | 2,9 GB |

## Arquitectura y entrenamiento

No hay información sobre entrenamiento del modelo: el repositorio no describe corpus, número de tokens, técnicas de alineación como RLHF o DPO ni innovaciones de arquitectura del motor de lenguaje. Lo que sí documenta el autor es la arquitectura de despliegue de la demo:

- El avatar se ejecuta con el renderizador y el streamer de AVTR-1 en el commit `eb1e5a8`, más un parche con motor local, endpoint `/say`, toma de control de sesiones previas y una interfaz web de una sola página.
- El streaming utiliza un TURN en el puerto 70000/tcp con puerto simétrico, y la interfaz se sirve en el puerto 7860/http.
- Los motores TensorRT incluidos están compilados únicamente para compute capability 8.9; en tarjetas distintas se reconstruyen al arrancar (unos 7 minutos).
- La voz procede de OmniVoice, con un clip de referencia (`v6_C.wav`) y su transcripción (`reference.txt`).
- El "cerebro" conversacional es externo: cualquier proceso que responda en `127.0.0.1:18521`, con una lista JSON de entrada y una cadena JSON de salida (según `local_engine.py`). También puede fijarse una frase fija mediante la variable de entorno `LOCAL_FIXED_REPLY`.
- El arranque lo gestiona la imagen `radu372/avtr1-live` (unos 1 GB) mediante `boot.sh`: levanta sshd, descarga en paralelo cada conjunto con `curl | zstd | tar -x -C /` y arranca el servidor de voz y la demo. Las rutas dentro de los tar son absolutas, por lo que la demo debe residir en `/root/avtr-1` y `/root/store`.

## Capacidades

- Renderizado y streaming en directo de un avatar hablante a partir de una imagen 16:9 (`carla.png`, con variante sin desenfoque `carla_169_sharp.png`).
- Síntesis de voz clonada mediante OmniVoice a partir de un clip de referencia y su texto.
- Exposición de una interfaz web de una sola página en el puerto 7860.
- Conexión a un cerebro conversacional externo mediante un protocolo JSON sencillo en `127.0.0.1:18521`.
- Modo de respuesta fija para pruebas sin cerebro conversacional (`LOCAL_FIXED_REPLY`).
- Endpoint `/say` para forzar locuciones desde el motor local.
- Toma de control de sesiones antiguas.
- Soporte de acceso SSH (puerto 22/tcp) y streaming vía TURN (70000/tcp).
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles, porque el repositorio no incluye ni describe un modelo de lenguaje propio.

## Casos de uso

- Reproducir la demo oficial de AVTR-1 sin compilar: ejecutar la imagen `radu372/avtr1-live` con `PUBLIC_KEY` y los puertos 22, 7860 y 70000 abiertos permite tener el avatar operativo en minutos, útil para evaluar el renderizador y el streamer antes de integrarlos.
- Demostraciones comerciales de avatar con voz de marca: usando un clip de voz propio en `/root/voice` y `reference.txt`, se puede presentar un avatar con voz clonada coherente con la identidad de la marca en ferias o páginas de producto.
- Integración de un cerebro conversacional propio: cualquier servicio que responda en `127.0.0.1:18521` con lista JSON de entrada y cadena JSON de salida puede sustituir al cerebro por defecto, lo que permite conectar un LLM propio o un flujo con RAG sin tocar el renderizador.
- Pruebas de latencia y calidad de streaming en red: el uso de TURN en 70000/tcp con puerto simétrico permite medir el comportamiento del streamer en condiciones de NAT restrictivo, un escenario habitual en despliegues corporativos.
- Validación de motores TensorRT en hardware Ada: con `avtr1-engines-sm89.tar.zst` se puede comparar el arranque inmediato en tarjetas de compute capability 8.9 frente a la reconstrucción de unos 7 minutos en otras GPU.
- Generación de locuciones puntuales mediante el endpoint `/say`: útil para pregenerar avisos o mensajes cortos del avatar sin interacción en tiempo real.
- Base para un entorno de desarrollo reproducible: los directorios `/root/avtr-1` y `/root/store` y el script `boot.sh` sirven como plantilla para construir imágenes propias con el mismo empaquetado paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: una única tarjeta Ada de 48 GB; el autor indica L40, L40S o RTX 4090 (esta última, en su variante de 48 GB).
- VRAM: el requisito declarado es de 48 GB para ejecutar renderizador, streamer, pesos y motor de voz en la misma tarjeta; no se detalla el desglose por componente.
- Motores TensorRT precompilados: solo para compute capability 8.9; en otras tarjetas se reconstruyen al arrancar, con un coste aproximado de 7 minutos.
- Almacenamiento: el repositorio ocupa 17,1 GB y el arranque descomprime los conjuntos en `/root/avtr-1` y `/root/store`, por lo que hay que prever espacio adicional para el entorno desplegado.
- Contenedor: imagen `radu372/avtr1-live` de aproximadamente 1 GB.
- Puertos: 22/tcp (SSH), 7860/http (interfaz web) y 70000/tcp (TURN, puerto simétrico).
- Variables de entorno: `PUBLIC_KEY` obligatoria; `LOCAL_FIXED_REPLY` opcional.
- Despliegue: pensado para pods o contenedores con acceso a GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no identifica modelos comparables de la misma categoría (aplicaciones de avatar en directo empaquetadas con voz clonada) ni ofrece métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia "other" sin texto de licencia en la información disponible: no se puede determinar si el uso comercial está permitido; hay que consultar el repositorio original de AVTR-1 antes de cualquier despliegue productivo.
- El repositorio no contiene un modelo de lenguaje: sin un proceso externo en `127.0.0.1:18521` o sin `LOCAL_FIXED_REPLY`, la conversación no funciona.
- Requisito estricto de GPU Ada de 48 GB; no cabe en GPU de consumo con menos memoria.
- Los motores TensorRT solo están compilados para compute capability 8.9; en otras tarjetas el primer arranque añade unos 7 minutos.
- Las rutas son absolutas dentro de los tar: la demo debe montarse en `/root/avtr-1` y `/root/store`, lo que dificulta adaptarla a otras rutas.
- El autor advierte de que la clonación de voz puede tener implicaciones legales y éticas según la jurisdicción; no se especifican restricciones concretas.
- Repositorio sin descargas ni "likes" y con muy pocas horas de antigüedad en el momento de la consulta: no hay evidencia de mantenimiento ni de soporte de la comunidad.
- No se declaran idiomas soportados ni pipeline; el comportamiento multilingüe queda sin verificar.
- Los servicios expuestos (SSH en el puerto 22 y TURN en el 70000) amplían la superficie de ataque si el pod es accesible desde internet; conviene restringir el acceso por red.

## Enlaces

- Hugging Face: https://huggingface.co/Noname010101/avtr1-live
- Repositorio de AVTR-1 (referenciado en la model card, commit `eb1e5a8`): no disponible como URL en la información proporcionada
- Imagen de contenedor `radu372/avtr1-live`: no disponible como URL en la información proporcionada
- Papers, blogs y demos adicionales: no disponibles
