# reaperdoesntknow/delta

## Resumen

**delta** es un checkpoint de lenguaje experimental de la arquitectura propietaria TAMELM (`tamelm_two_axis`), publicado por el autor reaperdoesntknow en Hugging Face. Se trata de un modelo de tipo MoE con enrutado de atención (*routed attention*), *depth attention* y mezcla de expertos sin descarte (*dropless MoE*), pensado como exploración de una configuración arquitectónica concreta dentro de la familia de conceptos TAMELM.

El repositorio incluye pesos en `safetensors`, `config.json`, los activos del tokenizador y el código de modelo personalizado `modeling_tamelm.py`, cargado mediante `auto_map` y ejecución de código remoto. Los metadatos del Hub registran 410.256.184 parámetros de pesos completos y un tamaño de repositorio de 4,9 GB, con una ventana de contexto configurada de 1024 tokens. El autor advierte explícitamente de que la configuración publicada describe la implementación y no evidencia capacidad de razonamiento ni rendimiento medido.

Su relevancia es exclusivamente de investigación: permite inspeccionar y experimentar con un diseño de atención en dos ejes y MoE dropless con backend FlexAttention y GEMM agrupado en Triton. No se han publicado informes de entrenamiento, evaluación ni benchmarks, y el modelo no está orientado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con routed attention, depth attention y MoE dropless |
| Parametros totales | 410.256.184 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (máximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado: float32) |
| Idiomas soportados | no disponible (vocabulario de 49152 tokens) |
| Licencia | no disponible |
| Formato de pesos | safetensors, con código de modelo personalizado (`modeling_tamelm.py`) |

Configuración adicional publicada: 28 capas, dimensión de embedding 512, 16 cabezas de query, 2 cabezas key/value, 4 expertos con top-k 2 y dimensión oculta de experto 2048, modo de profundidad `attention` con dimensión 512, 4 cabezas y 16 slots, backend de atención `flex`, backend de expertos `grouped`, `use_cache: false` y versión de Transformers registrada 5.5.0.

## Arquitectura y entrenamiento

El modelo se implementa con un transformer de 28 capas y dimensión 512 que combina tres mecanismos: atención enrutada, atención de profundidad en dos ejes con 4 cabezas y 16 slots, y una capa de mezcla de expertos sin descarte con 4 expertos, selección top-2 y dimensión oculta 2048. El código incluye alternativas densas de referencia y aceleración opcional mediante FlexAttention en CUDA y GEMM agrupado en Triton, de modo que la elección de backend depende del hardware y de los paquetes instalados.

No hay documentación del proceso de entrenamiento: el repositorio no especifica conjuntos de datos ni sus licencias, preprocesado, número de tokens, duración del entrenamiento, optimizador, hardware ni criterios de selección de checkpoint. Tampoco se documenta ningún método posterior como RLHF o DPO. El `use_cache` desactivado en la configuración implica que la generación no reutiliza caché de claves y valores por defecto, lo que afecta a la latencia en secuencias largas.

## Capacidades

- Generación de texto autorregresiva en modo `text-generation`, con vocabulario de 49152 tokens.
- Exploración experimental de mecanismos de atención enrutada y atención de profundidad en dos ejes.
- Mezcla de expertos dropless con top-k 2, que activa 2 de los 4 expertos por token.
- Soporte de backend acelerado con FlexAttention (CUDA) y GEMM agrupado (Triton), sujeto a compatibilidad del entorno.
- No hay evidencia publicada de razonamiento, generación de código, matemáticas, visión, tool calling, agentes, modo de pensamiento ni capacidades multilingües.
- El autor no declara una receta de carga y generación validada de extremo a extremo.

## Casos de uso

- Investigación de arquitecturas de atención: el código de `modeling_tamelm.py` permite analizar el enrutado de atención y la atención de profundidad con 4 cabezas y 16 slots, comparando el comportamiento frente a las alternativas densas de referencia incluidas.
- Estudio de MoE dropless en modelos pequeños: con 4 expertos, top-k 2 y dimensión oculta 2048, sirve como banco de pruebas para medir el equilibrio de carga entre expertos sin pérdida de tokens.
- Evaluación de backends de atención: el modelo permite comparar el camino denso frente a FlexAttention y GEMM agrupado en Triton en un mismo grafo de 28 capas.
- Reproducción de configuraciones de concepto TAMELM: los campos de `config.json` documentan 28 capas, 512 de dimensión y contexto de 1024, lo que facilita replicar la variante `tamelm_two_axis` como línea base.
- Experimentos de infraestructura de inferencia: al ser código personalizado con `auto_map` y no una arquitectura nativa de Transformers, es útil para probar la carga de modelos con código remoto y el versionado reproducible de revisiones del repositorio.
- Docencia y análisis de configuraciones: la ficha técnica del autor separa explícitamente configuración de rendimiento, lo que lo convierte en un caso práctico para estudiar cómo documentar artefactos de investigación sin sobreafirmar capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica de forma explícita que el repositorio no contiene un informe de evaluación reproducible, no declara puntuaciones de benchmarks ni mejoras comparativas, y no formula afirmaciones de disponibilidad para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medición. Como referencia aritmética, con 410.256.184 parámetros en float32 los pesos ocuparían aproximadamente 1,6 GB, más el estado de activaciones del tokenizador y la caché.
- GPU recomendadas: no hay recomendaciones publicadas. La aceleración documentada requiere CUDA para FlexAttention y Triton para el GEMM agrupado, lo que apunta a GPU NVIDIA.
- Cabe en GPU de consumo: no confirmado por el autor; cualquier afirmación en ese sentido queda pendiente de validación en el entorno objetivo.
- Opciones de despliegue: carga mediante `transformers` con código remoto (`auto_map` a `TAMEConfig` y `TAMELM`). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF impide el despliegue directo en esos motores.
- Latencia y throughput: no disponibles. La configuración fija `use_cache: false`, lo que previsiblemente incrementa el coste de decodificación en secuencias largas.
- Dependencias: la versión registrada de Transformers es 5.5.0 y se describe como metadato de exportación, no como fichero de bloqueo de dependencias probado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma arquitectura o tamaño en la información proporcionada. Los modelos de la familia de conceptos TAMELM citados por el autor varían en tamaño y configuración y, según la propia model card, deben evaluarse individualmente; no se publican datos que permitan una comparación cuantitativa frente a ellos u otras alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/delta | 410.256.184 | 1024 | no disponible | no disponible | Hugging Face, código remoto |
| Otras variantes TAMELM | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay licencia declarada en los metadatos ni en la model card: el autor indica que no asigna licencia nueva y que debe confirmarse con el propietario antes de redistribuir o desplegar. No asumas uso comercial permitido.
- Es un modelo de investigación sin evaluación reproducible: no se han publicado benchmarks, datos de entrenamiento, número de tokens ni criterio de selección de checkpoint.
- Riesgo de alucinación y sesgo no cuantificado: la model card advierte de que la salida puede ser incorrecta, sesgada o insegura y no debe usarse sin verificación independiente en decisiones con consecuencias.
- Idioma y cobertura: los idiomas soportados no están declarados; no hay evidencia de calidad multilingüe.
- Contexto limitado a 1024 tokens configurados; el autor advierte de que un límite configurado no es prueba de calidad en contexto largo.
- Requiere ejecución de código remoto (`trust_remote_code`): es código personalizado, no una arquitectura nativa de Transformers, por lo que conviene revisar `modeling_tamelm.py` y fijar una revisión concreta del repositorio antes de ejecutarlo.
- Compatibilidad de backends: FlexAttention y el GEMM agrupado en Triton dependen de la versión de CUDA, el hardware y los paquetes instalados; no hay garantía de inferencia independiente del hardware.
- No existe receta de carga y generación validada de extremo a extremo, y no hay evidencia de disponibilidad para producción.
- El repositorio ocupa 4,9 GB para un modelo con 410 millones de parámetros, lo que conviene tener en cuenta al planificar el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py
