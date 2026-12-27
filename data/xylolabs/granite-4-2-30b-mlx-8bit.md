# Xylolabs/granite-4.2-30b-MLX-8bit

## Resumen

Xylolabs/granite-4.2-30b-MLX-8bit es una cuantizacion en 8 bits del modelo ibm-granite/granite-4.2-30b, preparada por Xylolabs para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base, de 30.000 millones de parametros y licencia Apache 2.0, esta orientado a generacion de texto, conversacion y casos de uso empresariales; esta variante cuantizada reduce el peso de los pesos para que quepan en equipos Mac con memoria unificada de 48 GB o superior.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 30B en hardware de consumo Apple sin salir del ecosistema MLX, con una perdida de calidad muy contenida: la propia model card reporta una divergencia KL media de 0,004315 y un 97,45 % de acuerdo top-1 frente a la referencia BF16 en WikiText-2. El repositorio ocupa 31,1 GB y se publica como cuantizacion afina de 8 bits con grupos de 64 y normas, escalas y sesgos en BF16.

El modelo esta pensado para desarrolladores que quieran ejecutar inferencia local en Mac con `mlx-lm`, incluyendo su integracion en flujos de agentes de programacion. No se dispone de informacion publicada sobre la longitud de contexto del modelo base ni sobre sus idiomas soportados en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base granite-4.2-30b; cuantizacion MLX 8-bit afina g=64) |
| Parametros totales | 30.000 millones (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8 bits afin con grupos de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base granite-4.2-30b en la documentacion proporcionada. Se trata de un modelo de generacion de texto de 30.000 millones de parametros del que esta ficha solo cubre la variante cuantizada. La cuantizacion aplicada por Xylolabs es de 8 bits con cuantizacion afina por grupos de 64, manteniendo las normas, escalas y sesgos en BF16 para preservar precision numerica.

La model card reporta metricas de fidelidad frente a la referencia BF16 del modelo base: divergencia KL media de 0,004315 y 97,45 % de acuerdo top-1 en WikiText-2, y 0,002718 de KL con 97,95 % de acuerdo top-1 en prosa reservada. Existe tambien una variante de 4 bits con cuantizacion OBS publicada por el mismo autor, que ocupa 21,52 GB pero degrada bastante mas la fidelidad (KL 0,0537 y 90,90 % top-1 en WikiText-2). No consta informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas del modelo original.

## Capacidades

- Generacion de texto y conversacion multiturno, segun el pipeline declarado (`text-generation`, `conversational`).
- Ejecucion nativa en Apple Silicon via `mlx-lm`, con un quickstart de una linea para generar texto.
- Integracion prevista con agentes de programacion: la model card incluye un prompt para que un agente de codigo ejecute el modelo en `mlx-lm`.
- Cuantizacion de 8 bits con fidelidad alta frente al modelo BF16 (97,45 % de acuerdo top-1 en WikiText-2).
- Compatibilidad con el ecosistema MLX (Apple), con gemelo de 4 bits para equipos con menos memoria.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Asistente local en Mac con 48 GB o mas: el modelo de 8 bits ocupa 31,11 GB y la model card indica que cabe con contexto de 32K en un MacBook Pro o Mac mini de 48 GB, permitiendo inferencia sin depender de la nube.
- Desarrollo con agentes en Apple Silicon: la model card ofrece un prompt para que un agente de codigo ejecute el modelo en `mlx-lm`, encajando en flujos de trabajo donde el asistente de programacion lanza el modelo localmente.
- Procesamiento de documentos extensos: con ventana de 32K, se pueden resumir informes o analizar contratos en lotes por bloques dentro de una misma Mac.
- Prototipado de aplicaciones de texto generativo: el quickstart con `mlx_lm.generate` permite validar prompts y formato de salida en minutos antes de escalar a infraestructura mayor.
- Investigacion academica con presupuesto de GPU limitado: un Mac Studio con 64-128 GB unificados puede servir como plataforma de experimentacion para un modelo 30B sin adquirir A100/H100.
- Comparativa de cuantizaciones: el par 8-bit/4-bit publicado por Xylolabs permite evaluar el compromiso tamano-precision (31,11 GB frente a 21,52 GB) para decidir que variante desplegar.
- Inferencia offline y privacidad: al ejecutarse en hardware local, resulta adecuado para entornos donde los datos no pueden enviarse a APIs externas.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano del modelo | 31,11 GB | 21,52 GB |
| WikiText-2 KL | 0,004315 | 0,05366 |
| WikiText-2 top-1 | 97,45 % | 90,90 % |
| Prosa reservada KL | 0,002718 | 0,03195 |
| Prosa reservada top-1 | 97,95 % | 93,08 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada necesaria: 48 GB como minimo para la variante de 8 bits (tamano del repositorio 31,11 GB) con contexto de 32K.
- Equipos recomendados: MacBook Pro, Mac mini (48 GB), MacBook Pro/Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB), segun la tabla de la model card.
- No cabe en GPU de consumo con menos de 32 GB de VRAM dedicada; no esta pensado para CUDA ni para GPUs tipo RTX 4090, A100 o H100, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (biblioteca oficial para ejecutar modelos MLX en Apple Silicon); no se mencionan adaptadores para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Rendimiento reportado |
|---|---|---|---:|---:|---|---|
| Xylolabs/granite-4.2-30b-MLX-8bit | 30.000 M | 32K | MLX safetensors | 31,11 GB | Apache 2.0 | KL 0,0043 / top-1 97,45 % (WikiText-2) |
| Xylolabs/granite-4.2-30b-MLX-4bit | 30.000 M | 32K | MLX safetensors | 21,52 GB | Apache 2.0 | KL 0,0537 / top-1 90,90 % (WikiText-2) |
| ibm-granite/granite-4.2-30b (base) | 30.000 M | no disponible | safetensors BF16 | no disponible | Apache 2.0 | Referencia BF16 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (por ejemplo, alternativas de ~30B en MLX de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: un 2,55 % de desacuerdo top-1 en WikiText-2 frente a BF16, lo que puede afectar a tareas sensibles a tokens exactos.
- Riesgo de alucinacion inherente a los modelos de generacion de texto de esta familia; no se ha publicado evaluacion especifica de alucinacion en esta ficha.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue sin verificar la documentacion del modelo base.
- Contexto de 32K limitado frente a modelos actuales con ventanas de 128K o mayores.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base (ibm-granite) para confirmar condiciones adicionales.
- Requiere hardware Apple Silicon con al menos 48 GB de memoria unificada; no es desplegable en GPUs CUDA sin conversion previa.
- El recuento de parametros no esta verificado por el autor de la ficha; el tamano de 30B proviene del nombre del modelo y del base_model declarado.
- No existe informacion sobre requisitos de system prompt, plantillas de chat o comportamiento en modo agente especificos de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante de 4 bits: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq (activos de marca citados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y graficas de precision referenciadas en la model card (dentro del repositorio del modelo): https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
