# scratchery/GLM-4.7-Flash-OptiQ-3bit

## Resumen

GLM-4.7-Flash-OptiQ-3bit es una cuantizacion de precision mixta del modelo zai-org/GLM-4.7-Flash, publicada por el usuario scratchery. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que reduce el peso del modelo original en bf16 (aproximadamente 62 GB) hasta 14,2 GB manteniendo una calidad medida sorprendentemente alta en tareas de razonamiento matematico. La herramienta empleada es OptiQ (mlx-optiq 0.8.6), que asigna bits por modulo segun calibracion, eligiendo entre candidatos de 2, 3, 4 y 8 bits con tamano de grupo 64.

El modelo base GLM-4.7-Flash pertenece a la familia GLM de Zhipu AI (zai-org) y usa una arquitectura MoE ligera (glm4_moe_lite) con aproximadamente 30.000 millones de parametros totales. Esta version cuantizada esta pensada para ejecutarse en Apple Silicon mediante MLX, y su interes principal es que demuestra que una asignacion no uniforme de bits puede superar a cuantizaciones uniformes de tamano similar: con 3,99 bits por peso alcanza un 78,0% en GSM8K-50, frente al 68,0% de una cuantizacion uniforme de 4 bits y el 46,0% de una de 3 bits uniforme.

La relevancia actual radica en la posibilidad de ejecutar un modelo MoE de casi 30.000 millones de parametros en un equipo de consumo con memoria unificada, manteniendo capacidad de razonamiento. El router MoE se conserva en bf16 para preservar la calidad del enrutamiento, y el cabezal MTP (multi-token prediction) de la capa 47 se ha eliminado en esta variante "headless"; solo se conserva en la variante de 2,5 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE ligera (glm4_moe_lite) |
| Parametros totales | 29.943.393.920 (~30 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta OptiQ, media 3,99 bpw; candidatos 2, 3, 4 y 8 bits; grupo 64; router MoE en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato afín MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia GLM-4.7-Flash, identificado en los tags como glm4_moe_lite. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original, ya que la model card de esta cuantizacion no los detalla.

La innovacion tecnica de este checkpoint es el proceso de cuantizacion OptiQ: en lugar de aplicar un numero fijo de bits a todas las capas, se realiza una busqueda por modulo guiada por calibracion, asignando entre 2 y 8 bits a cada bloque segun su sensibilidad. El resultado es una media de 3,99 bits por peso con un tamano de 14,2 GB. El mapa de bits por modulo queda registrado en el bloque `quantization` del `config.json`, y los metadatos del asignador se guardan en el directorio `optiq/`. El router MoE se mantiene en bf16 para evitar degradar la seleccion de expertos, un punto critico en modelos de este tipo. El cabezal MTP de la capa 47 se ha eliminado en esta variante, lo que la hace "headless" y ligeramente mas pequena que la variante de 2,5 bits, que si lo conserva.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, con salida coherente verificada en pruebas cualitativas (secuencia de Fibonacci con temperatura 0).
- Razonamiento matematico: obtiene un 78,0% en GSM8K-50, lo que indica capacidad solida para problemas aritmeticos de varios pasos.
- Razonamiento conciso y de bajo esfuerzo: la evaluacion se realizo con ajustes de "low-reasoning", lo que sugiere buen comportamiento en modos de respuesta breve.
- Ejecucion local en Apple Silicon mediante MLX, con inferencia nativa en memoria unificada.
- Soporte de plantilla de chat (chat template) empleada en las evaluaciones.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento matematico local: el modelo puede resolver problemas aritmeticos de varios pasos en un portatil con Apple Silicon, sin conexion a la nube, gracias a sus 14,2 GB y su 78,0% en GSM8K-50. Adecuado para tutoria o verificacion de calculos en entornos con requisitos de privacidad.
- Prototipado de agentes en estacion de trabajo: al ser un MoE de ~30 B con licencia MIT, permite experimentar con flujos multi-paso y generacion de texto en local antes de desplegar en servidor.
- Generacion de codigo asistida en el editor: integrable mediante MLX en herramientas de desarrollo para macOS, aprovechando la ventana de contexto del modelo base (no confirmada en esta ficha) para autocompletado y explicacion de fragmentos.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia practica para investigadores que quieran reproducir el pipeline OptiQ y comparar asignaciones de bits por modulo frente a cuantizaciones uniformes.
- Procesamiento de documentos y resumenes en local: con 14,2 GB cabe en equipos de 32 GB o mas de memoria unificada, lo que permite resumir textos largos sin enviar datos a terceros.
- Educacion e investigacion: al tener licencia MIT, puede usarse en cursos y proyectos academicos para demostrar el funcionamiento de modelos MoE cuantizados y el impacto del reparto no uniforme de bits.
- Despliegue en entornos con recursos limitados: la variante de 2,5 bits (11,4 GB) del mismo autor amplia el rango de equipos compatibles, y esta de 3,99 bpw sirve como punto intermedio entre calidad y huella de memoria.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de GSM8K-50 (50 muestras, 3-shot, plantilla de chat, greedy, ajustes concisos de bajo razonamiento), ejecutados en un Apple M5 Max:

| Checkpoint | ~bpw | Tamano | GSM8K-50 |
|---|---|---|---|
| zai-org/GLM-4.7-Flash (bf16 base) | 16 | ~62 GB | no ejecutado (no cabe) |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0% |
| scratchery/GLM-4.7-Flash-3bit (3 bits uniforme, eliminado) | ~3,4 | 12,4 GB | 46,0% |
| **este repositorio** | **3,99** | **14,2 GB** | **78,0%** |
| scratchery/GLM-4.7-Flash-OptiQ-2.5bit | 3,10 | 11,4 GB | 76,0% |
| scratchery GLM-4.7-Flash-OptiQ-2bit (no publicado) | ~2,5 | 9,0 GB | 4,0% |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 14,2 GB de pesos en formato MLX; en Apple Silicon se usa memoria unificada, por lo que se recomienda un equipo con al menos 18-24 GB para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon (M-series) con MLX; el autor midio en un M5 Max. No hay datos de ejecucion en GPU NVIDIA o AMD para este checkpoint.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 24 GB o mas; en GPUs dedicadas no se ha validado el formato MLX.
- Opciones de despliegue: mlx-lm (libreria indicada en los tags); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-50 | Licencia | Formato |
|---|---|---|---|---|---|
| Este repositorio (OptiQ 3bit) | ~30 B (MoE) | no disponible | 78,0% | MIT | MLX safetensors |
| mlx-community/GLM-4.7-Flash-4bit | ~30 B (MoE) | no disponible | 68,0% | no disponible | MLX |
| scratchery/GLM-4.7-Flash-OptiQ-2.5bit | ~30 B (MoE) | no disponible | 76,0% | MIT | MLX safetensors |
| zai-org/GLM-4.7-Flash (bf16) | ~30 B (MoE) | no disponible | no ejecutado | no disponible | safetensors |

## Limitaciones y advertencias

- El benchmark GSM8K-50 usa solo 50 muestras, por lo que la diferencia de 10 puntos frente a la cuantizacion de 4 bits tiene un margen de error elevado y no debe tomarse como una ventaja definitiva sin evaluaciones mayores.
- El modelo base no se ha evaluado en bf16 en el mismo entorno (no cabe en el equipo de prueba), de modo que no se conoce la perdida exacta de calidad respecto al original.
- La variante de 2 bits no publicada cae al 4,0% en GSM8K-50, lo que evidencia que el limite de cuantizacion de esta familia es estrecho; no se recomienda bajar de 3 bpw sin validacion propia.
- El cabezal MTP de la capa 47 se ha eliminado en esta variante; si se necesita decodificacion especulativa o multi-token prediction, debe usarse la variante de 2,5 bits.
- Solo se ha validado en MLX sobre Apple Silicon; el rendimiento en otras plataformas no esta documentado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion; deben asumirse los del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash, que no se detalla en la informacion disponible.
- El repositorio tiene pocas descargas (230) y cero likes, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-3bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante de 2,5 bits: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-2.5bit
- Cuantizacion de referencia de la comunidad: https://huggingface.co/mlx-community/GLM-4.7-Flash-4bit
