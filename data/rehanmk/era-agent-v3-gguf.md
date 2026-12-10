# rehanmk/era-agent-v3-gguf

## Resumen

era-agent-v3-gguf es un modelo de lenguaje conversacional publicado por el usuario rehanmk en Hugging Face, distribuido exclusivamente en formato GGUF para su uso con llama.cpp y herramientas compatibles. A partir de los archivos disponibles en el repositorio y de los tags de la model card, el modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de aproximadamente 7.600 millones de parametros desarrollado originalmente por Alibaba Qwen. El autor ha aplicado un fine-tuning adicional (presumiblemente orientado a tareas de agente) y ha convertido los pesos a GGUF mediante Unsloth.

El repositorio contiene un unico archivo de pesos, `Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf`, lo que indica que solo se distribuye la cuantizacion Q4_K_M (aproximadamente 4 bits por peso con mezcla de precision). El tamano total del repositorio es de 16,1 GB, un dato llamativo para un modelo de 7B en Q4_K_M (que tipicamente ocupa en torno a 4,7 GB), lo que sugiere que el repositorio puede incluir archivos adicionales no detallados en la model card, como el modelo base sin cuantizar o artefactos de entrenamiento.

La relevancia de este modelo es limitada pero practica: ofrece un punto de partida listo para desplegar en local con llama.cpp u Ollama, orientado a flujos de agente y generacion de codigo, sobre una base ampliamente conocida (Qwen2.5-Coder-7B-Instruct). No obstante, la ausencia de informacion sobre el proceso de fine-tuning, la licencia y los idiomas limita seriamente su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), segun tags y nombre del archivo |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-Coder-7B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors reportados por el hub para el conteo de parametros) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2, un transformer decoder-only con atencion causal estandar, RoPE para codificacion posicional y normalizacion RMSNorm, tal como se deduce del nombre del archivo (`Qwen2.5-Coder-7B-Instruct`) y del tag `qwen2`. El modelo base Qwen2.5-Coder-7B-Instruct fue entrenado por Alibaba Qwen sobre un corpus masivo de codigo y texto, con fases de preentrenamiento, ajuste supervisado y preferencia (DPO/RLHF) documentadas por el autor original.

Sobre esa base, rehanmk ha realizado un fine-tuning adicional cuyo dataset, numero de tokens, metodologia (SFT, DPO, RL) y objetivo concreto no se detallan en la model card. La unica informacion tecnica aportada es que el entrenamiento y la conversion a GGUF se realizaron con Unsloth, una libreria de optimizacion de fine-tuning que reduce el uso de memoria y acelera el entrenamiento (el autor afirma "2x faster"). No hay informacion sobre innovaciones tecnicas adicionales, decodificacion especulativa ni tecnicas de atencion alternativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Generacion y asistencia de codigo en multiples lenguajes de programacion, dada la base Qwen2.5-Coder.
- Razonamiento orientado a tareas de agente (el nombre "era-agent" sugiere un ajuste para flujos agenticos, aunque no se documenta el alcance).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp, lo que habilita el formato de conversacion del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue en infraestructuras compatibles con la API de Hugging Face.
- Capacidades multilingues: no disponibles de forma explicita; el modelo base Qwen2.5-Coder soporta varios idiomas, pero no se confirma en esta ficha.
- Soporte de tool calling / function calling: no disponible de forma explicita (el modelo base lo soporta, pero no se verifica en este fine-tuning).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo puede desplegarse con llama.cpp u Ollama en una maquina de desarrollo y utilizarse para autocompletar, explicar y refactorizar codigo, aprovechando la base Qwen2.5-Coder y el formato GGUF listo para usar.
- Agente de automatizacion de tareas de desarrollo: integrado en un pipeline con `llama-cli` o mediante la API compatible de endpoints, puede encadenar pasos de razonamiento para tareas como generar tests, revisar diffs o proponer parches.
- Prototipado rapido de aplicaciones conversacionales: al incluir un Modelfile de Ollama, permite levantar un chatbot funcional en minutos sin infraestructura GPU dedicada.
- Educacion y formacion en programacion: el modelo puede explicar conceptos, corregir ejercicios y generar ejemplos de codigo en un entorno controlado y sin dependencia de la nube.
- Evaluacion de fine-tunings sobre Qwen2.5-Coder: sirve como referencia practica para investigadores que quieran comparar el efecto de un ajuste adicional sobre el modelo base en tareas de agente.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en formato GGUF, permite procesar codigo propietario sin enviarlo a servicios externos.
- Integracion en herramientas de linea de comandos: mediante `llama-cli --jinja`, puede incorporarse en scripts de shell para tareas de generacion de texto o codigo bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB para el archivo Q4_K_M (aproximadamente 4,7 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070, etc.).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere despliegue en infraestructura de Hugging Face.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa para un 7B en Q4_K_M, en una RTX 4090 se pueden esperar decenas de tokens por segundo, pero no se aportan mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| era-agent-v3-gguf (este modelo) | 7,6B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face, 304 descargas |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens (segun autor original) | Apache 2.0 (segun autor original) | safetensors, GGUF | Hugging Face, ampliamente usado |
| CodeLlama-7B-Instruct | 6,7B | 16.384 tokens | Llama 2 Community License | safetensors, GGUF | Hugging Face, ampliamente usado |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.384 tokens | DeepSeek License | safetensors, GGUF | Hugging Face, ampliamente usado |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; los datos de licencia y contexto de este fine-tuning concreto no estan confirmados por el autor.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base (Qwen2.5-Coder-7B-Instruct, Apache 2.0) y asumir que el fine-tuning puede heredar restricciones no documentadas.
- No se documenta el dataset de fine-tuning, por lo que se desconocen sesgos introducidos, posibles contaminaciones o comportamientos no deseados.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo o generacion de codigo en lenguajes poco representados.
- Solo se publica la cuantizacion Q4_K_M, lo que limita la precision maxima alcanzable; no hay versiones en FP16, Q8 ni Q5 disponibles en el repositorio.
- El tamano del repositorio (16,1 GB) es desproporcionado para un unico archivo Q4_K_M, lo que sugiere la presencia de artefactos no documentados; conviene revisar la lista completa de archivos antes de descargar.
- No se confirman los idiomas soportados ni el contexto real tras el fine-tuning; el modelo base soporta 32.768 tokens, pero el ajuste podria haber alterado esta capacidad.
- No hay informacion sobre tool calling verificado, por lo que su uso en flujos de agente debe validarse empiricamente antes de llevarlo a produccion.
- El modelo tiene 0 likes y 304 descargas, lo que indica una validacion comunitaria muy limitada; no se recomienda su uso en produccion sin una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rehanmk/era-agent-v3-gguf
- Unsloth (libreria de entrenamiento y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
