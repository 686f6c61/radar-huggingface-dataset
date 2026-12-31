# reaperdoesntknow/echo

## Resumen

**echo** es un checkpoint de modelo de lenguaje de la familia TAMELM publicado por el usuario `reaperdoesntknow` en Hugging Face. Se trata de un modelo de investigación con arquitectura personalizada (`tamelm_two_axis`) que combina atención enrutada, atención de profundidad y un mezclador de expertos (MoE) sin descarte de tokens (*dropless*). El repositorio incluye pesos, configuración, tokenizador y el código de implementación (`modeling_tamelm.py`), con 707.140.400 parámetros y un tamaño total de 14,1 GB.

El modelo está pensado como concepto de investigación sobre una configuración arquitectónica concreta, no como un modelo listo para producción. La model card es explícita al señalar que los nombres de arquitectura y los campos de configuración describen la implementación, no una capacidad de razonamiento demostrada ni resultados de benchmarks. Con 12 capas, dimensión de embedding de 1024, 16 cabezas de consulta y 4 de clave/valor, y una longitud máxima de secuencia configurada de 1024 tokens, su uso realista se limita a la experimentación con la arquitectura.

Su relevancia actual es acotada: sirve como artefacto de estudio para quienes investigan variantes de atención y MoE, pero carece de licencia declarada, de receta de entrenamiento documentada y de evaluación reproducible, lo que limita seriamente su adopción fuera de entornos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`): atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (configuración MoE con 4 expertos y top-k=2, pero sin desglose de parámetros activos) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32 según la configuración) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors |

Otros parámetros de configuración publicados: 12 capas, dimensión de embedding 1024, 16 cabezas de consulta, 4 cabezas de clave/valor, 4 expertos con top-k 2 y dimensión oculta de experto 4096, modo de profundidad `attention` con dimensión 768, 8 cabezas de profundidad y 16 slots, backend de atención `flex`, backend de expertos `grouped`, vocabulario de 49152 tokens, `use_cache: false` y versión de Transformers registrada 5.5.0.

## Arquitectura y entrenamiento

La arquitectura es un transformer personalizado de tipo TAMELM con dos innovaciones principales: atención enrutada y atención de profundidad (*depth attention*). La atención de profundidad opera con 8 cabezas, dimensión 768 y 16 slots, lo que sugiere un mecanismo que permite a las capas atender a representaciones de otras profundidades de la red, no solo a tokens de la secuencia. El componente MoE utiliza 4 expertos con top-k 2 y dimensión oculta de 4096 por experto, en modalidad *dropless* (sin descarte de tokens, evitando el problema de capacidad fija). La implementación incluye alternativas densas/de referencia y aceleración opcional mediante CUDA FlexAttention y Triton grouped-GEMM.

No hay información sobre el entrenamiento: la model card indica explícitamente que no se documenta la receta completa, ni los conjuntos de datos y sus licencias, ni el preprocesado, la duración o el número de tokens de entrenamiento, los ajustes del optimizador, el hardware ni los criterios de selección de checkpoints. Tampoco se menciona RLHF, DPO ni ninguna fase de alineación. La configuración registra `float32` como dtype configurado, pero la propia card advierte que esto no constituye un informe de precisión de entrenamiento. Existe una exportación separada denominada `Echo_R` que selecciona el backend de atención `dense`; la card aclara que esta diferencia de configuración no establece un linaje de entrenamiento ni equivalencia entre pesos.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` con código personalizado (`modeling_tamelm.TAMELM`).
- Capacidad de razonamiento, código, matemáticas o visión: no disponible; la card no declara ninguna de estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Vocabulario de 49152 tokens y tokenizador incluido en el repositorio.
- La card advierte que la salida del modelo puede ser incorrecta, sesgada o insegura y que no debe usarse sin verificación independiente en decisiones consecuentes.

## Casos de uso

- Investigación sobre atención enrutada y atención de profundidad: el modelo permite estudiar el comportamiento de mecanismos de atención entre capas y de enrutamiento de tokens en un transformer pequeño (707 M de parámetros), con la implementación de referencia disponible en `modeling_tamelm.py`.
- Experimentación con MoE dropless: con 4 expertos y top-k 2, sirve para analizar cómo se distribuye la carga entre expertos sin descarte de tokens y comparar con variantes densas (como la exportación `Echo_R` con backend `dense`).
- Pruebas de backend de atención: la selección del backend `flex` frente a `dense` permite evaluar el rendimiento y la compatibilidad de FlexAttention y Triton grouped-GEMM en distintos entornos de ejecución.
- Reproducción de configuraciones arquitectónicas: el repositorio publica `config.json` y el código de modelo, lo que facilita replicar la configuración en estudios comparativos de arquitecturas alternativas.
- Docencia y formación en implementación de transformers personalizados: el código muestra cómo registrar un modelo con `auto_map` (`AutoConfig` y `AutoModelForCausalLM`) y cómo integrar atención y MoE con backends opcionales.
- Evaluación de riesgos y sesgos en modelos de investigación: al no existir informe de evaluación, el modelo puede usarse como caso de estudio para diseñar protocolos de evaluación de sesgo, memorización y seguridad antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: con 707 M de parámetros en float32, los pesos ocupan aproximadamente 2,8 GB; en float16/bfloat16, unos 1,4 GB. La configuración publicada indica `float32`, aunque no se documentan cuantizaciones disponibles.
- GPU recomendadas: no disponible; la card no especifica hardware objetivo. La aceleración opcional con CUDA FlexAttention y Triton grouped-GEMM requiere un entorno CUDA con las dependencias correspondientes, pero no se detallan versiones ni GPUs concretas.
- Compatibilidad con GPU de consumo: no confirmada. Por tamaño de pesos cabría en GPUs de consumo con suficiente VRAM (por ejemplo, 8 GB o más en float32), pero la card no valida ningún entorno de ejecución.
- Opciones de despliegue: carga mediante Transformers con `trust_remote_code=True` y revisión fijada del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato es safetensors y el código es personalizado, no una arquitectura integrada en Transformers.
- Latencia y throughput estimados: no disponible. La card indica que no se ha validado una receta de carga y generación de extremo a extremo y que no se ofrece garantía de inferencia independiente del hardware. Además, `use_cache` está configurado como `false`, lo que afecta al coste de generación en secuencias largas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de benchmarks del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| echo (TAMELM) | 707.140.400 | 1024 | no disponible | Hugging Face, código personalizado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

La model card menciona que existen otros modelos de concepto TAMELM de distinto tamaño o configuración, que deben evaluarse individualmente, pero no se proporcionan nombres, parámetros ni resultados que permitan una comparación concreta.

## Limitaciones y advertencias

- Sin licencia declarada: el repositorio no declara licencia de modelo y la card indica que no se infiere ninguna a partir del backbone, framework o dependencias. Debe confirmarse con el propietario antes de redistribuir o desplegar.
- Sin evaluación reproducible: no hay benchmarks, informes de evaluación ni afirmaciones de preparación para producción.
- Sin receta de entrenamiento documentada: se desconocen datasets, licencias de datos, número de tokens, optimizador, hardware y criterios de selección de checkpoints.
- Riesgo de alucinación y sesgo: la card advierte que la salida puede ser incorrecta, sesgada o insegura y que no debe usarse sin verificación independiente en decisiones consecuentes.
- Contexto limitado: máximo configurado de 1024 tokens, insuficiente para la mayoría de aplicaciones de contexto largo; además, la card advierte que un límite configurado no es evidencia de calidad en contexto largo.
- Idiomas no declarados: no se especifica cobertura lingüística.
- Código personalizado: requiere ejecución de código remoto (`trust_remote_code`), con el riesgo de seguridad asociado; se recomienda revisar `modeling_tamelm.py` y fijar una revisión del repositorio.
- Compatibilidad de backends dependiente del entorno: FlexAttention y Triton grouped-GEMM dependen del runtime, el hardware y los paquetes instalados.
- Receta de carga y generación no validada de extremo a extremo, sin garantía de inferencia independiente del hardware.
- `use_cache: false` en la configuración, lo que puede penalizar el rendimiento en generación.
- Metadatos de versión de Transformers (5.5.0) registrados como exportación, no como bloqueo de dependencias probado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
