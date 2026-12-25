# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de generacion de texto de autor individual (reaperdoesntknow, Convergent Intelligence LLC) construido como un hibrido a nivel de pesos entre Gemma-3 (1B) y Qwen-3 (0.6B). La arquitectura conserva el cuerpo y el MLP de Gemma-3 (26 capas, hidden size 1152, MLP 6912) y sustituye la atencion y la cabeza de salida por las de Qwen-3, reproyectadas y alineadas con el tamano oculto de Gemma en 4 cabezas de 256 dimensiones. El resultado es un modelo de aproximadamente 1B de parametros totales con tokenizer y plantilla de chat de Gemma-3.

Sobre la fusion base se ha aplicado un ajuste supervisado (SFT) orientado a seguir instrucciones y razonamiento paso a paso, con datos de tres conjuntos: Alpaca-cleaned, OpenO1-SFT y un subconjunto de razonamiento STEM destilado de gpt-oss-120b. La variante Redux incorpora ademas una segunda fusion con Qwen3-0.6B y escalado de posiciones RoPE de tipo YaRN en ratio 1:1 respecto a `max_position_embeddings`, con el objetivo declarado de ampliar la ventana de contexto efectiva.

Es relevante para desarrolladores que exploran tecnicas de fusion de modelos de distinto tokenizer y arquitectura, y como alternativa ligera para inferencia en CPU o GPU de gama de entrada, aunque su entrenamiento (unas 1.152 actualizaciones en total) es muy limitado y su soporte es esencialmente experimental y solo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion estilo Qwen repartida en 4 cabezas de 256 antes + RoPE scaling YaRN 1:1 |
| Parametros totales | No disponible como cifra exacta; el tamano del repo es de 12,0 GB en BF16/multiples pesos, coherente con un modelo de aproximadamente 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma numerica; la model card indica escalado YaRN 1:1 respecto a `max_position_embeddings`, sin declarar el valor final |
| Tipos de cuantizacion | No disponible (solo se menciona carga en `bfloat16` en el ejemplo de uso) |
| Idiomas soportados | Ingles (en) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | PyTorch / Transformers (safetensors), libreria `transformers`, compatible con text-generation-inference |

## Arquitectura y entrenamiento

El modelo es un hibrido a nivel de pesos sin adaptadores: parte del cuerpo (embeddings, MLP y normalizaciones) de Gemma-3 1B y de la atencion y la cabeza de Qwen-3 0.6B, reproyectadas y alineadas al tamano oculto de Gemma (1152) con 4 cabezas de 256 dimensiones. Mantiene el tokenizer y la plantilla de chat de Gemma-3 (`chat_template.jinja`). La variante Redux anade una segunda fusion con Qwen3-0.6B y escalado YaRN con ratio 1:1 para extender la ventana de contexto respecto a la posicion maxima original.

El entrenamiento se realizo con TRL 0.25.0 y Transformers 4.57.1 sobre una base `reaperdoesntknow/Qemma-sft` en tres fases encadenadas: aproximadamente 512 pasos de warm-start con datos estilo Alpaca; 256 pasos adicionales de pretraining sobre OpenO1-SFT; 128 pasos de SFT con el conjunto de razonamiento STEM de Jackrong (`gpt-oss-120b-reasoning-STEM-5K`); y 256 pasos finales de SFT con OpenO1-SFT. No se documenta uso de RLHF ni DPO, ni el numero de tokens totales procesados. El autor enmarca el trabajo en su marco teorico "Discrepancy Calculus" (DISC), con publicaciones asociadas en Hugging Face, aunque no se aportan metricas de validacion en la model card.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones basicas.
- Razonamiento paso a paso parcialmente reforzado mediante SFT sobre datos OpenO1-SFT y un conjunto STEM de razonamiento.
- Resolucion de problemas matematicos y cientificos elementales, segun el ejemplo de la model card sobre valores absolutos de expresiones lineales.
- Ayuda con codigo y analisis tecnico a nivel basico, limitado por el tamano de 1B y los datos de entrenamiento.
- Conversacion multi-turno mediante la plantilla de chat de Gemma-3.
- Compatibilidad con endpoints y text-generation-inference para despliegue como API.
- Soporte de tool calling, agentes, razonamiento multi-paso estructurado, vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Prototipado de inferencia local en equipos sin GPU: al ser un modelo de ~1B en BF16, puede ejecutarse con cuantizacion en CPU y en GPUs de consumo, adecuado para pruebas de concepto de fusiones de modelos.
- Asistente de conversacion en ingles para tareas sencillas de soporte o FAQ: la plantilla de chat de Gemma-3 facilita conversaciones multi-turno, aunque la ventana efectiva no esta cuantificada.
- Generacion de explicaciones matematicas paso a paso en ingles: los datos de SFT de OpenO1-SFT y STEM refuerzan este patron, util como tutor basico de ejercicios.
- Banco de pruebas para investigacion en model merging: permite estudiar el efecto de combinar tokenizers y cabezas de atencion de arquitecturas distintas sin adaptadores.
- Punto de partida para ajuste fino adicional (SFT o RLHF) en dominio especifico: el autor lo declara explicitamente como uso previsto y la licencia OSL-3.0 permite modificacion y redistribucion bajo sus terminos.
- Integracion como endpoint de text-generation-inference en entornos de desarrollo: el modelo esta marcado como compatible con TGI y endpoints, util para validar pipelines antes de migrar a modelos mayores.
- Limpieza y reescritura basica de texto tecnico en ingles: tareas generativas cortas donde la latencia de un modelo de ~1B es ventajosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB en BF16 para un modelo de ~1B; alrededor de 1 GB en cuantizacion de 8 bits y 0,7-1 GB en 4 bits (valores estimados por tamano, no medidos).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; H100/A100 no son necesarias. El entrenamiento del autor se realizo en CPU (PyTorch 2.8.0+cpu segun la model card), lo que indica que el modelo es viable para inferencia y ajuste fines en hardware modesto.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060/4090); tambien en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), text-generation-inference y endpoints de Hugging Face. Compatibilidad con vLLM, llama.cpp u Ollama: no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-redux | ~1B (fusion Gemma-3 1B + Qwen-3 0.6B) | No disponible (YaRN 1:1) | OSL-3.0 | Hugging Face | Fusion de pesos experimental; 2.298 descargas |
| Gemma-3 1B (base original) | 1B | 32K (segun especificaciones publicas de Gemma-3) | Gemma Terms of Use | Hugging Face, amplia integracion | Modelo oficial, benchmarks publicados, soporte multimodal en la familia |
| Qwen3-0.6B | 0.6B | 32K (segun especificaciones publicas de Qwen3) | Apache 2.0 | Hugging Face, Ollama, vLLM | Modelo oficial con modo thinking, multilingue y mayor ecosistema |
| Qemma-sft | ~1B | No disponible | OSL-3.0 | Hugging Face | Version anterior del mismo autor, base de esta variante |

Los datos de Gemma-3 y Qwen3-0.6B proceden del conocimiento general de esos modelos oficiales y no de la informacion proporcionada; los del Qemma-redux si son los documentados en la model card. No hay datos de rendimiento comparado disponibles para Qemma-redux.

## Limitaciones y advertencias

- Entrenamiento muy corto: cerca de 1.152 actualizaciones totales con datasets pequenos, por lo que el seguimiento de instrucciones y la calidad general seran limitados frente a modelos oficiales del mismo tamano.
- Riesgo elevado de alucinacion: el autor lo reconoce expresamente y recomienda no usarlo en decisiones medicas, legales, financieras ni criticas para la seguridad.
- Solo ingles: no se declara soporte multilingue.
- Ventana de contexto sin cuantificar: el escalado YaRN se describe de forma cualitativa sin validacion sobre tareas de contexto largo.
- Fusion de arquitecturas distintas (Gemma MLP + Qwen attention): el comportamiento puede divergir del esperado en modelos homogeneos; no se publican evaluaciones de estabilidad.
- Sin resultados de benchmarks: imposible verificar el rendimiento frente a Gemma-3 1B, Qwen3-0.6B u otros modelos.
- Licencia OSL-3.0: permite uso comercial y modificacion, pero exige el cumplimiento de sus clausulas de redistribucion y patentes; revisar antes de integrar en productos cerrados. Ademas podrian aplicar terminos de los modelos base (Gemma Terms of Use y Apache 2.0 de Qwen3).
- El propietario del modelo no es el desarrollador original de Gemma ni de Qwen; el modelo no cuenta con el soporte ni las garantias de Google o Alibaba.
- Modelo de investigacion con 0 "likes" y un historial de actualizacion reciente: sin validacion de la comunidad ni auditoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (metodologia declarada): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Dataset OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset STEM reasoning: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl
