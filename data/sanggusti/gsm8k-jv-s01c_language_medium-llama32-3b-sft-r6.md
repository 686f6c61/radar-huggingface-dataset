# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El identificador sugiere que se ha entrenado sobre una variante del dataset GSM8K, probablemente en javanes (por el segmento "jv" del nombre), y con una configuracion de entrenamiento etiquetada como "language_medium" y "r6", que podria corresponder a la sexta iteracion o ronda de un experimento de ajuste. El modelo tiene 3.212.749.824 parametros reales segun los pesos en safetensors y ocupa 6,5 GB en el repositorio.

La relevancia de este modelo es limitada y muy especifica: se trata de un checkpoint de investigacion sin model card sustantiva, sin licencia declarada, sin idiomas documentados y sin resultados de evaluacion publicados. No es un modelo listo para produccion ni un lanzamiento oficial de Meta; es un artefacto derivado del Llama 3.2 3B, con toda la incertidumbre que ello implica sobre datos de entrenamiento, sesgos y calidad final.

Para desarrolladores e investigadores, este modelo solo resulta util como referencia de un experimento concreto de SFT sobre razonamiento matematico en un idioma de bajos recursos. Cualquier evaluacion seria requiere inspeccionar los pesos, reproducir el entrenamiento o contactar con el autor, ya que la informacion publicada es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el base Llama 3.2 3B soporta 128.000 tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles (el nombre sugiere javanes, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Etiquetas | trl, sft, conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El modelo se ha sometido a un ajuste fino supervisado (SFT) mediante la libreria TRL, segun las etiquetas del repositorio. No se especifica el dataset exacto, el numero de tokens de entrenamiento, la composicion de los datos, ni si hubo etapas posteriores de RLHF o DPO. El nombre del repositorio apunta a GSM8K como fuente de datos, lo que sugiere un enfoque en razonamiento aritmetico de varios pasos, pero no hay confirmacion en la model card.

La model card es la plantilla autogenerada de Hugging Face, con todos los campos marcados como "[More Information Needed]". No se documentan hiperparametros, regimen de precision (fp32, bf16, fp16), infraestructura de computo, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de lo inferido del nombre y las etiquetas seria especulativa.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B.
- Razonamiento aritmetico de varios pasos, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado).
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas.
- Capacidades multilingues: no confirmadas; el nombre sugiere javanes, pero el modelo base Llama 3.2 esta optimizado para ingles y otros idiomas mayoritarios.
- Tool calling y function calling: no documentado en este ajuste (el base Llama 3.2 3B lo soporta, pero no se garantiza tras el SFT).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre razonamiento matematico en javanes: el modelo puede servir como punto de partida para estudiar como el SFT sobre GSM8K afecta al rendimiento en un idioma de bajos recursos, comparando con el base sin ajustar.
- Reproduccion de experimentos de SFT: util para validar recetas de entrenamiento con TRL sobre modelos de 3B, siempre que se documente el proceso a partir de los pesos.
- Generacion de cadenas de razonamiento aritmetico: en entornos controlados, podria emplearse para producir soluciones paso a paso a problemas de matematicas de nivel escolar, con verificacion humana obligatoria.
- Base para nuevos ajustes: al ser un checkpoint intermedio, puede servir como inicializacion para experimentos posteriores de SFT o DPO en el mismo dominio.
- Evaluacion comparativa de checkpoints: util en estudios que comparan distintas rondas ("r6") de un mismo pipeline de entrenamiento.
- Demostraciones academicas: para ilustrar el impacto del SFT en modelos pequenos dentro de cursos o talleres, sin pretension de uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- Cuantizacion a 8 bits: alrededor de 3,5-4 GB de VRAM, viable en GPUs consumer de gama media.
- Cuantizacion a 4 bits (si se genera GGUF/AWQ): alrededor de 2-2,5 GB, cabe en GPUs con 6-8 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para despliegues concurrentes.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superiores en bf16; en 4 bits, en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM (si se convierte el checkpoint), llama.cpp/Ollama (requiere conversion a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6 | 3.212.749.824 | no disponible | no disponible | Hugging Face | Checkpoint de investigacion sin documentacion |
| meta-llama/Llama-3.2-3B | 3.210.000.000 aprox. | 128.000 tokens | Llama 3.2 Community License | Hugging Face, oficial | Modelo base oficial, documentado y evaluado |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | Llama 3.2 Community License | Hugging Face, oficial | Version instruida oficial con RLHF |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face, oficial | Alternativa abierta con licencia permisiva |

La comparacion directa con el base oficial es la mas informativa: este ajuste hereda la arquitectura y el tokenizador de Llama 3.2 3B, pero pierde la documentacion, la licencia clara y las evaluaciones publicadas del modelo original. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (Apache 2.0 frente a no disponible) y la trazabilidad del entrenamiento.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: todos los campos estan sin rellenar, lo que impide conocer datos de entrenamiento, hiperparametros y evaluaciones.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, al derivar de Llama 3.2, hereda las restricciones de la Llama 3.2 Community License, que exigen cumplimiento de su politica de uso aceptable.
- Idiomas no documentados: el nombre sugiere javanes, pero no se confirma; el rendimiento en castellano o en otros idiomas es incierto.
- Riesgo de alucinacion: al ser un modelo de 3B ajustado sobre un dataset especifico, es propenso a errores en razonamiento fuera del dominio de entrenamiento.
- Sesgos desconocidos: no se han realizado evaluaciones de sesgo ni de seguridad.
- Contexto no confirmado: aunque el base soporta 128.000 tokens, el ajuste podria haber reducido la ventana efectiva; no hay datos.
- Sin garantias de tool calling ni de comportamiento agentico tras el SFT.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura (2026-12-10) en los metadatos: inconsistencia que sugiere datos de catalogo poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria TRL: https://github.com/huggingface/trl
- Dataset GSM8K (paper): https://arxiv.org/abs/2110.14168
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
