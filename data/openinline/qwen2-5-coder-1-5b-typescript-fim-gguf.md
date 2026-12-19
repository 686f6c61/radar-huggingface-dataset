# OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-GGUF

## Resumen

OpenInline TypeScript FIM 1.5B GGUF es la version cuantizada en formato GGUF de un modelo de generacion de codigo especializado en autocompletado inline (fill-in-the-middle, FIM) para TypeScript y TSX. Lo desarrolla OpenInline, un proyecto centrado en completado de codigo local dentro del editor, y deriva de Qwen2.5-Coder-1.5B, al que se ha aplicado un ajuste fino con LoRA sobre un dataset propio de FIM (`OpenInline/OpenInline-FIM`).

El modelo resuelve un problema muy concreto: sugerir inserciones de codigo en el punto del cursor en archivos TypeScript y TSX, respetando el contexto que aparece antes y despues del cursor mediante los marcadores FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`). Con 1.543.714.304 parametros y un peso de 986 MB en Q4_K_M y 1,65 GB en Q8_0, esta pensado para ejecutarse en local con llama.cpp y alimentar la extension de VS Code del propio proyecto sin depender de servicios en la nube.

Su relevancia actual radica en que demuestra que un modelo de 1.5B ajustado especificamente para FIM en TypeScript puede superar a su base en decisiones de edicion (OQS 51,3 frente a 42,9 en la comparativa de desarrollo en MLX 8-bit) manteniendo requisitos de memoria muy bajos para un portatil o un equipo de desarrollo convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); existen variantes BF16, MLX-8bit y MLX-4bit en repos separados |
| Idiomas soportados | no disponible (especializado en codigo TypeScript/TSX) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 y MLX en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2.5, y se ajusta mediante LoRA sobre el dataset `OpenInline/OpenInline-FIM`. El entrenamiento esta orientado a la tarea de fill-in-the-middle: el prompt incluye codigo antes del cursor (`fim_prefix`), codigo despues del cursor (`fim_suffix`) y la peticion de completar el hueco (`fim_middle`). La model card indica que la version GGUF es una cuantizacion del checkpoint BF16 (`OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16`) y que existe tambien un adaptador LoRA publicado por separado.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta un proceso de evaluacion propio con la metrica OpenInline Quality Score (OQS), que mide decisiones correctas del editor en una escala de 0 a 100, y una variante OQS-250 que solo puntua decisiones completadas en menos de 250 ms. En la comparativa de desarrollo sobre 2.256 casos de TypeScript y TSX en MLX 8-bit, el modelo ajustado obtiene OQS 51,3 frente a 42,9 del base Qwen2.5-Coder, con una ganancia ponderada de 5,96 puntos (intervalo de confianza del 95 % entre 2,32 y 10,01) en un panel fresco independiente.

## Capacidades

- Generacion de codigo TypeScript y TSX en modo fill-in-the-middle, insertando codigo en el punto del cursor a partir del prefijo y el sufijo.
- Autocompletado inline orientado a editor: la model card documenta filtros de editor que descartan inserciones no deseadas y detectan paradas correctas.
- Finalizacion de funciones, expresiones y fragmentos de codigo con contexto posterior al cursor (por ejemplo, completar el cuerpo de una funcion sabiendo su firma y su cierre).
- Generacion de texto general (pipeline `text-generation`, tag `conversational`), aunque el ajuste esta claramente orientado a FIM.
- Deteccion de informacion ausente: el modelo puede emitir una parada en lugar de inventar cuando falta un dato, segun las comprobaciones publicadas (27 paradas correctas sobre 432 casos de informacion ausente en la comparativa de desarrollo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para completado de una sola pasada.
- Capacidades multilingues: no disponibles; el ajuste se centra en TypeScript y TSX.
- Modo de razonamiento o vision/audio: no disponible.

## Casos de uso

- Autocompletado en VS Code con extension OpenInline: el modelo se conecta a un servidor `llama-server` local en el endpoint `/v1` con la plantilla `qwen` y ofrece sugerencias inline en archivos TypeScript y TSX; al ejecutarse en local, las peticiones de completado no salen de la maquina.
- Asistente de codigo en entornos con restricciones de privacidad: al ser un modelo de 1.5B cuantizado a Q4_K_M (986 MB) o Q8_0 (1,65 GB), puede desplegarse en portatiles y estaciones de trabajo sin GPU dedicada, manteniendo el codigo fuente dentro de la organizacion.
- Relleno de funciones a partir de firma y cierre: el modelo recibe `fim_prefix` con la cabecera de la funcion y `fim_suffix` con el cierre, y genera el cuerpo; es util en refactorizaciones donde el esqueleto ya existe.
- Generacion de expresiones en pipelines de datos: por ejemplo, completar `map(row => row[key])` en funciones genericas de TypeScript, caso documentado en la model card.
- Integracion en flujos de edicion por lotes: mediante `llama-completion` con `--temp 0` y los marcadores FIM se pueden generar inserciones deterministas para tareas de migracion o relleno de plantillas de codigo.
- Evaluacion local de calidad de completado: el propio proyecto publica scripts y metricas (OQS, OQS-250) que permiten reproducir la evaluacion sobre paneles de desarrollo con llama.cpp y comparar cuantizaciones Q4_K_M frente a Q8_0.
- Prototipado de asistentes de codigo especializados: el adaptador LoRA y el checkpoint BF16 permiten reajustar el modelo a otros lenguajes o dominios manteniendo la misma interfaz FIM.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados propios. El primero es una comprobacion de formato con 720 prompts por build, ejecutada con llama.cpp y las cuantizaciones correspondientes:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
|---|---:|---:|---:|---:|---:|
| Base Q8_0 | 62 | 24 | 68 | 43 | 0 |
| Q8_0 | 79 | 51 | 91 | 36 | 5 |
| Base Q4_K_M | 62 | 28 | 70 | 42 | 2 |
| Q4_K_M | 80 | 53 | 90 | 31 | 4 |

El segundo es la comparativa de desarrollo en MLX 8-bit sobre 2.256 casos de TypeScript y TSX:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| TypeScript v0.1.0 | 51,3 | 51,3 |

Desglose por tarea de la comparativa de desarrollo:

| Tarea | Base | TS2 |
|---|---:|---:|
| Functions /160 | 110 | 117 |
| Natural exact /512 | 136 | 176 |
| Supported facts /864 | 141 | 292 |
| Edits /192 | 81 | 89 |
| Missing information stops /432 | 0 | 27 |
| Intact stops /96 | 66 | 91 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas internas del proyecto OpenInline y no son directamente comparables con benchmarks publicos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M (986 MB de pesos) y 1,7 GB con Q8_0 (1,65 GB), mas overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM es suficiente para Q4_K_M, y con 4 GB o mas para Q8_0.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-completion`), con integracion documentada en la extension de VS Code OpenInline; existen variantes MLX-8bit y MLX-4bit para Apple Silicon.
- Latencia y throughput estimados: la model card indica que la comparativa MLX 8-bit se ejecuto en un Mac Studio con oMLX 0.8.5 y OpenInline 0.11.0, y que los tiempos dependen del dispositivo y del runtime; no se publican cifras concretas de tokens por segundo. La metrica OQS-250 sugiere que las decisiones se completan por debajo de 250 ms en el entorno de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM 1.5B GGUF | 1.543.714.304 | no disponible | OQS 51,3 en panel de desarrollo TypeScript/TSX | Apache 2.0 | Hugging Face, GGUF/BF16/MLX/LoRA |
| Qwen2.5-Coder-1.5B (base) | 1.543.714.304 (misma familia) | no disponible | OQS 42,9 en el mismo panel | Apache 2.0 | Hugging Face |
| OpenInline TypeScript FIM 1.5B BF16 | 1.543.714.304 | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| OpenInline TypeScript FIM 1.5B MLX-8bit | 1.543.714.304 | no disponible | OQS 51,3 en la comparativa de desarrollo | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de terceros (por ejemplo, otros modelos FIM de 1-2B) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte que el modelo hace suposiciones cuando falta informacion o cuando el dato necesario aparece despues del cursor. En una prueba separada de transferencia a JavaScript, el modelo devolvio en ocasiones un objeto en lugar de un literal.
- Inserción de texto espurio: puede generar texto extra antes de un identificador existente; los filtros del editor de OpenInline estan disenados para mitigarlo, pero no eliminan el riesgo por completo.
- Cuantizacion: la cuantizacion a 4 bits (Q4_K_M) puede cambiar completados individuales respecto a 8 bits; la model card recomienda preferir Q8_0 cuando la memoria lo permita.
- Ambiguedad en el prompt: el ejemplo de la model card muestra que la salida puede incluir un espacio inicial o un marcador de fin de texto que debe filtrarse para quedarse solo con el codigo generado.
- Cobertura de idiomas y lenguajes: el ajuste esta orientado a TypeScript y TSX; no hay datos sobre su rendimiento en otros lenguajes de programacion ni en idiomas naturales.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, por lo que no puede garantizarse el comportamiento con archivos muy largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base y del dataset de entrenamiento; no se detallan en la informacion disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la version publicada es v0.1.0; el modelo debe considerarse experimental.
- Evaluacion: las metricas publicadas son internas del proyecto (OQS) y se obtuvieron en un panel de desarrollo que contribuyo a la seleccion de checkpoints, por lo que pueden estar sesgadas al alza; la propia model card reporta una ganancia menor en un panel fresco independiente (5,96 puntos ponderados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-GGUF
- Checkpoint BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-4bit
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-GGUF/blob/main/SHA256SUMS
- Documentacion de OpenInline: https://docs.openinline.dev/
- Guia de llama.cpp en OpenInline: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de la metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
