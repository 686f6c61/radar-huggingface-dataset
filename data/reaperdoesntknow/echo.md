# reaperdoesntknow/echo

## Resumen

echo es un checkpoint de lenguaje de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de investigación, no de un modelo de producción: la propia model card lo describe como un "concepto de investigación" que explora una configuración arquitectónica concreta (atención enrutada, atención de profundidad y mezcla de expertos sin descarte de tokens). El repositorio incluye pesos, configuración, tokenizer y el código de modelado personalizado (`modeling_tamelm.py`), por lo que no se apoya en ninguna arquitectura nativa de Transformers.

El modelo declara 707.140.400 parámetros totales según los safetensors del repositorio, 12 capas, dimensión de embedding de 1024, 16 cabezas de consulta y 4 de clave/valor, y una mezcla de expertos con 4 expertos y top-k 2. La longitud máxima de secuencia configurada es de 1024 tokens y el vocabulario de 49152 entradas. El dtype configurado es float32, lo que explica en parte el tamaño del repositorio (14,1 GB) para un modelo de unos 700 millones de parámetros.

Su relevancia actual es limitada y fundamentalmente exploratoria: no hay receta de entrenamiento documentada, ni informe de evaluación reproducible, ni resultados de benchmarks, ni licencia declarada. Resulta útil como artefacto para estudiar la implementación de las variantes arquitectónicas TAMELM, pero no como base para aplicaciones en producción sin una validación independiente exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`): atención enrutada, atención de profundidad y MoE sin descarte |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el número de parámetros activos por token no se publica) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en float32; no hay GGUF ni variantes cuantizadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors, más código de modelado personalizado (`modeling_tamelm.py`) y tokenizer |

Otros parámetros relevantes de la configuración publicada: 12 capas, dimensión de embedding 1024, 16 cabezas de consulta, 4 cabezas de clave/valor, 4 expertos con top-k 2, dimensión oculta de experto 4096, modo de profundidad `attention` con dimensión 768, 8 cabezas de profundidad y 16 slots de profundidad, backend de atención `flex`, backend de expertos `grouped`, vocabulario de 49152, dtype configurado float32, versión de Transformers registrada 5.5.0 y `use_cache: false`.

## Arquitectura y entrenamiento

La arquitectura es un transformer con dos ejes de procesamiento: por un lado, atención enrutada con un esquema de mezcla de expertos sin descarte de tokens (dropless MoE), con 4 expertos, selección top-2 y dimensión oculta de experto de 4096; por otro, un eje de "profundidad" basado en atención, con dimensión 768, 8 cabezas y 16 slots de profundidad. La atención utiliza el backend `flex` (FlexAttention de PyTorch) y la implementación de los expertos emplea grouped GEMM, con alternativas densas/de referencia y aceleración opcional CUDA FlexAttention/Triton. El modelo usa 16 cabezas de consulta frente a 4 de clave/valor (GQA), con 12 capas y dimensión 1024.

No hay información sobre el entrenamiento: la model card indica explícitamente que no se documentan los datasets ni sus licencias, el preprocesado, la duración o el número de tokens, los hiperparámetros del optimizador, el hardware ni los criterios de selección de checkpoints. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento. No se han publicado innovaciones verificadas más allá de las propias variantes arquitectónicas descritas (atención enrutada, atención de profundidad, MoE sin descarte). El autor advierte que los nombres de arquitectura describen la implementación, no una capacidad de razonamiento demostrada.

## Capacidades

- Generación de texto autoregresiva: es la tarea declarada en el pipeline (`text-generation`), aunque no hay ejemplos validados de carga y generación en la model card.
- Razonamiento y matemáticas: no hay evidencia publicada; la model card no afirma capacidades de razonamiento ni resultados de benchmarks.
- Generación de código: no documentada ni evaluada.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible; no se menciona soporte.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se documentan.
- Contexto largo: limitado a 1024 tokens configurados, sin pruebas de calidad en esa ventana.

## Casos de uso

- Investigación de arquitecturas MoE: el modelo permite estudiar en la práctica una implementación de mezcla de expertos sin descarte con enrutado top-2 sobre 4 expertos, útil para comparar el comportamiento de los expertos y el coste de cómputo frente a un transformer denso equivalente.
- Estudio de atención de profundidad: sirve para experimentar con el eje de profundidad (16 slots, 8 cabezas, dimensión 768) y analizar cómo interactúa con la atención estándar en una pila de 12 capas.
- Evaluación de backends de atención: al seleccionar `flex` y ofrecer alternativas densas, permite comparar FlexAttention frente a implementaciones de referencia en términos de compatibilidad y rendimiento en el mismo checkpoint.
- Reproducción de código personalizado: útil para validar el flujo de `auto_map` con `AutoConfig` y `AutoModelForCausalLM` apuntando a `modeling_tamelm.TAMEConfig` y `modeling_tamelm.TAMELM`, y para auditar el código antes de habilitar ejecución remota.
- Docencia y divulgación: como ejemplo didáctico de un transformer con GQA (16 cabezas de consulta, 4 de clave/valor), MoE y atención de profundidad en un tamaño manejable de unos 700 millones de parámetros.
- Pruebas de infraestructura: con 14,1 GB en float32, sirve para probar pipelines de carga, tokenización y generación en entornos de investigación antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma explícitamente que no se declaran puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción, y que no existe un informe de evaluación reproducible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los pesos ocupan aproximadamente 2,8 GB (707 M de parámetros × 4 bytes), aunque el repositorio completo pesa 14,1 GB por artefactos adicionales; a ello hay que sumar el estado de activaciones y el coste de los expertos y de la atención de profundidad, no cuantificado.
- GPU recomendadas: no disponible; no se especifican requisitos oficiales. Por tamaño, una GPU con 8-16 GB de VRAM podría alojar los pesos en float32, pero la compatibilidad real depende de los backends (FlexAttention/Triton) y del runtime.
- ¿Cabe en GPU de consumo? Probablemente sí en términos de pesos (por debajo de 3 GB en float32), pero la model card no valida ninguna configuración de hardware ni garantiza la inferencia.
- Opciones de despliegue: al ser código personalizado con `auto_map`, requiere `trust_remote_code=True` en Transformers; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma familia TAMELM con datos verificables, ni benchmarks que permitan situar a echo frente a alternativas de tamaño similar (por ejemplo, modelos densos de ~700 M de parámetros). La model card menciona un export separado, `Echo_R`, que selecciona el backend `dense`, pero advierte que esa diferencia de configuración no establece linaje de entrenamiento ni equivalencia entre pesos, por lo que no se ofrece como comparación válida.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso para uso comercial, redistribución o despliegue; hay que confirmar los términos con el propietario del repositorio.
- Sin receta de entrenamiento ni datos documentados: se desconocen datasets, licencias de datos, número de tokens, hiperparámetros y criterios de selección de checkpoints.
- Sin evaluación reproducible: no hay benchmarks, ni estudios de sesgo, memorización o seguridad; la model card recomienda evaluar accuracy, sesgo, memorización y seguridad antes de cualquier uso aplicado.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar contenido incorrecto, sesgado o inseguro; no debe usarse sin verificación independiente en decisiones relevantes.
- Contexto limitado: 1024 tokens configurados, sin pruebas de calidad en ventana larga; no apto para tareas que requieran contexto extenso.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Código personalizado: requiere ejecución remota (`trust_remote_code=True`); hay que revisar `modeling_tamelm.py` y fijar una revisión del repositorio para reproducibilidad.
- Dependencias frágiles: la versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile probado; la compatibilidad de backends depende de runtime, hardware y paquetes instalados.
- Sin receta de carga y generación validada: la model card no ofrece un ejemplo end-to-end y no garantiza la inferencia independientemente del hardware.
- `use_cache: false` en la configuración: puede afectar al rendimiento en generación autoregresiva al no reutilizar la caché de clave/valor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
