# shoumenchougou/RWKV7-G1n-7.2B-GGUF

## Resumen

RWKV7-G1n-7.2B-GGUF es la versión cuantizada en formato GGUF del modelo base RWKV-7 "Goose" de 7.200 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL. RWKV-7 es una arquitectura de lenguaje recurrente sin atención (attention-free) que sustituye la caché KV de los transformers por un estado recurrente de tamano constante, lo que permite un coste de inferencia por token constante independientemente de la longitud del contexto.

El modelo está pensado para inferencia local con Ollama (versión 0.33.2 o superior, con soporte para RWKV-7) y llama.cpp. El repositorio ofrece cinco variantes de cuantización, desde Q4_K_M (4,27 GiB, la recomendada y predeterminada formal de Ollama para este tamano) hasta FP16 (13,48 GiB), con sumas SHA-256 publicadas para verificar la integridad de cada archivo.

Se trata de un modelo base, no de un asistente alineado por seguridad ni ajustado por instrucciones: la model card advierte explícitamente de que puede no seguir instrucciones de forma consistente, aunque incluye plantillas de prompt conversacionales (plantilla "Go Bot") y soporte de etiquetas think para modos de razonamiento. Su licencia Apache 2.0 y su naturaleza recurrente lo hacen relevante para despliegues con contextos largos y memoria acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 "Goose", recurrente sin atención (attention-free), causal-LM |
| Parametros totales | 7.200.194.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el Modelfile; el checkpoint fuente se distribuye como ctx65536) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

RWKV-7, denominado "Goose", es un modelo de lenguaje recurrente que prescinde del mecanismo de atención. En lugar de mantener una caché KV que crece linealmente con la secuencia de entrada, conserva un estado recurrente de tamano fijo, de modo que el trabajo de inferencia por token generado es constante. El entrenamiento, sin embargo, sigue siendo paralelizable, lo que combina las ventajas de eficiencia de los modelos recurrentes en inferencia con la escalabilidad de entrenamiento de los transformers. La model card subraya que la propiedad de estado fijo se refiere únicamente al estado de secuencia: el consumo total de memoria depende igualmente de los pesos, el runtime, la configuración de contexto, el tamano de lote y el backend de hardware.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El checkpoint G1n corresponde a una revisión concreta: el archivo fuente original de BlinkDL (`rwkv7-g1n-7.2b-20261212-ctx65536.pth`) ocupa 14.400.007.869 bytes. La model card menciona etiquetas think y una plantilla de chat Jinja embebida en `tokenizer.chat_template`, así como un modo conversacional "Go Bot" para Ollama.

## Capacidades

- Generación de texto autoregresiva en 12 idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Modelo base de propósito general: no está ajustado por instrucciones ni alineado por seguridad, por lo que su seguimiento de instrucciones es limitado e inconsistente.
- Interfaz conversacional mediante plantilla de prompt "Go Bot" incluida en el `Modelfile.ollama`.
- Soporte de modos de razonamiento mediante etiquetas think, activables con el flag `.Think` del Modelfile.
- Inferencia con coste por token constante gracias al estado recurrente de tamano fijo, independiente de la longitud del contexto.
- Compatibilidad con Ollama (0.33.2 o superior) y llama.cpp.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Generación de texto local en equipos de consumo: con la cuantización Q4_K_M (4,27 GiB) el modelo cabe en GPUs de consumo y en muchos equipos con RAM unificada, lo que permite ejecutar un modelo de 7.200 millones de parámetros sin infraestructura dedicada.
- Procesamiento de documentos largos con memoria acotada: el estado recurrente de tamano fijo evita el crecimiento de la caché KV con la longitud de la secuencia, lo que resulta adecuado para resumir o analizar textos de hasta 65.536 tokens en entornos con VRAM limitada.
- Experimentación e investigación en arquitecturas recurrentes: sirve como banco de pruebas reproducible para comparar RWKV-7 frente a transformers de tamano similar en tareas de modelado de lenguaje, gracias a las sumas SHA-256 publicadas y a la disponibilidad de cinco precisiones.
- Prototipado de asistentes conversacionales multilingües: la cobertura de 12 idiomas y la plantilla Go Bot permiten construir demos de chat en español, francés, alemán, chino o árabe, asumiendo que al ser un modelo base la calidad conversacional será inferior a la de un modelo ajustado por instrucciones.
- Despliegue en entornos con restricciones de latencia: al mantener un coste de inferencia por token constante, el modelo es apto para servicios de generación de texto en streaming donde la latencia no debe degradarse a medida que crece el contexto.
- Sustitución de modelos transformer en pipelines existentes de Ollama: al integrarse mediante `ollama create` con un Modelfile estándar, puede incorporarse a flujos de trabajo locales ya basados en Ollama sin cambiar la interfaz de invocación.
- Generación de texto en chino e inglés para aplicaciones bilingües: los dos idiomas principales del entrenamiento original de RWKV permiten su uso en tareas de redacción y transformación de texto en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q4_K_M requiere aproximadamente 4,27 GiB de pesos; Q5_K_M, 5,02 GiB; Q6_K, 5,81 GiB; Q8_0, 7,39 GiB; FP16, 13,48 GiB. El consumo total de memoria es superior al tamano del archivo y depende del runtime, la configuración de contexto, el tamano de lote y el backend.
- GPU recomendadas: no se especifican en la información disponible. Por tamano de pesos, las cuantizaciones Q4 a Q8 son compatibles con GPUs de consumo de 8-12 GB de VRAM o más; la variante FP16 requiere GPUs de gama alta (por ejemplo, A100 o H100) o memoria unificada amplia.
- Cabe en GPU de consumo: sí, al menos las variantes Q4_K_M, Q5_K_M, Q6_K y Q8_0 en GPUs con 8 GB o más de VRAM, sujeto al consumo adicional del contexto y del runtime.
- Opciones de despliegue: Ollama 0.33.2 o superior (soporte nativo de RWKV-7) y llama.cpp. No se documentan en la información disponible integraciones con vLLM o TGI.
- Latencia y throughput estimados: no disponibles. La arquitectura garantiza un coste de inferencia por token constante con independencia de la longitud del contexto, pero no se publican cifras concretas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| RWKV7-G1n-7.2B-GGUF | 7,2 B | 65.536 | Recurrente sin atención | Apache 2.0 | GGUF |
| Modelos transformer de ~7-8 B con GGUF | ~7-8 B | variable según modelo | Transformer con atención | variable | GGUF |
| Modelos recurrentes/SSM de ~7 B | ~7 B | variable | Recurrente o híbrida | variable | variable |

No se dispone en la información proporcionada de datos de rendimiento comparativos con modelos concretos de la misma categoría. La comparación se limita, por tanto, a parámetros, contexto y licencia; no se dispone de cifras de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Es un modelo base, no un asistente ajustado por instrucciones ni alineado por seguridad: puede no seguir instrucciones de forma consistente y no debe desplegarse como asistente de producción sin evaluación previa y capas de control adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo base entrenado con datos web, es previsible que herede sesgos de esos datos, aunque no se detallan.
- Cobertura idiomática desigual: aunque se declaran 12 idiomas, no se especifica el volumen de datos por idioma; el inglés y el chino son los idiomas principales del ecosistema RWKV.
- La longitud de contexto de 65.536 tokens está configurada en el Modelfile; superar ese límite o usar configuraciones distintas puede degradar la calidad.
- El consumo total de memoria no equivale al tamano del archivo GGUF: deben considerarse el contexto, el tamano de lote, el runtime y el backend.
- Requiere Ollama 0.33.2 o superior para el soporte de RWKV-7; versiones anteriores no son compatibles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de alineación por seguridad traslada al desplegador la responsabilidad sobre las salidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada sobre la calidad de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-7.2B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint fuente G1n: https://huggingface.co/BlinkDL/rwkv7-g1/blob/e2703625592aac50693ba6fa95d07f03f6ae067d/rwkv7-g1n-7.2b-20261212-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web oficial RWKV: https://www.rwkv.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
