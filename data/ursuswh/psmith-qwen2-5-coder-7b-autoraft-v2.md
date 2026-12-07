# ursuswh/psmith-qwen2.5-coder-7b-autoraft-v2

## Resumen

`psmith-qwen2.5-coder-7b-autoraft-v2` es un adaptador LoRA (con variantes rslora y qlora en el entrenamiento) publicado por el usuario ursuswh sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, que a su vez es una cuantizacion de 4 bits de Qwen2.5-Coder-7B-Instruct de Alibaba. El adaptador esta especializado en generacion de codigo PowerShell y en el patron RAG/RAFT (Retrieval-Augmented Fine-Tuning), segun indican los tags del repositorio.

El modelo resuelve el problema de adaptar un LLM generalista de codigo a un dominio vertical muy concreto (automatizacion y scripting en PowerShell) sin necesidad de reentrenar el modelo completo, manteniendo el coste de entrenamiento e inferencia bajo gracias a la cuantizacion 4-bit del base y al uso de PEFT. Es relevante para equipos que necesitan un asistente de codigo especializado en entornos Windows y pipelines de administracion de sistemas, donde los modelos generalistas suelen producir sintaxis incorrecta o cmdlets inexistentes.

La informacion publica disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no declara licencia, esta restringido por gating y solo lista ingles como idioma. No se han publicado detalles sobre el dataset de entrenamiento, hiperparametros ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa aproximadamente 0,2 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio (el base Qwen2.5-Coder soporta hasta 32.768 tokens, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | Base en 4-bit (bnb-4bit); el adaptador se distribuye en safetensors. No se listan otras cuantizaciones |
| Idiomas soportados | en (ingles) segun los tags del repositorio |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se distribuye por separado en formato bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal estandar, entrenado originalmente por Alibaba sobre un corpus masivo de codigo y texto. El adaptador se entreno con tecnicas LoRA, rslora y qlora, lo que implica que los pesos base permanecen congelados en 4 bits y solo se actualizan las matrices de bajo rango inyectadas. El tag `raft` sugiere el uso de Retrieval-Augmented Fine-Tuning, una variante que entrena al modelo para generar respuestas a partir de documentos recuperados, con distractores, de modo que aprenda a citar y usar contexto recuperado en lugar de depender solo de su conocimiento parametrico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO o innovaciones tecnicas adicionales. El tag `powershell` y `code-generation` indica que el corpus de ajuste esta centrado en scripts y cmdlets de PowerShell, probablemente combinado con pares pregunta-respuesta en formato RAG. No hay publicados detalles sobre la estrategia de enmascaramiento de perdida ni sobre el rango del adaptador.

## Capacidades

- Generacion de codigo, con especializacion declarada en PowerShell (cmdlets, pipelines, scripts de administracion).
- Generacion aumentada por recuperacion (RAG): el tag `raft` sugiere que el adaptador esta entrenado para responder usando documentos recuperados como contexto.
- Conversacion multi-turno: el pipeline es `text-generation` con tag `conversational`, heredado del formato chat de Qwen2.5-Coder-Instruct.
- Razonamiento sobre codigo y explicacion de scripts, aunque sin datos publicados que lo cuantifiquen.
- Soporte de tool calling y function calling: no confirmado para este adaptador; el base Qwen2.5-Coder-Instruct lo soporta, pero el ajuste puede haber degradado esta capacidad.
- Capacidades multilingues: limitadas a ingles segun los tags; el base soporta mas idiomas, pero no se garantiza en el adaptador.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente de scripting PowerShell en entornos Windows: el adaptador puede generar cmdlets y pipelines correctos para tareas de administracion (gestion de usuarios, servicios, registro, ficheros) gracias a su ajuste especifico sobre este lenguaje.
- Automatizacion de tareas de IT y DevOps: integrado en un pipeline RAG que recupere la documentacion interna de la organizacion, el modelo puede redactar scripts de despliegue y mantenimiento citando las fuentes recuperadas.
- Generacion de codigo en produccion con contexto recuperado: el entrenamiento RAFT permite alimentar el modelo con runbooks y manuales internos para que genere scripts alineados con las convenciones de la empresa.
- Soporte a administradores de sistemas: chat multi-turno que explica errores de PowerShell, sugiere correcciones y adapta scripts existentes a nuevas versiones.
- Educacion y formacion interna: generacion de ejemplos comentados de PowerShell para materiales de onboarding de nuevos tecnicos.
- Migracion de scripts legacy: el modelo puede reescribir scripts antiguos (batch, VBScript) a PowerShell moderno, usando el contexto recuperado de la documentacion de destino.
- Analisis de codigo en pipelines de CI/CD: clasificacion y explicacion de errores en scripts de automatizacion, siempre que se valide la salida antes de ejecutarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base en 4-bit ocupa aproximadamente 4-5 GB de pesos; con overhead de activaciones y cache KV, se estiman 8-10 GB para contextos moderados. El adaptador anade menos de 0,2 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia comoda; A100/H100 para servir a multiples usuarios o contextos largos.
- Cabe en GPU de consumo: si, en GPUs con al menos 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante), siempre que se use cuantizacion 4-bit.
- Opciones de despliegue: vLLM y TGI para servir el base con el adaptador cargado; llama.cpp/Ollama requieren convertir el adaptador a GGUF; transformers + PEFT para prototipado.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. Con un base 7B en 4-bit sobre una RTX 4090 se puede esperar decodificacion en el orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psmith-qwen2.5-coder-7b-autoraft-v2 | 7B (adaptador LoRA) | no disponible | PowerShell + RAG/RAFT | no disponible | Gated en Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (segun model card del base) | Codigo generalista | Apache 2.0 (segun el base) | Publico en Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Codigo generalista | Llama 2 Community License | Publico en Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16.384 tokens | Codigo generalista | DeepSeek License | Publico en Hugging Face |

La comparativa se basa en los modelos base de la misma categoria; no hay datos de rendimiento del adaptador que permitan comparar calidad. La ventaja del adaptador es la especializacion en PowerShell y RAG; su desventaja es la falta de licencia declarada, el acceso restringido y la ausencia de evaluaciones.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o aceptar las condiciones del gating antes de usarlo en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado aunque el base sea multilingue.
- Especializacion estrecha: el ajuste en PowerShell puede degradar el rendimiento en otros lenguajes de programacion respecto al base.
- Riesgo de alucinacion: como todo LLM de codigo, puede generar cmdlets inexistentes o parametros incorrectos; es obligatorio validar los scripts antes de ejecutarlos en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base ni de regresion en tareas generales.
- Contexto no confirmado: no se especifica la ventana efectiva tras el ajuste; no asumir los 32.768 tokens del base sin verificar.
- Repositorio sin traccion: 0 descargas y 0 likes implican ausencia de validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ursuswh/psmith-qwen2.5-coder-7b-autoraft-v2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
