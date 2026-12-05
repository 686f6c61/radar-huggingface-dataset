# sajuofficial/looptrace-sft-passsup

## Resumen

Looptrace-sft-passsup es un ajuste fino supervisado (SFT) del modelo de investigación `thinkingmachines/TML-d24-varloop-research`, desarrollado por el usuario sajuofficial para la competición White Circle Halo (pista ft-inkling, "Depth on demand"). El objetivo declarado del ajuste es el trazado de código sin cadena de pensamiento (no-CoT code tracing), es decir, producir trazas de ejecución de fragmentos de código sin recurrir a razonamiento explícito paso a paso.

El modelo se ha entrenado con la librería TRL (versión 1.14.2) sobre Transformers 5.24.1 y PyTorch 2.11.0, y se distribuye en formato safetensors con un tamaño de repositorio de 0,1 GB. Se trata de un artefacto de investigación ligado a una competición concreta, con documentación mínima y sin datos publicados sobre arquitectura interna, número de parámetros, contexto o composición del dataset de entrenamiento.

Su relevancia es limitada fuera del contexto de la competición: no hay descargas ni interacciones registradas, la licencia no está especificada y la model card no incluye especificaciones técnicas. Cualquier evaluador debe tratarlo como un experimento reproducible de SFT sobre una base de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/TML-d24-varloop-research; probablemente transformer, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; conversión a GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card menciona "licence: license" sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `thinkingmachines/TML-d24-varloop-research` en la documentación proporcionada; el nombre sugiere un diseño orientado a bucles variables (varloop), pero no hay confirmación técnica. El ajuste se realizó mediante SFT con TRL 1.14.2, sobre Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1, según las versiones declaradas en la model card.

El entrenamiento se enmarca en la pista "Depth on demand" de la competición White Circle Halo, centrada en trazado de código sin CoT: el modelo debe generar trazas de ejecución sin emitir etiquetas think ni razonamiento intermedio explícito. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO posteriores. El tamaño del repositorio (0,1 GB) sugiere un modelo de pequeño tamaño o pesos muy comprimidos, pero no permite inferir el número de parámetros con fiabilidad.

## Capacidades

- Generación de texto y trazas de código: el ajuste está orientado específicamente a producir trazas de ejecución de código sin cadena de pensamiento explícita.
- Trazado de código no-CoT: capacidad central del ajuste, según la descripción de la competición ("no-CoT code tracing").
- Razonamiento: no documentado de forma independiente al trazado de código.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el ajuste busca precisamente evitar el modo CoT explícito.

## Casos de uso

- Trazado de ejecución de código en entornos educativos: el modelo puede generar trazas paso a paso de fragmentos de código para que estudiantes comprendan el flujo de ejecución, sin exponer razonamiento intermedio.
- Depuración asistida: dado un fragmento de código, producir la secuencia de estados de variables y llamadas para localizar divergencias respecto al comportamiento esperado.
- Evaluación automática de ejercicios de programación: comparar la traza generada por el modelo con la traza real de un intérprete para detectar errores conceptuales del alumno.
- Generación de documentación de comportamiento: producir descripciones de la ejecución de funciones para documentación técnica interna.
- Investigación en modelos sin CoT: servir como base para estudiar hasta qué punto un modelo puede razonar sobre código sin emitir cadena de pensamiento explícita.
- Reproducción de experimentos de la competición White Circle Halo: validar y comparar el ajuste con otras propuestas de la pista ft-inkling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que podría ejecutarse en GPU de consumo, pero no hay confirmación del número de parámetros ni del contexto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; probablemente sí dado el tamaño del repositorio, pero sin datos verificables.
- Opciones de despliegue: transformers (pipeline de text-generation, según la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (ajustes SFT para trazado de código sin CoT sobre bases de investigación).

## Limitaciones y advertencias

- Documentación mínima: la model card no incluye arquitectura, parámetros, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad técnica.
- Licencia sin concretar: la model card indica "licence: license" sin especificar términos; no se puede garantizar el uso comercial.
- Sesgos conocidos: no documentados; al ser un ajuste sobre una base de investigación sin información sobre el dataset, no es posible evaluar sesgos.
- Riesgo de alucinación: alto en tareas de trazado de código, ya que el modelo genera trazas sin verificación contra un intérprete real.
- Limitaciones de contexto e idioma: no documentadas.
- Uso en producción: no recomendado sin una evaluación previa, dado el carácter experimental del ajuste y la ausencia de benchmarks.
- Restricciones de la competición: el modelo se creó para una competición concreta; su generalización fuera de ese dominio no está validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-passsup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Repositorio de TRL: https://github.com/huggingface/trl
