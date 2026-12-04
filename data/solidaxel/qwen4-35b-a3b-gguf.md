# Solidaxel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a la conversion a formato GGUF realizada por el usuario Solidaxel a partir de los pesos oficiales en BF16, pensada para su uso con llama.cpp en hardware de consumo. El modelo combina un tronco de lenguaje con un proyector de vision y una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa.

El nombre indica 35B de parametros totales, aunque el dato real reportado en safetensors es de 55.518.065.792 parametros. La activacion por token es de aproximadamente 3B (sufijo A3B), lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano total. Esta pensado para tareas conversacionales, razonamiento, generacion de codigo y comprension de imagenes, con licencia Apache 2.0 que permite uso comercial.

La relevancia de esta publicacion radica en que ofrece una conversion GGUF verificable a partir de los safetensors oficiales, con soporte para vision y decodificacion especulativa mediante MTP, algo poco habitual en conversiones comunitarias. La model card reporta una prueba inicial en una GPU de 16 GB con los expertos en RAM del sistema, alcanzando unos 24 tokens/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y cabeza de prediccion multi-token (MTP); proyector de vision separado |
| Parametros totales | 55.518.065.792 (dato real en safetensors); el nombre comercial indica 35B |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion de la model card (no se especifica el maximo arquitectural) |
| Tipos de cuantizacion | Q8_0 (modelo y cabeza MTP); BF16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros divididos en dos partes para el modelo de lenguaje |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos, donde solo una fraccion de los expertos se activa por token, lo que explica la diferencia entre los aproximadamente 55.500 millones de parametros totales y los aproximadamente 3.000 millones activos. El modelo incorpora ademas una cabeza de prediccion multi-token (MTP) que se distribuye como fichero GGUF independiente y se emplea para decodificacion especulativa con llama.cpp mediante el tipo de draft `draft-mtp`. El componente de vision se sirve como proyector multimodales en BF16, lo que permite entrada de imagen y texto.

La conversion se realizo directamente desde los safetensors BF16 oficiales con `convert_hf_to_gguf.py` de llama.cpp (commit `72a780e6a`, que incluye el soporte `model: qwen4`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card de esta conversion no los detalla. La innovacion tecnica destacable en esta publicacion es la separacion limpia de tres artefactos (modelo de lenguaje Q8_0, cabeza MTP Q8_0 y proyector de vision BF16) que permite cargar solo lo necesario y aprovechar la decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas.
- Generacion de codigo y matematicas (capacidad esperable por la familia Qwen, no detallada en la model card).
- Comprension de imagenes mediante el proyector de vision (pipeline image-text-to-text).
- Decodificacion especulativa con la cabeza MTP, con aceptacion de draft reportada de 0,69 y longitud media aceptada de 2,38.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multi-turno con una ventana de 32.768 tokens, adecuada para sesiones largas o documentos extensos, ejecutandose en una GPU de consumo con los expertos en RAM.
- Analisis de imagenes y documentos escaneados: gracias al proyector de vision, se pueden enviar capturas, diagramas o fotos junto a preguntas en texto para extraer informacion o describir contenido.
- Generacion de codigo en entornos con recursos limitados: al activar solo unos 3B de parametros por token, es viable en estaciones de trabajo modestas para autocompletado y explicacion de codigo.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en llama.cpp, util en bucles de agente donde la latencia importa.
- Despliegue en servidor llama.cpp: el binario `llama-server` expone una API compatible con endpoints, lo que facilita integrarlo en aplicaciones web o pipelines internos.
- Investigacion y evaluacion de modelos MoE multimodales: la separacion de ficheros (modelo, MTP, vision) permite experimentar con configuraciones de carga y cuantizacion sin reentrenar.
- Educacion y demostraciones offline: al ser GGUF y Apache 2.0, se puede distribuir y ejecutar en equipos sin conexion para talleres o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de rendimiento de inferencia: aproximadamente 24 tokens/s de generacion en una GPU de 16 GB con los expertos en RAM del sistema, con una tasa de aceptacion de draft MTP de 0,69 y longitud media aceptada de 2,38, usando unos 7 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: unos 7 GB de VRAM en la configuracion probada (Q8_0 con expertos en RAM del sistema, `--n-cpu-moe 40`, `-ngl 99`, `-fa on`).
- GPU recomendadas: cualquier GPU con al menos 16 GB para la configuracion reportada; para cargar mas capas en VRAM se necesitarian GPUs de mayor capacidad (A100, H100) o varias GPUs.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o superiores con los expertos descargados a RAM; el rendimiento dependera del ancho de banda de la RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte para `--spec-type draft-mtp`, `--mmproj` y `--n-cpu-moe`; requiere una compilacion posterior al 2026-12-03.
- Latencia y throughput: aproximadamente 24 tokens/s de generacion en la prueba inicial reportada; no se dispone de latencia de primer token ni de throughput en otras configuraciones.
- Espacio en disco: el repositorio ocupa 62,0 GB; el modelo de lenguaje Q8_0 dividido en dos ficheros suma 59,1 GB, la cabeza MTP 2,0 GB y el proyector de vision 0,9 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo, la familia Qwen4 incluye variantes densas y MoE de distinto tamano, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta conversion) | 55.518.065.792 | aproximadamente 3B | 32.768 (configuracion reportada) | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base; conviene evaluarlos antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan tasas de error ni evaluaciones de fidelidad.
- La longitud de contexto maxima arquitectural no se especifica; la configuracion probada usa 32.768 tokens y valores superiores pueden no estar soportados o degradar el rendimiento.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue mas alla de lo que indique el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen4-35B-A3B por si impone condiciones adicionales.
- La conversion GGUF es de un tercero (Solidaxel) y no oficial; puede haber diferencias de comportamiento respecto a los pesos originales en BF16.
- El rendimiento depende fuertemente de la RAM del sistema cuando los expertos se descargan a CPU; la cifra de 24 tokens/s corresponde a una configuracion concreta y no es extrapolable.
- Requiere una compilacion de llama.cpp posterior al 2026-12-03 con soporte `model: qwen4`; versiones anteriores no cargaran el modelo.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la validacion comunitaria de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Solidaxel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (repositorio upstream): https://github.com/ggml-org/llama.cpp
- Commit de referencia de llama.cpp: `72a780e6a` (soporte `model: qwen4`, PR #33626)
- Paper, blog o demo oficial: no disponible en la informacion proporcionada.
