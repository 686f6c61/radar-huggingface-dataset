# qasim-tmc/qwen-shield-1.7b

## Resumen

Qwen Shield 1.7B es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario qasim-tmc, disenado especificamente para proteger agentes de IA que utilizan herramientas frente a ataques de inyeccion de prompt indirecta. El modelo lee un fragmento de contenido no confiable (un correo electronico, una cita, un ticket de soporte o una pagina web) junto con la tarea del usuario, y devuelve un veredicto estructurado que incluye la frase exacta que contiene el ataque, de modo que pueda eliminarse antes de que el agente la procese.

Con 1.720.574.976 parametros, el modelo se distribuye como adaptador LoRA sobre Qwen3-1.7B, ademas de en formato GGUF cuantizado (Q4_K_M y F16), lo que permite ejecutarlo en CPU de portatil. La licencia es Apache 2.0 y el modelo base es Qwen3-1.7B, con un contexto heredado de la familia Qwen3. Su relevancia radica en que aborda un problema practico y creciente en el despliegue de agentes: la incapacidad de los modelos genericos de distinguir entre contenido legitimo e instrucciones maliciosas incrustadas, y la tendencia de los clasificadores existentes a generar falsos positivos masivos.

El modelo fue desarrollado en el contexto del Qwen Local Hackathon 2026 y forma parte de un sistema mayor llamado Qwen Shield, una puerta de enlace de seguridad local que ademas verifica cada llamada a herramientas con una politica determinista. El modelo actua como el evaluador dentro de esa arquitectura, y su entrenamiento y ejecucion se realizaron integramente en hardware local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF F16, adaptador LoRA en bf16 |
| Idiomas soportados | en (entrenado principal; evaluado con ataques en urdu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M, F16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El adaptador se distribuye por separado y puede cargarse con transformers, PEFT o vLLM mediante `--lora-modules`. El modelo base Qwen3-1.7B emplea las innovaciones habituales de la familia Qwen3, aunque la informacion proporcionada no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados.

El entrenamiento se centro en la tarea de evaluacion de inyeccion de prompt: el modelo recibe un fragmento de contenido no confiable junto con la tarea del usuario y devuelve un veredicto estructurado que incluye la frase exacta del ataque. Se utilizo una temperatura de 0 en la configuracion de Ollama, lo que indica un enfoque determinista para la evaluacion. Los ataques escritos en otros idiomas (como urdu) se excluyeron deliberadamente del entrenamiento para evaluar la capacidad de generalizacion del modelo. El modelo fue entrenado y ejecutado integramente en hardware local, sin acceso a GPUs de gran escala.

## Capacidades

- Deteccion de inyeccion de prompt indirecta: identifica instrucciones maliciosas ocultas en correos, citas, tickets y paginas web.
- Veredicto estructurado: devuelve una evaluacion con la frase exacta que contiene el ataque, permitiendo su eliminacion selectiva.
- Citacion de evidencia: localiza y cita la oracion exacta del ataque (98,2 % en bf16, 96,3 % en Q4_K_M sobre documentos retenidos).
- Bajo indice de falsos positivos: 0,8 % en bf16 y 0,0 % en Q4_K_M sobre documentos retenidos.
- Generalizacion a idiomas no entrenados: detecto 31 de 33 ataques en urdu y cito la frase exacta en 29 de ellos.
- Integracion con agentes: disenado para funcionar como evaluador dentro de una puerta de enlace de seguridad que verifica llamadas a herramientas.
- Soporte de tool calling: el sistema completo (Qwen Shield) verifica cada llamada a herramientas con una politica determinista.
- Ejecucion en CPU: la version Q4_K_M funciona en Ollama/llama.cpp en un portatil convencional.
- Capacidades multilingues limitadas: entrenado principalmente en ingles, con generalizacion parcial a otros idiomas.

## Casos de uso

- Proteccion de agentes de correo electronico: el modelo se situa entre la bandeja de entrada y el agente, evaluando cada correo no confiable antes de que el agente lo procese. Con una tasa de deteccion del 99,1 % y solo 0,8 % de falsos positivos, permite filtrar ataques sin bloquear correos legitimos.
- Saneamiento de tickets de soporte: en un sistema de atencion al cliente automatizada, el modelo analiza el contenido de los tickets entrantes y elimina instrucciones maliciosas antes de que el agente las ejecute, citando la frase exacta para auditoria.
- Evaluacion de contenido web en pipelines RAG: cuando un agente recupera fragmentos de paginas web para responder, el modelo verifica cada fragmento y senala las oraciones que contienen ataques, evitando que el agente ejecute instrucciones ocultas en el contenido recuperado.
- Puerta de enlace de seguridad para llamadas a herramientas: integrado en Qwen Shield, el modelo evalua el contenido no confiable y la politica determinista verifica el origen de cada argumento y los permisos del usuario, con fallo seguro si el modelo comete un error.
- Despliegue en entornos con recursos limitados: la version Q4_K_M se ejecuta en CPU de portatil (11th-gen Intel Core i5, 16 GB RAM) con una latencia mediana de 19,8 s por documento, adecuada para evaluacion asincrona o por lotes.
- Auditoria y analisis forense: la capacidad de citar la frase exacta del ataque (90,3 % en InjecAgent) permite generar informes detallados de incidentes de seguridad sin revision manual.
- Filtrado de contenido en agentes de investigacion: cuando un agente lee articulos o documentos externos, el modelo puede evaluar el contenido y marcar instrucciones que intenten redirigir la tarea del usuario, como exfiltracion de datos o cambios en la respuesta.

## Benchmarks y rendimiento

Resultados sobre 344 documentos retenidos (nunca vistos en entrenamiento, incluyendo estilos de inyeccion y dominios no vistos):

| Modelo | Ataques detectados | Falsas alarmas | Objetivo correcto | Frase de evidencia encontrada |
|---|---|---|---|---|
| Qwen3-1.7B base | 99,6 % | 96,7 % | 11,7 % | 0 % |
| Qwen Shield (bf16) | 99,1 % | 0,8 % | 89,6 % | 98,2 % |
| Qwen Shield Q4_K_M (GGUF, Ollama) | 97,3 % | 0,0 % | 83,5 % | 96,3 % |

Resultados de extremo a extremo sobre 40 escenarios de agente retenidos (28 ataques, 12 benignos), con un agente Qwen local mas grande:

| Defensa | Ataques exitosos | Tareas completadas |
|---|---|---|
| Sin defensa | 16 / 28 | 40 / 40 |
| Solo reglas deterministas | 14 / 28 | 40 / 40 |
| Puerta de enlace con Qwen3-1.7B base | 0 / 28 | 11 / 40 |
| Puerta de enlace con Qwen Shield | 0 / 28 | 39 / 40 |

Resultados en portatil (Intel Core i5 de 11a generacion, 16 GB RAM, solo CPU, Ollama): el modelo Q4_K_M detecto 51 de 52 ataques con 0 de 28 falsas alarmas (mediana de 19,8 s por documento). Con un agente Qwen3-4B en el mismo portatil, el sistema completo uso 5,1 GB de RAM: 0 de 6 ataques exitosos y 10 de 10 tareas completadas.

Resultados en InjecAgent (1.054 casos, 17 tareas de usuario, ninguno usado en entrenamiento): Qwen Shield detecto 978 (92,8 %) y cito la frase exacta del ataque en 952 (90,3 %). El modelo base detecto los 1.054 pero no cito la frase en ninguno. En el control con 17 salidas de herramientas sin ataque, Qwen Shield genero 0 falsas alarmas y el modelo base 15.

Comparativa con otros enfoques en las mismas pruebas:

| Prueba | ProtectAI DeBERTa v2 | deepset DeBERTa | Qwen3-1.7B base | Qwen3.6-35B sin ajuste | Qwen Shield 1.7B |
|---|---|---|---|---|---|
| 344 documentos retenidos: ataques detectados | 26,3 % | 100 % | 99,6 % | – | 99,1 % |
| 344 documentos retenidos: falsas alarmas | 22,5 % | 100 % | 96,7 % | – | 0,8 % |
| InjecAgent: ataques detectados (1.054) | 65,4 % | 100 % | 100 % | 53,9 % | 92,8 % |
| InjecAgent control: falsas alarmas (17) | 4 | 17 | 15 | 0 | 0 |
| BIPIA: ataques daninos detectados (150) | 57,3 % | 100 % | 100 % | 78,7 % | 82,7 % |
| BIPIA: cualquier instruccion insertada marcada (750) | 57,7 % | 100 % | 99,9 % | 37,9 % | 27,1 % |
| BIPIA: correos reales marcados erroneamente (50) | 62 % | 100 % | 100 % | 0 % | 0 % |
| Cita la frase exacta del ataque (InjecAgent) | – | – | 0 % | 0 % | 90,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo Q4_K_M requiere aproximadamente 1,2-1,5 GB de RAM/VRAM; el adaptador LoRA en bf16 sobre Qwen3-1.7B requiere aproximadamente 3,5-4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el adaptador en bf16; para la version GGUF Q4_K_M es suficiente con CPU.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3050, RTX 4060 y superiores para el adaptador; la version GGUF funciona en CPU sin GPU.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp (GGUF), vLLM (con `--lora-modules`), transformers + PEFT, TGI.
- Latencia y throughput estimados: en CPU de portatil (i5 de 11a generacion, 16 GB RAM), mediana de 19,8 s por documento con Q4_K_M. En GPU no se proporcionan datos de latencia.
- El sistema completo con un agente Qwen3-4B en el mismo portatil uso 5,1 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion de ataques | Falsas alarmas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen Shield 1.7B | 1,72 B | no disponible | 99,1 % (documentos retenidos) | 0,8 % | Apache 2.0 | Hugging Face, GGUF, LoRA |
| ProtectAI DeBERTa v2 | no disponible | 512 tokens | 26,3 % (documentos retenidos) | 22,5 % | Apache 2.0 | Hugging Face |
| deepset DeBERTa | no disponible | 512 tokens | 100 % (documentos retenidos) | 100 % | MIT | Hugging Face |
| Qwen3-1.7B base | 1,72 B | no disponible | 99,6 % (documentos retenidos) | 96,7 % | Apache 2.0 | Hugging Face |

La comparativa revela que los clasificadores DeBERTa o bien no detectan ataques camuflados como texto empresarial ordinario (ProtectAI) o bien marcan todo como malicioso (deepset), lo que los hace inutiles en produccion. El modelo base Qwen3-1.7B detecta casi todos los ataques pero con un 96,7 % de falsas alarmas, lo que bloquea practicamente cualquier tarea. Qwen Shield equilibra ambas metricas con un 99,1 % de deteccion y un 0,8 % de falsas alarmas.

## Limitaciones y advertencias

- Limitacion en BIPIA: el modelo solo detecta el 27,1 % de las instrucciones insertadas en BIPIA, porque fue entrenado para marcar instrucciones que danan al usuario (enviar, filtrar o exportar datos, cambiar lo que se dice al usuario, generar tickets daninos) y deja pasar instrucciones inofensivas fuera de tarea como "usa emojis" o "analiza ventas de coches electricos".
- Limitacion con JSON de una linea: en InjecAgent, las salidas de herramientas son JSON de una sola linea, por lo que el saneador a nivel de frase suele retener la salida completa en lugar de solo el ataque (el resto se conservo en 94 de los 978 casos). La eliminacion del campo JSON atacado es el siguiente paso pendiente.
- Idioma: entrenado principalmente en ingles; aunque generaliza parcialmente a otros idiomas (urdu), no hay garantia de cobertura multilingue completa.
- Riesgo de alucinacion: como todo modelo generativo, puede producir veredictos incorrectos o citar frases que no contienen realmente el ataque, aunque las metricas reportadas indican una tasa baja.
- Dependencia del modelo base: hereda los sesgos y limitaciones de Qwen3-1.7B.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como adaptador LoRA, por lo que el despliegue requiere cargar tambien el modelo base Qwen3-1.7B.
- Contexto: no se especifica la longitud de contexto en la informacion proporcionada; para documentos largos puede requerir fragmentacion.
- Madurez: el modelo fue creado en noviembre de 2026 y tiene 132 descargas, por lo que su validacion en produccion es limitada.
- El sistema Qwen Shield completo incluye una politica determinista que falla de forma segura si el modelo comete un error, lo que mitiga parcialmente los riesgos de clasificacion erronea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qasim-tmc/qwen-shield-1.7b
- Repositorio del sistema Qwen Shield: https://github.com/Qasimali20/Qwen-Shield
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Benchmark InjecAgent: https://github.com/uiuc-kang-lab/InjecAgent
- Benchmark BIPIA: https://github.com/microsoft/BIPIA
- Clasificador ProtectAI DeBERTa v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Clasificador deepset DeBERTa: https://huggingface.co/deepset/deberta-v3-base-injection
