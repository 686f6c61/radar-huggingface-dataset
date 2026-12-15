# thread13/Ternary-Bonsai-2-4B-llamafile

## Resumen

Ternary-Bonsai-2-4B-llamafile es un ejecutable universal en formato llamafile (APE, *Actually Portable Executable*) que empaqueta el modelo prism-ml/Ternary-Bonsai-2-4B en cuantizacion ternaria de 2 bits (Q2_0) sobre un runtime derivado de llama.cpp. Lo publica el usuario thread13 en Hugging Face, partiendo del GGUF oficial de prism-ml, y su proposito es ofrecer una distribucion de un solo archivo que incluye el modelo y el servidor de inferencia, de modo que el usuario pueda lanzar un chat de consola o una interfaz web sin instalar dependencias.

El modelo subyacente pertenece a la familia Ternary-Bonsai, etiquetada en la model card con la arquitectura Qwen3.5 (tag `qwen35`) y con pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y texto. El repo pesa 1,6 GB, coherente con un modelo de aproximadamente 4.000 millones de parametros almacenado en cuantizacion ternaria de 2 bits, y se distribuye tambien como `.exe` para Windows. La relevancia actual reside en la combinacion de tres factores: cuantizacion extrema de 2 bits, empaquetado ejecutable portable y soporte de modo de razonamiento (*thinking mode*) configurable mediante argumentos de plantilla de chat.

La informacion disponible procede unicamente de la model card y de los metadatos de Hugging Face; no se han publicado datos de entrenamiento, licencia ni benchmarks en las fuentes consultadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3.5 (segun tag `qwen35`); multimodal image-text-to-text |
| Parametros totales | Aproximadamente 4.000 millones (deducido del nombre `2-4B`; no confirmado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion recomiendan `--ctx-size 16384` |
| Tipos de cuantizacion | Ternaria de 2 bits, etiqueta `Q2_0` (`ternary-bonsai-2-4b-q2_0`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Llamafile (APE con GGUF embebido); el modelo base se distribuye como GGUF |
| Tamano del repositorio | 1,6 GB |
| Runtime | llamafile 0.10, basado en llama.cpp |
| Modelo base | prism-ml/Ternary-Bonsai-2-4B-gguf |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Los metadatos indican que se trata de un transformer de la familia Qwen3.5 con capacidad de entrada de imagen y texto (`image-text-to-text`), y que el modelo se ha cuantizado a precision ternaria de 2 bits mediante el esquema Q2_0. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

La innovacion tecnica destacable de esta publicacion no esta en el modelo sino en el empaquetado: un llamafile es un ejecutable APE que embebe el GGUF y un binario de llama.cpp compilado, de modo que un unico fichero funciona en Linux, macOS y Windows (con matices, como la interferencia de Wine en sistemas Unix, documentada en los enlaces de la model card). El runtime expone tres interfaces: chat de consola (`--chat`), servidor web (`--server`) y completado por CLI (`--cli`). La model card documenta tambien la activacion del modo de razonamiento mediante `--chat-template-kwargs '{"enable_thinking":true}'`, con recomendaciones de muestreo de Unsloth para Qwen3.5 (temperatura 0,6 y top_p 0,95 para codigo en modo thinking; temperatura 1,0 para tareas de razonamiento).

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline `conversational`.
- Entrada multimodal de imagen y texto (`image-text-to-text`), segun los tags del repositorio.
- Modo de razonamiento (*thinking mode*) activable mediante argumentos de plantilla de chat; la model card lo describe como mas lento pero con mejores resultados.
- Generacion de codigo y tareas de razonamiento, con parametros de muestreo recomendados por Unsloth para Qwen3.5.
- Interfaz de chat de consola, servidor web y completado CLI integrados en el propio ejecutable.
- Soporte de cuantizacion ternaria de 2 bits para reducir el peso en disco y el consumo de memoria.
- No se documentan en las fuentes consultadas capacidades de tool calling, function calling, agentes, audio ni idiomas concretos.

## Casos de uso

- Prototipado local sin instalacion: un desarrollador descarga el `.llamafile`, lo ejecuta y obtiene un chat web o de consola con el modelo embebido, sin necesidad de instalar Python, CUDA ni llama.cpp. Es adecuado porque el ejecutable APE incluye runtime y pesos en un unico fichero de 1,6 GB.
- Evaluacion de cuantizacion ternaria: investigadores que quieran medir la perdida de calidad de un modelo de 4B al pasar a 2 bits ternarios pueden ejecutar este llamafile y comparar respuestas con el GGUF base de prism-ml.
- Despliegue en entornos con recursos limitados: al ocupar 1,6 GB en disco y requerir poca memoria en inferencia, el modelo cabe en portatiles y equipos sin GPU dedicada, lo que permite probar asistentes conversacionales en maquinas de gama baja.
- Razonamiento con modo thinking en tareas de codigo: activando `enable_thinking` y los parametros de muestreo recomendados (temperatura 0,6, top_p 0,95, top_k 20), el modelo puede usarse como asistente de programacion en local con una ventana de 16.384 tokens.
- Analisis de imagenes en local: el pipeline `image-text-to-text` permite describir o interrogar imagenes desde la interfaz web del llamafile, sin enviar datos a servicios externos.
- Integracion en scripts y pipelines: la interfaz `--cli` y el servidor web permiten invocar el modelo desde shell o desde un cliente HTTP en flujos automatizados de generacion de texto.
- Formacion y demos: al ser un ejecutable portable, resulta practico para talleres, aulas o demostraciones en las que no se puede garantizar acceso a internet ni instalar dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con un fichero de 1,6 GB en cuantizacion ternaria de 2 bits, la inferencia deberia caber holgadamente en GPUs de 4 GB o incluso en CPU, aunque no hay mediciones publicadas.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, y tambien para ejecucion en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, dado el tamano del fichero; no confirmado con datos de la model card.
- Opciones de despliegue: llamafile 0.10 (runtime incluido, basado en llama.cpp), con modos `--chat`, `--server` y `--cli`. El GGUF base puede desplegarse tambien con llama.cpp u otras herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles. La model card advierte de que el modo thinking es mas lento y sugiere `presence_penalty` entre 0,0 y 1,5 si la generacion entra en bucle.
- Notas de ejecucion: en Windows se distribuye como `.exe`; en Unix puede lanzarse como script de shell (`sh /ruta/al/llamafile -h`) para evitar problemas con Wine. VirusTotal marca los llamafiles como sospechosos, segun la propia model card, un comportamiento que tambien afecta a los llamafiles de Mozilla AI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2-4B-llamafile (thread13) | ~4B | No disponible (ejemplos con 16.384) | Ternaria 2 bits (Q2_0) | No disponible | Llamafile (APE + GGUF) | Ejecutable unico con runtime incluido |
| prism-ml/Ternary-Bonsai-2-4B-gguf | ~4B | No disponible | Ternaria 2 bits | No disponible | GGUF | Modelo base del llamafile; requiere runtime externo |
| Llamafiles de Mozilla AI (llamafile 0.10) | Variable | Variable | Variable | Variable | Llamafile | Mismo formato de empaquetado, distintos modelos embebidos |

No se dispone de datos de benchmarks ni de licencias que permitan una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el modelo permite uso comercial; debe verificarse en el repositorio del modelo base prism-ml/Ternary-Bonsai-2-4B-gguf antes de usarlo en produccion.
- Idiomas no disponibles: no se documenta que idiomas soporta el modelo.
- Riesgo de alucinacion: no hay evaluaciones publicadas; la cuantizacion ternaria de 2 bits puede degradar la calidad respecto al modelo original en precision completa.
- Bucles de generacion: la model card advierte de que el modelo puede entrar en bucles infinitos y recomienda ajustar `presence_penalty` entre 0,0 y 1,5.
- Seguridad del ejecutable: la model card reconoce que VirusTotal marca los llamafiles como sospechosos (un motor de 75, SecureAge, lo senala como malicioso por el LLM embebido) y recomienda escanear con ClamAV o ejecutar en una VM. El autor declina cualquier responsabilidad por los efectos de ejecutar el binario.
- Compatibilidad: en sistemas Unix con Wine instalado puede fallar con el error "File does not contain a valid CIL image"; existe un workaround documentado (ejecutar como script de shell).
- Comportamiento de red: versiones anteriores del runtime escuchaban en todas las interfaces por defecto; la model card indica que esto ya no parece ser el caso, pero conviene verificar el bind del servidor web antes de exponerlo.
- Contexto: no se documenta la longitud maxima de contexto del modelo; los 16.384 tokens son solo un valor de ejemplo en los comandos recomendados.
- Datos de entrenamiento y sesgos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thread13/Ternary-Bonsai-2-4B-llamafile
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Llamafile, guia de inicio rapido: https://github.com/mozilla-ai/llamafile/blob/main/docs/quickstart.md
- Llamafile, ejecucion: https://github.com/mozilla-ai/llamafile/blob/main/docs/running_llamafile.md
- Llamafile, creacion: https://github.com/mozilla-ai/llamafile/blob/main/docs/creating_llamafiles.md
- Documentacion de llamafile: https://mozilla-ai.github.io/llamafile/
- Issue de llamafile mencionado en la model card: https://github.com/mozilla-ai/llamafile/issues/373
- Llamafile 0.9.0, gotchas y troubleshooting: https://github.com/mozilla-ai/llamafile/tree/0.9.0?tab=readme-ov-file#gotchas-and-troubleshooting
- Especificacion APE: https://github.com/jart/cosmopolitan/blob/master/ape/specification.md#3-ape-debug-magic
- Llamafiles de Mozilla AI 0.10: https://huggingface.co/mozilla-ai/llamafile_0.10/tree/main
- Documentacion de Unsloth para Qwen3.5: https://unsloth.ai/docs/models/qwen3.5
- Unsloth, activar o desactivar razonamiento y thinking: https://unsloth.ai/docs/models/qwen3.5#how-to-enable-or-disable-reasoning-and-thinking
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
