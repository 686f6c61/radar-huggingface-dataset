# sartajbhuvaji/bonsai-distilled-depth0-experts32-500-warmup75-lr1e4-fixedloss-best

## Resumen

bonsai-distilled-depth0-experts32 es un modelo de lenguaje derivado de Qwen3-30B-A3B-Base mediante poda estructurada y destilación de conocimiento, siguiendo la receta Minitron aplicada por primera vez a un modelo de mezcla de expertos (MoE). Lo desarrolla sartajbhuvaji como parte del proyecto bonsai, un barrido de variantes de poda sobre el mismo modelo base, y está especializado en autocompletado de código TypeScript.

El modelo conserva las 48 capas del transformer original pero reduce los expertos enrutados de 128 a 96 por capa, lo que deja el total en aproximadamente 23.280 millones de parámetros, un 76,3 % del tamaño del modelo base (~30.500 millones). La ventana de contexto, los idiomas y la arquitectura de atención heredan las características de Qwen3-30B-A3B-Base, si bien la model card no las detalla de forma explícita.

Su relevancia es metodológica: demuestra que el eje de poda de expertos, no cubierto por los papers originales de Minitron, es viable en un MoE y permite retener el 84,2 % de la precisión del profesor en HumanEval-TS con solo el 76,3 % de los parámetros. El entrenamiento es muy corto (500 pasos, checkpoint final en el paso 29), por lo que debe considerarse un experimento de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas |
| Parametros totales | 23.281.219.584 (~23,28B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3-30B-A3B-Base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer con mezcla de expertos. La poda aplicada es exclusivamente en el eje de expertos: se eliminan 32 de los 128 expertos enrutados por capa (quedan 96) y no se toca la profundidad (0 de 48 capas eliminadas). El resultado son ~23,28B parámetros frente a los ~30,5B del profesor. No se especifican en la información disponible el número de parámetros activos por token ni la estrategia de selección de expertos podados.

El entrenamiento consiste en destilación de conocimiento contra el profesor sin corregir, con un schedule corto de 500 pasos, warmup de 75 pasos y LR máximo de 1e-4. El checkpoint publicado es el de mejor validación, correspondiente al paso 29. No se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; dado el tag "typescript" y el objetivo declarado, el corpus de destilación está orientado a código TypeScript.

## Capacidades

- Generación de texto y código, con especialización declarada en autocompletado de TypeScript.
- Razonamiento y matemáticas: capacidad heredada del modelo base, no evaluada de forma específica en la información disponible.
- Tool calling y function calling: no documentado para esta variante.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no documentados.

## Casos de uso

- Autocompletado de TypeScript en IDE: el modelo fue destilado específicamente sobre código TypeScript y alcanza 0,604 de pass@1 en HumanEval-TS, por lo que encaja en asistentes de edición con latencia contenida al tener menos parámetros que el profesor.
- Generación de tests unitarios en TypeScript: puede producir funciones de prueba a partir de firmas y descripciones, aprovechando la distribución de código del corpus de destilación.
- Migración de fragmentos JavaScript a TypeScript: útil para tareas de tipado y refactorización asistida en pipelines de desarrollo internos.
- Experimentación en investigación sobre poda de MoE: sirve como punto de comparación reproducible frente al profesor y a otras variantes del barrido bonsai (por ejemplo, depth0/experts64).
- Prototipado de asistentes de código en entornos con presupuesto de GPU limitado: los ~23,28B parámetros reducen los requisitos de memoria frente al modelo base de ~30,5B.
- Evaluación de pipelines de destilación cortos: el schedule de 500 pasos y el checkpoint en el paso 29 lo convierten en un caso de estudio para medir la relación entre coste de entrenamiento y retención de calidad.

## Benchmarks y rendimiento

HumanEval-TS (TypeScript MultiPL-E), suite completa de 159 problemas, temperatura 0,2, top-p 0,95:

| Modelo | pass@1 |
|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 0,717 (114/159) |
| bonsai depth0/experts32 | 0,604 (96/159) |

Retención: 84,2 % de la precisión del profesor con el 76,3 % de sus parámetros. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 46,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 sin cuantizar.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriría cuantización a 4 bits (no publicada) para acercarse a ese límite.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI para servir en producción, llama.cpp/Ollama solo si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval-TS pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsai depth0/experts32 | ~23,28B | no disponible | 0,604 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Base (profesor) | ~30,5B | no disponible | 0,717 | Apache 2.0 | Hugging Face |
| Otras variantes bonsai (p. ej. depth0/experts64) | no disponible | no disponible | no disponible | Apache 2.0 | Colección bonsai |

## Limitaciones y advertencias

- Pérdida de precisión respecto al profesor: 11,3 puntos de pass@1 en HumanEval-TS (0,717 a 0,604).
- Entrenamiento muy corto (500 pasos, mejor checkpoint en el paso 29): el modelo no está validado para uso en producción y debe tratarse como un experimento de investigación.
- Especialización estrecha en TypeScript: el rendimiento en otros lenguajes o en tareas generales no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de código, puede generar APIs o firmas inexistentes.
- Idiomas y contexto: no documentados en la model card; conviene verificar el comportamiento real antes de desplegarlo.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-30B-A3B-Base conviene revisar también las condiciones del modelo base.
- El repositorio de código y el writeup completo del proyecto apuntan a un repositorio privado, lo que limita la reproducibilidad del pipeline de poda y destilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/bonsai-distilled-depth0-experts32-500-warmup75-lr1e4-fixedloss-best
- Colección bonsai: https://huggingface.co/collections/sartajbhuvaji/bonsai-6adaa6c9472b58d28f07d796
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Repositorio del proyecto (privado): github.com/SartajBhuvaji/bonsai
- Referencias metodológicas citadas: Muralidharan et al. 2024 (Minitron), Sreenivas et al. 2024 (LLM pruning and distillation)
