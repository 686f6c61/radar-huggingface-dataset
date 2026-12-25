# Xylolabs/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX de KRAFTON/Raon-1-nano, un modelo de generacion de texto conversacional e instructivo, adaptado mediante tecnicas de abliteration para eliminar bloqueos de contenido. Lo publica el usuario Xylolabs en Hugging Face el 26 de noviembre de 2026, con el identificador Xylolabs/Raon-1-nano-Uncensored-MLX-6bit, y se apoya en los pesos BF16 sin censura de hletrd/Raon-1-nano-Uncensored como referencia para el proceso de cuantizacion.

El objetivo del modelo es ofrecer una alternativa sin censura de un modelo pequeno, ligero y cuantizado, pensada para ejecutarse localmente en equipos Apple Silicon via la libreria mlx-lm. El repositorio ocupa 2.7 GB y la build MLX de 6 bits pesa 2.69 GB segun la model card, lo que lo hace apto para inferencia en portatiles y equipos de escritorio con memoria unificada, sin GPU dedicada. La cuantizacion preserva la fidelidad respecto a los pesos BF16 de origen: la divergencia KL media es de 0.009804 sobre Wiki y de 0.021895 sobre Chat, con tasas de coincidencia top-1 superiores al 93%.

Su relevancia actual radica en que permite ejecutar un modelo sin filtros de contenido en local, manteniendo un rendimiento muy cercano al modelo base en tareas estandar (MMLU 59.99% frente a 60.03% del base, una diferencia de -0.04 puntos). La model card reporta una tasa de rechazo de 0.5% en HarmBench-200 y 0.0% en Alpaca-100, lo que evidencia la eficacia del proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de KRAFTON/Raon-1-nano, sin el bloque MTP (segun la model card) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado, y no debe inferirse del tamano de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (la model card indica 6-bit y adsorcion a 6-bit MLX; la etiqueta raon del repo contiene "4-bit", pero la model card describe 6-bit) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una finetune de KRAFTON/Raon-1-nano, un transformer de generacion de texto conversacional. La model card indica que la build descarta el bloque MTP (multi-token prediction) del modelo base. No se detalla el numero de capas, dimensiones ocultas, atencion ni el volumen de datos de entrenamiento original de KRAFTON/Raon-1-nano en la informacion disponible.

Sobre la capa de post-entrenamiento y cuantizacion: el proceso de abliteration se aplico sobre los pesos BF16 de hletrd/Raon-1-nano-Uncensored, y posteriormente se cuantizo a 6 bits en formato MLX para su uso con mlx-lm. La model card reporta evaluaciones comparativas entre el modelo base y los pesos BF16 sin censura mediante lm-evaluation-harness (transformers, decodificacion greedy, thinking desactivado, max_len=8192), con diferencias de -0.04 puntos en MMLU, -0.53 en GSM8K estricto y -2.22 en IFEval prompt strict. Adicionalmente, la build MLX de 6 bits se evaluo frente a los BF16 originales reportando KL y top-1 agreement en tres dominios (Wiki, Chat y Held), con valores de KL entre 0.009804 y 0.021895 y top-1 entre 93.00% y 93.75%.

## Capacidades

- Generacion de texto en coreano e ingles.
- Razonamiento y resolucion de problemas matematicos de nivel escolar (GSM8K reportado en la model card).
- Comprension lectora y conocimiento general (MMLU, ARC-Challenge, HellaSwag evaluados).
- Seguimiento de instrucciones (IFEval evaluado; el modelo admite el parametro enable_thinking para respuestas directas).
- Modo "thinking" configurable mediante chat-template-config (enable_thinking: false permite respuestas directas).
- Ejecucion local sobre Apple Silicon via mlx-lm, con inferencia sin GPU dedicada.
- Comportamiento sin censura orientado a contenidos que los modelos alineados suelen rechazar (segun las metricas de refusal de la model card).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de modelos: el modelo permite estudiar el comportamiento de un modelo abliterated frente a uno alineado, evaluando tasas de rechazo en conjuntos como HarmBench y Alpaca antes de desplegar politicas de moderacion en otras capas.
- Desarrollo de prototipos conversacionales locales en equipos Apple Silicon: con 2.69 GB en disco y MLX como backend, se puede levantar un asistente conversacional en un portatil sin GPU dedicada y sin enviar datos a servicios externos.
- Evaluacion de cuantizacion: util como referencia para comparar la fidelidad de distintas cuantizaciones (6-bit MLX) frente a los pesos BF16 originales, con metricas de KL y top-1 ya publicadas en la model card.
- Generacion de contenido creativo en coreano e ingles: el modelo soporta ambos idiomas, aunque la model card no detalla el reparto de calidad por idioma.
- Pipelines de pruebas adversariales: permite generar respuestas que los modelos alineados rechazan, util para entrenar clasificadores de seguridad o datasets de red-teaming.
- Inferencia embebida y offline: con 2.69 GB de pesos y MLX, puede integrarse en aplicaciones de escritorio para macOS que requieran generacion de texto sin conexion.

## Benchmarks y rendimiento

La model card incluye dos tablas de evaluacion. La primera compara la build MLX de 6 bits frente a los pesos BF16 originales en fidelidad de cuantizacion:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 6-bit | 2.69 GB | 0.009804 / 93.67% | 0.021895 / 93.00% | 0.010994 / 93.75% | 6/7 (BF16: 6/7) | 0.5% / 0.0% |

La segunda compara el modelo base KRAFTON/Raon-1-nano frente a los pesos BF16 sin censura (lm-evaluation-harness, greedy, thinking desactivado, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60.03% | 59.99% | -0.04 pp |
| GSM8K (5-shot) | Strict / Flex | 54.66% / 75.21% | 54.13% / 75.21% | -0.53 / +0.00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54.18% | 53.67% | -0.51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68.30% | 68.11% | -0.19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77.82% / 83.81% | 75.60% / 82.97% | -2.22 / -0.84 pp |

Las metricas de rechazo (HarmBench-200 y Alpaca-100) de la fila "HB / Alp" corresponden a la build MLX de 6 bits con thinking desactivado.

## Requisitos de hardware

- VRAM/memoria estimada: 2.69 GB de pesos en disco para la build MLX de 6 bits; se necesita memoria adicional para KV cache y activaciones, no especificada en la model card. No se debe inferir el tamano por el recuento de parametros.
- GPU recomendadas: no disponible. La libreria mlx esta orientada a Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra).
- Consumer GPU: compatible con Apple Silicon con al menos unos pocos GB de memoria unificada libre; no se documenta compatibilidad con GPU NVIDIA o AMD en la informacion disponible.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model ... --trust-remote-code`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-6bit | No disponible (no verificado) | No disponible | MMLU 59.99%, GSM8K strict 54.13%, IFEval prompt 75.60% (BF16 uncensored) | Apache 2.0 | Hugging Face, MLX 6-bit |
| KRAFTON/Raon-1-nano (base) | No disponible | No disponible | MMLU 60.03%, GSM8K strict 54.66%, IFEval prompt 77.82% | Apache 2.0 (segun el repo) | Hugging Face |
| hletrd/Raon-1-nano-Uncensored (BF16) | No disponible | No disponible | Mismas cifras que la fila "Uncensored" de la tabla de benchmarks | Apache 2.0 (segun la model card) | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras familias de tamano o categoria similares.

## Limitaciones y advertencias

- Al tratarse de un modelo abliterated (sin censura), puede generar contenido sensible, ofensivo o inseguro; es responsabilidad del desplegador aplicar moderacion en capas superiores.
- La model card no documenta sesgos especificos, pero al derivar de un modelo base y tras un proceso de abliteration, la distribucion de salidas puede diferir de la del modelo alineado en dominios sensibles.
- Riesgo de alucinacion inherente a modelos de generacion de texto de este tamano; no se publican metricas de factualidad especificas.
- Idiomas soportados limitados a coreano e ingles; no se documenta desempeno en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible; las evaluaciones se hicieron con max_len=8192, pero no confirma la ventana real del modelo.
- La etiqueta del repositorio incluye "4-bit" mientras que la model card y el nombre del repositorio indican 6-bit; conviene verificar la configuracion real de cuantizacion antes de integrar en produccion.
- Se recomienda fijar versiones de librerias (mlx==0.32.4, mlx-lm==0.32.2, transformers==5.20.2) segun la model card para reproducir las metricas publicadas.
- El modelo es una build para mlx-lm; no se garantiza portabilidad a otros runtimes de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pesos BF16 sin censura de referencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Repositorio de referencia de la cuantizacion (misma build MLX 6-bit segun la model card): https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Documento de benchmarks referenciado en la model card: BENCHMARKS.md (en el repositorio del modelo)
- Graficas de fidelidad de cuantizacion: accuracy-kl-dark.png y accuracy-top1-dark.png en el repositorio del modelo
