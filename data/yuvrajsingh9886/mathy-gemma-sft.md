# YuvrajSingh9886/mathy-gemma-sft

## Resumen

`mathy-gemma-sft` es un ajuste fino completo (full fine-tuning) del modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`, publicado por el usuario YuvrajSingh9886 en Hugging Face. A pesar del nombre, la arquitectura declarada en los metadatos es `gemma3_text` sobre un backbone SmolLM2, con 268.098.176 parámetros totales. El modelo está orientado a tareas matemáticas, en particular al conjunto de datos GSM8K, y se ha entrenado mediante supervisión fina (SFT) con decodificación greedy (`eval-k=0`).

El modelo es relevante como ejemplo de ajuste fino de un LLM pequeño (sub-400M) para razonamiento aritmético de nivel escolar, un caso de uso donde los modelos compactos suelen fallar por falta de capacidad de cómputo simbólico. Su licencia Apache 2.0 y su tamaño reducido lo hacen desplegable en hardware muy modesto, aunque el repositorio tiene un número muy bajo de descargas y no incluye documentación técnica detallada sobre el proceso de entrenamiento.

La información disponible es escasa: la model card se limita a indicar el modelo base, la metodología de evaluación (GSM8K test con 3 semillas y `eval-k=0`) y la ubicación de los artefactos del dataset. No se publican resultados numéricos de benchmarks ni detalles sobre hiperparámetros, composición del dataset o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (según metadatos del Hub); backbone base SmolLM2 |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar a 8/4 bits con herramientas como llama.cpp o bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Tamano del repo | 1.1 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo parte de `SmolLM2-360M-Instruct`, un transformer decoder-only de la familia SmolLM2 de Hugging Face, con 268 millones de parámetros. Los metadatos del Hub etiquetan la arquitectura como `gemma3_text`, lo que sugiere que el ajuste se realizó sobre una configuración compatible con la clase `Gemma3TextModel` o que el autor reetiquetó el backbone; no hay documentación que aclare esta discrepancia.

El entrenamiento consistió en un ajuste fino completo (full-FT) con SFT sobre el dataset `YuvrajSingh9886/Mathy/sft/full-k0/`, orientado a GSM8K. La evaluación se realizó sobre el split de test de GSM8K con 3 semillas y decodificación greedy (`eval-k=0`). No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El sufijo `k0` en los tags y en la ruta del dataset indica que la variante corresponde a `eval-k=0` (greedy), sin que se detalle si existen otras variantes con muestreo.

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (GSM8K), objetivo principal del ajuste.
- Resolución de problemas matemáticos de varios pasos, presumiblemente con cadenas de razonamiento, aunque no se documenta el formato exacto.
- Capacidad de instrucción heredada del modelo base `SmolLM2-360M-Instruct` (seguimiento de instrucciones básico).
- Soporte de tool calling / function calling: no disponible explícitamente; depende de las capacidades heredadas del base.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo base SmolLM2 está entrenado principalmente en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- **Tutor de matemáticas de primaria y secundaria**: el modelo puede resolver problemas de aritmética verbal del estilo GSM8K, explicando el razonamiento paso a paso. Es adecuado por su ajuste específico en ese dominio y su tamaño reducido, que permite ejecutarlo en local.
- **Generación de datos sintéticos matemáticos**: puede utilizarse para producir soluciones etiquetadas de problemas aritméticos que sirvan como datos de entrenamiento para modelos mayores, aprovechando su bajo coste de inferencia.
- **Evaluación de pipelines de SFT**: sirve como caso de estudio reproducible para comparar metodologías de ajuste fino (full-FT frente a LoRA, `eval-k=0` frente a muestreo) sobre un modelo pequeño.
- **Prototipado educativo en entornos sin GPU**: al tener 268M parámetros, puede ejecutarse en CPU con cuantización a 4 bits (aproximadamente 150-200 MB de pesos), lo que permite desplegarlo en portátiles o Raspberry Pi para demos educativas.
- **Filtrado y verificación de problemas matemáticos**: puede emplearse como clasificador o generador de soluciones candidatas en un pipeline de curación de datasets, descartando problemas mal formulados.
- **Investigación sobre razonamiento en modelos pequeños**: permite estudiar hasta qué punto un modelo sub-400M puede aprender razonamiento aritmético multi-paso, y comparar con el modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que se evaluó en GSM8K test con 3 semillas y `eval-k=0`, pero no incluye las cifras obtenidas ni comparaciones con el modelo base.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 550 MB de pesos más overhead de activaciones (menos de 1 GB en total). En cuantización 4 bits, alrededor de 150-200 MB.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutarlo con holgura.
- **Cabe en consumer GPU**: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, y también en CPU.
- **Opciones de despliegue**: `transformers` (PyTorch), `llama.cpp` (tras conversión a GGUF), `Ollama` (mediante Modelfile personalizado), `vLLM` (con soporte para arquitecturas compatibles), `TGI`. Dado el tamaño, `llama.cpp` y `Ollama` son las opciones más prácticas para despliegue local.
- **Latencia y throughput estimados**: no disponibles. Por el tamaño (268M parámetros), en una GPU consumer se espera un throughput de cientos de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `YuvrajSingh9886/mathy-gemma-sft` | 268M | no disponible | SFT en GSM8K | Apache 2.0 | Hugging Face (1 descarga) |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360M | 8K (según model card del base) | Instrucción general | Apache 2.0 | Hugging Face (ampliamente usado) |
| `Qwen/Qwen2.5-0.5B-Instruct` | 500M | 32K | Instrucción general multilingüe | Apache 2.0 | Hugging Face |
| `microsoft/Phi-3-mini-4k-instruct` | 3.8B | 4K | Instrucción general | MIT | Hugging Face |

El modelo se sitúa en la categoría de LLMs sub-500M especializados. Frente al base SmolLM2-360M-Instruct, el ajuste sacrifica generalidad para ganar en GSM8K, aunque no se publican cifras que cuantifiquen esa ganancia. Frente a Qwen2.5-0.5B-Instruct, el modelo de Alibaba es más grande, tiene contexto documentado de 32K y soporte multilingüe, pero no está específicamente ajustado en matemáticas. Phi-3-mini es un orden de magnitud mayor y no es directamente comparable en requisitos de hardware.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles. Al derivar de SmolLM2, hereda los sesgos del corpus de entrenamiento del base, que no se documentan.
- **Riesgo de alucinación**: alto en un modelo de 268M parámetros; puede generar pasos de razonamiento plausibles pero incorrectos en problemas matemáticos fuera de la distribución de GSM8K.
- **Limitaciones de contexto e idioma**: no se documenta la longitud de contexto efectiva; el modelo base SmolLM2 está orientado a inglés, por lo que el rendimiento en castellano u otros idiomas será previsiblemente bajo.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, el autor no proporciona garantías ni documentación sobre el dataset de entrenamiento, lo que puede complicar el cumplimiento si el dataset tiene restricciones adicionales.
- **Caveats para producción**: el repositorio tiene 1 descarga y 0 likes, sin pipeline declarado, sin resultados de benchmarks publicados y con una model card mínima. No se recomienda su uso en producción sin una evaluación propia exhaustiva. La discrepancia entre el nombre (`mathy-gemma`), la arquitectura declarada (`gemma3_text`) y el modelo base (`SmolLM2-360M-Instruct`) sugiere posibles errores de etiquetado que conviene verificar antes de integrarlo.
- **Formato de evaluación**: el ajuste y la evaluación se realizaron con `eval-k=0` (greedy); no hay datos sobre el comportamiento con muestreo (`k>0`) ni sobre robustez ante variaciones en el formato de las preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de artefactos SFT: https://huggingface.co/YuvrajSingh9886/Mathy/sft/full-k0/
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Paper de GSM8K: https://arxiv.org/abs/2110.14168
