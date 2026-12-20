# saltpi/ilike-inpaint-models

## Resumen

`ilike-inpaint-models` es un repositorio de distribucion que contiene el modelo LaMa (Resolution-robust Large Mask Inpainting with Fourier Convolutions) convertido a Core ML para su uso en dispositivos iOS. Lo publica el autor saltpi como dependencia fija de la aplicacion de camara `cn.saltpi.app.iLike`, que lo emplea en su funcion de eliminacion de objetos en imagenes.

El modelo resuelve la tarea de inpainting (rellenar regiones enmascaradas de una imagen de forma coherente), con entrada de 800x800 pixeles (imagen y mascara) y salida de 800x800x3. El repositorio no modifica los pesos: redistribuye el paquete `LaMa.mlpackage` procedente de `mlboydaisuke/LaMa-CoreML`, a su vez derivado de la implementacion original de advimman y de la conversion de john-rocky.

Su relevancia es acotada: no es un modelo de proposito general sino un artefacto de despliegue concreto, con licencia Apache-2.0, tamano de repositorio de 0,2 GB y solo 5 descargas registradas. Resulta util para desarrolladores iOS que necesiten inpainting on-device con Core ML y verifiquen la integridad de los pesos mediante SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaMa (red con convoluciones de Fourier para inpainting de mascara grande) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos Core ML, `weight.bin` de 207 MB) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`LaMa.mlpackage`, con `Manifest.json`, `model.mlmodel` y `weight.bin`) |

Datos adicionales: entrada 800x800 (imagen + mascara), salida 800x800x3. SHA-256 de `weight.bin`: `d0541f6044a94cd4982bfdac074fc1ccfe11d8f1f590c299d6b5071b501fc184`.

## Arquitectura y entrenamiento

El modelo subyacente es LaMa, una arquitectura de inpainting disenada para ser robusta a resolucion y a mascaras grandes, basada en convoluciones de Fourier que permiten un campo receptivo global. La ficha del repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; no aplica en un modelo de vision de este tipo.

La innovacion tecnica relevante en este repositorio no es el entrenamiento sino la cadena de conversion y empaquetado: pesos originales de advimman/lama, conversion a Core ML via john-rocky/CoreML-Models, redistribucion desde mlboydaisuke/LaMa-CoreML y fijado de revision inmutable con verificacion SHA-256 en el script `script/fetch_inpaint_model.sh`. El paquete se compila en Xcode a `LaMa.mlmodelc` para ejecucion en iOS.

## Capacidades

- Inpainting de imagenes: rellena regiones enmascaradas de una imagen de 800x800 y devuelve una imagen RGB de 800x800.
- Procesamiento on-device en iOS mediante Core ML, sin dependencia de servidor.
- Eliminacion de objetos en fotografias de camara (caso de uso principal en la app iLike).
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general ni audio; su unica modalidad es imagen de entrada y salida.

## Casos de uso

- Eliminacion de objetos en fotos de camara en iOS: la app integra `LaMa.mlmodelc` y aplica inpainting sobre la mascara dibujada por el usuario, con inferencia local a 800x800.
- Retoque rapido en aplicaciones de edicion movil: borrado de personas o elementos no deseados en segundo plano sin subir la imagen a la nube.
- Limpieza de marcas de agua o logotipos en imagenes propias: el modelo rellena la zona enmascarada de forma coherente con el entorno.
- Pipelines de preprocesado de datasets de vision: eliminacion de texto o artefactos sobre imagenes antes de entrenar otros modelos.
- Prototipos de investigacion en inpainting: punto de partida reproducible con pesos fijados por SHA-256 para comparar resultados entre ejecuciones.
- Integracion en apps de escaneo de documentos: borrado de anotaciones o manchas sobre capturas antes de exportar.
- Automatizacion de build en Xcode: el script `fetch_inpaint_model.sh` descarga la revision fija y valida el hash, lo que permite builds reproducibles en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia on-device en iOS mediante Core ML; no requiere GPU de escritorio.
- Tamano de pesos: 207 MB (`weight.bin`), repositorio completo de 0,2 GB.
- Entrada y salida fijas de 800x800, lo que condiciona el consumo de memoria en el dispositivo.
- No se especifican modelos de iPhone o iPad compatibles ni requisitos minimos de Neural Engine.
- No se proporcionan datos de latencia ni throughput.
- Opciones de despliegue: Core ML en iOS (compilacion a `LaMa.mlmodelc` con Xcode); no se documentan alternativas como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| saltpi/ilike-inpaint-models (LaMa Core ML) | Inpainting | 800x800 | Apache-2.0 | Core ML | Hugging Face, 5 descargas |
| mlboydaisuke/LaMa-CoreML | Inpainting | no disponible | no disponible | Core ML | Hugging Face (origen del paquete) |
| advimman/lama | Inpainting | no disponible | Apache-2.0 | PyTorch (upstream) | GitHub |
| john-rocky/CoreML-Models | Conversion Core ML | no disponible | no disponible | Core ML | GitHub |

La comparativa se limita a la cadena de origen del propio modelo; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un repositorio de redistribucion: no aporta mejoras ni cambios sobre los pesos originales de LaMa.
- La resolucion esta fijada a 800x800; imagenes de otra dimension requieren redimensionado previo y posterior.
- No se documentan sesgos ni comportamiento en dominios concretos (rostros, texto, escenas nocturnas).
- Riesgo de artefactos o alucinacion visual en regiones enmascaradas grandes o con texturas complejas, inherente al inpainting.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; conviene revisar tambien las licencias de los repositorios upstream.
- El modelo esta orientado exclusivamente a iOS/Core ML; no hay pesos en safetensors ni GGUF en este repositorio.
- La model card esta redactada en chino; la documentacion en castellano o ingles no esta disponible.
- Verificar el SHA-256 de `weight.bin` antes de integrarlo, tal como indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/saltpi/ilike-inpaint-models
- Repositorio origen del paquete: https://huggingface.co/mlboydaisuke/LaMa-CoreML
- Upstream LaMa: https://github.com/advimman/lama
- Conversion Core ML: https://github.com/john-rocky/CoreML-Models
