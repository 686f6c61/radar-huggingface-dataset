# udgamlabs/Gargi-MLX

## Resumen

Gargi-MLX es la conversión al formato MLX del modelo Gargi, un modelo de lenguaje pequeño desarrollado desde cero por Udgam Labs, un laboratorio de investigación independiente. Con 384,4 millones de parámetros, está diseñado para ejecutarse de forma eficiente en hardware de Apple Silicon (chips M1, M2, M3 y M4), aprovechando el framework MLX de Apple para inferencia optimizada en memoria unificada. El modelo base se publica bajo licencia Apache-2.0 y está orientado a generación de texto conversacional en inglés.

La relevancia de esta ficha radica en que Gargi-MLX es un ejemplo de modelo entrenado desde cero (no un fine-tuning de un modelo existente) por un laboratorio pequeño, con un tamaño que permite ejecución local en portátiles y equipos de sobremesa con chip Apple. La conversión a MLX en bf16 ocupa 769 MB, lo que lo hace adecuado para prototipado rápido, experimentación educativa y despliegue en entornos con recursos limitados. El repositorio tiene 521 descargas y no cuenta con likes, lo que sugiere un modelo de nicho con adopción temprana.

La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: la model card remite explícitamente a la ficha del modelo base Gargi para evaluación, seguridad y limitaciones, datos que no se han proporcionado en esta consulta. Por tanto, varios apartados de esta ficha indican "no disponible" en lugar de especular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo gemma4_text, según tags de Hugging Face); detalles internos no disponibles |
| Parametros totales | 384.389.268 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (único formato publicado en este repo); no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16, 769 MB) |

## Arquitectura y entrenamiento

La información disponible indica que Gargi es un modelo entrenado desde cero (tag "from-scratch") por Udgam Labs, con 384,4 millones de parámetros y arquitectura de tipo transformer etiquetada como "gemma4_text" en los tags de Hugging Face. Gargi-MLX es una conversión cuantizada del modelo base Gargi a MLX en bf16, no un reentrenamiento: la relación declarada es "quantized" respecto al modelo base. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

La model card de Gargi-MLX remite explícitamente a la ficha del modelo base para obtener detalles sobre evaluación, seguridad y limitaciones, lo que confirma que la conversión no introduce cambios arquitectónicos ni de entrenamiento respecto al original. Cualquier afirmación sobre el proceso de entrenamiento requeriría consultar la model card de udgamlabs/Gargi, no incluida en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline declarado (text-generation).
- Modelo de lenguaje pequeño (384M parámetros) orientado a tareas de generación y diálogo.
- Ejecución nativa en Apple Silicon mediante MLX, con integración en `mlx-lm` para chat e inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: gracias a su tamaño de 384M parámetros y formato MLX bf16 (769 MB), se puede ejecutar en un MacBook con chip M1 o superior usando `mlx_lm.chat`, ideal para experimentar con generación de texto sin depender de la nube.
- Generación de texto asistida en aplicaciones de escritorio: el modelo puede integrarse en apps nativas de macOS mediante MLX para autocompletar, resumir o redactar textos breves en inglés, con latencia baja al residir en memoria unificada.
- Educación e investigación: al ser un modelo entrenado desde cero y de pequeño tamaño, es útil para estudiar el comportamiento de transformers pequeños, analizar sesgos y realizar experimentos controlados sin grandes recursos de cómputo.
- Chatbots de dominio acotado: para asistentes conversacionales en inglés con alcance limitado (FAQ, soporte básico), el modelo puede desplegarse localmente y personalizarse mediante prompting sin costes de API.
- Pruebas de pipelines de inferencia: sirve como modelo de referencia para validar flujos con `mlx-lm`, comparar rendimiento entre formatos (safetensors MLX frente a otros) y medir throughput en hardware Apple.
- Generación de contenido de bajo riesgo: borradores de correos, descripciones cortas o textos creativos simples en inglés, donde la calidad de un modelo de 384M puede ser suficiente y el coste de ejecución es prácticamente nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de Gargi-MLX remite a la ficha del modelo base (udgamlabs/Gargi) para evaluación, pero esos datos no se han proporcionado en esta consulta. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada: al ser un modelo MLX para Apple Silicon, utiliza memoria unificada. En bf16 ocupa aproximadamente 769 MB de pesos, más overhead de inferencia; se estima un consumo total inferior a 2 GB en la mayoría de configuraciones.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (incluidas variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA/AMD en este formato; para esas plataformas habría que usar el modelo base en otro formato (no documentado aquí).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también en equipos con al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (chat y generate), integración con MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gargi-MLX | 384M | no disponible | Apache-2.0 | Hugging Face (MLX) | Conversión MLX de Gargi; solo inglés |
| Gargi (base) | 384M | no disponible | Apache-2.0 | Hugging Face | Modelo original; evaluación y limitaciones en su ficha |
| Modelos pequeños comparables (p. ej., TinyLlama, Phi-1.5) | 1.1B–1.3B | 2K–4K típicamente | Apache-2.0 / MIT | Hugging Face | No se dispone de datos de rendimiento de Gargi para comparar |

No se dispone de datos de benchmarks de Gargi-MLX que permitan una comparación cuantitativa con alternativas. La comparativa se limita a parámetros, licencia y disponibilidad; el rendimiento relativo es "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; la model card remite a la ficha del modelo base para este punto.
- Riesgo de alucinación: inherente a modelos de lenguaje pequeños; no se han publicado evaluaciones específicas para Gargi.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: al ser un modelo de 384M parámetros, su calidad en tareas complejas (razonamiento, código, matemáticas) será limitada; no se recomienda para aplicaciones críticas sin evaluación previa. La model card advierte explícitamente de que comparte las limitaciones de Gargi ("where it falls short").
- Formato específico: este repositorio es una conversión MLX; para otros entornos (NVIDIA, CPU sin MLX) habría que usar el modelo base u otra conversión no documentada aquí.

## Enlaces

- Hugging Face (Gargi-MLX): https://huggingface.co/udgamlabs/Gargi-MLX
- Modelo base (Gargi): https://huggingface.co/udgamlabs/Gargi
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/gargi
- Notas de investigación: https://udgamlabs.com/research/gargi
- Sitio web de Udgam Labs: https://udgamlabs.com
