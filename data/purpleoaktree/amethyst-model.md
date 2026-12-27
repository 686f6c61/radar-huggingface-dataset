# purpleoaktree/amethyst-model

## Resumen

Amethyst es un modelo de lenguaje conversacional y de generacion de codigo desarrollado por OakTree AI Studios (usuario de Hugging Face `purpleoaktree`). Se presenta como la version local y sin conexion de PURPLE, el asistente de IA de la compania, empaquetado en un unico fichero GGUF de 5,7 GB. Segun la model card, esta version, denominada "Amethyst Full Power I", esta pensada para equipos con 16 GB de memoria RAM.

El modelo es un ajuste fino (fine-tune) de un modelo abierto de otra compania, cuyo nombre no se especifica en la documentacion publicada. Los metadatos del Hub registran 8.953.803.264 parametros en los pesos completos. El prompt de sistema de PURPLE viene integrado en el propio fichero, y se puede cargar con llama.cpp o con la aplicacion propietaria de escritorio para Windows.

Su relevancia actual es limitada pero ilustrativa: muestra el patron emergente de distribuir asistentes conversacionales como artefactos GGUF autocontenidos para inferencia offline, con licencia Apache 2.0 y sin dependencia de APIs externas. La ausencia de benchmarks, de especificaciones de contexto y de detalle sobre el modelo base limita la evaluacion tecnica de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica que es un ajuste fino de un modelo abierto de terceros) |
| Parametros totales | 8.953.803.264 (8,95 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; la model card solo distribuye "Full Power I" (5,7 GB); otras variantes anunciadas sin publicar |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 5,7 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna: la model card declara explicitamente que Amethyst es una version ajustada de un modelo de IA abierto fabricado por otra empresa, sin nombrarlo ni describir su estructura (transformer denso, MoE o hibrida). Los metadatos del Hub confirman 8,95 mil millones de parametros en los pesos completos y un pipeline de `text-generation`.

Tampoco se publican datos sobre el volumen de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El repositorio incluye un fichero `NOTICE-I.txt` que, segun la model card, documenta los cambios realizados y los creditos de los datos de entrenamiento; no obstante, su contenido no esta disponible en la informacion proporcionada. El prompt de sistema de PURPLE esta incorporado en el propio GGUF, lo que sugiere un ajuste orientado a conversacion y codigo con un formato de chat predefinido.

## Capacidades

- Generacion de texto conversacional en ingles, en formato de chat.
- Generacion y asistencia de codigo, segun el tag `code` del repositorio y la descripcion del autor.
- Inferencia completamente local y offline una vez descargado el fichero.
- Prompt de sistema de PURPLE integrado, sin necesidad de configuracion adicional.
- Compatibilidad con la aplicacion de escritorio "Amethyst Model" (Windows) y con llama.cpp en versiones recientes.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistencia de programacion offline: un desarrollador puede cargar el GGUF en llama.cpp y pedir explicaciones, refactorizaciones o esqueletos de codigo sin enviar codigo propietario a una API externa.
- Entornos con restricciones de conectividad: equipos en redes aisladas o air-gapped donde no se permite salida a internet y se necesita un asistente conversacional local.
- Prototipado rapido de interfaces de chat: la aplicacion de Windows de OakTree permite descargar el modelo y abrir una ventana de conversacion sin escribir codigo de servidor.
- Evaluacion de asistentes empaquetados como GGUF: util para investigadores que quieran estudiar como se comporta un asistente con prompt de sistema embebido en el fichero de pesos.
- Integracion en pipelines de texto con llama.cpp: al ser un unico fichero GGUF, se puede invocar desde scripts de linea de comandos para tareas de generacion de texto en lote.
- Educacion y demostraciones: al ejecutarse en un PC con 16 GB de RAM y sin conexion, sirve para mostrar conceptos de inferencia local en talleres o aulas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento aparece en la model card: en una prueba en un pequeno ordenador en la nube, el modelo genero aproximadamente 2 tokens por segundo sin tarjeta grafica.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que "Amethyst Full Power I" esta pensado para PCs con 16 GB de memoria. Con un fichero GGUF de 5,7 GB, la inferencia cabe con holgura en 8 GB de RAM en teoria, aunque la model card reserva esa franja para una variante "Amethyst on Lap II" aun no publicada.
- GPU recomendadas: no se especifican. No disponible.
- Cabe en GPU de consumo: tecnicamente un modelo de 8,95 mil millones de parametros en GGUF de 5,7 GB puede cargarse en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 o RTX 4090), aunque el autor no lo confirma ni publica pruebas al respecto.
- Opciones de despliegue: llama.cpp (version reciente), la aplicacion propietaria "Amethyst Model" para Windows y, segun los tags del Hub, endpoints compatibles. No se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: en CPU, alrededor de 2 tokens por segundo segun la prueba del autor en un pequeno equipo en la nube. Sin datos para GPU.

## Comparativa con modelos similares

No disponibles modelos comparables en la informacion proporcionada: la model card no identifica el modelo base ni se publican benchmarks que permitan situar a Amethyst frente a otros modelos de ~9 mil millones de parametros.

## Limitaciones y advertencias

- El autor reconoce que el modelo puede cometer errores y recomienda verificar respuestas importantes y probar el codigo antes de usarlo.
- No tiene acceso a internet, por lo que sus respuestas pueden estar desactualizadas en temas recientes.
- Sin tarjeta grafica, la generacion puede ser lenta (unas 2 palabras por segundo en la prueba publicada).
- Solo soporta ingles; no se han documentado capacidades multilingues.
- No se detalla la longitud de contexto ni el modelo base, lo que impide evaluar sesgos heredados o restricciones de ventana.
- Licencia Apache 2.0: permite uso comercial, pero el fichero `NOTICE-I.txt` documenta cambios y creditos de datos que deben conservarse al redistribuir.
- La mayoria de variantes anunciadas (Lap II, Pocket III, Low IV) no estan publicadas, lo que limita las opciones de despliegue segun hardware.
- El prompt de sistema esta integrado en el GGUF, lo que puede dificultar su personalizacion en segun que entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purpleoaktree/amethyst-model
- Descarga directa del GGUF: https://huggingface.co/purpleoaktree/amethyst-model/resolve/main/Amethyst-Full-Power-I.gguf?download=true
- Aplicacion de escritorio Amethyst Model: https://purple.oaktreeaistudios.com/download/amethyst
- Licencia: LICENSE.txt (en el repositorio de Hugging Face)
- Creditos y cambios: NOTICE-I.txt (en el repositorio de Hugging Face)
