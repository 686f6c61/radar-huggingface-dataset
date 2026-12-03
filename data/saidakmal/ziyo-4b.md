# Saidakmal/Ziyo-4B

## Resumen

Ziyo-4B es un modelo de lenguaje especializado en uzbeko (escritura latina) desarrollado por Saidakmal, obtenido mediante ajuste fino del modelo base Qwen3.5-4B. Con 4.205.751.296 parámetros totales, el modelo parte de la arquitectura transformer de Qwen3.5 y se ha adaptado al uzbeko mediante un proceso en tres fases: preentrenamiento continuado sobre aproximadamente 60.000 millones de tokens, ajuste supervisado (SFT) con instrucciones en uzbeko y aprendizaje por refuerzo con GRPO.

El modelo resuelve el problema de la baja cobertura del uzbeko en los LLM generalistas: el Qwen3.5-4B original obtiene un 40,0% en UzLiB y un 23,8% en MMLU uzbeko, mientras que Ziyo-4B alcanza el 75,2% y el 52,2% respectivamente. La puntuación ponderada normalizada del modelo (0,662) supera tanto a NeuronAI-4B (0,643) como al Qwen3.5-4B base (0,542) bajo el mismo protocolo de evaluación.

Es relevante ahora porque demuestra que un ajuste fino bien ejecutado sobre un modelo de 4B puede superar a alternativas especializadas del mismo tamaño en tareas de uzbeko, manteniendo licencia Apache 2.0 y un tamaño de repositorio de 8,4 GB que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | uzbeko (latino), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ziyo-4B hereda la arquitectura transformer de Qwen3.5-4B y se entrena en tres etapas. La primera es un preentrenamiento continuado sobre aproximadamente 60.000 millones de tokens, presumiblemente con fuerte presencia de corpus en uzbeko para reforzar la representación del idioma. La segunda etapa es SFT sobre instrucciones en uzbeko que cubren razonamiento, traducción, chat y seguimiento de instrucciones. La tercera etapa aplica aprendizaje por refuerzo con GRPO, una variante de optimización de política proximal que no requiere modelo crítico separado.

Una innovación destacable es la conservación del modo de razonamiento (thinking) del modelo base, activable mediante `enable_thinking=True`. En la evaluación IdrockBench, el modo thinking mejora el compuesto de 28,03 a 30,54, aunque degrada ligeramente tareas como traducción e ifeval. El modelo es compatible con vLLM (incluido `--reasoning-parser qwen3`) y con sglang, lo que facilita su despliegue en producción.

## Capacidades

- Generación de texto conversacional en uzbeko e inglés, con soporte de plantilla de chat.
- Razonamiento en modo thinking (etiquetas think) y modo directo sin razonamiento.
- Traducción bidireccional en→uz y uz→en con calidad medida por COMET (0,910 y 0,881 respectivamente).
- Comprensión lectora y conocimiento en uzbeko (UzLiB 75,2%, MMLU uzbeko 52,2%).
- Seguimiento de instrucciones en uzbeko (ifeval_uz 55,96 sin thinking).
- Análisis de sentimiento en uzbeko (92,3% de precisión).
- Resolución de adivinanzas y refranes uzbekos (zarbulmasal 57,40 en formato de opción múltiple).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Atención al cliente en uzbeko: el modelo gestiona conversaciones multi-turno con plantilla de chat y responde en registro conversacional, adecuado para bots de soporte en empresas que operan en Uzbekistán.
- Traducción profesional en→uz y uz→en: con COMET de 0,910 y 0,881, es apto para localización de documentación, webs y contenidos editoriales, superando al Qwen3.5-4B base en ambas direcciones.
- Procesamiento de noticias y análisis de sentimiento: la precisión del 92,3% en sentimiento permite monitorizar opinión pública en medios uzbekos y clasificar reseñas o comentarios a escala.
- Generación de contenido educativo: con 52,2% en MMLU uzbeko y 75,2% en UzLiB, puede redactar material didáctico, resúmenes y preguntas de examen en uzbeko para plataformas educativas.
- Preparación de exámenes de acceso (DTM): el modo thinking eleva la puntuación DTM de 39,04 a 49,19, útil para tutores automáticos que explican razonamientos paso a paso a estudiantes uzbekos.
- Traducción y explicación de refranes y adivinanzas: la puntuación de 57,40 en zarbulmasal_mc (frente a 37,46 del base) lo hace adecuado para aplicaciones culturales y de preservación del patrimonio oral uzbeko.
- Asistente de escritura y corrección en uzbeko: el seguimiento de instrucciones (ifeval_uz 55,96) permite usarlo para reescritura, resumen y adaptación de tono en textos uzbekos.

## Benchmarks y rendimiento

Resultados bajo el protocolo NeuronAI-4B (chat template, `enable_thinking=False`, decodificación greedy, salidas cortas, parsing estricto):

| Benchmark | Metrica | Peso | Ziyo-4B | NeuronAI-4B | Qwen3.5-4B |
|---|---|---:|---:|---:|---:|
| UzLiB | accuracy | 0,20 | 75,2% | 61,5% | 40,0% |
| TUMLU-Uzbek | accuracy | 0,20 | 41,7% | 34,1% | 34,9% |
| FLORES en→uz | COMET | 0,15 | 0,910 | 0,889 | 0,851 |
| Uzbek news | accuracy | 0,10 | 64,9% | 78,3% | 66,4% |
| MMLU English | accuracy | 0,10 | 51,2% | 62,8% | 61,9% |
| MMLU Uzbek | accuracy | 0,10 | 52,2% | 54,1% | 23,8% |
| FLORES uz→en | COMET | 0,05 | 0,881 | 0,868 | 0,861 |
| Uzbek sentiment | accuracy | 0,05 | 92,3% | 96,1% | 84,8% |
| Puntuacion ponderada normalizada | | 1,00 | 0,662 | 0,643 | 0,542 |

Resultados en IdrockBench v2.0.0 (vLLM, bf16, temperatura 0; ejecución no oficial):

| Tarea | Ziyo-4B sin thinking | Ziyo-4B thinking | Qwen3.5-4B sin thinking |
|---|---:|---:|---:|
| DTM (examen de acceso, 4 opciones) | 39,04 | 49,19 | 36,08 |
| reasoning_uz (puzles lógicos) | 9,72 | 16,13 | 36,75 |
| translation_uz (FLORES, chrF++) | 53,69 | 52,96 | 41,94 |
| ifeval_uz | 55,96 | 55,25 | 51,01 |
| zarbulmasal (adivinanzas, respuesta libre) | 11,78 | 11,62 | 0,30 |
| zarbulmasal_mc (adivinanzas, 4 opciones) | 57,40 | 57,01 | 37,46 |
| Compuesto (media normalizada por azar) | 28,03 | 30,54 | 26,62 |

Referencia de compuestos en la clasificación IdrockBench: Qwen3.5 9B 30,67, Gemma 4 E4B 29,47, Qwen3.5 4B (Q4_K_M) 22,37.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 12-16 GB para inferencia cómoda.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB de pesos, viable en GPUs de 8 GB.
- GPUs recomendadas: A100, H100 o L40S para producción en bf16; RTX 4090 (24 GB) para desarrollo y despliegue en bf16 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización 4 bits, en RTX 3060/4060 de 8 GB.
- Opciones de despliegue: vLLM (con `--reasoning-parser qwen3` para modo thinking), sglang, transformers; llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UzLiB | MMLU uzbeko | Compuesto IdrockBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Ziyo-4B | 4,2B | no disponible | 75,2% | 52,2% | 30,54 (thinking) | Apache 2.0 | Hugging Face |
| NeuronAI-4B | no disponible | no disponible | 61,5% | 54,1% | no disponible | no disponible | no disponible |
| Qwen3.5-4B | 4B | no disponible | 40,0% | 23,8% | 26,62 | no disponible | Hugging Face |
| Gemma 4 E4B | no disponible | no disponible | no disponible | no disponible | 29,47 | no disponible | no disponible |

Ziyo-4B lidera en UzLiB y traducción, mientras que NeuronAI-4B mantiene ventaja en MMLU uzbeko (54,1% frente a 52,2%), noticias uzbekas (78,3% frente a 64,9%) y sentimiento (96,1% frente a 92,3%). Frente al base Qwen3.5-4B, la mejora es sustancial en todas las tareas de uzbeko salvo en reasoning_uz, donde el base obtiene 36,75 frente a 16,13 en modo thinking.

## Limitaciones y advertencias

- Debilidad conocida en razonamiento lógico (reasoning_uz): 9,72 sin thinking y 16,13 con thinking, cerca del nivel de azar (15,6) y muy por debajo del base (36,75); el modelo no descompone puzles tipo cebra paso a paso y a menudo rompe el formato `<solution>A, B, C</solution>`.
- Rendimiento inferior en inglés: MMLU English 51,2% frente a 62,8% de NeuronAI-4B y 61,9% del base, lo que sugiere cierto olvido catastrófico en capacidades inglesas.
- Caída en noticias uzbekas: 64,9% frente a 78,3% de NeuronAI-4B, lo que indica menor robustez en comprensión de actualidad.
- En modo thinking, el 7,2% de las respuestas DTM alcanzan el límite de tokens y son excluidas por el harness; contarlas como incorrectas daría aproximadamente 45,6 en lugar de 49,19.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM de 4B, puede generar hechos incorrectos, especialmente fuera de dominio uzbeko.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene verificar.
- Los resultados de IdrockBench son una ejecución no oficial; la clasificación oficial no lista Ziyo-4B todavía.
- Longitud de contexto no documentada, lo que limita la planificación de cargas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saidakmal/Ziyo-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio IdrockBench: https://github.com/idrock-ai/IdrockBench
- Clasificación IdrockBench: https://eval.idrock.uz/#leaderboard
- Modelo de referencia NeuronAI-4B: no disponible
