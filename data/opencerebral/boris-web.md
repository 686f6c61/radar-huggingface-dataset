# opencerebral/boris-web

## Resumen

boris-web es un repositorio de conversión de modelos, no un modelo nuevo. Lo publica opencerebral y contiene los ficheros de pesos de cinco modelos de la familia Boris y Lucy, empaquetados para ejecutarse dentro del navegador del visitante mediante WebGPU en el sitio chat.kunix.org. Los modelos originales se distribuyen por separado en Hugging Face y el autor indica explícitamente que para usar los modelos en Python hay que descargar los originales.

El repositorio agrupa cinco carpetas: boris-2 y boris-2-think (291 MB cada una, conversiones de Boris-2-Instruct y Boris-2-Think-Instruct), boris-1.3-125m (249 MB, de Boris-1.3-125M-Instruct), boris-250m (501 MB, de Boris-250M-Instruct) y lucy-2 (571 MB, de Lucy-2 junto con su codificador de texto y su decodificador de imagen). El tamaño total del repositorio es de 1,9 GB.

Su relevancia es de tipo práctico: demuestra un formato propio de pesos cuantizados a 16 bits para inferencia en WebGPU, con un manifiesto por carpeta que indexa cada tensor y ficheros troceados de 32 MB con hashes SHA-256. Las licencias son mixtas: las carpetas Boris mantienen Apache 2.0 y lucy-2 queda restringida a uso de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversiones de pesos de los modelos originales; el repositorio no describe la arquitectura de cada modelo) |
| Parametros totales | no disponible (los nombres de carpeta sugieren 125M y 250M para dos de los modelos; no se confirma en la model card) |
| Parametros activos | no disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Matrices redondeadas a float de 16 bits; normas, sesgos y otros vectores en 32 bits; formato propio con manifiesto JSON y ficheros de 32 MB con SHA-256 |
| Idiomas soportados | no disponible |
| Licencia | Mixta: carpetas Boris bajo Apache License 2.0; lucy-2 solo para investigacion; incluye componentes de openai/clip-vit-large-patch14 y stabilityai/sd-vae-ft-mse con sus propias condiciones |
| Formato de pesos | Formato propietario de un flujo de bytes (un `manifest.json` por carpeta con tipo, forma y posicion de cada tensor), troceado en ficheros de 32 MB; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre la arquitectura de los modelos originales ni sobre sus datos de entrenamiento. No se indican número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Para esos datos habría que consultar las model cards de los modelos originales (Boris-2-Instruct, Boris-2-Think-Instruct, Boris-1.3-125M-Instruct, Boris-250M-Instruct y Lucy-2).

La única información técnica específica es la del proceso de conversión: las matrices se redondean a float de 16 bits mientras las normas, sesgos y otros vectores permanecen en 32 bits. Cada carpeta incluye un `manifest.json` que describe el tipo, la forma y la posición de cada tensor dentro de un flujo de bytes único, dividido en ficheros de 32 MB con hashes SHA-256 para verificación de integridad. Según el autor, en una RTX 3060 el motor de navegador con su opción superior coincidió con PyTorch (con los mismos pesos redondeados) en todos los pasos de 20 prompts de prueba por cada modelo Boris, y la imagen de prueba de Lucy-2 coincidió dentro del error de redondeo.

## Capacidades

- Generación de texto en navegador mediante WebGPU, a través de las conversiones de los modelos Boris (boris-2, boris-2-think, boris-1.3-125m y boris-250m).
- Modo de razonamiento: la carpeta boris-2-think deriva de Boris-2-Think-Instruct, lo que sugiere soporte de un modo de pensamiento, aunque el repositorio no detalla su funcionamiento.
- Generación de imágenes: la carpeta lucy-2 incluye el modelo Lucy-2 con su codificador de texto (openai/clip-vit-large-patch14) y su decodificador de imagen (stabilityai/sd-vae-ft-mse).
- Inferencia local en el cliente: los modelos se ejecutan en el navegador del visitante, sin servidor de inferencia.
- Verificación de integridad de pesos mediante SHA-256 y manifiestos por carpeta.
- Soporte de tool calling, function calling, agentes, capacidades multilingües, visión o audio: no disponible en la información del repositorio.

## Casos de uso

- Demo web de chat con inferencia local: el caso de uso real y documentado es chat.kunix.org, donde los visitantes ejecutan los modelos Boris directamente en su navegador mediante WebGPU, sin enviar datos a un servidor.
- Despliegue de demos sin coste de GPU en servidor: al ejecutarse en el cliente, el autor del sitio no necesita aprovisionar GPUs para atender a los visitantes; el coste computacional recae en el dispositivo del usuario.
- Evaluación de modelos pequeños en el navegador: las carpetas de 249 MB (boris-1.3-125m) y 291 MB (boris-2) permiten probar modelos de escala reducida en equipos con GPU integrada o dedicada moderada.
- Aplicaciones con requisitos de privacidad: al no salir los datos del dispositivo del usuario, el formato es adecuado para prototipos que procesan texto sensible en local.
- Generación de imágenes en cliente con Lucy-2: la carpeta lucy-2 (571 MB) incluye codificador de texto y decodificador, lo que permite generar imágenes en el navegador, restringido a investigación por la licencia.
- Referencia para conversión de pesos a WebGPU: el formato de manifiesto más ficheros troceados con SHA-256 sirve como ejemplo reproducible para otros desarrolladores que quieran portar modelos PyTorch a inferencia en navegador.
- Integración en aplicaciones web de terceros: los ficheros pueden servirse desde cualquier CDN y cargarse en un motor WebGPU compatible, siempre que se respeten las licencias de cada carpeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es cualitativo: en una RTX 3060, el motor de navegador con su opción superior coincidió con PyTorch en todos los pasos de 20 prompts de prueba para cada modelo Boris, y la imagen de prueba de Lucy-2 coincidió dentro del error de redondeo. No se proporcionan latencias ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, los tamaños de carpeta son 249 MB (boris-1.3-125m), 291 MB (boris-2 y boris-2-think), 501 MB (boris-250m) y 571 MB (lucy-2), más el espacio de trabajo del motor WebGPU.
- GPU recomendadas: el autor cita una RTX 3060 como entorno de prueba. No se indican otros modelos.
- GPU de consumo: los tamaños reducidos sugieren que pueden caber en GPU de consumo, pero no se confirma en la información disponible.
- Opciones de despliegue: motor de navegador con WebGPU (el usado en chat.kunix.org). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato propietario no es compatible con esas herramientas sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| boris-web (boris-2) | no disponible | no disponible | Formato propio WebGPU, 291 MB | Apache 2.0 | Si, WebGPU |
| boris-web (boris-1.3-125m) | no disponible (nombre sugiere 125M) | no disponible | Formato propio WebGPU, 249 MB | Apache 2.0 | Si, WebGPU |
| boris-web (boris-250m) | no disponible (nombre sugiere 250M) | no disponible | Formato propio WebGPU, 501 MB | Apache 2.0 | Si, WebGPU |
| boris-web (lucy-2) | no disponible | no disponible | Formato propio WebGPU, 571 MB | Solo investigacion | Si, WebGPU |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos originales para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo nuevo: son conversiones de modelos ya publicados. Para uso en Python hay que descargar los originales.
- Licencia mixta: las carpetas Boris son Apache 2.0, pero lucy-2 es solo para investigación porque Lucy-2 se entrenó parcialmente con CelebA. Además, lucy-2 incluye el codificador de openai/clip-vit-large-patch14 y el decodificador de stabilityai/sd-vae-ft-mse, sujetos a sus propias condiciones.
- Formato propietario: no es safetensors ni GGUF, por lo que no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- Dependencia de WebGPU: la inferencia requiere un navegador y un dispositivo con soporte de WebGPU; el rendimiento depende del hardware del visitante.
- Sin datos de evaluación: no hay benchmarks publicados, ni información sobre sesgos, riesgo de alucinación, idiomas soportados o longitud de contexto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción externa.
- El autor no describe el proceso de cuantización más allá del redondeo a 16 bits de las matrices y la conservación en 32 bits de normas y sesgos; no se cuantifica la pérdida de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/opencerebral/boris-web
- Demo en navegador: https://chat.kunix.org
- Modelo base Boris-2-Instruct: https://huggingface.co/opencerebral/Boris-2-Instruct
- Modelo base Boris-2-Think-Instruct: https://huggingface.co/opencerebral/Boris-2-Think-Instruct
- Modelo base Boris-1.3-125M-Instruct: https://huggingface.co/opencerebral/Boris-1.3-125M-Instruct
- Modelo base Boris-250M-Instruct: https://huggingface.co/opencerebral/Boris-250M-Instruct
- Modelo base Lucy-2: https://huggingface.co/opencerebral/Lucy-2
- Codificador de texto: https://huggingface.co/openai/clip-vit-large-patch14
- Decodificador de imagen: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Seccion de licencias: https://huggingface.co/opencerebral/boris-web#licenses
