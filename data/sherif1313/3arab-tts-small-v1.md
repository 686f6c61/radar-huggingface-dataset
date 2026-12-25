# sherif1313/3arab-TTS-Small-v1

## Resumen

3arab-TTS-Small-v1 es un modelo de texto a voz (TTS) en arabe desarrollado por el usuario sherif1313, construido como un ajuste fino de kyutai/pocket-tts. Su objetivo es la lectura de audiolibros en arabe con un consumo de recursos muy bajo: unos 107,5 millones de parametros y 0,5 GB de pesos en formato safetensors. Esta pensado para ejecutarse en CPU sin GPU, con generacion de audio en streaming y una latencia de aproximadamente 200 ms hasta el primer fragmento de audio.

El modelo se entrena sobre unas 400 horas de voz en arabe y sustituye los pesos, el tokenizador y la configuracion originales de Kyutai por unos especificos para arabe, con tratamiento de letras arabes, signos diacriticos (tashkeel), puntuacion y numerales. Incluye clonacion de voz a partir de grabaciones de referencia, con mas de 27 voces disponibles y posibilidad de anadir nuevas.

Su relevancia radica en cubrir un nicho poco atendido, TTS en arabe de bajo coste y ejecutable en local o incluso en el navegador, con una hoja de ruta orientada a un lector de audiolibros completo (TXT y EPUB, segmentacion inteligente, reanudacion de lectura). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publico el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de kyutai/pocket-tts (arquitectura de sintesis de voz para CPU; detalles internos no disponibles) |
| Parametros totales | 107.461.314 (~100M segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soporta textos arbitrariamente largos mediante segmentacion) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de software y el diseno de kyutai/pocket-tts, orientada a la generacion eficiente de voz en CPU. Sin embargo, no se limita a cambiar el idioma de entrada: emplea pesos independientes entrenados sobre aproximadamente 400 horas de audio en arabe, junto con un tokenizador y una configuracion especificos para arabe. La model card no detalla el tipo exacto de red (por ejemplo, si es un transformer autorregresivo, un modelo acustico con vocoder o una arquitectura hibrida), por lo que ese dato queda como no disponible.

El pipeline de streaming es un modulo independiente desarrollado por el propio proyecto, con flujo de control propio: emite fragmentos de audio de forma incremental, mantiene la identidad de la voz de referencia entre fragmentos y coopera con el troceador de textos largos. El procesamiento de texto en arabe cubre limpieza, manejo de puntuacion, numerales y signos diacriticos. No se informa de uso de RLHF, DPO ni tecnicas de alineacion por preferencias.

## Capacidades

- Sintesis de voz en arabe a partir de texto, orientada a la lectura de audiolibros y textos largos.
- Generacion de audio en streaming con latencia de aproximadamente 200 ms hasta el primer fragmento.
- Rendimiento de aproximadamente 6 veces tiempo real en un MacBook Air M4 usando solo 2 nucleos de CPU.
- Clonacion de voz mediante grabaciones de referencia: mas de 27 voces predefinidas y soporte para anadir voces nuevas.
- Continuidad de la identidad de voz entre fragmentos transmitidos en streaming.
- Manejo de entradas de texto arbitrariamente largas mediante segmentacion.
- Procesamiento de texto en arabe: letras y formas de letra, tashkeel, puntuacion, numerales y frases largas.
- Soporte de TXT y EPUB para el flujo de audiolibros.
- Interfaces: API de Python, CLI y servidor HTTP local con FastAPI.
- Ejecucion en el lado del cliente en el navegador.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de audiolibros en arabe: el modelo esta disenado especificamente para leer textos largos, con soporte de TXT y EPUB y un pipeline de streaming que mantiene la continuidad de la voz; resulta adecuado porque combina baja latencia y segmentacion automatica de textos extensos.
- Accesibilidad para personas con discapacidad visual: integrado en una aplicacion de escritorio o web con la API de Python o el servidor FastAPI en local, permite convertir articulos o documentos en audio sin GPU ni servicios en la nube.
- Aplicaciones web en el navegador: al poder ejecutarse en el lado del cliente, se puede integrar en una pagina para leer noticias o articulos en voz alta sin enviar el contenido a un servidor externo.
- Generacion de contenido educativo y narrativo: con clonacion de voz y mas de 27 voces de referencia, se pueden producir audios de cursos, cuentos o guias con una voz consistente a lo largo de varios capitulos.
- Prototipado de asistentes de voz en arabe: con un servidor HTTP local (FastAPI) se puede conectar el TTS a un sistema de reconocimiento de voz o a un chatbot para pruebas de extremo a extremo en CPU.
- Produccion de audios en entornos con recursos limitados: con 2 nucleos de CPU y 0,5 GB de pesos, es viable generar audios en portatiles, contenedores pequenos o dispositivos edge sin acelerador grafico.
- Automatizacion de lectura de noticias o boletines: el procesamiento previo de texto (limpieza, puntuacion) y la segmentacion permiten generar audios por lotes de articulos en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por la model card son operativos: aproximadamente 200 ms hasta el primer fragmento de audio, unas 6 veces tiempo real en un MacBook Air M4, 2 nucleos de CPU utilizados y entrenamiento sobre 400 horas de voz en arabe.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; ejecucion en CPU.
- Memoria y almacenamiento: pesos de aproximadamente 0,5 GB (107,5 millones de parametros en safetensors).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. No se documentan pruebas en GPU.
- Compatibilidad con GPU de consumo: no es un requisito; puede ejecutarse en cualquier equipo con Python 3.10-3.14 (Linux, macOS o Windows), incluido un MacBook Air M4 con 2 nucleos.
- Opciones de despliegue: API de Python, CLI, servidor HTTP local con FastAPI, ejecucion en el navegador (del lado del cliente) y entorno gestionado con `uv` (`uv sync --frozen --no-dev --extra audio` para inferencia).
- Latencia y throughput estimados: ~200 ms hasta el primer fragmento de audio; ~6 veces tiempo real en un MacBook Air M4 con 2 nucleos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idioma | Licencia | Ejecucion en CPU | Disponibilidad |
|---|---|---|---|---|---|---|
| 3arab-TTS-Small-v1 | ~107,5M | Texto de longitud arbitraria (segmentado) | Arabe | Apache-2.0 | Si, disenado para CPU (~6x tiempo real) | Hugging Face y GitHub del autor |
| kyutai/pocket-tts | No disponible en la informacion proporcionada | No disponible | No disponible (modelo base) | No disponible | Si (arquitectura orientada a CPU) | Hugging Face (modelo base) |
| Otros modelos TTS en arabe | No disponible | No disponible | Arabe | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar con el modelo base kyutai/pocket-tts, del que se conocen la arquitectura reutilizada y el hecho de que 3arab-TTS-Small-v1 emplea pesos, tokenizador y configuracion propios para arabe entrenados con ~400 horas de voz. No se dispone de datos de benchmarks ni de otros modelos TTS en arabe en la informacion proporcionada.

## Limitaciones y advertencias

- Manejo de numeros: los numerales dentro de texto en arabe son un punto debil conocido; el modelo no lee de forma fiable formas cardinales, ordinales, moneda, decimales o fechas. La model card recomienda preprocesar los numeros a palabras en arabe antes de la generacion.
- Puntuacion y signos: la model card advierte de que los signos de puntuacion (comas, puntos, dos puntos, comillas y otros) pueden afectar al resultado; el detalle completo del aviso aparece truncado en el README.
- Idioma: solo arabe; no se documenta soporte multilingue.
- Riesgo de alucinacion y errores de pronunciacion: no se documenta una evaluacion formal de calidad (MOS, WER u otras metricas), por lo que la fidelidad de la prosodia y la pronunciacion no esta verificada en modelos de referencia.
- Sesgos: no se documenta analisis de sesgos de voz, dialectos o genero.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base kyutai/pocket-tts y las condiciones de las grabaciones de referencia usadas para la clonacion de voz.
- Estado del proyecto: componentes de la hoja de ruta aun no implementados (guardado y fusion de audio troceado, segmentacion inteligente, reproductor de audiolibros con reanudacion y exportacion).
- Madurez: el modelo tiene fecha de creacion del 24 de diciembre de 2026 y 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Requisitos de entorno: Python 3.10-3.14 y dependencias gestionadas con `uv`; el entorno de desarrollo es distinto del de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sherif1313/3arab-TTS-Small-v1
- Repositorio GitHub: https://github.com/sherif1313/3arab-TTS-Small/
- Perfil de Hugging Face del autor: https://huggingface.co/sherif1313/
- Demo en Spaces: https://huggingface.co/spaces/sherif1313/3arab-TTS-Small
- Cookbooks (enlace de la model card): https://github.com/sherif1313/Arabic-English-handwritten-OCR-v3/tree/main
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Documentacion de uv: https://docs.astral.sh/uv/
