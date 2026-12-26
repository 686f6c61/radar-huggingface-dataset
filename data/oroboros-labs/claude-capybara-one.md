# oroboros-labs/claude-capybara-one

## Resumen

Capybara One es un modelo de lenguaje de propósito general para ejecución local, publicado por oroboros-labs. Los pesos corresponden a una base de arquitectura Qwen2 de 14,8 mil millones de parámetros, distribuida en cuantización Q5_K_M dentro de un único archivo GGUF de 10,5 GB. El autor acompaña los pesos con un `Modelfile` para Ollama que define un marco de identidad a nivel de prompt de sistema, descrito en la model card como "engineering build" y sin componentes propietarios empaquetados.

El modelo está orientado a flujos de trabajo de tipo agente y razonamiento estructurado: la model card describe comportamientos como descomposición por capas de un problema, matrices de verificación cruzada entre afirmaciones, revisión en tres pasadas (borrador, crítica, entrega) y descomposición de escenas para imágenes descritas textualmente. No incluye codificador de visión ni runtime de herramientas; las capacidades de agente dependen del entorno anfitrión.

Su relevancia actual es acotada pero clara: es un empaquetado reproducible de pesos abiertos con licencia Apache-2.0, ejecutable en Ollama con un consumo de memoria de alrededor de 10,5 GB, lo que permite desplegarlo en una GPU de consumo con 12 GB o más, o incluso en CPU con suficiente RAM. El repositorio registra 985 descargas y ningún "like" en el momento de la consulta, y no publica resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 14.770.033.664 (14,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q5_K_M (única publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los pesos; CC BY 4.0 para el marco de identidad y la model card |
| Formato de pesos | GGUF (archivo `capybara-one.Q5_K_M.gguf`, 10.508.875.905 bytes) |

## Arquitectura y entrenamiento

La arquitectura es Qwen2, un transformer decoder-only con atención completa y 14,8 B de parámetros totales, distribuido a través de `llama.cpp` en formato GGUF con cuantización Q5_K_M. El repositorio ocupa 10,5 GB e incluye tres archivos: el GGUF, un `Modelfile` de Ollama (marco de sistema, contexto y plantilla) y un `NOTICE` con atribución de la base y licencia.

No se detalla en la información disponible el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card tampoco describe innovaciones técnicas propias del autor: el único componente añadido sobre la base Qwen2 es el marco de identidad por prompt de sistema, que la propia card califica explícitamente como instrucciones de comportamiento y no como capacidades medidas. No se menciona decodificación especulativa, atención lineal ni ningún mecanismo de aceleración adicional.

## Capacidades

- Generación de texto conversacional y de carácter técnico en registro directo y profesional.
- Razonamiento estructurado mediante descomposición por capas: separar las partes de un problema antes de combinarlas.
- Verificación cruzada de afirmaciones y detección de contradicciones ("cross-check matrix").
- Revisión en tres pasadas: borrador, crítica y entrega.
- Declaración explícita de invariantes y aviso cuando el invariante falla.
- Razonamiento sobre imágenes descritas textualmente mediante descomposición de escena (sujeto, encuadre, movimiento, luz, continuidad); sin codificador de visión.
- Etiquetas think mencionadas en el marco de comportamiento de la model card.
- Integración con Ollama mediante `Modelfile`, plantilla y contexto predefinidos.
- Tool calling y function calling: no disponibles de forma nativa; no se empaqueta runtime de herramientas y las capacidades de agente son responsabilidad del host.
- Capacidades multilingües: no disponibles como dato declarado; no se enumeran idiomas soportados.

## Casos de uso

- Asistente local de desarrollo en estación de trabajo: con 10,5 GB de pesos en Q5_K_M y 16.384 tokens de contexto, el modelo cabe en una GPU de 12 GB y permite consultas de código y explicaciones técnicas sin salida a red, usando `ollama run` directamente sobre el puerto local.
- Revisión de documentos técnicos en tres pasadas: el marco de comportamiento define borrador, crítica y entrega, lo que encaja con la revisión de especificaciones, RFC o documentación de arquitectura donde se necesita separar la generación inicial de la autocrítica.
- Detección de contradicciones en documentación extensa: la matriz de verificación cruzada sirve para contrastar afirmaciones entre secciones de un mismo documento que quepan en la ventana de 16.384 tokens, por ejemplo un pliego de requisitos frente a su memoria técnica.
- Análisis de imágenes a partir de descripciones o enlaces: la descomposición de escena en sujeto, encuadre, movimiento, luz y continuidad permite extraer estructura de una descripción textual, aunque no hay visión real y no debe usarse para inferir contenido visual no descrito.
- Prototipado de flujos de agente en local: al ejecutarse en Ollama expone una API compatible con la de Ollama, lo que permite conectar el modelo a un orquestador propio en el host que gestione las herramientas, dado que el runtime de herramientas no forma parte del build.
- Generación de texto técnico en entornos aislados o con requisitos de soberanía del dato: al ser pesos Apache-2.0 descargables y ejecutables sin servicio externo, es adecuado para entornos sin acceso a internet o con restricciones de fuga de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y advierte expresamente que los porcentajes o pesos citados en el marco de comportamiento son instrucciones de conducta y no cognición medida.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 10,5 GB para los pesos en Q5_K_M, más 1-2 GB de overhead de contexto y caché KV; se recomienda presupuesto de 12 GB o superior para 16.384 tokens de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB). En el ámbito profesional, A100, H100 y L40S disponen de margen sobrado y admitirían mayor paralelismo de contexto o lotes.
- GPU de consumo: cabe en tarjetas de 12 GB con configuración ajustada de contexto y en tarjetas de 16 GB sin problemas. Con 8 GB no caben los pesos en Q5_K_M; sería necesario recurrir a cuantizaciones menores no publicadas en este repositorio.
- Ejecución en CPU: viable con 16 GB de RAM o más, a costa de una latencia muy superior; el formato GGUF es compatible con `llama.cpp`.
- Opciones de despliegue: Ollama mediante el `Modelfile` incluido; `llama.cpp` directamente sobre el GGUF; vLLM y TGI no están documentados para este repositorio.
- Latencia y throughput estimados: no disponible. La información proporcionada no incluye mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Capybara One (oroboros-labs) | 14,8 B | 16.384 | Q5_K_M (GGUF, 10,5 GB) | Apache-2.0 (pesos) / CC BY 4.0 (marco) | Ollama, GGUF |
| Qwen2-14B base | ~14 B | hasta 32.768 en la familia Qwen2 | múltiples | Apache-2.0 | Hugging Face, GGUF, safetensors |
| Qwen2.5-14B-Instruct | ~14 B | 32.768 según documentación pública de la familia | múltiples | Apache-2.0 | Hugging Face, GGUF, vLLM, Ollama |

El dato de contexto de las alternativas procede de la documentación pública de la familia Qwen2 y no está verificado en la información de esta búsqueda. No se dispone de comparativas de rendimiento frente a otros modelos de 14 B porque Capybara One no publica benchmarks.

## Limitaciones y advertencias

- Sin visión real: no existe codificador de visión; cualquier análisis de imagen se limita a texto descriptivo o enlaces aportados por el usuario.
- Sin runtime de herramientas: no hay tool calling nativo empaquetado; las capacidades de agente dependen íntegramente del host.
- Riesgo de alucinación: el modelo declara un comportamiento de verificación cruzada, pero esta es una instrucción de prompt y no reduce por sí misma la tasa de alucinación; conviene verificación humana en salidas técnicas.
- Los porcentajes o pesos mencionados en el marco de comportamiento son instrucciones conductuales, no capacidades medidas, según la propia model card.
- Idiomas soportados no declarados, por lo que no hay garantía de cobertura multilingüe más allá del inglés y castellano de la base Qwen2.
- Doble licencia: los pesos heredan Apache-2.0 de la base Qwen2, mientras que el marco de identidad y la model card se publican bajo CC BY 4.0 con atribución a Oroboros / Anthropic; conviene revisar el `NOTICE` antes de un uso comercial y mantener la atribución.
- La atribución en la model card menciona a Anthropic pese a que la base es Qwen2 y el autor es oroboros-labs; esa marca no implica que el modelo derive de pesos de Anthropic, lo que puede generar confusión en evaluación y cumplimiento.
- Contexto máximo de 16.384 tokens: insuficiente para documentos largos o repositorios extensos sin técnicas de recuperación.
- Métricas de rendimiento no disponibles: no hay evidencia publicada que permita comparar su calidad frente a otras cuantizaciones del mismo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oroboros-labs/claude-capybara-one
- Autor en Hugging Face: https://huggingface.co/oroboros-labs
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentación de reproducibilidad con Ollama (referencia general): https://docs.ollama.com/
- Repositorio de llama.cpp, runtime compatible con GGUF: https://github.com/ggml-org/llama.cpp
