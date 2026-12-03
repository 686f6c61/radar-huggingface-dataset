# TokenBender/Apprentice-v0.5

## Resumen

Apprentice v0.5 es un modelo derivado de Qwen/Qwen3.8-27B (27B parámetros, arquitectura Qwen3) publicado por el usuario TokenBender. No se trata de un fine-tuning ni de un LoRA: el autor aplica una técnica propia denominada "Chantless capability extraction" para extraer un subconjunto de pesos del modelo base congelado y producir un GGUF de 10,96 GB. El objetivo declarado es corregir el "overthinking" (exceso de tokens de razonamiento y bucles de repetición) de Qwen3.8 sin sacrificar el rendimiento en tareas de código de horizonte largo.

La propuesta es relevante para despliegues en hardware de gama consumer: el autor afirma que el modelo corre en una GPU de 16 GB o en un MacBook de 24 GB con caché KV `f16` sin pérdida y 64K de contexto sobre `llama.cpp` estándar. El modelo base indicado es Qwen/Qwen3.8-27B, con un total real de 26.895.998.464 parámetros según los safetensors del repositorio.

La licencia es Apache 2.0 y el formato principal es GGUF para `llama.cpp`. No hay información publicada sobre composición del dataset de entrenamiento, idiomas soportados ni resultados numéricos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens recomendados en 16 GB; hasta 262.144 en GPUs de 40 GB+ (según model card) |
| Tipos de cuantizacion | GGUF (fichero publicado de 10,96 GB; nivel de cuantización exacto no especificado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-Apprentice-v0.5.gguf`); máscaras JSON de extracción (`chantless.mask/v3`) |
| Modelo base | Qwen/Qwen3.8-27B (revisión fijada `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) |
| Tamaño del repo | 11,0 GB |
| Descargas / likes | 539 / 3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B congelado y no emplea fine-tuning ni LoRA. Según la model card, el autor recopiló trayectorias de investigación personales durante 1,5 meses junto con trayectorias DeepSWE de acceso abierto, las anotó para identificar problemas recurrentes y aplicó "Chantless capability extraction" en dos etapas: una máscara de extracción (`chantless.mask/v3`) que define qué pesos del modelo base se conservan, y una máscara overlay de segunda etapa (`Apprentice v0.5 overlay`) con delta de tamaño `+0 B`. El resultado es un GGUF de 10,96 GB que, según el autor, mantiene las capacidades de código de horizonte largo del base mientras reduce el exceso de razonamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO (la técnica declarada no es entrenamiento supervisado convencional). El autor menciona decodificación especulativa opcional mediante un draft model DFlash2 (`z-lab/Qwen3.8-27B-DFlash2-GGUF`, cuantización Q8_0) con `--spec-type draft-dflash2` y `--spec-draft-n-max 11`, soportada en `llama.cpp` reciente. También se recomienda mantener la caché KV en `f16` (`-ctk f16 -ctv f16`) y no activar DRY ni penalizaciones de repetición, ya que el modelo suprime bucles de forma nativa.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con modo de pensamiento heredado del base Qwen3.8.
- Generación de código: el autor cita ejemplos de C++20 (ring buffer SPSC lock-free) y tareas de Terminal-Bench 2.1.
- Reducción declarada de "overthinking": menos tokens de pensamiento, menor tasa de "hesitation" y de "doom-loops" según las gráficas de la model card.
- Soporte de plantillas de chat vía `--jinja` en `llama.cpp`, con API compatible con OpenAI (`llama-server`).
- Compatibilidad con decodificación especulativa DFlash2 para acelerar la inferencia.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte explícito de tool calling / function calling: no documentado en la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en C++, Python y otros lenguajes sobre `llama.cpp` en una GPU de 16 GB, lo que permite integrarlo en un IDE o CLI sin depender de la nube.
- Agentes de terminal y tareas de horizonte largo: el autor valida el modelo en Terminal-Bench 2.1, por lo que encaja en flujos de agente que ejecutan comandos, leen salidas y corrigen errores de forma iterativa.
- Automatización de pipelines CI/CD: con la API compatible con OpenAI de `llama-server`, se puede desplegar como servicio interno para revisión de parches, generación de tests o resumen de fallos de build.
- Investigación reproducible: al publicar las máscaras de extracción y el SHA-256 del GGUF base, permite reconstruir el modelo desde Qwen3.8-27B con la CLI de Chantless y auditar qué pesos se han conservado.
- Despliegue en estaciones de trabajo con 24 GB (MacBook o RTX 4090): con contexto de 64K y caché KV `f16`, sirve para análisis de repositorios completos o documentos técnicos largos sin cuantización agresiva de la caché.
- Servicio de razonamiento con latencia controlada: al reducir el número de tokens de pensamiento, baja el coste por consulta en entornos con límite de throughput, manteniendo el modo de razonamiento del base.
- Experimentación con decodificación especulativa: en A100/H100 se puede combinar con el draft DFlash2 Q8_0 y ampliar el contexto hasta 262.144 tokens para tareas de agente de muy largo alcance.

## Benchmarks y rendimiento

La model card incluye gráficas (no tablas numéricas) de los siguientes conjuntos: "Anthropic Perf Take-Home Headliner", Terminal-Bench 2.1, un radar de overthinking, "Hesitation", "Thinking Length", "Doom-Loops" y "Clean Solves". No se proporcionan los valores numéricos en el texto disponible, por lo que no es posible reproducir una tabla de resultados.

No se han publicado resultados de benchmarks en la informacion disponible con cifras verificables (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: 10,96 GB para los pesos en el GGUF publicado; el autor indica que cabe en una GPU de 16 GB con contexto de 64K y caché KV `f16`.
- GPU recomendadas: RTX 4090 / 4080 de 16 GB o superior para 64K de contexto; A100 o H100 (40 GB+) para contexto de hasta 262.144 tokens y decodificación especulativa DFlash2.
- Consumer GPU: sí, en GPUs de 16 GB o más; también en MacBook de 24 GB de memoria unificada según el autor.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), descarga directa con `huggingface-cli` o `-hf TokenBender/Apprentice-v0.5` en builds recientes. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Parámetros de muestreo recomendados: `temp=0.6`, `top_p=0.95`, `top_k=20`, sin DRY ni penalización de repetición.
- Latencia y throughput: no disponibles. La decodificación especulativa DFlash2 se ofrece como opción de aceleración, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apprentice v0.5 (este) | 26,9B | 64K (hasta 256K en 40 GB+) | Apache 2.0 | GGUF | Derivado por extracción de Qwen3.8-27B; orientado a código y reducción de overthinking |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible en la información | No disponible en la información | Safetensors / GGUF F16 | Modelo original; Apprentice conserva su licencia Apache 2.0 |
| Otros derivados de Qwen3 de tamaño similar | No disponible | No disponible | No disponible | No disponible | No hay datos suficientes en la información proporcionada |

No se dispone de datos de benchmarks comparativos verificables frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Técnica no estándar: "Chantless capability extraction" no es un método de entrenamiento convencional; la eliminación selectiva de pesos puede degradar capacidades no evaluadas por el autor.
- Validación limitada: solo 3 likes y 539 descargas en el momento de la ficha; los resultados se presentan como gráficas sin cifras ni protocolo detallado.
- Sesgos: no documentados. Al heredar el base Qwen3.8, es previsible que arrastre sus sesgos, pero no hay análisis publicado.
- Alucinación: no se han publicado evaluaciones de factualidad; el ajuste contra el overthinking no garantiza menor tasa de alucinación.
- Idiomas: no se especifica qué idiomas conserva tras la extracción; conviene validar en el idioma de producción antes de desplegar.
- Tool calling: no está documentado; si el pipeline depende de function calling, hay que verificarlo empíricamente.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe cumplir su propia licencia; conviene revisar los términos del base antes de un despliegue comercial.
- Reproducibilidad: las máscaras y los SHA-256 publicados permiten auditar la extracción, pero el resultado depende de la versión de Chantless y de `llama.cpp` utilizada.
- Contexto: el límite de 262.144 tokens solo se declara viable en GPUs de 40 GB o más; en 16 GB hay que ceñirse a 64K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenBender/Apprentice-v0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta Chantless: https://github.com/DeusExperiments/chantless
- Draft model DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
