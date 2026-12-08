# tanmay891/tiny-aya-indicfin-grpo

## Resumen

Tiny Aya IndicFinance Reasoner (run 1) es un adaptador LoRA entrenado sobre el modelo base CohereLabs/tiny-aya-global, desarrollado por el usuario tanmay891 en el marco del proyecto IndicFinance Reasoner. El adaptador está especializado en la resolución de problemas aritméticos de finanzas personales indias (matemáticas con rupias) en inglés, hindi e hinglish, con un formato de salida muy específico que incluye una línea `calc:` re-ejecutable y una respuesta final envuelta en `\boxed{}` o `\boxed{INSUFFICIENT}` cuando los datos son insuficientes.

El modelo se entrena mediante una variante de GRPO denominada VeRC-GRPO (verifiable-rewards con curriculum inverso), con recompensas descompuestas en corrección, formato, validez de la línea de cálculo, proceso y idioma. Se trata de un sistema intermedio: según la propia model card, está superado por las ejecuciones run 2 y run 3, siendo esta última (tanmay891/tiny-aya-indicfin-grpo-run3) el modelo final recomendado del proyecto.

Es relevante como ejemplo de aplicación de RL con recompensas verificables (RLVR) sobre un modelo pequeño multilingüe, orientado a un dominio vertical concreto (finanzas personales en el contexto indio) y con énfasis en la trazabilidad del razonamiento aritmético mediante líneas de cálculo re-ejecutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer decoder-only (base: CohereLabs/tiny-aya-global) |
| Parametros totales | no disponible (adaptador; el modelo base tiny-aya-global no se detalla en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; QLoRA sugiere entrenamiento con cuantizacion del base) |
| Idiomas soportados | en, hi (y hinglish segun la model card) |
| Licencia | cc-by-nc-4.0 (licencia de Tiny Aya + politica de uso aceptable de Cohere) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global, un transformer decoder-only multilingüe de la familia Aya de Cohere Labs. El ajuste se realiza con LoRA/QLoRA y se entrena con GRPO (Group Relative Policy Optimization) en su variante VeRC-GRPO, con 4 generaciones por prompt, beta 0 y tres fases (A/B/C) de 30, 40 y 80 pasos respectivamente, partiendo de una ejecución previa (E1). Las recompensas son verificables y se descomponen en cinco componentes: corrección de la respuesta, formato (incluyendo `\boxed{}` y línea `calc:`), validez de la línea de cálculo, calidad del proceso de razonamiento y adecuación del idioma.

El dataset de entrenamiento es tanmay891/indicfin-data, centrado en problemas de matemáticas financieras indias. La innovación principal es el uso de recompensas verificables con curriculum inverso (reverse-curriculum) para forzar un formato de salida re-ejecutable y auditable, lo que permite validar automáticamente la aritmética intermedia del modelo. El repositorio contiene únicamente el adaptador (0,3 GB), no los pesos completos del modelo base.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a finanzas personales indias (rupías, tipos de interés, presupuestos, conversiones).
- Producción de una línea `calc:` re-ejecutable que permite auditar el cálculo intermedio.
- Formato de respuesta estructurado con `\boxed{}` para la respuesta final y `\boxed{INSUFFICIENT}` cuando faltan datos.
- Soporte multilingüe limitado a inglés, hindi e hinglish.
- Razonamiento de tipo chain-of-thought implícito en el proceso evaluado por la recompensa de proceso (no se documenta un modo thinking explícito).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente educativo de matemáticas financieras en hindi e inglés: el modelo puede resolver problemas de interés simple y compuesto, descuentos y presupuestos mostrando la línea `calc:` para que el estudiante verifique el cálculo paso a paso.
- Generación de ejercicios con solución verificable: la línea `calc:` re-ejecutable permite a un pipeline docente comprobar automáticamente la corrección de cada problema generado antes de mostrarlo al alumno.
- Prototipado de chatbots financieros para el mercado indio: útil para experimentar con respuestas en hinglish sobre cálculos cotidianos (división de facturas, EMI, conversiones), siempre con revisión humana.
- Investigación en RLVR: sirve como caso de estudio reproducible de GRPO con recompensas descompuestas y curriculum inverso sobre un modelo pequeño multilingüe.
- Evaluación de robustez aritmética multilingüe: permite comparar el rendimiento del modelo en inglés frente a hindi e hinglish en tareas de cálculo con moneda.
- Filtrado de datos sintéticos: el formato `\boxed{INSUFFICIENT}` facilita detectar problemas mal planteados y descartarlos en la generación de datasets financieros.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del conjunto de desarrollo y selección:

| Conjunto | VeRC-GRPO run 1 | SFT (referencia) |
|---|---|---|
| dev | 32,0 % | 27,3 % |
| select | 40,9 % | 40,7 % (no significativo) |

No se han publicado resultados en el conjunto de test ni comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; los requisitos reales dependen del modelo base tiny-aya-global, cuyas dimensiones no se detallan en la información.
- Al ser un adaptador LoRA sobre un modelo "tiny", es plausible su despliegue en GPU de consumo (RTX 3060/4060/4090), aunque no se confirma en la información.
- Opciones de despliegue: carga mediante PEFT sobre transformers; compatible con vLLM, TGI o llama.cpp solo si el modelo base y la fusión del adaptador lo permiten (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| tiny-aya-indicfin-grpo (este) | adaptador LoRA | no disponible | RLVR financiero en/hi | cc-by-nc-4.0 |
| tiny-aya-indicfin-grpo-run3 | adaptador LoRA | no disponible | Versión final del proyecto | cc-by-nc-4.0 |
| tiny-aya-global (base) | no disponible | no disponible | Multilingüe general | licencia Aya |
| Modelos financieros pequeños (p. ej. FinGPT) | variable | variable | Dominio financiero general | variable |

No se dispone de datos de rendimiento comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo superado: la propia model card indica que run 2 y run 3 lo reemplazan; run 3 es el modelo final del proyecto.
- Requiere un system prompt específico para funcionar correctamente (según la card de run 3).
- Licencia CC-BY-NC-4.0: prohibido el uso comercial; además se aplica la política de uso aceptable de Cohere.
- No es asesoramiento financiero; las respuestas pueden contener errores aritméticos o de interpretación.
- Cobertura lingüística limitada a inglés, hindi e hinglish; no se documenta comportamiento en otras lenguas.
- Riesgo de alucinación en problemas mal especificados o fuera del dominio financiero indio; el formato `\boxed{INSUFFICIENT}` mitiga parcialmente este riesgo.
- Sin evaluación en test ni benchmarks estándar (MMLU, GSM8K), lo que dificulta la comparación objetiva.
- Tamaño del modelo base reducido ("tiny"), lo que limita su capacidad de razonamiento en problemas complejos.

## Enlaces

- Hugging Face: https://huggingface.co/tanmay891/tiny-aya-indicfin-grpo
- Modelo final (run 3): https://huggingface.co/tanmay891/tiny-aya-indicfin-grpo-run3
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset: https://huggingface.co/datasets/tanmay891/indicfin-data
- Código: https://github.com/tanmay-srivastav4/indic_finance
