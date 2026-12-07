# tanmay891/tiny-aya-indicfin-sft

## Resumen

Tiny Aya IndicFinance Reasoner E1 es un adaptador LoRA sobre el modelo base CohereLabs/tiny-aya-global, desarrollado por el usuario tanmay891 en el contexto del proyecto IndicFinance Reasoner. Se trata de una etapa intermedia de un pipeline de entrenamiento por fases cuyo objetivo es resolver problemas de matemáticas financieras indias en inglés, hindi e hinglish, emitiendo una línea `calc:` re-ejecutable y una respuesta final en formato `\boxed{}` o `\boxed{INSUFFICIENT}` cuando los datos son insuficientes.

El adaptador corresponde a la etapa 1 (curriculum SFT sobre los niveles 1 y 2, incluyendo problemas sin respuesta posible), entrenado sobre 2.583 filas durante una época con learning rate 1e-4 y pérdida solo sobre la completion. Según la model card, es la mejor etapa SFT sobre el conjunto de desarrollo, pero no es el modelo final: el autor remite a tanmay891/tiny-aya-indicfin-grpo-run3 para el sistema completo, incluyendo el prompt de sistema obligatorio, la tabla de resultados y las limitaciones.

La relevancia de esta ficha es acotada: se trata de un adaptador de 0,3 GB con licencia CC-BY-NC-4.0 (no comercial), pensado para investigación en razonamiento matemático-financiero multilingüe con recompensas verificables, no para despliegue en producción. Los datos de benchmarks publicados en la model card son limitados y se refieren a métricas internas del proyecto, no a benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer CohereLabs/tiny-aya-global |
| Parametros totales | no disponible (adaptador de 0,3 GB; parámetros del base no especificados en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | en, hi (según la model card; incluye hinglish en los datos) |
| Licencia | CC-BY-NC-4.0 (licencia de Tiny Aya + política de uso aceptable de Cohere) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA sobre el modelo base CohereLabs/tiny-aya-global, un transformer de la familia Aya de Cohere Labs. El entrenamiento combina QLoRA y SFT con curriculum: la etapa 1 cubre los niveles de dificultad 1 y 2, incluyendo problemas sin respuesta posible (unanswerable), con 2.583 filas, una época, learning rate 1e-4 y pérdida calculada solo sobre la completion (completion-only loss). Las soluciones de entrenamiento fueron generadas por código y verificadas por un verificador automático, lo que encaja con el paradigma de recompensas verificables (RLVR) que el autor emplea en etapas posteriores con GRPO.

La innovación principal del proyecto es el formato de salida: el modelo debe emitir una línea `calc:` que pueda re-ejecutarse para comprobar el cálculo, más una respuesta final en `\boxed{}`, o `\boxed{INSUFFICIENT}` cuando faltan datos. Este diseño permite verificación automática de la cadena de cálculo, algo poco habitual en adaptadores de razonamiento financiero. La model card no detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Razonamiento matemático-financiero sobre moneda india (cálculos con rupias, tipos de interés, conversiones y operaciones financieras básicas).
- Generación de una línea `calc:` re-ejecutable que permite verificar el cálculo de forma automática.
- Emisión de respuestas finales en formato `\boxed{}` y abstención explícita con `\boxed{INSUFFICIENT}` cuando los datos son insuficientes.
- Capacidad de abstención entrenada (abstain recall del 91,2 % en el conjunto de test del proyecto).
- Soporte multilingüe limitado a inglés, hindi e hinglish.
- Generación de texto conversacional (pipeline text-generation).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Investigación en razonamiento matemático verificable: el adaptador sirve como etapa base para estudiar cómo el curriculum SFT afecta a la capacidad de abstención y al formato de salida verificable, antes de aplicar GRPO.
- Evaluación de técnicas de recompensas verificables: la línea `calc:` permite construir verificadores automáticos que comprueben la corrección del cálculo sin intervención humana, útil en experimentos de RLVR.
- Prototipado de asistentes financieros en hindi e inglés: para entornos de investigación donde se quiera probar la resolución de problemas de dinero indio con trazabilidad del cálculo.
- Estudio de abstención en modelos pequeños: con un abstain recall del 91,2 %, es un caso útil para analizar cómo un modelo pequeño aprende a decir "no hay datos suficientes" en lugar de alucinar.
- Base para fine-tuning posterior: al ser un adaptador PEFT, puede combinarse con otras etapas del pipeline (por ejemplo, la etapa GRPO del mismo autor) o reutilizarse sobre el mismo modelo base.
- Docencia y experimentación con PEFT: el reducido tamaño del adaptador (0,3 GB) facilita su carga en entornos docentes o de laboratorio con recursos limitados.
- Análisis de sesgos lingüísticos en hinglish: permite estudiar cómo se comporta un modelo pequeño ante mezcla de código hindi-inglés en dominios numéricos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas internas del proyecto, no benchmarks estándar:

| Metrica | Este adaptador (E1) | Base tiny-aya-global |
|---|---|---|
| test_infamily | 21,6 % | 11,3 % |
| model+calculator | 84,9 % | 12,4 % |
| held-out | 9,3 % | 11,3 % |
| abstain recall | 91,2 % | 8,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,3 GB y debe cargarse junto con el modelo base tiny-aya-global, cuyos requisitos de VRAM no se detallan en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño del modelo base, no especificado.
- Opciones de despliegue: al ser un adaptador PEFT con safetensors, es compatible con el ecosistema Hugging Face Transformers y PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría. El modelo base (CohereLabs/tiny-aya-global) y el modelo final del mismo proyecto (tanmay891/tiny-aya-indicfin-grpo-run3) son las referencias naturales, pero no se aportan sus especificaciones completas ni resultados comparables en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-aya-indicfin-sft (este) | no disponible | no disponible | CC-BY-NC-4.0 | Hugging Face |
| tiny-aya-indicfin-grpo-run3 | no disponible | no disponible | no disponible | Hugging Face |
| CohereLabs/tiny-aya-global | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial. Además, se aplica la política de uso aceptable de Cohere sobre el modelo base.
- No es el modelo final del proyecto: el autor remite explícitamente a tiny-aya-indicfin-grpo-run3 para el sistema completo y su prompt de sistema obligatorio.
- El prompt de sistema es obligatorio para el uso previsto; sin él, el comportamiento del modelo puede degradarse.
- Rendimiento limitado en el conjunto held-out (9,3 %), lo que indica escasa generalización fuera de la distribución de entrenamiento.
- Riesgo de alucinación en cálculos financieros: aunque el formato `calc:` facilita la verificación, el modelo puede emitir cálculos incorrectos que deben comprobarse con un verificador externo.
- Cobertura lingüística restringida a inglés, hindi e hinglish; no se documentan otros idiomas.
- No es asesoramiento financiero; la model card lo indica explícitamente.
- Al ser un adaptador LoRA, requiere cargar el modelo base, lo que añade dependencias y consumo de recursos no cuantificados.
- No se documentan sesgos específicos, pero al entrenarse sobre datos financieros indios puede heredar sesgos del dataset y del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/tanmay891/tiny-aya-indicfin-sft
- Modelo final del proyecto: https://huggingface.co/tanmay891/tiny-aya-indicfin-grpo-run3
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset: https://huggingface.co/datasets/tanmay891/indicfin-data
- Repositorio de código: https://github.com/tanmay-srivastav4/indic_finance
