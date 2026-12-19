# ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-GGUF es la distribucion en formato GGUF del modelo Swift 1.5 Qwen3.8-Flash-Next, desarrollado por UkisAI como derivado de Qwen3.8-Flash-Next de Qwen. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de aproximadamente 177.000 millones de parametros totales, orientado a razonamiento eficiente en tokens y a tareas agenticas de largo horizonte como uso de terminal, agentes personales e ingenieria de software.

El modelo resuelve el problema del "sobrepensamiento" (overthinking) en modelos de razonamiento: segun el autor, reduce el numero de tokens de pensamiento en un 63,4% y acelera la generacion 1,8 veces respecto al modelo base, manteniendo una perdida de precision inferior al 1% en el nivel xhigh. Ademas, incorpora post-entrenamiento especifico para codigo y flujos agenticos, y soporta entrada de imagen y texto (pipeline image-text-to-text).

Esta ficha corresponde a la version cuantizada en GGUF generada con llama.cpp, pensada para ejecutarse en runtimes compatibles como `llama-server`. El repositorio acumula 41.929 descargas y 80 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (~177.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; incluye variante GSQ-RCO GGUF en repositorio separado) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | ukisai/Swift-Qwen3.8-Flash-Next |
| Tamano del repositorio | 2643,8 GB |
| Pipeline | image-text-to-text |
| Acceso | gated (requiere solicitud) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next y emplea una arquitectura MoE con aproximadamente 177.000 millones de parametros totales. El numero de parametros activos por token no se detalla en la informacion disponible. La variante GGUF se genera con llama.cpp y admite cuantizacion con imatrix, segun las etiquetas del repositorio.

El entrenamiento de Swift 1.5 se centra en la eficiencia de razonamiento. Segun el autor, se identificaron los tokens asociados a sobrepensamiento patologico y se penalizaron sin atacar directamente la longitud del razonamiento, recuperando despues la precision mediante RL y OPD (on-policy distillation). El resultado son trazas de razonamiento mas cortas y, segun sus pruebas, menos errores de sobrepensamiento. El post-entrenamiento se adapto especificamente a codigo y trabajo agentico de largo horizonte (agentes personales, uso de terminal y desarrollo de software). El dataset de entrenamiento es publico (`ukisai/Qwen3.8-27B-multi-turn-agent-sft`), aunque el autor indica que no se usa tal cual, sino remuestreado y convertido en entornos de RL.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con trazas mas cortas que el modelo base.
- Generacion de codigo: el autor demuestra la creacion de un juego 3D completo a partir de un prompt en lenguaje natural.
- Capacidades agenticas: uso de terminal, agentes personales y tareas de ingenieria de software de largo horizonte, con evaluacion en Terminal-Bench 2.1.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Razonamiento multi-paso: implicitamente soportado por el modo de pensamiento y el enfoque agentico.

## Casos de uso

- Agentes de terminal automatizados: el modelo esta entrenado para uso de terminal y evaluado en Terminal-Bench 2.1, por lo que es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucles multi-paso.
- Ingenieria de software asistida: la reduccion de tokens de pensamiento y el post-entrenamiento en codigo permiten integrarlo en flujos de generacion y revision de codigo donde la latencia y el coste por token importan.
- Generacion de aplicaciones y prototipos jugables: como muestra el demo del autor, puede producir un juego 3D funcional a partir de una descripcion, util para prototipado rapido.
- Agentes personales multi-turno: el dataset de SFT de agente multi-turno sugiere uso en conversaciones largas con acciones encadenadas, aunque la longitud exacta de contexto no esta disponible.
- Despliegue local con llama.cpp: al distribuirse en GGUF, puede servirse con `llama-server` en infraestructura propia, util para entornos con requisitos de privacidad o sin acceso a APIs externas.
- Tareas que combinan imagen y texto: el pipeline image-text-to-text permite escenarios de analisis de capturas o documentos con instrucciones en lenguaje natural.
- Evaluacion comparativa de eficiencia de razonamiento: util para equipos de investigacion que estudian tecnicas de compresion de trazas de pensamiento frente al modelo base.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparando el checkpoint BF16 de Qwen3.8-Flash-Next con Swift 1.5 BF16, con columnas de puntuacion, tokens de pensamiento y mediana. Sin embargo, los valores numericos de esa tabla no estan incluidos en la informacion proporcionada. Los unicos datos cuantitativos disponibles son:

| Metrica | Valor |
|---|---|
| Reduccion de tokens de pensamiento | 63,4% |
| Aceleracion | 1,8x |
| Perdida de precision (xhigh) | <1% |
| Demo de generacion de juego (base) | 8 min 52 s |
| Demo de generacion de juego (Swift 1.5) | 4 min 56 s |

No se han publicado en la informacion disponible los resultados numericos por benchmark (MMLU, HumanEval, GSM8K, Terminal-Bench 2.1, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con ~177.000 millones de parametros totales, incluso en cuantizaciones agresivas de 4 bits el peso rondaria los 90 GB, por lo que la inferencia requeriria multiples GPU o memoria unificada de gran capacidad.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el despliegue completo exige configuraciones multi-GPU de clase centro de datos (A100/H100 o superiores) o cuantizaciones parciales con offload.
- GPU de consumo: no cabe en GPU de consumo individual en cuantizacion completa; seria necesario offload a RAM/SSD o cuantizaciones muy agresivas con rendimiento degradado.
- Opciones de despliegue: llama.cpp (`llama-server`) es el runtime indicado por el autor; tambien hay una variante GSQ-RCO GGUF en repositorio separado.
- Latencia y throughput: no disponibles; el autor reporta una aceleracion de 1,8x respecto al modelo base en sus pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-Flash-Next (GGUF) | ~177.000 M (MoE) | no disponible | Razonamiento eficiente en tokens, agentico | swift-open-license-1.0 (gated) | Hugging Face, GGUF |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | Razonamiento general | no disponible | Hugging Face |
| Swift 1.5 Qwen3.8-Flash-Next (BF16) | ~177.000 M (MoE) | no disponible | Checkpoint original sin cuantizar | swift-open-license-1.0 | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento numerico frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia `swift-open-license-1.0`: es una licencia propia del autor, no una licencia open source estandar; el uso comercial y empresarial requiere revisar los terminos y posiblemente licencia enterprise segun la model card.
- Acceso restringido (gated): es necesario solicitar acceso en el Hub antes de descargar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo de razonamiento, persiste el riesgo, aunque el autor afirma menos errores de sobrepensamiento.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita planificar despliegues con ventanas largas.
- Tamano del repositorio (2643,8 GB) y de los pesos: el despliegue completo es costoso en almacenamiento y memoria; las cuantizaciones GGUF reducen el requisito pero no se detallan los niveles disponibles.
- Los benchmarks completos no estan incluidos en la informacion disponible, por lo que las afirmaciones de rendimiento del autor no se pueden verificar con los datos proporcionados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Qwen3.8-Flash-Next original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Demo jugable: https://ukisai.com/swift-games/flash-next
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
