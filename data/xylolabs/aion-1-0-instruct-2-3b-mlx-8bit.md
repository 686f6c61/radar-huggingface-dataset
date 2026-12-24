# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 8-bit es una cuantizacion en 8 bits del modelo instructivo Aion 1.0 Instruct 2.3B de Microsoft, publicada por Xylolabs. El modelo resuelve el problema de desplegar un modelo conversacional de 2,3B de parametros en hardware Apple Silicon con memoria unificada, ofreciendo un peso de 2,43 GB que mantiene una fidelidad elevada frente a los pesos BF16 originales.

La relevancia de esta version radica en que la cuantizacion en 8 bits logra una divergencia KL media de 0,00047 y una coincidencia top-1 del 98,96% respecto a BF16, con un tamano de 2,43 GB, lo que permite ejecutarlo con multiples ventanas de contexto de hasta 32K en equipos con 36 GB de memoria unificada. Incluye un port propio del codigo del modelo (`aion_instruct.py`) para mlx-lm, que debe cargarse con `--trust-remote-code`.

Se trata de un modelo de generacion de texto conversacional multilingue que soporta ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones) bajo licencia MIT, lo que facilita su adopcion tanto en prototipos como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es instructivo; el puerto MLX usa `aion_instruct.py`) |
| Parametros totales | 2,3B (segun el nombre del modelo; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | 8-bit (MLX 8-bit); existe version 4-bit del mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Microsoft/Aion-1.0-Instruct-2.3B. Lo que si se indica es que Xylolabs ha realizado la cuantizacion de los pesos a MLX 8-bit y ha anadido el archivo `aion_instruct.py`, descrito como su port a MLX del codigo del modelo.

Como innovacion tecnica, la model card reporta metricas de fidelidad de la cuantizacion frente a los pesos BF16 evaluados en float32 sobre chat en held-out y WikiText-2: divergencia KL media de 0,00047 y coincidencia top-1 del 98,96% para la version 8-bit, frente a 0,01738 y 94,17% en la version 4-bit. El modelo base se distribuye como cuantizado (relacion `quantized` en los metadatos) y el repositorio ocupa 2,4 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `chat`).
- Modelo instruido, orientado a seguir instrucciones y a mantener dialogos conversacionales.
- Multilingue: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ventana de contexto de 32K, adecuada para conversaciones largas y documentos extensos.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Asistente conversacional multilingue en local: con 32K de contexto puede gestionar dialogos multi-turno y responder en ocho idiomas, incluido el espanol, sin depender de la nube.
- Atencion al cliente automatizada en Apple Silicon: el peso de 2,43 GB cabe en cualquier Mac con 36 GB de memoria unificada, lo que permite desplegar un asistente interno que conserve el historial de la conversacion durante largas sesiones.
- Generacion de texto y resumen de documentos extensos: la ventana de 32K permite resumir informes, correos largos o articulos sin trocear el contenido, manteniendo coherencia sobre el texto completo.
- Redaccion asistida de contenido tecnico y de marketing: el modelo puede generar borradores en varios idiomas y traducir entre los ocho idiomas soportados en una misma sesion.
- Prototipos de investigacion en MLX: el puerto `aion_instruct.py` y las metricas KL/top-1 permiten estudiar el impacto de la cuantizacion en este modelo concreto frente a los pesos BF16.
- Aplicaciones de privacidad local: al ejecutarse en el dispositivo con `mlx-lm`, los datos de usuario no salen del equipo, algo util en entornos con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: la existencia de versiones 8-bit y 4-bit con metricas publicadas facilita elegir el compromiso tamano/calidad para cada caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos reportados son metricas de fidelidad de la cuantizacion frente a los pesos BF16 evaluados en float32:

| Cuantizacion | Tamano | KL media (mixed-text) | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,43 GB | 0,00047 | 98,96% |
| Xylolabs MLX 4-bit | 1,639 GB | 0,01738 | 94,17% |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ocupa 2,43 GB; la memoria total necesaria incluye el peso mas la cache KV para el contexto (hasta 32K), aunque no se proporcionan cifras exactas de memoria en inferencia.
- GPU recomendadas: la model card esta orientada a Apple Silicon con memoria unificada; no se mencionan GPUs NVIDIA ni AMD.
- Equipos soportados segun la model card: Mac Studio M5 Max (36, 48, 64 y 128 GB), Mac Studio M5 Ultra (96, 256 y 512 GB) y MacBook Pro 14-inch M5 Max (32 y 40 nucleos de GPU), todos con contexto de 32K.
- Cabe en hardware de consumo: si, en Macs con Apple Silicon y al menos 36 GB de memoria unificada; no se indica soporte para otras plataformas.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code` (obligatorio para cargar `aion_instruct.py`); vLLM, llama.cpp, Ollama y TGI no se mencionan como compatibles con este formato MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit | 2,3B | 32K | MLX 8-bit | MIT | 2,43 GB |
| Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit | 2,3B | 32K | MLX 4-bit | MIT | 1,639 GB |
| microsoft/Aion-1.0-Instruct-2.3B | 2,3B | no disponible | no disponible | no disponible | no disponible |

El modelo 8-bit presenta una fidelidad superior al 4-bit (KL 0,00047 frente a 0,01738; top-1 98,96% frente a 94,17%) a cambio de un 48% mas de tamano. No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo de 2,3B, es previsible que sea mas propenso a errores factuales que modelos mayores, pero no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: el contexto maximo declarado es de 32K; no se especifican degradaciones por posicion ni calidad por idioma.
- Restricciones de licencia: licencia MIT, permisiva y valida para uso comercial, con obligacion de conservar el aviso de copyright y la licencia.
- Caveat de produccion: es obligatorio usar `--trust-remote-code` en `mlx-lm`, lo que implica ejecutar codigo remoto (`aion_instruct.py`); conviene auditar dicho archivo antes de desplegarlo.
- La cuantizacion 8-bit puede tener un impacto minimo pero no nulo en la calidad (98,96% de top-1, no 100%); para tareas sensibles a la precision debe validarse contra los pesos BF16.
- La model card solo documenta compatibilidad con Apple Silicon mediante `mlx-lm`; no se garantiza el funcionamiento en otros backends.
- El recuento de parametros del repositorio no esta verificado por Hugging Face; el dato de 2,3B procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit/blob/main/BENCHMARKS.md
