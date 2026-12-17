# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un modelo de lenguaje de 1,7B parametros efectivos (2.031.739.904 parametros en los pesos del Hub) desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador `reaperdoesntknow`. Se trata de un ajuste supervisado (SFT) sobre la arquitectura Qwen3 que elimina los comportamientos de rechazo impuestos por el alineamiento, manteniendo las capacidades de razonamiento y generacion del modelo base. Forma parte de una cadena de destilacion junto a Disctil-Qwen3-1.7B y TopologicalQwen.

El modelo resuelve un problema concreto: las respuestas evasivas o de rechazo ante consultas tecnicas, analiticas o de investigacion legitimas que los filtros de seguridad suelen bloquear de forma erronea. La intervencion es puramente de superficie de respuesta (SFT con TRL sobre datos de instruccion sin censura), sin modificaciones arquitectonicas respecto a Qwen3.

Su relevancia actual radica en su tamano reducido (apto para edge y GPUs de consumo) combinado con una ventana de contexto de 40.960 tokens y un vocabulario de 151.936 tokens, lo que lo hace util para despliegues locales donde se necesita control total sobre las respuestas sin restricciones de filtrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en la model card (existe variante GGUF en el ecosistema del autor: DistilQwen3-1.7B-uncensored-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Intermediate size | 6144 |
| Vocabulario | 151.936 |
| Modelo base | reaperdoesntknow/TopologicalQwen |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM: un transformer decoder-only con 28 capas, hidden size de 2048, 16 cabezas de consulta y 8 de clave/valor (GQA), capa intermedia de 6144 y un vocabulario de 151.936 tokens. No hay modificaciones estructurales respecto al Qwen3 original; el modelo conserva arquitectura y tokenizador del base.

El entrenamiento consistio en un ajuste supervisado (SFT) con TRL sobre datos de instruccion sin censura, con el objetivo de desplazar la distribucion de respuestas del modelo fuera de los patrones de rechazo. El autor enmarca el trabajo en un marco teorico propio denominado Discrepancy Calculus (DISC), una construccion de teoria de la medida que descompone la distribucion de salida del profesor en componentes suaves (AC), de salto y de Cantor mediante la identidad fundamental de Mesh, con un operador de discrepancia que cuantifica el desajuste estructural local que la divergencia KL estandar promedia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles (idiomas soportados no declarados explicitamente).
- Razonamiento y generacion de codigo heredados de Qwen3.
- Respuestas sin filtrado de rechazo ante consultas tecnicas, analiticas y de investigacion.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Contexto largo de 40.960 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (el modelo base Qwen3 las incluye, pero la model card no las confirma para este fine-tune).

## Casos de uso

- Investigacion tecnica sin filtrado: analisis de vulnerabilidades, ingenieria inversa o explicacion de tecnicas de seguridad ofensiva/defensiva donde los modelos alineados suelen rechazar la consulta. La ventana de 40.960 tokens permite incluir documentacion completa en el prompt.
- Despliegue local en edge: con ~2B parametros y cuantizacion a 4 bits cabe en GPUs de consumo (8-12 GB VRAM), lo que permite ejecutar el modelo en portatiles o equipos de escritorio sin conexion.
- Generacion de codigo en pipelines internos: su tamano reducido y contexto largo lo hacen apto para autocompletado y revision de codigo en entornos de desarrollo con GPU modesta.
- Analisis de documentos largos: resumen y extraccion de informacion sobre contratos, papers o informes de hasta ~40k tokens en una sola pasada.
- Asistente conversacional multi-turno: la plantilla de chat y el contexto extendido permiten mantener conversaciones largas con memoria de contexto.
- Experimentacion academica en destilacion: el modelo forma parte de una cadena documentada (TopologicalQwen -> DiStil -> Disctil) que sirve como caso de estudio reproducible de transferencia de capacidades sin alineamiento.
- Prototipado rapido de agentes: su tamano permite iterar rapido en entornos de desarrollo con vLLM o llama.cpp antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4-5 GB en BF16/FP16 (2,03B parametros); ~1,5-2,5 GB con cuantizacion de 4 bits (Q4_K_M o similar).
- GPU recomendadas: cualquier GPU con >=6 GB VRAM para BF16; RTX 3060 12GB, RTX 4070, RTX 4090 para mayor throughput; A100/H100 solo si se busca alto rendimiento en batch.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores; tambien en Apple Silicon con >=16 GB de memoria unificada.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), vLLM, llama.cpp, Ollama y TGI (no confirmados explicitamente en la model card, pero compatibles con el formato safetensors y la arquitectura Qwen3; existe variante GGUF del autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | ~2,03B | 40.960 | no disponible | Hub (539 descargas) | SFT sin censura sobre Qwen3 |
| Qwen3-1.7B (Alibaba) | ~2,03B | 32.768 (segun version) | Apache 2.0 (segun Qwen3) | Hub oficial | Modelo base alineado |
| DistilQwen3-1.7B-uncensored | ~2,03B | no disponible | no disponible | Hub (351 descargas) | Variante paralela del mismo autor |
| Disctil-Qwen3-1.7B | ~2,03B | no disponible | no disponible | Hub (286 descargas) | Refinamiento DISC de este modelo |

## Limitaciones y advertencias

- Al eliminarse los comportamientos de rechazo, el modelo puede generar contenido danino, ilegal o eticamente cuestionable sin advertencia; no es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que cuantifiquen la fidelidad factual tras el SFT.
- Idiomas soportados no declarados: la model card esta en ingles y no confirma cobertura multilingue.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de desplegarlo en produccion.
- El marco teorico DISC y la cadena de destilacion son propuestas del autor sin validacion independiente publicada en la informacion disponible.
- El modelo base es TopologicalQwen, un fine-tune del propio autor, no el Qwen3 oficial; las diferencias respecto al Qwen3 original no estan cuantificadas.
- La model card no documenta el dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar sesgos y riesgos de contaminacion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Refinamiento DISC: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia (DOI): https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
