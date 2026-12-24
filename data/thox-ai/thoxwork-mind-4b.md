# Thox-ai/ThoxWork-Mind-4B

## Resumen

ThoxWork-Mind-4B es un modelo de 4B parametros publicado por Thox-ai (THOX.ai) sobre los pesos de Qwen/Qwen3-4B, empaquetado como perfil de decision para entornos empresariales MeshGroup y distribuido principalmente vía Ollama y llama.cpp. Es importante entender que se trata de una configuracion, no de un entrenamiento: los pesos son los del modelo base Qwen3-4B y THOX añade sistema de prompts, un Knowledge Pack versionado y el empaquetado (Modelfile, manifiesto y documentacion).

El modelo se posiciona para despliegue local-first en dispositivos de borde de la gama THOX (ThoxMini y ThoxClip, con placa Allwinner A733 y 12 GB de RAM) y para casos de uso de trabajo empresarial donde la privacidad de los datos es un requisito estricto. Comparte exactamente los mismos pesos que Thox-ai/thoxagent-core-4b (mismo SHA256), diferenciandose solo en el nombre, el prompt de sistema y la configuracion expuesta.

Su relevancia actual radica en la combinacion de un tamaño contenido (cuantizacion Q4_K_M de 2,50 GB) con una ventana de contexto de 32.768 tokens y resultados medidos sobre evaluaciones estandarizadas (GSM8K 88,0%, ARC-Challenge 88,7%), lo que lo hace viable en hardware de consumo y en dispositivos de borde con RAM limitada, aunque su desempeño en function calling es notablemente bajo (29,5% de coincidencia exacta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B); no disponible el detalle interno de la configuracion |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (2,50 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, heredada del modelo base; los elementos propios de THOX (perfil de sistema, knowledge pack y empaquetado) tambien se publican bajo esa licencia con aviso de atribucion |
| Formato de pesos | Ollama Modelfile y GGUF; repositorio de empaquetado y documentacion, los pesos se descargan del modelo base fijado |

## Arquitectura y entrenamiento

ThoxWork-Mind-4B no fue entrenado por THOX: los pesos son los de Qwen3-4B, un transformer de 4.000 millones de parametros desarrollado por Qwen y liberado bajo Apache-2.0. THOX no modifico los pesos, sino que construyo un perfil de decision empresarial (system prompt, configuracion de contexto y un Knowledge Pack versionado) y lo publico como Modelfile para Ollama y como artefacto GGUF.

No se ha publicado informacion sobre el proceso de entrenamiento especifico del modelo base mas alla de su identificacion (Qwen3-4B). La innovacion de este lanzamiento es de empaquetado: una cartulina de configuracion reproducible con SHA256 fijado y una evaluacion estandarizada propia (THOX standard evaluation, ejecutada el 2026-12-03 con 150 elementos por conjunto, Ollama 0.40.17, modo pensamiento activado y semilla por elemento). La evaluacion mide tanto exactitud en tareas de razonamiento como comportamiento de function calling, incluyendo una prueba de "no invocar herramienta cuando ninguna aplica" (100,0% de acierto).

## Capacidades

- Generacion de texto en ingles y razonamiento de varios pasos con un modo de pensamiento activable (etiquetas think) heredado de Qwen3.
- Matematicas: resolucion de problemas GSM8K y MATH niveles 1-4 con cadenas de razonamiento largas (mediana de 1.045 y 1.438 tokens respectivamente).
- Razonamiento cientifico: evaluado en ARC-Challenge con 88,7% de acierto.
- Function calling / tool calling nativo: 41,8% de invocaciones nativas en 146 prompts reservados; 29,5% de coincidencia exacta; 100% de abstenccion correcta cuando no aplica ninguna herramienta.
- Capacidades multilingues limitadas al ingles segun la model card (aunque Qwen3-4B base soporta mas idiomas).
- Despliegue local-first en dispositivos de borde (ThoxMini con placa Allwinner A733, ThoxClip con Allwinner A733 + XIAO ESP32-S3 Sense) y en Ollama/llama.cpp.
- Knowledge Pack: base de conocimiento versionada que permite "grounding" sobre el dominio empresarial, con 8/8 en la prueba de anclaje medida el 2026-11-01.
- Uso como perfil de decision para sitios MeshGroup: el modelo emite recomendaciones, no ejecuta acciones ("a model recommendation is not permission to execute").

## Casos de uso

- Atencion al cliente empresarial con privacidad on-premise: el modelo cabe en 2,50 GB en formato Q4_K_M y se ejecuta en dispositivos con 7,4 GB de pico de RAM, permitiendo gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto sin enviar datos a terceros.
- Asistente de decision para sitios MeshGroup: el perfil de decision y el Knowledge Pack permiten consultar politicas y procedimientos internos y devolver recomendaciones documentadas; el alto indice de abstenccion correcta (100% sin herramienta aplicable) reduce falsos positivos en entornos sensibles.
- Automatizacion con function calling moderada: admite tool calls nativos (41,8%) para integraciones sencillas (consultas de estado, recuperacion de datos) en pipelines ligeros donde el 29,5% de coincidencia exacta es suficiente, o combinado con validacion posterior.
- Edge computing en dispositivos THOX (ThoxMini, ThoxClip): el modelo es el runtime de referencia para la placa Allwinner A733 con 12 GB de RAM, con 7,4 GB de pico medido en contexto completo de 32.768 tokens.
- Procesamiento de documentos internos con anclaje: el Knowledge Pack permite anclar respuestas a una base versionada de conocimiento empresarial, util para resumen y Q&A sobre politicas internas.
- Educación y asistencia matemática en local: con 88,0% en GSM8K y 75,3% en MATH niveles 1-4 y modo pensamiento activado, el modelo cubre tareas de refuerzo escolar en entornos sin conexion.
- Evaluacion y prototipado rapido: es una alternativa reproductible (SHA256 fijado, evaluacion estandarizada publicada) para comparar configuraciones de Qwen3-4B sin reentrenar pesos.

## Benchmarks y rendimiento

| Test | Base Qwen3-4B | ThoxWork-Mind-4B |
|---|---|---|
| GSM8K accuracy | no medido | 88,0% |
| MATH L1-4 accuracy | no medido | 75,3% |
| ARC-Challenge accuracy | no medido | 88,7% |
| Tool calls: invocacion nativa | no medido | 41,8% |
| Tool calls: coincidencia exacta | no medido | 29,5% |
| Sin llamada cuando no aplica herramienta | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 1.045 |
| MATH tokens medianos de respuesta | no medido | 1.438 |
| ARC tokens medianos de respuesta | no medido | 970 |

Todas las metricas anteriores provienen de una unica ejecucion (2026-12-03) con 150 elementos por conjunto, Ollama 0.40.17, modo pensamiento activado, semilla por elemento y prompt de sistema plano. La model card advierte que con 150 elementos el margen es de ±4 puntos y con 50 elementos de ±7, por lo que numeros proximos deben considerarse empate. Los datos de 2026-11-01 en CPU (15,32 tok/s en textos largos, huella de 3,89 GB, grounding 8/8) no se volvieron a medir para esta tarjeta.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M = 2,50 GB de fichero; pico de RAM medido en Ollama = 7.427 MB con contexto de 32.768 tokens.
- Dispositivos objetivo: ThoxMini (Allwinner A733, 12 GB) y ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB).
- GPU de consumo: cabe en tarjetas con 8 GB o mas de VRAM (GTX 1070 Ti, RTX 2060 8 GB, RTX 3060 Ti 8 GB, RTX 4060 8 GB, RTX 4070 12 GB, RTX 4090 24 GB) en cuantizacion Q4_K_M; para 32.768 tokens completos se recomienda 8-10 GB.
- GPU de servidor: A100, H100, L40S, H200; tread con holgura pero el modelo es lo bastante pequeño como para que el cuello de botella sea el contexto y no la VRAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxwork-mind-4b`), llama.cpp, y cualquier runtime compatible con GGUF y Modelfile; vLLM y TGI no estan mencionados en la documentacion del autor, aunque serian tecnicamente compatibles con el base Qwen3-4B.
- Latencia y throughput: 15,32 tok/s en textos largos medido en CPU (2026-11-01); no se han publicado medidas de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rol |
|---|---|---|---|---|---|
| ThoxWork-Mind-4B | 4B | 32.768 | Ingles | Apache-2.0 | Perfil de decision empaquetado sobre Qwen3-4B |
| Qwen/Qwen3-4B | 4B | No disponible en la informacion | Multilingue | Apache-2.0 | Modelo base |
| Thox-ai/thoxagent-core-4b | 4B | 32.768 | Ingles | Apache-2.0 | Mismos pesos con distinto nombre y prompt |

ThoxWork-Mind-4B, Qwen3-4B y thoxagent-core-4b comparten pesos (mismo SHA256). La diferencia esta en la configuracion y el Knowledge Pack, no en el modelo. No se dispone de datos de rendimiento comparativo frente a otros modelos comparables de 4B (Llama-3.2-3B, Gemma-2-2B, Phi-3.5-mini) en la informacion proporcionada; los unicos benchmarks publicados son los del propio ThoxWork-Mind-4B.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 4B con razonamiento en cadena; la model card recalca que "una recomendacion del modelo no es permiso para ejecutar", por lo que no debe usarse como autoridad final en decisiones empresariales sin validacion.
- Function calling debil: 29,5% de coincidencia exacta en 146 prompts reservados. No es adecuado para agentes autonomos en produccion sin capa de validacion.
- Idiomas: la tarjeta declara exclusivamente ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Sesgos: no se han publicado analisis de sesgos; dado que es un fine-tune de configuracion sobre Qwen3-4B, hereda los sesgos del base.
- Licencia: Apache-2.0, uso comercial permitido; se debe conservar el aviso de atribucion de Apache y respetar las condiciones del repuesto de Qwen3-4B. No hay restricciones adicionales declaradas para el uso comercial.
- Empaquetado vs. entrenamiento: no se debe asumir que THOX haya entrenado o afinado los pesos; el valor añadido esta en el prompt de sistema, el Knowledge Pack y la configuracion reproducible.
- Reproducibilidad numerica: los benchmarks provienen de una unica ejecucion con 150 elementos (±4 puntos); no hay comparacion contra el base (no evaluado) y la infraestructura de evaluacion es un PC individual.
- Conjunto de tags que contiene "enterprise", "meshstack" y "local-first": son etiquetas de posicionamiento, no garantias tecnicas de cumplimiento o certificacion empresarial.
- El repositorio de Hugging Face contiene mayormente empaquetado y documentacion, no pesos; el peso real se descarga desde Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Mind-4B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxwork-mind-4b
- Modelo base (Qwen3-4B): https://huggingface.co/Qwen/Qwen3-4B
- Modelo con pesos compartidos: https://ollama.com/Thox-ai/thoxagent-core-4b
