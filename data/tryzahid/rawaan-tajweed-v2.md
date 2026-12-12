# tryzahid/rawaan-tajweed-v2

## Resumen

`tryzahid/rawaan-tajweed-v2` es un espejo (mirror) de un unico fichero del modelo HisnLabs Tajweed v2, desarrollado por HisnLabs. No se trata de un modelo original, sino de una copia byte a byte del fichero `onnx/model-int8.onnx` (23.173.931 bytes) de la revision `b3b0503d32b4d9a8a0447880b4564fd3e9d69c15` del repositorio upstream. El autor del espejo, tryzahid, lo publica para que su aplicacion web Rawaan (un curso de recitacion del Coran) pueda descargar una revision fija y verificable, comprobando tamano y SHA-256 antes de usarla.

El modelo subyacente es un sistema de reconocimiento automatico del habla (ASR) especializado en recitacion coranica con verificacion de reglas de tajwid. Se distribuye unicamente en formato ONNX cuantizado a int8, pensado para inferencia en el navegador (on-device) mediante onnxruntime, de modo que el audio del usuario nunca abandona el dispositivo. El pipeline declarado es `automatic-speech-recognition` y el unico idioma soportado es el arabe.

Su relevancia es limitada y muy especifica: no es un modelo de proposito general ni compite en la categoria de LLM, sino un componente de un producto educativo concreto. La ficha siguiente describe lo que la model card y los metadatos permiten afirmar, marcando como "no disponible" todo aquello que no se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del encoder de `tarteel-ai/whisper-base-ar-quran`, es decir, familia Whisper) |
| Parametros totales | no disponible (el fichero ONNX int8 ocupa 23.173.931 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico fichero publicado: `onnx/model-int8.onnx`) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

La model card del espejo no describe la arquitectura interna. Indica que el modelo upstream se construye sobre el encoder de `tarteel-ai/whisper-base-ar-quran` (Tarteel AI, Apache-2.0) y que se destila a partir de `obadx/muaalem-model-v3_2` (obadx, MIT). Por tanto, la base es un encoder de tipo Whisper adaptado al arabe y orientado a la deteccion de reglas de tajwid, no a transcripcion generica.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (poco probables en un modelo ASR). Tampoco se detalla el proceso de cuantizacion a int8 mas alla del nombre del fichero. La innovacion practica destacable es el despliegue en navegador: un unico fichero ONNX int8 de ~23 MB que permite verificar la recitacion localmente, sin enviar audio a un servidor.

## Capacidades

- Reconocimiento de voz en arabe orientado a recitacion coranica.
- Deteccion y evaluacion de reglas de tajwid (la model card menciona un motor de reglas asociado, `imam.py`, en el repositorio upstream).
- Inferencia on-device en el navegador mediante onnxruntime y ONNX int8.
- Verificacion de integridad del fichero por tamano y SHA-256 antes de su uso.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de vision ni audio mas alla del ASR.
- Multilingue: no, solo arabe.

## Casos de uso

- Verificacion de recitacion en una aplicacion web educativa: la app descarga este fichero ONNX y evalua la recitacion del alumno en el propio navegador, de modo que el audio no sale del dispositivo. Es el caso de uso para el que se creo el espejo (Rawaan).
- Autoevaluacion de estudiantes de tajwid: el alumno recita y recibe una comprobacion automatica de reglas como ayuda al estudio, sin sustituir al profesor.
- Repaso offline: al ser un fichero pequeno (~23 MB) y ejecutarse en local, permite practicar sin conexion una vez descargado.
- Integracion en pipelines de aprendizaje: una plataforma puede fijar esta revision concreta y verificar su hash para garantizar resultados reproducibles entre despliegues.
- Prototipado de herramientas de audio arabe en el navegador: sirve como ejemplo de ASR int8 con onnxruntime para desarrolladores que quieran montar inferencia local.
- Distribucion con integridad verificable: el SHA-256 publicado permite a terceros auditar que el fichero no ha cambiado, util en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en CPU/navegador con ONNX int8 y un fichero de ~23 MB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no aplica para el caso de uso previsto (inferencia en navegador); no se documentan requisitos de GPU.
- Cabe en GPU de consumo: si, en principio cualquier GPU moderna, aunque el diseno apunta a CPU.
- Opciones de despliegue: onnxruntime (libreria declarada), en navegador o en servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tryzahid/rawaan-tajweed-v2 (espejo) | ASR tajwid, ONNX int8 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| HisnLabs/tajweed-v2 (upstream) | ASR tajwid | no disponible | no disponible | Apache-2.0 | Hugging Face |
| tarteel-ai/whisper-base-ar-quran | ASR arabe (Whisper base) | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face |
| obadx/muaalem-model-v3_2 | ASR tajwid (fuente de destilacion) | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede equivocarse; es una ayuda al aprendizaje y al repaso, no sustituye a un profesor cualificado ni debe usarse para certificar a un recitador.
- Es un espejo de un unico fichero: no incluye model card completa, motor de reglas (`imam.py`), otros exports ni actualizaciones. Para cualquier uso mas alla de ese fichero debe acudirse al repositorio upstream.
- Solo soporta arabe; no es util para otros idiomas.
- No se documentan sesgos especificos, pero al ser un modelo ASR entrenado sobre recitacion coranica su dominio es muy estrecho y su comportamiento fuera de el es desconocido.
- Riesgo de alucinacion o de falsos positivos/negativos en la evaluacion de tajwid no cuantificado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion del aviso de licencia, pero conviene revisar las condiciones del modelo upstream y de sus dependencias (Whisper base de Tarteel AI y `muaalem-model-v3_2` de obadx).
- El repositorio muestra 0 descargas y 0 likes; es un artefacto de distribucion interna, no un modelo validado por la comunidad.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/tryzahid/rawaan-tajweed-v2
- Modelo upstream: https://huggingface.co/HisnLabs/tajweed-v2
- Revision upstream fijada: https://huggingface.co/HisnLabs/tajweed-v2/tree/b3b0503d32b4d9a8a0447880b4564fd3e9d69c15
- Encoder base (Tarteel AI): https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Fuente de destilacion (obadx): https://huggingface.co/obadx/muaalem-model-v3_2
