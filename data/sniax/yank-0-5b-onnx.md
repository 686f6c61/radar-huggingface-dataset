# Sniax/Yank-0.5B-ONNX

## Resumen

Yank-0.5B-ONNX es un modelo experimental de clasificacion de texto derivado de Qwen2.5-0.5B-Instruct, publicado por el autor Sniax y empaquetado en formato ONNX para su ejecucion en Android con ONNX Runtime CPU. Su proposito concreto es seleccionar codigos de recuperacion ya presentes en texto OCR: clasifica un numero detectado en cinco categorias (no relacionado, recogida de comida, recogida de paquetes, cola de restaurante y cupon). El peso transformador original se complementa con un adaptador LoRA de rango 8 entrenado sobre 1.784 fragmentos sinteticos etiquetados.

El modelo no es un asistente conversacional generico: la exportacion integra una cache fija del prompt de sistema y los pesos LoRA, y devuelve una softmax de cinco elementos. Requiere un lector Kotlin especifico y no puede cargarse en interfaces de chat genericas. Su relevancia radica en mostrar un flujo completo de despliegue en dispositivo (cuantizacion 4 bits de embeddings, grafo ONNX con cache de atencion causal y verificacion de integridad SHA-256), util para desarrolladores que necesitan clasificadores pequenos y offline en movil.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face: el repositorio ocupa 0,3 GB, no registra descargas ni likes y fue creado y actualizado el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2, base Qwen2.5-0.5B-Instruct) con adaptador LoRA de rango 8 en las ultimas seis proyecciones query y value |
| Parametros totales | 0,5B en el modelo base; adaptador LoRA con 135.168 parametros entrenados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Embeddings de entrada en 4 bits; pesos exportados a ONNX para ejecucion CPU; los archivos auxiliares incluyen tablas de merges BPE |
| Idiomas soportados | Chino (zh) y ingles (en); el autor lo describe como un experimento con predominio del chino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, con tres archivos bajo el directorio `yank` que deben mantenerse juntos; tablas separadas de byte BPE y embeddings de 4 bits |

## Arquitectura y entrenamiento

El modelo parte de la conversion cuantizada a 4 bits en MLX de Qwen2.5-0.5B-Instruct (revision `a5339a4131f135d0fdc6a5c8b5bbed2753bbe0f3`). Sobre esa base se entrena un adaptador LoRA de rango 8 aplicado a las ultimas seis proyecciones query y value, que actualiza 135.168 parametros durante dos epocas sobre 1.784 fragmentos etiquetados de forma sintetica. El adaptador se entreno unicamente con texto sintetico: no se emplearon mensajes personales, capturas de pantalla ni correcciones de usuarios.

El grafo exportado a ONNX consume embeddings de token, valores de posicion rotatoria y una mascara de atencion causal. Incluye la cache fija del prompt de sistema y los pesos LoRA fusionados, de modo que la salida final es una softmax de cinco elementos que corresponde a las etiquetas `unrelated`, `food pickup`, `parcel pickup`, `restaurant queue` y `voucher`. El runtime de la aplicacion verifica los tres archivos descargados frente a tamano y digests SHA-256 incluidos en el propio binario; cualquier modificacion exige una version de modelo revisada y metadatos de app actualizados.

## Capacidades

- Clasificacion de numeros presentes en texto OCR en cinco clases: no relacionado, recogida de comida, recogida de paquetes, cola de restaurante y cupon.
- Procesamiento offline en el dispositivo con ONNX Runtime CPU sobre Android.
- Flujo de dos fases en la aplicacion Yank: primero se aplican etiquetas explicitas de forma local y despues el modelo puede sugerir fragmentos adicionales para revision.
- Las sugerencias permanecen sin marcar hasta que el usuario las selecciona manualmente, como medida de seguridad frente a falsos positivos.
- Soporte multilingue limitado a chino e ingles, con predominio del chino segun el autor.
- No dispone de tool calling, modos de razonamiento ni capacidades de vision, audio o agentes.

## Casos de uso

- Extraccion de codigos de recogida de comida en aplicaciones de delivery: el modelo recibe los numeros detectados por OCR sobre un ticket o una captura y propone cuales corresponden a la categoria `food pickup`; reduce el trabajo manual de revision cuando el texto viene desordenado o parcialmente corrupto.
- Gestion de puntos de recogida de paquetes: en un lector de etiquetas o recibos de mensajeria, clasifica el identificador de recogida frente a precios o codigos de pedido y presenta las sugerencias sin confirmar para que el operador las valide contra el original.
- Control de reservas en restaurantes: en una aplicacion de gestion de turnos que fotografia tickets numerados, distingue el numero de cola de un importe o identificador personal, siempre con revision posterior del usuario.
- Validacion de cupones y vales caducados: el clasificador etiqueta codigos de `voucher` en capturas de mensajes o promociones; el aviso del autor sobre confusion con cupones caducados obliga a comparar contra la fuente antes de canjear.
- Extraccion de datos en investigacion sobre OCR movil: con 1.784 fragmentos sinteticos y un adaptador de 135.168 parametros, sirve como baseline reproducible de clasificacion ligera para comparar enfoques de extraccion de campos en selftests de aplicaciones.
- Aplicaciones de escaneo offline en dispositivos sin conectividad: el paquete ONNX con embeddings de 4 bits y ejecucion en ONNX Runtime CPU esta pensado para moviles sin GPU dedicada y sin transmision de capturas a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte ademas de que las pruebas realizadas con texto sintetico no establecen fiabilidad sobre recibos reales, mensajes privados, nuevos idiomas, nuevas disposiciones de pantalla o nuevos dispositivos.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB, lo que da una cota superior aproximada del peso total descargable; el tamaño exacto en memoria durante la inferencia no esta publicado.
- Especificamente disenado para ejecucion en CPU con ONNX Runtime dentro de Android, segun indica la model card; no se declara soporte para GPU.
- No se dispone de VRAM estimada por cuantizacion ni de listado de GPU recomendadas (A100, H100, RTX 4090, etc.).
- No hay datos publicados sobre latencia ni throughput.
- El formato no es compatible con herramientas de servido generico como vLLM, llama.cpp o TGI: la model card indica que una interfaz de chat generica no puede cargar esta exportacion y que se necesita el lector Kotlin de la aplicacion Yank.

## Comparativa con modelos similares

No se dispone de modelos comparables evaluados con las mismas metricas en la informacion proporcionada. La tabla siguiente compara solo atributos verificables extraidos de la ficha.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yank-0.5B-ONNX | 0,5B base; LoRA de 135.168 parametros | No disponible | Clasificacion en 5 clases sobre texto OCR | Apache 2.0 | Repositorio Hugging Face de 0,3 GB, lector Kotlin requerido |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible | Generacion de texto instructiva | Apache 2.0 | Publico en Hugging Face |
| Alternativas de clasificacion ONNX para movil | No disponible | No disponible | Clasificacion de texto | No disponible | No disponible |

## Limitaciones y advertencias

- El clasificador no puede recuperar digitos ausentes en el texto OCR: si el numero llega truncado, la clasificacion es sobre el texto incompleto.
- Las puntuaciones de la softmax no estan calibradas segun el autor.
- Riesgo documentado de confundir codigos similares, precios, identificadores de pedido, cupones caducados e identificadores personales.
- Se recomienda usar el tipo y los digitos sugeridos solo despues de compararlos con el documento original.
- Es un experimento estrecho con predominio del chino; las pruebas se limitaron a texto sintetico y no demuestran fiabilidad en recibos reales, mensajes privados, nuevos idiomas, nuevas disposiciones de pantalla o nuevos dispositivos.
- La exportacion contiene la cache fija del prompt de sistema y los pesos LoRA: no es reutilizable en otros prompts ni en una interfaz de chat generica.
- Los tres archivos del directorio `yank` deben permanecer juntos; modificar cualquiera exige una version de modelo revisada y metadatos actualizados en la aplicacion por la verificacion SHA-256.
- El adaptador se entreno solo con datos sinteticos: pueden existir sesgos derivados de las plantillas usadas para generar los 1.784 fragmentos, aunque no se detalla su composicion.
- No hay resultados de benchmarks publicados que respalden el rendimiento en produccion.
- La licencia Apache 2.0 permite uso comercial; deben revisarse `LICENSE` y `NOTICE.txt` para la licencia de la base y las modificaciones, segun remite el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sniax/Yank-0.5B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio, paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
