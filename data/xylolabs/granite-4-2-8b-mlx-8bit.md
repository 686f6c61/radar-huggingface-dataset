# Xylolabs/granite-4.2-8b-MLX-8bit

## Resumen
Xylolabs/granite-4.2-8b-MLX-8bit es una cuantizacion de 8 bits en formato MLX (8-bit affine con grupo de cuantizacion g=64 y normas/escalas/sesgos en BF16) del modelo ibm-granite/granite-4.2-8b de IBM. El repositorio lo publica la organizacion Xylolabs y esta pensado para ejecutar inferencia y generacion de texto en Apple Silicon mediante la libreria ml-explore/mlx-lm. Se trata, por tanto, de una distribucion practica de un modelo base generalista de 8.000 millones de parametros para Mac con memoria unificada.

El modelo base es un transformer denso decodificador autoconsciente, con capacidad conversacional (pipeline text-generation y tag conversational), y su contexto en la cuantizacion se limita a 8K en equipos de 16 GB de memoria unificada y a 32K en equipos de 24 GB o superiores, segun la tabla de hardware del autor. El repo ocupa 9,3 GB, con 362 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion incipiente.

Su relevancia actual es permitir ejecutar localmente un modelo de 8B en Mac sin GPU dedicada, con una perdida de fidelidad medida frente al modelo BF16 de referencia (KL divergente media de 0,00948 en WikiText-2 y un 97,12 % de acuerdo top-1), lo que lo hace util para prototipado, agentes locales y tareas de generacion en entornos privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-4.2-8b); cuantizacion MLX 8-bit affine (g=64) |
| Parametros totales | 8B segun el nombre del modelo base (recuento sin verificar; el autor indica que no se infiera el tamano de los pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 8K en 16 GB de memoria unificada; hasta 32K en 24 GB o mas |
| Tipos de cuantizacion | 8-bit MLX affine (grupo g=64); disponible tambien una variante 4-bit OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento
El modelo base ibm-granite/granite-4.2-8b es un transformer denso de 8.000 millones de parametros. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni el procedimiento de alineacion (RLHF/DPO) en la informacion facilitada.

La innovacion de este repositorio no reside en el entrenamiento sino en la cuantizacion: se aplica una cuantizacion affine de 8 bits con grupo g=64, manteniendo las normas, escalas y sesgos en BF16. Frente al modelo BF16 original, el autor reporta una KL divergente media de 0,00948 en WikiText-2 con un 97,12 % de acuerdo top-1, y de 0,00426 con un 97,50 % de acuerdo top-1 en prosa retenida. La variante 4-bit OBS del mismo autor (6,55 GB) presenta una fidelidad muy inferior (KL 0,08167 y 90,02 % top-1 en WikiText-2), lo que justifica el uso de la version de 8 bits cuando el espacio lo permite.

## Capacidades
- Generacion de texto en contexto conversacional y de un solo turno (pipeline text-generation).
- Razonamiento y respuesta a instrucciones segun el modelo base granite-4.2-8b.
- Soporte de cuantizacion local en Apple Silicon mediante MLX, con ejecucion sin GPU dedicada.
- Compatibilidad con el ecosistema mlx-lm para generacion, chat y despliegue local.
- Capacidad de operar con contextos de hasta 32K en equipos con 24 GB o mas de memoria unificada.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso
- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en mlx-lm con ventanas de hasta 32K en equipos de 24 GB o superiores, sin enviar datos a servicios externos.
- Generacion y resumen de documentos en equipos de 24 GB o mas: el contexto de 32K permite procesar documentos largos (actas, informes, articulos) completamente en local.
- Prototipado de aplicaciones de IA generativa en portatil: con mlx_lm.generate o mlx-lm.chat, un desarrollador puede validar prompts y flujos en un MacBook sin infraestructura GPU.
- Inferencia privada para datos sensibles: al ejecutarse en memoria unificada del dispositivo, el modelo es adecuado para entornos donde los datos no pueden salir del equipo (sanidad, incentivos, asuntos internos).
- Generacion de codigo asistida a nivel de autocompletado y explicacion: el modelo base granite-4.2-8b tiene capacidad de codigo, aunque este repo no documenta capacidades especificas de tool calling; se usaria como asistente de generacion y explicacion en CLI.
- Investigacion sobre cuantizacion y evaluacion de fidelidad: el repositorio publica metricas KL y top-1 frente a BF16, por lo que sirve como caso de estudio para medir el impacto de cuantizaciones de 8 y 4 bits.
- Pipelines batch sobre Mac Studio: con 64-256 GB de memoria unificada, se puede ejecutar el modelo para procesar lotes de prompts en tareas de clasificacion y generacion sin infraestructura adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa retenida | Top-1 prosa retenida |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 en normas/escalas/sesgos) | 9,34 GB | 0,00948 | 97,12 % | 0,00426 | 97,50 % |
| Xylolabs MLX 4-bit (OBS) | 6,55 GB | 0,08167 | 90,02 % | 0,04484 | 91,72 % |

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repo ocupa 9,3 GB y el autor reporta un tamano de pesos de 9,34 GB para la cuantizacion de 8 bits; en Apple Silicon la memoria unificada debe alojar pesos mas el contexto KV.
- Equipos recomendados segun el autor: MacBook Air / Mac mini con 16 GB para contexto de hasta 8K; MacBook Pro / Mac mini con 24 GB, 36 GB, 48 GB, 64 GB y Mac Studio con 128 GB y 256 GB para contexto de hasta 32K.
- No cabe en GPU consumer dedicadas (RTX 4090, etc.) en el formato MLX, ya que la libreria MLX esta orientada a Apple Silicon; para otras plataformas habria que usar el modelo base en otro formato.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate y modo chat), con guia de ejecucion en modelzoo.xylolabs.com.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Formato |
|---|---:|---:|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-8bit | 8B (base) | 8K-32K segun memoria | KL 0,00948 en WikiText-2; 97,12 % top-1 | Apache 2.0 | MLX safetensors (8-bit) |
| Xylolabs/granite-4.2-8b-MLX-4bit (OBS) | 8B (base) | Segun memoria | KL 0,08167; 90,02 % top-1 | Apache 2.0 | MLX safetensors (4-bit) |
| ibm-granite/granite-4.2-8b (BF16 original) | 8B | No disponible en la informacion | Referencia BF16 | Apache 2.0 | Safetensors BF16 |

## Limitaciones y advertencias
- Al ser una cuantizacion, introduce una perdida medible de fidelidad frente al modelo BF16: 97,12 % de acuerdo top-1 en WikiText-2 y 0,00948 de KL, lo que puede afectar a tareas sensibles a la precision.
- La ventana de contexto efectiva queda limitada por la memoria del dispositivo: 8K en equipos de 16 GB y 32K en 24 GB o mas.
- No se documentan los idiomas soportados; a efectos practicos, el repo no certifica cobertura multilingue.
- No se documenta soporte de tool calling, razonamiento con etiquetas think ni capacidades multimodales en la informacion disponible.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente utilizable con vLLM, TGI, llama.cpp ni Ollama.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos; no hay evaluacion publicada de sesgos en este repo.
- El recuento de parametros no esta verificado y el autor advierte que no se infiera el tamano de pesos ni la VRAM a partir de el.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias ni respaldo de IBM o Xylolabs.
- Adopcion muy baja (362 descargas, 0 likes), por lo que conviene validar el comportamiento antes de llevarlo a produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante 4-bit OBS: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
