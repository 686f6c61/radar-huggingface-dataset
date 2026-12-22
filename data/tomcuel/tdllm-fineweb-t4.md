# tomcuel/tdllm-fineweb-t4

## Resumen

`tdllm-fineweb-t4` es un modelo de lenguaje decoder-only de estilo Llama, entrenado desde cero (from-scratch) por el usuario tomcuel mediante el framework propio `tiny-decoder-llm`, en la ejecución `fineweb_t4` (step 3815). Se trata de un modelo pequeño de investigación, con 512 dimensiones de modelo, 8 capas y una ventana de contexto de 1024 tokens, entrenado sobre el corpus FineWeb.

Su relevancia es fundamentalmente didáctica y experimental: sirve como referencia reproducible para estudiar el entrenamiento de modelos tipo Llama desde cero, con curvas de entrenamiento publicadas en TensorBoard y un pipeline de generación incluido en el propio repositorio. No está pensado para producción ni para tareas de razonamiento complejo, sino como banco de pruebas de arquitectura y entrenamiento.

El modelo se distribuye en un único fichero `model.pt` de aproximadamente 0,1 GB que contiene los pesos en fp16, la configuración del modelo y el tokenizador, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | no disponible (d_model 512, 8 capas, 8 cabezas de atención con 4 KV) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch, fp16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama, con `d_model` de 512, 8 capas, 8 cabezas de atención y 4 cabezas KV (atención con grouped-query attention), vocabulario de 49152 tokens y contexto máximo de 1024 tokens. Fue entrenado desde cero con el framework `tiny-decoder-llm` del mismo autor, en la ejecución `fineweb_t4`, alcanzando el paso 3815 con una pérdida de validación de 3.539.

El corpus de entrenamiento es FineWeb, según indica el nombre del modelo y de la ejecución. No se dispone de información sobre el número exacto de tokens procesados, la composición detallada del dataset ni si se aplicaron fases de ajuste como RLHF o DPO. Las curvas de entrenamiento están disponibles en la pestaña de métricas de TensorBoard del repositorio.

## Capacidades

- Generación de texto autoregresiva a partir de un prompt, mediante el script `tdllm.use.generate`.
- Interfaz de conversación (`tdllm.use.chat`) prevista para modelos ajustados a chat; el modelo base no está ajustado a chat.
- Tokenizador incluido en el propio fichero de pesos, con vocabulario de 49152 tokens.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Experimentación educativa con arquitecturas Llama: el modelo permite reproducir el entrenamiento desde cero con un framework pequeño y curvas de entrenamiento públicas, útil para cursos y talleres sobre LLMs.
- Investigación sobre escalado y dinámicas de entrenamiento: con 512 dimensiones y 8 capas, sirve para estudiar cómo evoluciona la pérdida de validación (3.539) en función del paso de entrenamiento en un corpus web como FineWeb.
- Pruebas de pipelines de tokenización y generación: el repositorio incluye scripts de generación que permiten validar el flujo completo (tokenizador, carga de pesos fp16, decodificación) antes de escalar a modelos mayores.
- Benchmarking de frameworks de inferencia: al ser un modelo pequeño y con pesos en PyTorch, es adecuado para comparar latencias y consumo de memoria entre backends de inferencia en entornos de desarrollo.
- Generación de texto de dominio general a pequeña escala: puede producir continuaciones de texto coherentes a nivel local en ventanas de hasta 1024 tokens, útil para demos y prototipos internos.
- Base para ajuste fino experimental: al estar bajo licencia MIT y publicarse con tokenizador y configuración, puede servir como punto de partida para experimentos de fine-tuning en tareas concretas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento publicado es la pérdida de validación de 3.539 en el paso 3815.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (el repositorio completo ocupa 0,1 GB), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX, RTX, integradas con soporte CUDA).
- Opciones de despliegue: scripts propios del repositorio `tiny-decoder-llm` (`tdllm.use.generate`, `tdllm.use.chat`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de pequeños decoders de investigación (d_model 512, 8 capas, contexto 1024), pero no se han publicado métricas que permitan una comparación rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tdllm-fineweb-t4 | no disponible (d_model 512, 8 capas) | 1024 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de muy pequeño tamaño (d_model 512, 8 capas): su calidad de generación es limitada y no es adecuado para tareas de razonamiento, código o matemáticas complejas.
- Ventana de contexto reducida (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- No está ajustado a chat: la interfaz `tdllm.use.chat` está pensada para modelos fine-tuned a chat, por lo que el modelo base no seguirá instrucciones de forma fiable.
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo, propio de un modelo entrenado solo hasta el paso 3815.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb, puede heredar sesgos del corpus web.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías ni soporte del autor.
- No se documenta soporte para cuantización ni para backends de inferencia optimizados, lo que limita su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tomcuel/tdllm-fineweb-t4
- Repositorio del framework: https://github.com/tomcuel/tiny-decoder-llm
