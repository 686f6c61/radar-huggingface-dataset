# Reallexi-llc/lexi-coder-2b

## Resumen

Lexi 1.642B (publicado como `Reallexi-llc/lexi-coder-2b`) es un modelo de lenguaje causal de 1.641.979.392 parámetros (1,64B) desarrollado por Reallexi LLC mediante su plataforma local Reallexi AI Model Builder (job de entrenamiento #105). Se trata de un ajuste fino con LoRA —rango 16, alpha 32, fusionado en los pesos base— sobre el checkpoint interno `Lexi 1.637B`, a su vez derivado del modelo base `Reallexi-llc/lexi-1.6b` de la familia Qwen2. El resultado es un modelo autónomo que no requiere adaptador PEFT en tiempo de ejecución.

El modelo está orientado a generación de texto de tipo conversacional con especial énfasis en tareas de programación estructurada: los ejemplos de la model card muestran contratos técnicos en JavaScript (simulación de operaciones de delta con acuses de recibo fuera de orden, contabilidad de cargas de cadenas de mipmaps, residentia de tiles con política LRU), con entradas y salidas en formato JSON. Su contexto de entrenamiento es de 2.048 tokens, corto comparado con la media actual, lo que condiciona los casos de uso realistas.

Es relevante ahora porque ejemplifica la tendencia de modelos pequeños (por debajo de 2B) ajustados con LoRA sobre pesos abiertos para tareas concretas y desplegables en hardware de consumo (861 MB en cuantización Q4_K_M). Su licencia, sin embargo, hereda los términos del modelo base y del conjunto de datos de entrenamiento, por lo que su uso comercial requiere revisión legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen2, tag `qwen2`) |
| Parametros totales | 1.641.979.392 (1,64B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | FP16/BF16 (3,06 GB), 8-bit Q8_0 (1,53 GB), 4-bit Q4_K_M (861 MB) |
| Idiomas soportados | no disponible |
| Licencia | `other` — hereda los términos del modelo base y del dataset (`inherits-base-model-and-dataset-terms`) |
| Formato de pesos | safetensors (también GGUF implícito por las cuantizaciones declaradas); repositorio de 6,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Qwen2, con 1,64B de parámetros densos (no MoE). El modelo se obtuvo mediante ajuste fino con LoRA de rango 16 y alpha 32 ("Auto LoRA") sobre el checkpoint `Lexi 1.637B`, derivado a su vez de `Reallexi-llc/lexi-1.6b`. El adaptador se fusionó en los pesos base, de modo que la inferencia se realiza directamente con el modelo fusionado, sin cargar artefactos PEFT adicionales.

El entrenamiento se ejecutó en la plataforma Reallexi AI Model Builder con un conjunto de datos privado (ruta local `upload-01e822ba059d/trainingFiles`), 4.908 pasos, 2 épocas y 62.400 muestras aprendidas hasta la fase 26 de 126, lo que indica que el proceso no se completó. Las métricas registradas son pérdida 0,1126 y perplejidad 1,1192, medidas sobre filas del propio conjunto de entrenamiento: el autor advierte que se necesitan pruebas independientes de hold-out para medir generalización. No se documentan fases de RLHF, DPO ni datos de composición del dataset más allá de los ejemplos de prompts sobre contratos de programación en JavaScript.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas estructuradas alrededor de contratos técnicos y fixtures JSON.
- Generación de código JavaScript: implementación de contratos especificados en lenguaje natural con entrada/salida en JSON.
- Razonamiento acotado sobre problemas algorítmicos (simulaciones de estado, políticas LRU, acotación de recursos).
- Seguimiento de instrucciones en formato de prompt estructurado (bloques `version`, `prompts`, `Contract`, `Input fixture`).
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta modo de razonamiento explícito ni etiquetas think.
- Capacidades multilingües: no disponible (idiomas no declarados).
- No consta soporte de visión, audio ni entrada multimodal.

## Casos de uso

- Generación de implementaciones de contratos técnicos: dado un contrato en lenguaje natural y un fixture de entrada JSON, el modelo produce la función JavaScript correspondiente; es adecuado porque su ajuste LoRA se realizó sobre ejemplos de este formato exacto.
- Prototipado de utilidades algorítmicas en JavaScript: simulaciones de estado (contabilidad de tiles con LRU, acumulación de deltas con acuses de recibo) para validar la especificación antes de escribir la versión de producción.
- Generación de fixtures de prueba: a partir de un contrato, producir entradas JSON coherentes con el formato esperado por una batería de tests existente.
- Asistente local de programación en entornos sin conexión: con 861 MB en Q4_K_M, cabe en portátiles sin GPU discreta y cubre autocompletado o asistencia de funciones cortas.
- Clarke de prototipado en CI/CD: integrar el modelo en un pipeline que genere esqueletos de funciones o fixtures para revisión humana, dado que no requiere adaptadores PEFT ni infraestructura distribuida.
- Educación y evaluación de flujos LoRA: como referencia reproducible de un pipeline de ajuste fino con LoRA fusionado sobre Qwen2, útil para comparar hiperparámetros (rango 16, alpha 32) y curvas de pérdida.
- Evaluación comparativa local: el repositorio incluye `compare_models.py` y `test-and-compare.html` para enfrentar el modelo entrenado contra el checkpoint original y contra otros modelos locales compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta métricas internas de entrenamiento (pérdida 0,1126; perplejidad 1,1192) medidas sobre datos del propio conjunto de entrenamiento, además de pares de muestras "antes/después" que el autor declara explícitamente que no constituyen un benchmark.

## Requisitos de hardware

- Memoria para pesos: 3,06 GB en FP16/BF16; 1,53 GB en Q8_0; 861 MB en Q4_K_M. Hay que añadir la sobrecarga de contexto (2.048 tokens) y del runtime.
- GPU con al menos 4 GB de VRAM para FP16/BF16 con contexto completo, y con al menos 2 GB para Q4_K_M.
- Recomendadas para producción: NVIDIA A10, L4, T4 o superiores; para desarrollo: RTX 3060 12 GB, RTX 4060 Ti 8 GB.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, incluso inferencia por CPU con Q4_K_M).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (método indicado en la model card), Text Generation Inference (tag `text-generation-inference`), `endpoints_compatible`; cuantizaciones GGUF declaradas, lo que facilita despliegue con llama.cpp/Ollama aunque no se detalla el procedimiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Lexi 1.642B (este) | 1,64B | 2.048 | Hereda términos del base y del dataset | Fine-tune LoRA de Qwen2 sobre dataset privado; solo métricas internas |
| Qwen2.5-Coder-1.5B | 1,5B | 32.768 (según documentación pública de la familia) | Apache 2.0 (según documentación pública) | Contexto mucho mayor y benchmarks públicos; referencia natural de la misma familia |
| Qwen2-1.5B | 1,5B | 32.768 (según documentación pública de la familia) | Apache 2.0 (según documentación pública) | Base generalista de la familia; mismo orden de magnitud |
| SmolLM2-1.7B | 1,7B | 8.192 (según documentación pública) | Apache 2.0 (según documentación pública) | Alternativa ligera de propósito general con benchmarks publicados |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; deben verificarse antes de tomar decisiones. Lexi 1.642B no publica resultados de benchmarks que permitan una comparación de rendimiento con estos modelos.

## Limitaciones y advertencias

- Entrenamiento incompleto: se aprendieron 62.400 muestras hasta la fase 26 de 126, lo que sugiere que el modelo no consumió todo el plan de entrenamiento.
- Métricas no generalizables: pérdida 0,1126 y perplejidad 1,1192 se miden sobre filas del propio conjunto de entrenamiento; el autor reconoce la necesidad de pruebas independientes de hold-out.
- Riesgo de sobreajuste al formato de prompts interno (bloques `version`, `prompts`, `Contract`, `Input fixture`) y a los dominios presentes en el dataset (JavaScript, simulación de estado); fuera de ese formato el rendimiento puede degradarse.
- Contexto de 2.048 tokens: insuficiente para conversaciones largas, repositorios completos o documentos extensos.
- Idiomas no declarados; no hay evidencia de soporte multilingüe ni de español.
- Licencia no estándar (`other`): los términos efectivos se heredan del modelo base y del dataset de entrenamiento, no de la licencia del proyecto; es necesario revisar ambos antes de uso comercial o redistribución.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no apto para pipelines que dependan de esas funciones.
- Advertencia de producción: el modelo tiene apenas 107 descargas y 1 like, sin validación externa independiente; conviene tratarlo como experimental.
- Riesgo de alucinación estándar en modelos de 1,6B de parámetros, incrementado por el ajuste a un dataset privado de dominio estrecho.
- Sesgos conocidos: no disponible (no se documenta análisis de sesgos).

## Enlaces

- Hugging Face: https://huggingface.co/Reallexi-llc/lexi-coder-2b
- Plataforma del creador: https://llm.reallexi.io
- Modelo base declarado: https://huggingface.co/Reallexi-llc/lexi-1.6b
- Artefactos incluidos en el repositorio: `SAMPLES.md`, `samples.json`, `training_curve.png`, `test-and-compare.html`, `compare_models.py`
- Paper, blog o demo adicionales: no disponible
