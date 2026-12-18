# TNSA/NGen-5-5B

## Resumen

NGen-5 5B es un modelo de lenguaje de tipo transformer "looped" (con reutilización de capas) desarrollado por TNSA. Combina un backbone de 22 capas fisicas recorridas dos veces (44 capas logicas) con una innovacion propia llamada Tri-Flux Attention (TFA), un camino lateral recurrente de memoria constante O(1) inyectado en capas concretas. El modelo se distribuye en BF16/FP16 con un checkpoint de aproximadamente 8,34 GB y declara una ventana de contexto de 524K tokens.

La arquitectura, denominada NGen5OW, esta implementada en OpenArchX (`modeling_ngen5_ow.py`) y en PyTorch (`modeling_ngen5_ow_torch.py`), con soporte de ejecucion via `trust_remote_code` en Transformers y una etiqueta `ollama` que sugiere compatibilidad con ese runtime. El modelo esta publicado bajo licencia Apache 2.0 y declara soporte para ingles e hindi.

Su relevancia actual es limitada pero tecnica: propone una alternativa de bajo coste computacional a los transformers densos mediante atencion recurrente de memoria constante y embeddings residuales dedicados, aunque no hay evidencia publicada de rendimiento competitivo frente a modelos del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (NGen5OW) con Tri-Flux Attention (TFA) y GQA |
| Parametros totales | 4,17B (declarados en la model card); el nombre comercial indica 5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524K tokens (declarada) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16/FP16) |
| Idiomas soportados | Ingles, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16/FP16), con codigo personalizado (`trust_remote_code`) |

## Arquitectura y entrenamiento

El backbone consta de 22 capas decoder fisicas ejecutadas en dos bucles, lo que da 44 capas logicas efectivas. Usa Grouped Query Attention con 48 cabezas de consulta y 8 de clave/valor (`head_dim=128`). Sobre esa base se anaden dos componentes propietarios: Tri-Flux Attention, un camino lateral recurrente de memoria constante O(1) inyectado en las capas 3, 7, 11, 15, 19 y 21 (unos 453M de parametros adicionales), y unos embeddings residuales dedicados (`model.extra_embed_tokens`, unos 510M de parametros) que se integran con compuerta en el flujo residual de entrada.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card muestra una comparativa entre un checkpoint "pre-tune" y el final que sugiere una fase de ajuste, pero no detalla su metodologia. Tampoco se documenta ninguna innovacion adicional como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Razonamiento de varios pasos con etiquetas think, visibles en los ejemplos de la model card.
- Generacion de codigo (el ejemplo publicado resuelve el subcadena palindromica mas larga en O(n^2)).
- Ventana de contexto declarada de 524K tokens, adecuada para documentos largos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de vision, audio u otras modalidades.
- No se documenta modo de pensamiento configurable ni control de esfuerzo de razonamiento.

## Casos de uso

- Analisis de documentos extensos: la ventana declarada de 524K tokens permitiria procesar libros tecnicos, expedientes o repositorios completos en una sola pasada, aunque no hay validacion publicada de la calidad de recuperacion en contextos tan largos.
- Generacion de codigo asistida: los ejemplos publicados muestran resolucion de problemas algoritmicos; podria integrarse en asistentes de programacion para tareas acotadas, siempre que se valide su correccion en produccion.
- Prototipado de investigacion sobre atencion recurrente: al exponer Tri-Flux Attention y los embeddings residuales dedicados en codigo abierto, sirve como banco de pruebas para estudiar arquitecturas looped con memoria constante.
- Chat conversacional bilingue ingles-hindi: el soporte declarado de ambos idiomas lo hace apto para prototipos de atencion al cliente en esos mercados, sin garantias de calidad fuera de ellos.
- Despliegue en entornos con VRAM limitada: un checkpoint de 8,34 GB en BF16 cabe en GPUs de consumo de gama alta y en servidores con una sola A100/H100 de 40 GB o mas, lo que facilita experimentacion local.
- Evaluacion comparativa de eficiencia: su diseno O(1) en memoria para el camino atencional recurrente permite medir el compromiso entre coste y calidad frente a transformers densos de tamano similar.
- Procesamiento por lotes de texto en ingles: tareas de resumen, clasificacion o extraccion sobre corpus moderados, con la cautela de que no hay benchmarks estandar publicados.

## Benchmarks y rendimiento

| Benchmark | Pre-tune | NGen-5 5B (final) | Delta |
|---|---|---|---|
| ARC-Challenge (50Q, precision %) | 42,0 | 42,0 | 0,00 |
| Fable-5.1 Reasoning PPL (held-out, menor es mejor) | 288,462 | 9,268 | -279,19 |
| WikiText-2 PPL (menor es mejor) | 57,396 | 29,852 | -27,54 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de la tabla proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,5-9 GB solo para pesos, mas overhead de KV cache; con contexto de 524K tokens la cache de atencion puede crecer de forma significativa.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para contexto largo; para contexto moderado, una RTX 4090 (24 GB) es suficiente en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), siempre que se limite la longitud de contexto.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (PyTorch) y OpenArchX; la etiqueta `ollama` sugiere soporte, aunque no se documenta el procedimiento; no hay confirmacion de soporte en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NGen-5 5B (TNSA) | 4,17B | 524K (declarado) | Apache 2.0 | Arquitectura looped con TFA; benchmarks limitados y no verificados |
| Qwen2.5-3B | 3,1B | 32K (128K en variantes) | Apache 2.0 | Transformer denso estandar, ampliamente evaluado |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community | Ecosistema maduro, soporte en vLLM y Ollama |
| Phi-3.5-mini | 3,8B | 128K | MIT | Buen rendimiento en razonamiento y codigo segun benchmarks publicados |

La comparativa se basa en tamano y categoria; no hay datos publicados que permitan comparar el rendimiento de NGen-5 5B frente a estos modelos en benchmarks estandar.

## Limitaciones y advertencias

- Los benchmarks publicados son escasos (ARC-Challenge, WikiText-2 y una metrica propietaria "Fable-5.1") y no han sido verificados de forma independiente.
- El recuento de parametros no esta verificado por la plataforma; el nombre comercial (5B) no coincide con los 4,17B declarados.
- El contexto de 524K tokens esta declarado pero no hay evaluacion publicada de su calidad en contextos largos.
- Solo se declaran ingles e hindi; el rendimiento en castellano no esta documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y supone un riesgo de seguridad en produccion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.
- Riesgo de alucinacion no cuantificado; los ejemplos de la model card muestran razonamiento con etiquetas think que puede ser verboso o incorrecto.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtrado de contenido.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones independientes desaconseja su adopcion en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/TNSA/NGen-5-5B
- No se han encontrado en la busqueda web otros enlaces (paper, blog, repositorio o demo) asociados al modelo.
