# sraising/Qwen3.8-27B-super-adapted

## Resumen

`sraising/Qwen3.8-27B-super-adapted` es un adaptador PEFT (LoRA de rango 96) publicado por el usuario sraising sobre el modelo base `Qwen/Qwen3.8-27B`. Se presenta como una reproducción del trabajo de Hugging Face "Harness Adapters at Scale", en el que se combinan varios adaptadores entrenados con GRPO (Group Relative Policy Optimization) en un "super-adaptador" mediante una mezcla ponderada (peso 0,5 por cada uno) de tres componentes identificados como pi, Hermes y OpenCode. El resultado es un adaptador que se aplica sobre el modelo base para incorporar habilidades de agente y uso de herramientas, no un modelo autónomo.

El interés del artefacto es metodológico: documenta un pipeline de entrenamiento por refuerzo con TRL (`HarnessAsyncGRPOTrainer`), el entorno OpenEnv v1.0.0 y la librería `safeagents`, ejecutado sobre dos GPU H200 en Modal. Sin embargo, la información pública es muy escasa: no hay model card detallada, no se publican resultados de evaluación, no consta licencia explícita y el repositorio no tiene descargas ni likes en el momento de la consulta. Cualquier evaluación práctica debe hacerse contra el modelo base y verificarse de forma empírica.

El repositorio ocupa 3,0 GB y contiene pesos en formato safetensors compatibles con la librería PEFT. Al ser un adaptador, su tamaño y requisitos de hardware dependen enteramente del modelo base, cuyas especificaciones exactas (número de parámetros, longitud de contexto, licencia) no se detallan en la información disponible y no deben asumirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA, rango 96) sobre transformer denso `Qwen/Qwen3.8-27B` |
| Parametros totales | No disponible para el adaptador; depende del modelo base (no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del flujo de despliegue) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 96 que se fusiona con el modelo base `Qwen/Qwen3.8-27B` (cargado con la opción `--language-model-only`, es decir, sin componentes multimodales). El entrenamiento se realizó con el `HarnessAsyncGRPOTrainer` de TRL, el entorno OpenEnv v1.0.0 y la librería `safeagents`, sobre dos GPU H200 en la plataforma Modal. La ruta de origen indicada es `/training-outputs/merges/super-final/super-half`.

La innovación principal es la composición de adaptadores: se combinan tres adaptadores entrenados por refuerzo (pi, Hermes y OpenCode) con un peso de 0,5 cada uno para formar un "cat super-adapter". Este enfoque busca agregar habilidades complementarias (razonamiento de agente, formato de conversación estilo Hermes y uso de herramientas/código) sin reentrenar desde cero. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de SFT o DPO más allá del RL con GRPO.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base, potencialmente reforzada por el entrenamiento con GRPO.
- Uso de herramientas y function calling, presumiblemente derivado del adaptador OpenCode y del entorno de agentes.
- Comportamiento de agente multi-paso, dado el uso de `safeagents` y OpenEnv durante el entrenamiento.
- Formato conversacional estilo Hermes, por la inclusión del adaptador homónimo.
- Capacidades multilingües: no confirmadas (dependen del modelo base).
- Modo thinking, visión o audio: no disponibles; el base se cargó con `--language-model-only`.

## Casos de uso

- Automatización de tareas de agente con herramientas: el adaptador puede aplicarse sobre el modelo base para ejecutar flujos multi-paso con llamadas a funciones, aprovechando el entrenamiento con OpenEnv y `safeagents`.
- Asistentes de código en pipelines internos: la inclusión del adaptador OpenCode sugiere soporte para generación y edición de código dentro de entornos controlados, aunque requiere validación empírica.
- Investigación en RL para agentes: sirve como referencia reproducible del pipeline TRL + OpenEnv + GRPO para experimentar con composición de adaptadores.
- Evaluación de técnicas de model merging: útil para estudiar cómo la mezcla ponderada de adaptadores afecta al comportamiento final frente al modelo base.
- Prototipado de asistentes conversacionales con formato Hermes: adecuado para experimentar con plantillas de chat y tool calling en entornos de desarrollo.
- Fine-tuning incremental sobre el adaptador: al ser PEFT, permite seguir entrenando con recursos moderados sin tocar los pesos completos del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base `Qwen/Qwen3.8-27B`, cuyas dimensiones exactas no se confirman en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 2×H200; para inferencia se requeriría hardware proporcional al modelo base (no confirmado).
- Compatibilidad con GPU de consumo: no confirmada; dependería del tamaño real del base y de la cuantización aplicada.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), potencialmente vLLM o TGI si soportan adaptadores LoRA para el base; llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sraising/Qwen3.8-27B-super-adapted | Adaptador LoRA r96 | Depende del base | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | Modelo completo | No confirmado | No disponible | No disponible | Hugging Face |
| Adaptadores individuales pi / Hermes / OpenCode | Adaptadores LoRA | No disponible | No disponible | No disponible | Referenciados en la model card, sin enlaces |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks, curvas de entrenamiento ni comparaciones con el modelo base.
- Licencia no especificada: no se puede garantizar el uso comercial; debe verificarse la licencia del modelo base y del adaptador antes de producción.
- Idiomas no declarados: el soporte multilingüe es incierto.
- Riesgo de alucinación y sesgos heredado del modelo base y del corpus de RL, sin documentación al respecto.
- La composición ponderada (w=0,5) de tres adaptadores puede producir interferencias entre habilidades; no hay evidencia de que la mezcla supere a los adaptadores individuales.
- Repositorio sin tracción (0 descargas, 0 likes) y creado recientemente: menor fiabilidad para uso en producción.
- El adaptador requiere cargar el modelo base completo; el coste de hardware no se reduce respecto al base.
- No se documentan restricciones de seguridad ni filtros de contenido.

## Enlaces

- [Hugging Face: sraising/Qwen3.8-27B-super-adapted](https://huggingface.co/sraising/Qwen3.8-27B-super-adapted)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- Referencia citada: "Harness Adapters at Scale" (Hugging Face), sin URL directa en la información disponible.
- TRL (`HarnessAsyncGRPOTrainer`): sin enlace específico en la información disponible.
- OpenEnv v1.0.0 y `safeagents`: sin enlaces en la información disponible.
