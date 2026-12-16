# ronke21/rlcl-Qwen2.5-1.5B-igbo-s123

## Resumen

`rlcl-Qwen2.5-1.5B-igbo-s123` es un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`, `igbo-s123`), se trata de un experimento de investigación sobre olvido catastrófico (catastrophic forgetting) tras un ajuste con LoRA fusionado, orientado al idioma igbo. El modelo conserva la arquitectura Qwen2 y el tamaño del base (1.543.714.304 parámetros), por lo que su comportamiento de inferencia es equivalente al de un Qwen2.5-1.5B estándar.

El interés de este repositorio es fundamentalmente académico: sirve como punto de comparación en estudios sobre cómo el ajuste fino en una lengua de bajos recursos (igbo, una lengua nigero-congoleña hablada en Nigeria) afecta al rendimiento del modelo en sus capacidades originales. No es un modelo pensado para producción, sino un artefacto experimental con acceso restringido (gated) y sin métricas publicadas.

Al estar construido sobre Qwen2.5-1.5B, hereda la arquitectura transformer decoder-only del base, con una ventana de contexto de 32.768 tokens en la versión original y soporte multilingüe amplio, aunque el ajuste específico puede haber degradado parte de esas capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el base Qwen2.5-1.5B soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles (el ajuste apunta al igbo; el base soporta más de 29 idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Tamano del repositorio | 3,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B: un transformer decoder-only con atención de causalidad completa, normalización RMSNorm, activaciones SwiGLU y embeddings atados (tied embeddings). El modelo base fue entrenado por Alibaba Qwen con un corpus multilingüe de gran escala (más de 18 billones de tokens según la documentación de Qwen2.5) y posteriormente alineado mediante instrucciones y RLHF/DPO.

Sobre ese base, el autor aplicó un ajuste fino con LoRA que después fusionó en los pesos (`lora-merged`), probablemente con datos en igbo. Los tags `rlcl` y `forgetting` sugieren que el experimento forma parte de una línea de trabajo sobre regularización o mitigación del olvido catastrófico (posiblemente "RLCL" como acrónimo de alguna técnica de replay o consolidación). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros del LoRA (rango, alpha, tasa de aprendizaje) ni si hubo etapas de alineación adicionales. Tampoco se documenta ninguna innovación técnica propia más allá de la fusión del adaptador.

## Capacidades

- Generación de texto conversacional en el estilo del base Qwen2.5-1.5B (chat, preguntas y respuestas).
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 1,5 B parámetros.
- Generación de código y matemáticas a nivel de modelo pequeño; el base Qwen2.5-1.5B rinde de forma aceptable en tareas simples, pero el ajuste puede haber degradado estas capacidades.
- Soporte de tool calling y function calling heredado del base Qwen2.5 (formato ChatML), aunque no está verificado tras el ajuste.
- Capacidad multilingüe del base (más de 29 idiomas), potencialmente reducida por el ajuste en igbo.
- Capacidad específica en igbo: es el objetivo declarado del ajuste, aunque no hay evaluación publicada que lo confirme.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como sujeto de experimentos para medir cuánto se degradan las capacidades del base (MMLU, HumanEval, GSM8K) tras el ajuste en igbo, comparando con el Qwen2.5-1.5B original y con variantes con técnicas de mitigación.
- Evaluación de técnicas de ajuste eficiente (LoRA fusionado): permite reproducir el pipeline de fusión de adaptadores y analizar el impacto en los pesos finales frente a un ajuste completo.
- Procesamiento de texto en igbo: generación y resumen de textos en igbo en entornos de investigación lingüística, siempre que se valide la calidad con hablantes nativos.
- Traducción y normalización de corpus de bajos recursos: como herramienta auxiliar en la construcción de datasets paralelos igbo-inglés, con revisión humana obligatoria.
- Docencia y experimentación con transformers: ejemplo práctico de fine-tune de un modelo de 1,5 B con licencia y acceso controlados, útil en cursos de NLP.
- Pruebas de regresión de capacidades: banco de pruebas para detectar qué habilidades del base (código, matemáticas, multilingüismo) se pierden tras el ajuste, informando futuras estrategias de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; en la práctica, unos 4-5 GB para contextos cortos.
- VRAM en cuantización de 8 bits: alrededor de 1,8-2 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 1-1,2 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) para FP16; A100/H100 no son necesarias para un modelo de 1,5 B.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB o superiores en FP16; en GPUs integradas o CPU mediante llama.cpp con cuantización Q4.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles de Hugging Face; llama.cpp/Ollama/vLLM serían viables tras convertir a GGUF, pero no hay artefactos publicados.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5 B en una RTX 4090 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-igbo-s123 | 1,54 B | no disponible (base: 32.768) | no disponible | gated | Ajuste experimental en igbo con LoRA fusionado |
| Qwen/Qwen2.5-1.5B | 1,54 B | 32.768 | Apache 2.0 (según documentación de Qwen) | pública | Modelo base original, sin ajuste en igbo |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 (según documentación de Qwen) | pública | Versión alineada para chat del base |
| Llama-3.2-1B | 1,24 B | 128.000 | Llama 3.2 Community License | gated | Alternativa de tamaño similar con contexto mucho mayor |

La comparación directa con el base Qwen2.5-1.5B es la más relevante: el ajuste busca mejorar el rendimiento en igbo a costa de posibles regresiones en otras tareas. Frente a Llama-3.2-1B, el modelo de Meta ofrece un contexto cuatro veces mayor y una licencia comunitaria conocida, mientras que este repositorio no documenta licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial; el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Riesgo de olvido catastrófico: el propio tag `forgetting` indica que el ajuste puede haber degradado capacidades del base (código, matemáticas, multilingüismo); no hay evaluación que cuantifique el daño.
- Riesgo de alucinación: como todo modelo de 1,5 B parámetros, tiende a inventar hechos, especialmente en contextos largos o dominios especializados.
- Sesgos: el ajuste en igbo puede introducir sesgos específicos del corpus utilizado, cuya composición y procedencia no se documentan.
- Limitaciones de idioma: no hay evaluación de la calidad real en igbo; el modelo podría producir texto gramaticalmente incorrecto o mezclar igbo con inglés.
- Contexto: aunque el base soporta 32.768 tokens, no se confirma que el ajuste conserve esa ventana; conviene validar con pruebas propias.
- Producción: no se recomienda su uso en producción sin una evaluación exhaustiva y sin claridad sobre la licencia.
- Reproducibilidad: no se publican hiperparámetros de entrenamiento ni dataset, lo que impide reproducir el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-igbo-s123
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Documentación de Qwen2.5 (blog de Qwen): https://qwenlm.github.io/blog/qwen2.5/
- Repositorio de Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
