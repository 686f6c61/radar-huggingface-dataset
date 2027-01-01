# VoDa-Techno/VoDa-AI4.1-Lite-4b

## Resumen

VoDa-AI4.1-Lite-4b es un modelo de lenguaje conversacional de 4,2 mil millones de parametros publicado por VoDa-Techno en Hugging Face el 1 de enero de 2027. Se distribuye unicamente en formato GGUF y esta pensado para su ejecucion local mediante Ollama, con una variante afinada para programacion comercializada bajo el tag `Coder-4b`. La model card esta redactada integramente en ruso y declara el ruso como unico idioma soportado.

El modelo se presenta como parte de la linea "VoDa AI 4.1" y emplea una plantilla de chat basada en el renderer y parser `qwen3.5`, con una ventana de contexto configurada de 32.768 tokens. El prompt de sistema de la variante Coder lo describe como un agente programador que trabaja dentro de un entorno denominado "DeepSeek Harness", con acceso a busqueda web, lectura y creacion de ficheros y ejecucion de comandos.

Su relevancia practica es limitada pero concreta: es un modelo pequeno, con licencia Apache 2.0, empaquetado para inferencia en CPU o GPU de consumo, y con instrucciones de despliegue listas para usar en Ollama. La ausencia de documentacion tecnica sobre entrenamiento, datos o evaluaciones hace que deba tratarse como un modelo experimental de terceros sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card solo indica compatibilidad con renderer y parser `qwen3.5`) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun `num_ctx` del Modelfile) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: `VoDa-AI4.1-Lite-4b-Q4_K_M.gguf`) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas un fichero `mmproj` multimodal opcional) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La model card no describe el tipo de transformer, el numero de capas, las dimensiones de atencion ni si emplea mecanismos como atencion lineal o decodificacion especulativa. El unico indicio tecnico es la declaracion `RENDERER qwen3.5` y `PARSER qwen3.5` en el Modelfile, que sugiere que el formato de plantilla de chat y el parseo de tool calling siguen las convenciones de la familia Qwen 3.5, sin que ello permita confirmar que la arquitectura subyacente sea la misma.

Tampoco hay datos sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Existe un fichero `VoDa-AI4.1-Lite-4b-mmproj.gguf` citado en las instrucciones de importacion manual, lo que apunta a un posible componente de proyeccion multimodal (vision), aunque la model card no documenta ninguna capacidad de imagen.

## Capacidades

- Generacion de texto conversacional en ruso, con un prompt de sistema orientado a respuestas extensas y detalladas.
- Generacion de codigo en Python, JavaScript/TypeScript, HTML/CSS, C++, SQL y Bash, segun se especifica en el prompt de sistema de la variante Coder.
- Uso de herramientas (tool calling) mediante el parser `qwen3.5`, orientado a busqueda web, lectura y escritura de ficheros y ejecucion de comandos.
- Comportamiento de agente multi-paso dentro del entorno "DeepSeek Harness", con planificacion explicita (analisis, plan, codigo, verificacion).
- Razonamiento previo a la respuesta: la plantilla instruye a elaborar primero un breve razonamiento y despues emitir el codigo.
- Posible capacidad multimodal por la presencia del fichero `mmproj`, no documentada.
- No se documentan capacidades de matematicas avanzadas, audio ni modos de pensamiento con etiquetas think.

## Casos de uso

- Asistente de programacion local: el modelo puede generar funciones y scripts completos en varios lenguajes sin depender de la nube, ejecutandose en una GPU de consumo con la cuantizacion Q4_K_M y una ventana de 32.768 tokens que permite mantener el contexto de un fichero de codigo mediano.
- Agente de edicion de repositorios: gracias al soporte de tool calling declarado, se puede conectar a herramientas de lectura y escritura de ficheros y ejecucion de comandos para tareas de refactorizacion guiadas paso a paso.
- Generacion de scripts de administracion y automatizacion: su enfasis en Bash, SQL y C++ lo hace util para producir utilidades de linea de comandos y consultas, con la ventaja de que el codigo no sale de la maquina del desarrollador.
- Prototipado rapido de interfaces web: puede emitir bloques completos de HTML/CSS y JavaScript para maquetas o paginas estaticas, siempre que el usuario revise el resultado.
- Atencion al cliente en ruso: con 32.768 tokens de contexto puede sostener conversaciones multi-turno con historial largo, aunque la ausencia de evaluaciones impide garantizar la calidad de las respuestas.
- Documentacion tecnica en ruso: generacion de comentarios de codigo, guias de uso y explicaciones de dependencias directamente en ruso, aprovechando que es el idioma declarado del modelo.
- Entorno de pruebas para investigacion sobre agentes: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado como banco de pruebas de pipelines de tool calling sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 3,3 GB para el fichero Q4_K_M publicado (el repositorio completo ocupa 3,3 GB), mas la memoria del contexto KV para 32.768 tokens, que anade entre 1 y 2 GB segun la implementacion.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores manejan el modelo con holgura. En entornos de servidor, A100 o H100 no aportan ventaja significativa frente a soluciones de consumo dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6-8 GB de VRAM. Tambien es viable en CPU mediante llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: Ollama es la via documentada por el autor, con la etiqueta `beebosofficial/VoDa-AI4.1:Coder-4b` y un Modelfile de importacion manual. Al ser GGUF, tambien es compatible con llama.cpp y con el backend GGUF de vLLM; no se documenta soporte para TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VoDa-AI4.1-Lite-4b | 4,2 B | 32.768 | Apache 2.0 | GGUF | Solo ruso, sin benchmarks publicados |
| Qwen 3 4B | aproximadamente 4 B | no disponible | Apache 2.0 (segun familia) | safetensors, GGUF | Referencia de familia citada por el renderer; multilingue |
| Llama 3.2 3B | 3,2 B | 128.000 | Llama Community License | safetensors, GGUF | Multilingue con soporte de tool calling |
| Gemma 2 2B | 2,6 B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Multilingue, restricciones de uso comercial |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo VoDa que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No hay ningun benchmark ni evaluacion independiente publicada, por lo que el rendimiento real es desconocido.
- El modelo solo declara soporte de ruso; el comportamiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- La model card no documenta la arquitectura, los datos de entrenamiento ni el proceso de ajuste, lo que impide auditar sesgos o procedencia del contenido.
- Riesgo de alucinacion elevado en ausencia de evaluaciones y de documentacion sobre el corpus; el prompt de sistema pide al modelo admitir incertidumbre, pero no hay evidencia de que lo cumpla de forma fiable.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Las instrucciones de despliegue dependen de un tag de Ollama (`beebosofficial/VoDa-AI4.1:Coder-4b`) que no coincide con el ID del repositorio de Hugging Face, lo que genera ambiguedad sobre la procedencia real de los pesos.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia sobre el origen de los datos de entrenamiento ni sobre el cumplimiento de derechos de terceros.
- La presencia de un fichero `mmproj` sin documentacion asociada sugiere funcionalidad incompleta o no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4.1-Lite-4b
- Licencia Apache 2.0: http://www.apache.org/licenses/
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
