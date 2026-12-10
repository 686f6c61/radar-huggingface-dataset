# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo experimental de generación de texto publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se trata de un híbrido construido mediante fusión a nivel de pesos de dos arquitecturas distintas: el cuerpo y la MLP de Gemma-3 (1B) y la atención y la cabeza de Qwen3-14B, proyectadas y alineadas al tamaño oculto de Gemma. El resultado no es un modelo de 14B efectivos, sino un modelo de aproximadamente 1.009 millones de parámetros totales según los safetensors del repositorio, pese a la nomenclatura "Q14B" del identificador.

La propuesta técnica del autor se apoya en una formulación matemática propia denominada Discrepancy Calculus (DISC), y en concreto en la Gap Envelope Integral (GEI), que pretende medir la discontinuidad introducida en las fronteras de capa donde se encuentran las representaciones de ambas arquitecturas. El modelo se ha sometido a un ajuste supervisado (SFT) para razonamiento paso a paso y, en esta variante, incorpora escalado de RoPE de tipo Yarn con una ratio 1:1 respecto a un `max_position_embeddings` declarado de 524288.

Su relevancia es fundamentalmente investigadora: explora si es viable combinar tokenizador, atención y MLP de modelos con geometrías de representación incompatibles sin adaptadores intermedios. No obstante, la información pública es escasa, no hay benchmarks publicados y el propio autor lo restringe a investigación, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida por fusión de pesos: cuerpo y MLP de Gemma-3 (1B) con atención estilo Qwen3 proyectada a la dimensión oculta de Gemma; transformer denso |
| Parametros totales | 1.009.478.016 (según safetensors del repositorio) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | `max_position_embeddings` declarado de 524288 con RoPE scaling Yarn ratio 1:1; el contexto efectivo no está validado ni documentado |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye safetensors en bfloat16; no se publican GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Gemma-3 de 26 capas, dimensión oculta 1152 y MLP de 6912, sobre el que se injerta una atención de estilo Qwen con cabezas reagrupadas a la configuración 4×256 de Gemma. La model card describe dos geometrías en juego: la de Gemma (hidden 1152) y la de Qwen (head_dim 128, hidden 5120, intermediate_size 17408, 40 cabezas de atención, 8 cabezas KV y 40 capas). La fusión se realiza capa por capa con alineamiento de embeddings posterior, y el tokenizador y la plantilla de chat empleados son los de Gemma-3. Esta variante añade escalado Yarn de RoPE.

El entrenamiento consiste en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda corta de 8 pasos de realineamiento de embeddings tras la fusión, y aproximadamente 256 pasos de SFT sobre una mezcla de TIGER-Lab/MathInstruct y ultrachat_200k, orientados a seguimiento de instrucciones y razonamiento paso a paso. El stack declarado es TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0 y Datasets 4.4.1. No se documenta número total de tokens, composición detallada del dataset ni fases de RLHF o DPO. La innovación declarada es la propia metodología DISC/GEI para cuantificar el desajuste en las fronteras de fusión, sin validación externa publicada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat de Gemma-3.
- Razonamiento paso a paso mediante SFT específico y etiquetas think en la plantilla de prompt.
- Aritmética y resolución de problemas matemáticos básicos, por el entrenamiento sobre MathInstruct.
- Seguimiento de instrucciones y ayuda a la escritura o al análisis, según los usos previstos declarados.
- Base para ajuste adicional (SFT o RLHF), tal como indica el autor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multimodales, de visión o audio: no disponibles (aunque el backbone Gemma-3 sea multimodal, la fusión descrita es solo de texto).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación en fusión de modelos: servir como banco de pruebas para estudiar si el alineamiento de embeddings entre arquitecturas dispares (Gemma y Qwen) preserva capacidades, midiendo el desajuste con la formulación GEI del autor.
- Experimentos de escalado de contexto: evaluar empíricamente el comportamiento del escalado Yarn declarado a 524288 posiciones, comprobando degradación de perplejidad a distintas longitudes.
- Generación de explicaciones paso a paso en inglés: para tareas educativas o de depuración donde se quiera un razonamiento explícito con etiquetas think, siempre con revisión humana.
- Prototipado rápido de asistentes conversacionales en inglés: al ocupar aproximadamente 2 GB en bfloat16 (1.009 millones de parámetros), cabe en GPU de consumo y permite iterar en local sin infraestructura dedicada.
- Base para SFT de dominio: el autor lo plantea explícitamente como punto de partida para ajuste adicional sobre datos propios, aprovechando el tokenizador Gemma-3 y la plantilla de chat ya integrada.
- Docencia y divulgación sobre arquitecturas híbridas: ilustrar en un curso o artículo cómo se combinan atención y MLP de modelos distintos y qué artefactos aparecen en las fronteras de capa.
- Comparación de tokenizadores: analizar el impacto de usar el tokenizador de Gemma con una atención entrenada originalmente con el de Qwen, un escenario útil para estudiar desalineamientos de vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en bfloat16 para los 1.009 millones de parámetros, más overhead de activaciones y caché KV; con contexto largo el consumo de caché crece de forma significativa.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en bfloat16 o float16; A100 o H100 solo resultan útiles para entrenamiento o para probar contextos muy largos.
- GPU de consumo: sí, cabe en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de 8 GB con margen ajustado.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (el modelo declara `endpoints_compatible`) y, previsiblemente, vLLM; no hay GGUF publicado, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q14B | 1.009 M | 524288 declarado (sin validar) | OSL-3.0 | Hugging Face, safetensors | Fusión experimental Gemma-3 + Qwen3, solo inglés |
| google/gemma-3-1b-it | 1.000 M aprox. | 32768 | Gemma Terms of Use | Hugging Face, amplia difusión | Modelo base original, multimodal, multilingüe, estable |
| Qwen/Qwen3-14B | 14.000 M aprox. | 32768 nativo (extensible) | Apache 2.0 | Hugging Face, muy extendido | Modelo denso de referencia, multilingüe, con modo thinking |
| Qwen3-1.7B | 1.700 M aprox. | 32768 nativo | Apache 2.0 | Hugging Face | Alternativa pequeña consolidada con benchmarks públicos |

La comparación directa con Qwen3-14B no es homogénea: pese al nombre, Qemma-Q14B tiene un orden de magnitud menos de parámetros y carece de evaluaciones publicadas, por lo que no puede situarse en la misma categoría de rendimiento.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones independientes; el rendimiento real es desconocido y no puede compararse con modelos consolidados.
- El identificador "Q14B" induce a error: el recuento real de safetensors es de 1.009 millones de parámetros, no 14.000 millones.
- La fusión a nivel de pesos entre arquitecturas con tokenizadores y geometrías distintas puede producir degradación de coherencia, repeticiones y artefactos no documentados.
- Riesgo elevado de alucinación; el propio autor lo advierte y lo excluye de decisiones médicas, legales, financieras o de seguridad crítica.
- Contexto declarado de 524288 posiciones sin validación empírica publicada; el comportamiento más allá del contexto nativo de los modelos base es incierto.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Licencia OSL-3.0: conviene revisar sus cláusulas (incluida la reciprocidad sobre obras derivadas) antes de cualquier uso comercial.
- Sin versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos sin GPU o con poca VRAM.
- Documentación escasa y basada en una formulación matemática propia sin revisión por pares; trátese como artefacto de investigación, no como producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base Gemma-3-1B-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
