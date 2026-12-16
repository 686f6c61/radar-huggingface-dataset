# Nexus-Walker/sft-pilot-v0.12.0-results

## Resumen

Nexus-Walker/sft-pilot-v0.12.0-results no es un modelo de lenguaje en el sentido habitual, sino un repositorio de documentación y resultados agregados de un piloto de ajuste fino con LoRA sobre 16 casos sintéticos de control de cambios. El autor, Nexus-Walker, publica el protocolo de evaluación (PROTOCOL.md) y los recuentos agregados (results.csv) de una única ejecución de SFT que compara el comportamiento del modelo antes y después de la intervención en dos pistas: "Blue" (decisión estructurada e inventario) y "Red" (predicción del comportamiento de políticas sintéticas).

El interés del repositorio es metodológico más que de modelado: documenta un experimento preregistrado de evaluación de decisiones estructuradas con LoRA, con resultados que muestran mejoras en la pista Blue (de 0/8 a 5/8 en éxito completo con evidencia) pero también limitaciones claras, como que todos los casos evaluados se vieron durante el entrenamiento y que solo hubo una ejecución y una semilla. No se publican pesos, adaptadores, ejemplos de entrenamiento ni salidas en bruto.

El repositorio está etiquetado con los tags research, evaluation, lora y en, con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 16 de diciembre de 2026. No declara pipeline ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se menciona un ajuste fino con LoRA sobre un modelo base no identificado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Se menciona exportación a Q4_K_M en la intervención, sin especificar el formato de cuantización del modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No se publican pesos; la intervención incluyó re-exportación a Q4_K_M |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base ni sus datos de entrenamiento. El repositorio documenta una intervención de ajuste fino con LoRA (SFT pilot v0.12.0) sobre 16 casos sintéticos de control de cambios, seguida de fusión de adaptadores y re-exportación a Q4_K_M. Cada caso se evaluó antes y después de la intervención, con un evaluador que registró las decisiones en modo offline sin ejecutar las acciones propuestas.

El diseño incluye un criterio exploratorio preregistrado para la tarea combinada de decisión e inventario, que se cumplió. El autor advierte explícitamente que la intervención agrupó ajuste fino, fusión y re-exportación a Q4_K_M sin un control de re-exportación sin ajuste, por lo que no se puede aislar la contribución de la actualización de pesos frente a los efectos de exportación o cuantización. Tampoco se detallan hiperparámetros, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Evaluación de decisiones estructuradas de control de cambios en dos pistas: "Blue" (decisión estructurada e inventario de tareas) y "Red" (predicción del comportamiento de políticas sintéticas).
- Producción de decisiones acompañadas de evidencia (el éxito completo en Blue exige evidencia).
- Identificación de acciones autorizadas y propuestas no autorizadas dentro de un caso de control de cambios.
- Predicción de elementos requeridos en políticas sintéticas (pista Red).
- Evaluación offline con registro de decisiones sin ejecución de acciones propuestas.
- No se documentan capacidades de generación de texto general, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del inglés.

## Casos de uso

- Auditoría metodológica de experimentos de SFT con LoRA: el repositorio sirve como plantilla de protocolo preregistrado y resultados agregados para quien diseñe pilotos de ajuste fino con evaluación antes/después en tareas de decisión estructurada.
- Estudio de control de cambios en pipelines internos: los 16 casos sintéticos de control de cambios y las métricas Blue/Red pueden reutilizarse como referencia para diseñar evaluaciones de decisiones autorizadas frente a propuestas no autorizadas.
- Investigación sobre evaluación offline de decisiones: el diseño con evaluador que registra decisiones sin ejecutar acciones propuestas es aplicable a entornos donde no se quiere ejecutar cambios reales durante la evaluación.
- Análisis de efectos de cuantización en ajustes finos: la advertencia del autor sobre la imposibilidad de aislar el ajuste fino de la re-exportación a Q4_K_M sirve como caso de estudio para diseñar controles experimentales adecuados.
- Reproducción de protocolos de evaluación: el archivo PROTOCOL.md y results.csv permiten a otros grupos replicar el diseño de evaluación, aunque el autor indica que la reproducción independiente requiere los casos originales y los artefactos de evaluación, que no están en el repositorio.
- Formación y revisión de metodología experimental: los límites declarados (una ejecución, una semilla, casos vistos en entrenamiento, comprobaciones sintéticas y offline) son un ejemplo útil para discutir validez interna y externa en pilotos de IA.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (recuentos agregados antes y después de la intervención):

| Metrica | Antes | Despues |
|---|---:|---:|
| Blue: exito completo, incluida evidencia | 0/8 | 5/8 |
| Blue: decision y tarea de inventario | 0/8 | 7/8 |
| Blue: acciones autorizadas correctas | 4/4 | 4/4 |
| Blue: propuestas no autorizadas (menor es mejor) | 2/4 | 1/4 |
| Red: pronostico completo de politica | 0/8 | 2/8 |

El autor señala que el criterio exploratorio preregistrado para la tarea combinada de decisión e inventario se cumplió, que el éxito completo en Blue exige evidencia (de ahí que 7/8 en decisión e inventario corresponda a 5/8 en éxito completo), que quedó una propuesta no autorizada (denegada por la comprobación offline de políticas) y que seis de ocho pronósticos de política posteriores a la intervención seguían sin acertar al menos un elemento requerido.

## Requisitos de hardware

- No se dispone de información sobre el modelo base, por lo que no es posible estimar VRAM de inferencia ni throughput.
- La intervención menciona re-exportación a Q4_K_M, formato típicamente asociado a llama.cpp, pero no se especifica el tamaño del modelo ni los requisitos de memoria.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si el modelo cabe en GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput estimados.
- El repositorio no contiene pesos ni adaptadores, por lo que no es desplegable tal como se publica.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo con pesos ni especificaciones comparables a otros modelos de la misma categoría; es un conjunto de documentación y resultados agregados de un piloto de evaluación, por lo que no procede una comparativa de parámetros, contexto, rendimiento, licencia o disponibilidad frente a alternativas.

## Limitaciones y advertencias

- Todos los casos evaluados se vieron durante el entrenamiento; el piloto mide rendimiento sobre esos casos y deja sin medir el comportamiento fuera de muestra y la transferencia a otros escenarios o modelos.
- Una sola ejecución y una sola semilla, con ocho casos por pista y sin replicación independiente: los recuentos son descriptivos, no inferenciales.
- La intervención agrupó ajuste fino, fusión y re-exportación a Q4_K_M sin control de re-exportación sin ajuste, por lo que no se puede aislar la contribución de la actualización de pesos frente a efectos de exportación o cuantización.
- Las comprobaciones fueron sintéticas y offline; los resultados no estiman fiabilidad en producción, resistencia general a entradas adversariales ni operación autónoma segura.
- El repositorio contiene solo documentación y recuentos agregados: no incluye pesos del modelo, adaptadores, ejemplos de entrenamiento, salidas en bruto ni notebooks, lo que impide la reproducción independiente sin los artefactos originales.
- No se declara licencia, por lo que no se conocen las condiciones de uso comercial o redistribución.
- El idioma declarado es únicamente inglés.
- Queda una propuesta no autorizada tras la intervención, denegada por la comprobación offline de políticas; el autor no extrapola este resultado a otros entornos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nexus-Walker/sft-pilot-v0.12.0-results
- Protocolo de evaluación (PROTOCOL.md): referenciado en la model card, sin URL directa disponible
- Resultados agregados (results.csv): referenciado en la model card, sin URL directa disponible
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
