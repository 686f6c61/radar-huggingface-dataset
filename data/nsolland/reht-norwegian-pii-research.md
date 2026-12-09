# nsolland/reht-norwegian-pii-research

## Resumen

REHT Norwegian PII classifier pair es un artefacto de investigación publicado por el usuario nsolland en Hugging Face, consistente en dos clasificadores de tokens de perceptrón promediado (averaged perceptron) entrenados desde cero para la detección de información personal identificable (PII) en noruego bokmål. No se trata de un modelo de lenguaje ni de un checkpoint de Transformers, sino de un par de clasificadores lineales con características hasheadas deterministas que operan localmente en CPU sin dependencia de servicios remotos.

El modelo aborda un problema concreto: la identificación de entidades PII en textos clínicos sintéticos noruegos, un dominio donde la desidentificación automática es crítica por motivos regulatorios y de privacidad. Se entrenó sobre dos mitades disjuntas de 910 registros sintéticos del corpus UNN-SPKI (NLDL2024), con 10 etiquetas y 32.768 dimensiones de características por etiqueta y clasificador.

Su relevancia es limitada y experimental: el propio autor lo declara explícitamente como artefacto de investigación sin licencia declarada, con derechos de redistribución del dataset y de los pesos derivados sin aclarar. La disponibilidad pública no establece permiso de uso downstream. Es relevante únicamente como referencia metodológica para investigadores que trabajen en desidentificación de textos clínicos en lenguas nórdicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Par de clasificadores de tokens de perceptrón promediado (averaged perceptron), no transformer |
| Parametros totales | No disponible (pesos en JSON de 1.421.402 bytes; gzip 155.541 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (pesos JSON, sin cuantización) |
| Idiomas soportados | Noruego bokmål (nb); nynorsk no verificado |
| Licencia | No disponible (sin licencia declarada; el autor advierte que la disponibilidad pública no otorga permiso de uso) |
| Formato de pesos | JSON (weights.json.gz) con scripts JavaScript (journal-features.mjs, predict.mjs) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo de lenguaje: son dos clasificadores de tokens independientes basados en perceptrón promediado, ajustados por separado sobre mitades disjuntas de 910 registros sintéticos del corpus clínico noruego UNN (NLDL2024). Cada clasificador emplea características hasheadas deterministas con 32.768 dimensiones por etiqueta y 10 etiquetas de salida. El artefacto original pesa 1.421.402 bytes en JSON y 155.541 bytes comprimido en gzip, lo que refleja un modelo extremadamente ligero.

El entrenamiento se realizó desde cero sobre datos sintéticos, sin RLHF ni DPO. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de los 910 registros sintéticos. La inferencia es local en CPU mediante Node.js 22 o superior, ejecutando `predict.mjs` sobre los pesos descargados. No se incluye el motor de investigación completo de REHT, que es el que alcanza los mejores resultados en la evaluación pareada.

## Capacidades

- Clasificación de tokens para detección de PII en noruego bokmål (10 etiquetas).
- Identificación de entidades como nombres, teléfonos y otras categorías PII en textos sintéticos clínicos.
- Inferencia local en CPU sin dependencia de servicios remotos ni GPU.
- Salida de offsets de tokens en UTF-16 y predicciones no-O por cada clasificador.
- No incluye enmascaramiento, puerta de riesgo ni transferencia automática.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de generación de texto, código, matemáticas, visión ni audio.
- Multilingüismo limitado a noruego bokmål; nynorsk sin verificar.

## Casos de uso

- Investigación en desidentificación clínica: uso como referencia metodológica para comparar enfoques de detección de PII en corpus sintéticos noruegos, dado que el autor publica la metodología de evaluación agregada en el repositorio reht-privacy-shield.
- Evaluación de pipelines de anonimización: el clasificador puede emplearse para medir cobertura de detección de spans PII frente a adaptadores existentes como Rampart, aunque no sustituye a un sistema de anonimización completo.
- Prototipado local sin GPU: al ejecutarse en CPU con Node.js 22, permite experimentar con detección de PII en entornos sin infraestructura de aceleración.
- Docencia y formación en privacidad: sirve para ilustrar las limitaciones de clasificadores ligeros frente a motores completos en tareas de desidentificación.
- Validación de corpus sintéticos: puede usarse para inspeccionar qué entidades PII detecta un modelo ligero en textos clínicos sintéticos antes de pasarlos a sistemas mayores.
- Reproducción de experimentos: los hashes SHA-256 publicados (comprimido y sin comprimir) permiten verificar la integridad del artefacto en estudios de reproducibilidad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Evaluación pareada (670 textos, 2.360 spans anotados) | Unión de clasificadores: 2.133/2.360 (90,38%) |
| Adaptador Rampart existente (whole-word) | 1.033/2.360 (43,77%) |
| Motor de investigación REHT completo (no incluido) | 2.276/2.360 (96,44%) |

La cobertura de spans completos ignora espacios en blanco y no constituye validación ciega independiente, precisión ni garantía de anonimización. Tres textos con enmascaramiento incompleto superaron la puerta experimental del motor completo. No hay comparación con Runa ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: no aplica; inferencia en CPU.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier CPU consumer; requisito de software Node.js 22 o superior.
- Despliegue: ejecución local con `node predict.mjs` sobre los archivos `weights.json.gz`, `journal-features.mjs` y `predict.mjs`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI (no es un checkpoint de Transformers).
- Latencia y throughput: no disponibles; el tamaño del artefacto (155 KB comprimido) sugiere inferencia muy rápida en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento PII | Licencia |
|---|---|---|---|---|---|
| REHT Norwegian PII classifier pair | Perceptrón promediado (par) | No disponible (JSON 1,4 MB) | No disponible | 90,38% cobertura de spans | No disponible |
| Rampart (adaptador whole-word) | Adaptador existente | No disponible | No disponible | 43,77% cobertura | No disponible |
| Motor REHT completo | Motor de investigación (no incluido) | No disponible | No disponible | 96,44% cobertura | No disponible |

No se dispone de comparación con modelos transformer de token-classification para PII en noruego (por ejemplo, variantes de XLM-R o NorBERT) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto exclusivamente de investigación: el autor declara que los derechos de redistribución del dataset y de los pesos derivados no están aclarados y que no se declara licencia.
- La disponibilidad pública no establece permiso de uso downstream ni de redistribución.
- Los términos de licencia del corpus original UNN-SPKI no se han localizado; hay una solicitud de aclaración abierta.
- No debe usarse con datos clínicos, regulados o confidenciales.
- Las predicciones deben inspeccionarse manualmente; el artefacto no autoriza divulgación ni establece anonimato.
- Rendimiento en nynorsk y generalización a datos reales sin verificar.
- Sin comparación con Runa.
- No es un LLM ni un checkpoint de Transformers; no soporta generación, tool calling ni agentes.
- Riesgo de sesgo derivado del corpus sintético de origen y de la ausencia de validación ciega independiente.
- No se proporciona enmascaramiento, puerta de riesgo ni transferencia automática.

## Enlaces

- Hugging Face: https://huggingface.co/nsolland/reht-norwegian-pii-research
- Corpus de entrenamiento: https://github.com/UNN-SPKI/Nor-DeID-SynthData/releases/tag/nldl2024
- Paper de investigación: https://proceedings.mlr.press/v233/lund24a.html
- Corpus de regresión externo: https://github.com/synnobra/NorSynthClinical-PHI
- Evaluación agregada y metodología: https://github.com/rrglab/reht-privacy-shield/tree/main/research
- Vista previa en navegador (producto separado basado en Rampart): https://github.com/rrglab/reht-privacy-shield
- Solicitud de aclaración de licencia del dataset: https://github.com/UNN-SPKI/Nor-DeID-SynthData/issues/1
