# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de lenguaje de tipo causal decoder-only desarrollado por Convergent Intelligence LLC (Research Division) y publicado en Hugging Face bajo el identificador `reaperdoesntknow/Qwen3-1.7B-Thinking-Distil`. Se trata de un destilado por supervisión (SFT) del profesor Qwen3-30B-A3B-Thinking, cuyo objetivo es transferir a un estudiante de 1,7B parámetros los patrones de razonamiento extendido del profesor: cadenas de deliberación largas, backtracking y reevaluación antes de emitir una respuesta final.

El modelo parte de la arquitectura Qwen3ForCausalLM con 2.031.739.904 parámetros reales (1,7B efectivos), 28 capas, hidden size de 2048, 16 cabezas de atención de consulta y 8 de clave/valor (GQA), dimensión de cabeza de 128, capa intermedia de 6144 y un vocabulario de 151.936 tokens. Emplea activación SiLU y se distribuye en precisión BF16. La longitud máxima de posición es de 40.960 tokens, aunque el entrenamiento se realizó con secuencias de 4.096 tokens.

Su relevancia radica en que ofrece capacidades de razonamiento deliberativo en un tamaño apto para hardware de consumo, comprimiendo el comportamiento de un profesor MoE de 30B parámetros totales y aproximadamente 3B activos. Es el modelo más descargado del catálogo DistilQwen del autor (2.578 descargas en el momento de la consulta) y se publica bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (posición máxima); entrenado con 4.096 |
| Tipos de cuantizacion | no disponible en la model card; al ser BF16 y safetensors es compatible con cuantizaciones estándar (GGUF, AWQ, GPTQ) vía herramientas externas, aunque no se documentan en la ficha |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV) — GQA |
| Dimension de cabeza | 128 |
| Tamano intermedio | 6144 |
| Vocabulario | 151.936 |
| Funcion de activacion | SiLU |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con atención de consultas agrupadas (GQA) que reduce el coste de memoria KV al compartir 8 cabezas de clave/valor entre 16 cabezas de consulta. La dimensión de cabeza es de 128 y la capa feed-forward intermedia de 6144, con activación SiLU. El vocabulario de 151.936 tokens es el nativo de Qwen3, lo que permite reutilizar tokenizadores y pipelines existentes de esa familia.

El entrenamiento consistió en un ajuste fino supervisado (SFT) mediante TRL (SFTTrainer) sobre el dataset longwriter-6k, con secuencias de hasta 4.096 tokens, precisión BF16 y hardware NVIDIA H100. El profesor es Qwen3-30B-A3B-Thinking, y la destilación se realizó de forma directa sobre trazas de razonamiento (SFT directo), no mediante destilación a nivel de logits. Según la model card, esta elección es deliberada: el dataset longwriter-6k contiene muestras de generación larga que preservan cadenas de razonamiento extendidas, de modo que la señal útil reside en la estructura de la generación (cómo el profesor aborda, reconsidera y resuelve) y no solo en las probabilidades del token final. El autor menciona además que existe una variante con pipeline de destilación topológica completo (TopologicalQwen) con descomposición BV, detección de saltos y ordenación curricular, de la que este modelo es la versión SFT directa.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen3.
- Razonamiento extendido: el modelo hereda del profesor Thinking la tendencia a deliberar antes de responder, incluyendo backtracking y reevaluación de hipótesis.
- Generación de texto largo: entrenado sobre longwriter-6k con secuencias de 4.096 tokens y capaz de generar hasta 1.024-2.048 tokens nuevos de forma coherente según las recomendaciones del autor.
- Razonamiento matemático y de ecuaciones diferenciales: los datasets de entrenamiento incluyen CoT de ecuaciones diferenciales (636 muestras) y de álgebra lineal (667 muestras).
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el razonamiento extendido es la capacidad central, pero no se detallan flujos de agente.
- Capacidades multilingües: no documentadas; el vocabulario Qwen3 es multilingüe por herencia, pero no se especifican idiomas evaluados.
- Modo thinking: sí, es la característica principal del modelo; emplea etiquetas think en la generación.
- Visión y audio: no soportados.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo puede resolver problemas de álgebra lineal y ecuaciones diferenciales paso a paso, mostrando la cadena de razonamiento intermedia, gracias a los datasets CoT específicos incluidos en el entrenamiento.
- Tutoría educativa con explicaciones largas: su capacidad de generar hasta 2.048 tokens nuevos permite producir explicaciones detalladas de conceptos complejos, con espacio para desarrollar el razonamiento completo antes de la conclusión.
- Generación de documentación técnica extensa: el entrenamiento sobre longwriter-6k lo hace adecuado para redactar secciones largas y cohesionadas, como guías de referencia o artículos técnicos, manteniendo coherencia en ventanas de varios miles de tokens.
- Prototipado de razonamiento en local: con 1,7B parámetros efectivos y pesos BF16, puede ejecutarse en GPUs de consumo, lo que permite experimentar con cadenas de pensamiento extendidas sin depender de infraestructura en la nube.
- Investigación sobre destilación de razonamiento: sirve como referencia para estudiar cómo se transfieren patrones deliberativos de un profesor MoE de 30B a un estudiante denso de 1,7B mediante SFT directo, comparándolo con las otras variantes del catálogo DistilQwen.
- Chat conversacional con contexto largo: la ventana de 40.960 tokens permite mantener conversaciones multi-turno con documentos extensos adjuntos, aunque el entrenamiento se limitó a 4.096 tokens, por lo que el rendimiento más allá de esa longitud no está validado.
- Generación de texto creativo de formato largo: la preservación de cadenas de razonamiento y la capacidad de escritura extendida lo hacen útil para relatos, guiones o artículos que requieran estructura deliberada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 5-6 GB para inferencia con secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,1 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,1-1,3 GB para pesos.
- GPU recomendadas: NVIDIA H100 para entrenamiento (según la model card); para inferencia, cualquier GPU con al menos 6-8 GB de VRAM en BF16, como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en BF16, y en GPUs de 4-6 GB con cuantización a 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; para cuantización, llama.cpp u Ollama requerirían conversión a GGUF no documentada por el autor, y vLLM es compatible con arquitecturas Qwen3 aunque no se menciona explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | ~2,03B (1,7B efectivos) | 40.960 tokens (entrenado a 4.096) | Apache 2.0 | Destilado SFT del profesor Qwen3-30B-A3B-Thinking |
| Qwen3-1.7B (base) | 1,7B | 32.768 tokens (nativo Qwen3) | Apache 2.0 | Modelo original de Alibaba, sin destilación de razonamiento extendido |
| TopologicalQwen | ~1,7B | no disponible | no disponible | Variante del mismo autor con pipeline de destilación topológica completa (BV, detección de saltos, currículo) |
| Qwen3-1.7B-Coder-Distilled-SFT | ~1,7B | no disponible | no disponible | Variante del mismo autor orientada a descomposición jerárquica de problemas de código |

La comparación con Qwen3-1.7B base se basa en que este último es el punto de partida del estudiante; el destilado añade razonamiento extendido a costa de un entrenamiento adicional sobre longwriter-6k. No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el comportamiento de Qwen3, es previsible que arrastre sesgos del corpus original, pero no se aporta evidencia concreta.
- Riesgo de alucinación: no evaluado; el razonamiento extendido puede aumentar la confianza aparente en respuestas incorrectas, y el autor recomienda una penalización de repetición de 1,1-1,2 para evitar bucles de razonamiento.
- Limitación de contexto: aunque la posición máxima es de 40.960 tokens, el entrenamiento se realizó con secuencias de 4.096 tokens, por lo que el rendimiento más allá de esa longitud no está validado y puede degradarse.
- Idiomas: no se especifican idiomas soportados ni evaluados; el uso en castellano no está garantizado por la documentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat de producción: la model card no documenta tool calling, agentes ni evaluaciones de seguridad; el modelo está pensado para investigación y experimentación con razonamiento extendido, y su uso en producción debería ir acompañado de validación propia.
- El autor indica que es la variante SFT directa, más simple y rápida de entrenar que TopologicalQwen, pero sin la precisión estructural de esta última.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base del estudiante: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Variante DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Variante Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Variante DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
