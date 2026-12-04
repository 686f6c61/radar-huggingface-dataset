# yamada2wasabi/brain-ai-multimodal-preview

## Resumen

brain-ai-multimodal-preview es un conjunto de modelos multimodales de muy pequeno tamano publicado por el desarrollador independiente love-linux (usuario de Hugging Face yamada2wasabi). No se trata de un modelo de lenguaje al uso, sino de un paquete de modulos especializados de audio, imagen y video pensados para ejecutarse en hardware empotrado de gama muy baja, concretamente en la Sharp Brain, una agenda electronica japonesa. El modelo de texto asociado, brain-ai-v2-preview, se distribuye en un repositorio separado.

El repositorio contiene un reconocedor de voz de 284 KB, un sintetizador de voz de 560 KB con una unica voz masculina, un generador y clasificador de imagenes limitado a 64x64 pixeles y un generador de video en estado prototipo de 743 KB que produce clips de 32x32 pixeles y 16 fotogramas. Los pesos son binarios cuantizados a int8, no hay safetensors ni GGUF, y el repositorio ocupa 0.0 GB segun Hugging Face, lo que confirma que el objetivo es la huella minima, no el rendimiento bruto.

La relevancia de esta publicacion es acotada pero clara: demuestra que es posible empaquetar percepcion y generacion multimodal basica en dispositivos sin GPU y con memoria muy restringida. No obstante, el propio autor califica el resultado como "el peor multimodal" y advierte de limitaciones severas en diversidad de imagen y en el condicionamiento del video. Es material de experimentacion y de referencia para edge AI, no un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modulos separados de ASR, TTS, generacion y clasificacion de imagen, generacion de video; no se documenta la topologia interna) |
| Parametros totales | no disponible (los ficheros se miden en KB: ASR 284 KB, TTS 560 KB, video 743 KB, en formato int8) |
| Parametros activos | no aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ficheros `.bin` previamente cuantizados; no se ofrecen otras variantes) |
| Idiomas soportados | japones (la model card esta integramente en japones y el TTS usa un diccionario de lectura de kanji JMdict/KANJIDIC2) |
| Licencia | CC BY-SA 4.0 para los pesos; el diccionario `yomi.bin` se rige por `aud/YOMI_LICENSE.txt` (EDRDG); la aplicacion brain-ai es de codigo cerrado y solo se distribuye en binario |
| Formato de pesos | binarios propietarios (`.bin`, `.bxv`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de ningun modulo. Lo que si se documenta es la descomposicion funcional del paquete: un modulo de reconocimiento automatico del habla (`aud/asr_int8.bin`), un modulo de sintesis de voz (`aud/tts_int8.bin`) que depende de un diccionario de conversion de kanji a lectura (`yomi.bin`), un generador de imagenes con generador y decodificador separados bajo `img/`, un clasificador de imagenes (`img/cls.bin`) y un generador de video (`vid/vid.bxv`). Todos los artefactos estan cuantizados a int8 y empaquetados en formatos binarios propios, lo que sugiere un pipeline de entrenamiento y exportacion orientado a un runtime cerrado especifico del dispositivo.

No se publican datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico detalle de procedencia documentado es el diccionario de lectura, derivado de JMdict y KANJIDIC2 del proyecto EDRDG. El modelo de texto principal, brain-ai-v2-preview, vive en otro repositorio y no se describe aqui.

## Capacidades

- Reconocimiento de voz en japones mediante un modelo ASR int8 de 284 KB.
- Sintesis de voz en japones con una unica voz de narrador masculino, apoyada en conversion de kanji a lectura.
- Generacion de imagenes de 64x64 pixeles con generador y decodificador propios; el autor advierte baja diversidad: condiciones similares producen composiciones parecidas.
- Clasificacion de imagenes mediante `img/cls.bin`.
- Generacion de video en estado prototipo: 32x32 pixeles, 16 fotogramas; el condicionamiento por etiqueta de movimiento no funciona segun el autor.
- Capacidades de texto delegadas al modelo separado brain-ai-v2-preview.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni modo de pensamiento.
- Cobertura multilingue no disponible; toda la documentacion y los recursos linguisticos apuntan a japones exclusivamente.

## Casos de uso

- Pruebas de concepto de asistentes de voz en dispositivos empotrados: el par ASR + TTS en int8 permite construir un ciclo de escucha y respuesta hablada en japones dentro de las restricciones de memoria de una agenda electronica, sin depender de la nube.
- Investigacion en edge AI con presupuestos de memoria extremos: util como referencia para medir que calidad se obtiene con menos de 1 MB de pesos por modulo y para comparar tecnicas de cuantizacion agresiva.
- Prototipado de interfaces de accesibilidad en japones: lectura en voz alta de texto con conversion de kanji a lectura mediante `yomi.bin`, integrable en dispositivos de bajo coste para personas con discapacidad visual.
- Docencia sobre pipelines multimodales desacoplados: el repositorio separa claramente ASR, TTS, generacion, clasificacion y video, lo que facilita explicar cada etapa y sustituirla de forma aislada.
- Clasificacion de imagenes de baja resolucion en sensores empotrados: `img/cls.bin` puede emplearse para tareas de filtrado o disparo de eventos en camaras de vigilancia de bajo consumo, aceptando la perdida de precision que implica el modelo.
- Experimentacion con generacion de imagen y video a escala reducida: util para validar infraestructura de inferencia (formatos binarios, decodificadores) antes de escalar a modelos mayores, asumiendo las limitaciones de diversidad y de condicionamiento declaradas por el autor.
- Replicacion y auditoria de despliegues cerrados: al publicarse los pesos bajo CC BY-SA 4.0, un tercero puede verificar el comportamiento de los modulos aunque la aplicacion anfitriona sea de codigo cerrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula. Los pesos suman menos de 2 MB en int8 (284 KB + 560 KB + 743 KB mas los ficheros de `img/` y el diccionario `yomi.bin`), por lo que la inferencia puede residir en RAM de sistema o en memoria flash mapeada.
- GPU recomendadas: no se requiere GPU. El caso de uso declarado es la Sharp Brain, un dispositivo empotrado sin acelerador grafico dedicado.
- Compatibilidad con GPU de consumo: irrelevante para el diseno del modelo; cualquier GPU moderna puede ejecutarlo, pero no aprovecha sus capacidades.
- Opciones de despliegue: el runtime es la aplicacion brain-ai, de codigo cerrado y distribuida solo en binario; los pesos estan en formatos propietarios (`.bin`, `.bxv`), por lo que no son cargables directamente en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones en el dispositivo de referencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (multimodal empotrado en japones con pesos por debajo de 1 MB por modulo). Las alternativas habituales de ASR, TTS y generacion de imagen open source operan en ordenes de magnitud superiores de parametros y no son equiparables en restricciones de despliegue.

## Limitaciones y advertencias

- El propio autor describe el modelo como "el peor multimodal", lo que debe tomarse como una advertencia explicita sobre la calidad esperada.
- Diversidad de generacion de imagen insuficiente: condiciones de entrada similares producen composiciones parecidas.
- El generador de video es un prototipo y el condicionamiento por etiqueta de movimiento no funciona.
- La sintesis de voz ofrece una sola voz (narrador masculino); no hay control de hablante ni de estilo.
- Cobertura linguistica limitada al japones; no se documentan otros idiomas.
- Riesgo de alucinacion y de errores de transcripcion no cuantificado: no hay evaluaciones publicadas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir a love-linux con enlace al origen y a publicar las obras derivadas bajo la misma licencia. Esto puede ser incompatible con productos que requieran mantener los pesos en secreto.
- El diccionario `yomi.bin` tiene licencia propia (EDRDG) y debe revisarse antes de redistribuir.
- La aplicacion brain-ai es de codigo cerrado: los pesos son abiertos, pero el runtime necesario para ejecutarlos no lo es, lo que limita la reproducibilidad y la portabilidad.
- Formatos binarios propietarios sin documentacion de serializacion: la integracion en otros stacks exige ingenieria inversa o el uso del binario oficial.
- Sin datos de sesgo, robustez ni evaluacion de seguridad; no apto para produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yamada2wasabi/brain-ai-multimodal-preview
- Modelo de texto asociado: https://huggingface.co/yamada2wasabi/brain-ai-v2-preview
- Repositorio GitHub (incluye releases con el paquete para el dispositivo): https://github.com/love-linux/brain-ai-multimodal-preview
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ja
- Comunidad Discord (brainAI / Edge AI Lab): https://discord.gg/NRrf4Xuh
