# shoumenchougou/RWKV7-G1n-1.5B-GGUF

## Resumen

RWKV7-G1n-1.5B-GGUF es la versión cuantizada en formato GGUF del modelo base RWKV-7 "Goose" de 1.500 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL (rwkv7-g1). RWKV-7 es una arquitectura de lenguaje causal sin atención (attention-free), de tipo recurrente, que sustituye el mecanismo de atención transformer por un estado recurrente de tamaño constante. Esto elimina la caché KV que crece con la secuencia y mantiene un coste de inferencia por token constante, lo que resulta especialmente atractivo para despliegues locales y contextos largos.

El modelo se distribuye en cinco cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16), pensadas para su uso con llama.cpp y Ollama (a partir de la versión 0.33.2, que incorpora soporte para RWKV-7). El archivo recomendado por el autor es Q6_K (1,24 GiB), que constituye el valor por defecto formal para este tamaño en Ollama. El contexto de entrenamiento del checkpoint G1n es de 65.536 tokens.

Se trata de un modelo base, no de un asistente alineado por instrucciones ni ajustado con RLHF, por lo que su capacidad de seguir instrucciones es limitada y requiere plantillas de prompt específicas. Su licencia Apache 2.0 y su reducido tamaño lo convierten en una opción interesante para experimentación e inferencia en hardware de consumo, aunque con las limitaciones propias de un modelo base de 1.5B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, sin atención, causal-LM) |
| Parametros totales | 1.527.799.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (checkpoint G1n) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base original en .pth) |

## Arquitectura y entrenamiento

RWKV-7, denominada "Goose", es una arquitectura recurrente de lenguaje causal que prescinde por completo del mecanismo de atención. En lugar de mantener una caché KV que crece linealmente con la longitud de la secuencia, conserva un estado recurrente de tamaño constante, lo que se traduce en un coste de inferencia por token constante independientemente del contexto acumulado. A pesar de esta naturaleza recurrente en inferencia, el entrenamiento sigue siendo paralelizable, lo que permite escalar el cómputo de forma eficiente durante la fase de preentrenamiento.

El checkpoint G1n corresponde a una revisión concreta del modelo base publicado por BlinkDL (rwkv7-g1), con un contexto de 65.536 tokens y un archivo fuente original en formato .pth de 3.055.444.605 bytes. La información disponible no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el modelo se distribuye como modelo base sin alineación por instrucciones. La innovación técnica central es el estado recurrente de tamaño fijo, que reduce la memoria en contextos largos y simplifica el despliegue en entornos con recursos limitados.

## Capacidades

- Generación de texto causal en modo base, sin alineación por instrucciones.
- Razonamiento y generación de lenguaje general propio de un modelo base de 1.5B.
- Soporte multilingüe declarado para 12 idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Conversación mediante plantilla de chat específica (Go Bot template) incluida en el Modelfile de Ollama.
- Modo de razonamiento con etiquetas think, activable mediante el flag `.Think` del Modelfile (abre `think` cuando es verdadero y emite las etiquetas completas cuando es falso).
- Inferencia con estado recurrente de tamaño constante, lo que permite contextos largos sin crecimiento de la caché KV.
- Compatibilidad con llama.cpp y Ollama para despliegue local.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Experimentación con arquitecturas recurrentes: el modelo permite evaluar en local el comportamiento de RWKV-7 frente a transformers, con un coste de inferencia por token constante que facilita pruebas comparativas en hardware modesto.
- Generación de texto en contextos largos: gracias a los 65.536 tokens de contexto y al estado recurrente de tamaño fijo, es adecuado para tareas de continuación de documentos extensos sin el crecimiento de memoria típico de la caché KV.
- Prototipado de asistentes conversacionales locales: la plantilla Go Bot incluida en el Modelfile permite montar un chatbot básico con Ollama, útil para demos y pruebas de concepto en entornos sin conexión.
- Procesamiento multilingüe ligero: el soporte declarado de 12 idiomas permite tareas de generación y resumen en varios idiomas en dispositivos con recursos limitados.
- Investigación en eficiencia de inferencia: su naturaleza recurrente y sus cuantizaciones de menos de 1,3 GiB lo convierten en un banco de pruebas para estudiar latencia, memoria y throughput en CPU y GPU de consumo.
- Fine-tuning como base: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados o DPO orientados a tareas concretas, aunque requiere pipeline propio.
- Despliegue en entornos con RAM/VRAM restringida: las versiones Q4_K_M (0,95 GiB) y Q6_K (1,24 GiB) permiten ejecutar el modelo en equipos de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,95 GiB con Q4_K_M, 1,09 GiB con Q5_K_M, 1,24 GiB con Q6_K, 1,58 GiB con Q8_0 y 2,87 GiB con FP16, solo para los pesos; el uso total depende del runtime, la configuración de contexto, el tamaño de lote y el backend.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU de consumo con al menos 4 GB de VRAM puede alojar las cuantizaciones pequeñas, y el modelo también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM para las cuantizaciones Q4 a Q8; FP16 requiere alrededor de 3 GiB solo para pesos.
- Opciones de despliegue: llama.cpp y Ollama (versión 0.33.2 o superior con soporte RWKV-7). No se documentan vLLM ni TGI para esta arquitectura en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| RWKV7-G1n-1.5B-GGUF | 1.527.799.808 | 65.536 | RWKV-7 recurrente sin atención | Apache 2.0 | GGUF |
| Alternativas transformer de ~1.5B | no disponible | no disponible | Transformer con atención | variable | variable |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables que permitan una comparación cuantitativa rigurosa. La comparación cualitativa más relevante es arquitectónica: frente a transformers de tamaño similar, RWKV-7 ofrece estado recurrente de tamaño constante y coste de inferencia por token constante, a cambio de un ecosistema de herramientas más reducido.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado por instrucciones; puede no seguir instrucciones de forma consistente aunque se use la plantilla conversacional.
- Riesgo de alucinación y de generación de contenido inexacto, habitual en modelos base de 1.5B parámetros.
- Sesgos potenciales derivados de los datos de entrenamiento, no documentados en la información disponible.
- El soporte multilingüe está declarado, pero no se aportan métricas de calidad por idioma; el rendimiento en idiomas distintos del inglés y el chino puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin alineación, el despliegue en producción requiere evaluación y posibles ajustes adicionales.
- El soporte de RWKV-7 en Ollama exige la versión 0.33.2 o superior; versiones anteriores no son compatibles.
- El ecosistema de herramientas para arquitecturas recurrentes es más limitado que el de transformers (menos soporte en frameworks como vLLM o TGI).
- El tamaño del archivo no garantiza el uso total de RAM o VRAM; hay que considerar el runtime, el contexto configurado y el tamaño de lote.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-1.5B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original G1n: https://huggingface.co/BlinkDL/rwkv7-g1/blob/e2703625592aac50693ba6fa95d07f03f6ae067d/rwkv7-g1n-1.5b-20261212-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web oficial RWKV: https://www.rwkv.com/
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
