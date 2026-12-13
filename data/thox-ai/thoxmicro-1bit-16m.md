# Thox-ai/ThoxMicro-1bit-16M

## Resumen

ThoxMicro-1bit-16M es un modelo de lenguaje de escala microscópica desarrollado por Thox-ai (THOX.ai) dentro de su familia ThoxMicro. Se trata de un decodificador ternario BitNet b1.58 entrenado desde cero sobre el corpus TinyStories, con 15.737.088 parámetros totales y un 86,6 % de pesos en formato ternario. Su objetivo no es competir en capacidades generales, sino servir como modelo de referencia para despliegue local-first en dispositivos de borde (edge) de la propia plataforma THOX: ThoxAir, ThoxMini, ThoxClip y ThoxKey.

El modelo se distribuye exclusivamente en formato GGUF con dos cuantizaciones: Q8_0 (17 MB) y TQ2_0 (8 MB), además de un Modelfile para Ollama. Está pensado para ejecutarse en hardware muy limitado (placas Allwinner A733 con 4 o 12 GB de RAM, o incluso un host con 8 GB) con ventanas de contexto de hasta 32.768 tokens en las configuraciones de mayor memoria. La licencia es Apache-2.0 y el único idioma declarado es el inglés.

Es relevante ahora como ejemplo práctico de entrenamiento con cuantización consciente (QAT) en layout ternario y de empaquetado para inferencia en llama.cpp/Ollama. No obstante, sus resultados publicados en razonamiento (GSM8K, MATH, ARC-Challenge) son del 0,0 %, y no soporta tool calling nativo, por lo que debe evaluarse como artefacto de investigación y no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 ternary decoder (transformer denso) |
| Parámetros totales | 15.737.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir) / 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantización | Q8_0 (17 MB), TQ2_0 (8 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 y TQ2_0) + Modelfile de Ollama |
| Capas | 16 |
| Dimensión oculta | 256 |
| Proporción de pesos ternarios | 86,6 % |
| Corpus de entrenamiento | TinyStories |
| Pico de RAM medido | 243 MB (contexto 8.192) / 719 MB (contexto 32.768) |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer de 16 capas y dimensión oculta 256, construido sobre el esquema BitNet b1.58, en el que la mayor parte de los pesos se restringen a valores ternarios (-1, 0, +1). Según la model card, el 86,6 % de los pesos son ternarios, lo que permite almacenar el modelo en 8 MB con la cuantización TQ2_0. El entrenamiento se realizó desde cero (from-scratch) sobre TinyStories, un corpus de relatos infantiles sintéticos diseñado para estudiar el aprendizaje de lenguaje a pequeña escala, e incorpora cuantización consciente del entrenamiento (QAT) para que los pesos ternarios sean funcionales en inferencia.

La información disponible no detalla el número exacto de tokens vistos, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La model card advierte que los archivos ternarios (TQ2_0) requieren una compilación reciente de llama.cpp, mientras que Ollama y LM Studio solo cargan el archivo Q8_0.

## Capacidades

- Generación de texto en inglés a partir de prompts cortos, orientada a relatos simples propios del dominio TinyStories.
- No soporta tool calling ni function calling: la model card indica explícitamente "tool calls not supported" y el modelo de Ollama no declara la capacidad de herramientas.
- No dispone de modo de razonamiento ni de etiquetas think; la evaluación se ejecutó sin thinking mode.
- No soporta agentes ni razonamiento multi-paso: los benchmarks de matemáticas y razonamiento arrojan 0,0 %.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No tiene visión, audio ni otras modalidades.
- Ejecutable en llama.cpp, Ollama y LM Studio (este último solo con Q8_0), con huella de memoria muy reducida.

## Casos de uso

- Prototipado de pipelines de inferencia en llama.cpp: sirve para validar integraciones de carga de GGUF, plantillas y parámetros de muestreo con un modelo de 8-17 MB antes de pasar a modelos mayores.
- Pruebas de despliegue en Ollama: permite verificar el flujo `ollama run` y el empaquetado de Modelfiles en entornos de CI sin consumo relevante de recursos.
- Demostración de cuantización ternaria: útil en docencia e investigación para ilustrar cómo se comporta un modelo BitNet b1.58 con QAT frente a su versión Q8_0.
- Generación de texto de relleno en pruebas de interfaz: al producir respuestas cortas (mediana de 40-97 tokens según el conjunto), sirve para poblar UIs de chat en tests automatizados.
- Validación de hardware de borde: con un pico de 243 MB a contexto 8.192, permite comprobar el funcionamiento de placas Allwinner A733 y dispositivos con RAM limitada antes de desplegar modelos de mayor tamaño.
- Benchmark de infraestructura: como modelo de referencia en la evaluación estándar THOX, sirve para calibrar latencias y consumo en dispositivos THOX frente a otros modelos de la familia.
- Experimento educativo sobre TinyStories: permite reproducir la curva de aprendizaje de un modelo pequeño entrenado desde cero sobre un corpus controlado.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación estándar THOX, 150 ítems por conjunto, Ollama 0.40.17, sin thinking mode, semilla por ítem, ejecutado el 2026-12-03):

| Test | Base | ThoxMicro-1bit-16M |
|---|---|---|
| GSM8K accuracy | no medido | 0,0 % |
| MATH L1-4 accuracy | no medido | 0,0 % |
| ARC-Challenge accuracy | no medido | 0,0 % |
| GSM8K mediana de tokens de respuesta | no medido | 58 |
| MATH mediana de tokens de respuesta | no medido | 97 |
| ARC mediana de tokens de respuesta | no medido | 40 |
| Tool calls (nativo / exacto) | no medido | no soportado |

La model card advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que las cifras cercanas deben tratarse como empates. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 243 MB de pico con contexto de 8.192 tokens; 719 MB de pico con contexto de 32.768 tokens (mediciones del autor en Q8_0).
- Tamaño en disco: 17 MB (Q8_0) y 8 MB (TQ2_0).
- GPU recomendadas: no requiere GPU; el modelo está pensado para CPU en placas Allwinner A733 y hosts con 8 GB de RAM. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutarlo sobradamente.
- Cabe en cualquier GPU consumer e incluso en microcontroladores y SBC con RAM limitada.
- Opciones de despliegue: Ollama (`Thox-ai/thoxmicro-1bit-16m:q8_0`), llama.cpp (`llama-cli` con el GGUF), LM Studio (solo Q8_0). Los archivos TQ2_0 requieren una compilación reciente de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThoxMicro-1bit-16M | 15,7 M | 8.192-32.768 | GGUF Q8_0 / TQ2_0 | Apache-2.0 | BitNet b1.58, TinyStories, 0 % en GSM8K/MATH/ARC |
| ThoxMicro-1bit-9M | no disponible | no disponible | GGUF | Apache-2.0 | Hermano menor de la misma familia; la model card indica que ninguno sustituye al otro |
| Modelos TinyStories convencionales (p. ej. GPT-Neo-125M ajustado) | ~125 M | 2.048 típico | safetensors/GGUF | variable | Referencia habitual en el corpus, pero sin datos comparativos publicados aquí |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada; la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Rendimiento nulo en razonamiento: 0,0 % en GSM8K, MATH L1-4 y ARC-Challenge, lo que descarta su uso para tareas que requieran lógica o cálculo.
- Sin soporte de tool calling ni de agentes, lo que impide integrarlo en pipelines que dependan de function calling.
- Entrenado únicamente sobre TinyStories y en inglés: el dominio y el vocabulario están muy acotados; fuera de ese registro la calidad cae drásticamente.
- Riesgo alto de alucinación y de respuestas incoherentes en prompts ajenos al corpus de entrenamiento.
- Sesgos: no se documentan análisis de sesgo en la model card; al derivarse de un corpus sintético de relatos infantiles, puede reproducir estereotipos presentes en dicho corpus.
- Licencia Apache-2.0: permite uso comercial, pero el estado declarado es "RESEARCH MODEL", por lo que no hay garantías de idoneidad para producción.
- Los archivos TQ2_0 solo funcionan con compilaciones recientes de llama.cpp; Ollama y LM Studio cargan exclusivamente Q8_0.
- Las cifras de benchmarks provienen de un único PC y conjuntos pequeños (±4 a ±7 puntos), por lo que su precisión estadística es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMicro-1bit-16M
- Descarga directa de GGUF: https://huggingface.co/Thox-ai/ThoxMicro-1bit-16M/resolve/main/thoxmicro-1bit-16m.Q8_0.gguf
- Descarga directa TQ2_0: https://huggingface.co/Thox-ai/ThoxMicro-1bit-16M/resolve/main/thoxmicro-1bit-16m.TQ2_0.gguf
- Ejecución en Ollama: `ollama run Thox-ai/thoxmicro-1bit-16m:q8_0`
- Paper de BitNet b1.58: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
- Blog o demo de THOX.ai: no disponible en la información proporcionada
