# Outlier-Ai/Outlier-Compact-14B-MLX-4bit

## Resumen

Outlier-Compact-14B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por Outlier-Ai para su ejecucion local en Apple Silicon mediante la libreria MLX. El modelo conserva la arquitectura transformer decoder-only densa de Qwen2.5, con 14.770.033.664 parametros totales y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. La cuantizacion 4-bit reduce el peso en disco a aproximadamente 16,7 GB, lo que permite ejecutarlo en Macs con memoria unificada de 24 GB o superior.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de investigacion que el propio autor marca como superado y no recomendado para produccion, preservado unicamente por reproducibilidad. Por otro lado, sirve como referencia tecnica de como se comporta Qwen2.5-14B-Instruct bajo cuantizacion agresiva en hardware de consumo, un escenario cada vez mas comun para despliegues on-device y offline.

El modelo esta pensado para generacion de texto, conversacion multi-turno, function calling y razonamiento general en 15 idiomas. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque el autor advierte que las cifras de rendimiento de la model card original son provisionales y provienen de experimentos internos no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; hasta 131.072 con YaRN |
| Tipos de cuantizacion | 4-bit (MLX); el autor etiqueta tambien AWQ en los tags |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only denso con atencion por grupos (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). Qwen2.5 fue entrenado sobre aproximadamente 18 billones de tokens segun la documentacion publica de Alibaba, con una fase posterior de ajuste supervisado y optimizacion por preferencias humanas (RLHF/DPO) para alineamiento conversacional e instrucciones. La model card de esta cuantizacion no aporta detalles adicionales sobre el dataset ni sobre el proceso de alineamiento.

La contribucion de Outlier-Ai se limita a la cuantizacion en 4 bits para MLX, el framework de Apple para ejecucion de redes neuronales sobre Metal en chips M1, M2, M3 y M4. No se documentan adaptadores LoRA, destilaciones ni modificaciones arquitectonicas; el autor menciona que el repositorio podria contener "adaptadores experimentales u overlays" sin especificar cuales. No hay informacion disponible sobre decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia en esta publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en 15 idiomas, con especial solidez en ingles y chino.
- Razonamiento general, matematicas y codigo, heredados del modelo base Qwen2.5-14B-Instruct.
- Function calling y tool use, con soporte de plantillas de chat compatibles con el formato Qwen.
- Razonamiento multi-paso y uso como backend de agentes, aunque sin modo "thinking" explicito.
- Capacidad de seguir instrucciones complejas y mantener contexto largo dentro de los 32.768 tokens nativos.
- Ejecucion totalmente offline y on-device en Apple Silicon, sin dependencia de servicios en la nube.
- No dispone de vision, audio ni otras modalidades; es exclusivamente texto.

## Casos de uso

- Asistente de escritorio offline en macOS: el modelo puede gestionar conversaciones multi-turno con 32.768 tokens de contexto en una app nativa MLX, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad estrictos.
- Generacion de codigo en local: integrado en editores o scripts mediante function calling, permite autocompletar y refactorizar codigo sin conexion, aprovechando la calidad del modelo base en lenguajes como Python, JavaScript o SQL.
- Procesamiento de documentos largos en el dispositivo: resumen y extraccion de informacion de contratos, informes o articulos de hasta decenas de miles de tokens, con la ventaja de que el contenido no sale del equipo.
- Atencion al cliente en prototipos: util para validar flujos conversacionales multi-turno en demos internas antes de migrar a un modelo de produccion, gracias a su soporte de tool calling para consultar APIs.
- Traduccion y localizacion multilingue: con 15 idiomas soportados, puede emplearse en pipelines de traduccion automatica o generacion de contenido localizado, especialmente entre ingles, chino y lenguas europeas.
- Analisis de datos asistido: generacion de consultas SQL, explicaciones de resultados y scripts de analisis en notebooks locales, sin coste de API y con latencia aceptable en un Mac con memoria unificada suficiente.
- Educacion y tutoria personalizada: respuestas razonadas paso a paso en matematicas y ciencias, ejecutadas en el portatil del estudiante sin cuotas ni conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original indica explicitamente que las cifras mencionadas en revisiones anteriores eran de experimentos internos y no de las pruebas de release, y que deben tratarse como provisionales. No se aportan valores de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: entre 18 y 20 GB para inferencia en 4 bits con contexto moderado; el repositorio ocupa 16,7 GB en disco.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante Metal y MLX. No es ejecutable en GPUs NVIDIA o AMD con este formato.
- Cabe en Mac con 24 GB de memoria unificada o superior; en equipos de 16 GB puede funcionar con contextos reducidos, aunque con riesgo de swapping.
- Opciones de despliegue: libreria MLX (`mlx-lm`), `mlx_lm.generate` y `mlx_lm.server` para exponer una API compatible con OpenAI; tambien puede integrarse en aplicaciones nativas mediante el framework MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier-Compact-14B-MLX-4bit | 14,77 B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, solo MLX |
| Qwen2.5-14B-Instruct (original) | 14,77 B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, safetensors BF16 |
| Outlier-Lite-9B-MLX-4bit | no disponible | no disponible | no disponible | Hugging Face (tier actual del autor) |
| Outlier-Core-27B-MLX-4bit | no disponible | no disponible | no disponible | Hugging Face (tier actual del autor) |

La comparacion directa con el modelo base original es la mas informativa: misma arquitectura y licencia, pero el original en BF16 requiere aproximadamente 28 GB de memoria, mientras que esta cuantizacion reduce el peso a la mitad a costa de una posible perdida de precision no cuantificada en la informacion disponible. Los tiers actuales del mismo autor (Lite 9B y Core 27B) sustituyen a este checkpoint en la aplicacion Outlier.

## Limitaciones y advertencias

- Modelo marcado como superado por el propio autor: la model card indica que es un artefacto de investigacion preservado por reproducibilidad y que no se recomienda como descarga de produccion.
- Las cifras tecnicas de revisiones anteriores de la model card se describen como provisionales y no verificadas.
- Riesgo de alucinacion inherente a los modelos de 14 B, especialmente en tareas factuales especializadas o contextos muy largos.
- La cuantizacion 4-bit puede degradar el rendimiento en matematicas, codigo y razonamiento respecto al modelo en BF16; no se aportan mediciones de esta perdida.
- Compatibilidad limitada a Apple Silicon: no es desplegable en GPUs NVIDIA, AMD ni en servidores x86 convencionales con este formato.
- Sesgos conocidos del modelo base Qwen2.5, no evaluados especificamente en esta cuantizacion; se recomienda auditoria propia antes de uso en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantias ni soporte sobre este checkpoint.
- El tag "awq" presente en los metadatos no esta justificado en la model card, que solo describe cuantizacion MLX de 4 bits; conviene verificar el metodo real antes de confiar en el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Compact-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Sitio del autor: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B MLX: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
