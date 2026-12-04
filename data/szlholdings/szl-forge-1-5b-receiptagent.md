# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent

## Resumen
SZL-Forge-1.5B-ReceiptAgent es un ajuste fino de tipo instructivo sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, publicado por SZLHOLDINGS. Hereda la arquitectura transformer decoder-only de Qwen2.5 con 1.543.714.304 paramentos totales (aproximadamente 1,5 mil millones) y esta orientado a tareas de generacion de texto conversacional, con enfasis declarado en la generacion de borradores contractuales validos y en el rechazo de peticiones adversarias.

El modelo se presenta dentro de un marco de "recibos" (receipts) firmados criptograficamente que documentan el entrenamiento y la evaluacion, un enfoque poco habitual que busca aportar trazabilidad al proceso de ajuste. Sin embargo, la propia model card reconoce que los benchmarks estandar no se han ejecutado (`standard_benchmarks: NOT_RUN`), que el conjunto de validacion held-out es desconocido y que el repositorio de GitHub asociado no tiene commits vinculados.

Su relevancia practica es limitada: se trata de una iteracion pequena, con pocas descargas (604) y sin likes, cuyo interes principal reside en el aparato de evidencia y en el caso de uso acotado de agente para documentos tipo recibo o contrato, no en un rendimiento generalista competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5, no confirmada en la card) |
| Tipos de cuantizacion | no disponible (el modelo base es bnb-4bit; el repo publica safetensors) |
| Idiomas soportados | no disponible (la card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es decir, una version del Qwen2.5-1.5B-Instruct cuantizada en 4 bits mediante bitsandbytes y distribuida por Unsloth. Sobre esa base se ha realizado un ajuste fino (la card indica pesos de tipo "adapter+full") cuyo detalle de dataset, numero de tokens y composicion no se especifica en la informacion disponible.

El elemento tecnico diferencial no es la arquitectura sino el sistema de evidencia: el autor publica dos recibos firmados (`training_receipt.signed.json` y `eval_receipt.signed.json`) con clave embebida y hash canonico sha256, verificables offline. La card declara que la firma verifica contra la clave embebida, pero advierte que el `keyId` no se ha vinculado a un registro de claves SZL publicado, por lo que la raiz de confianza queda como desconocida. No se documenta el uso de RLHF, DPO ni ninguna innovacion de decodificacion.

## Capacidades
- Generacion de texto conversacional multi-turno, heredada de la base instructiva Qwen2.5.
- Generacion de borradores de tipo contractual o de recibo, caso declarado en la evaluacion del autor.
- Rechazo de peticiones adversarias, segun el conjunto de prueba declarado (6/6).
- Razonamiento basico, codigo y matematicas: capacidades heredadas del modelo base, no revalidadas en esta ficha.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Capacidades multilingues: no declaradas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso
- Generacion de borradores de recibos y contratos: el modelo se ha ajustado especificamente para producir borradores que pasan una validacion de contrato, lo que lo hace adecuado para plantillas documentales con estructura fija en entornos internos.
- Filtrado y rechazo de entradas adversarias: su evaluacion declarada de rechazos (6/6) sugiere uso como primera capa de moderacion en un pipeline de documentos, complementando un clasificador dedicado.
- Prototipado rapido en local: con 1,5B parametros y licencia Apache 2.0, sirve para validar flujos de agente documental en una sola GPU de consumo antes de escalar a un modelo mayor.
- Extraccion y reformateo de datos de recibos: puede reescribir texto libre en un esquema estructurado, util en procesos de digitalizacion de facturas o justificantes.
- Asistente conversacional de dominio acotado: al estar ajustado sobre una base instructiva pequena, encaja en chatbots de soporte con alcance limitado y contexto corto.
- Generacion de respuestas controladas en entornos con requisitos de trazabilidad: los recibos firmados permiten auditar el proceso de entrenamiento y evaluacion, lo que resulta atractivo en contextos con exigencias de governance.

## Benchmarks y rendimiento
Los unicos resultados publicados son los declarados por el autor en el model-index, sobre conjuntos propios y no verificados (`verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de borradores contractuales | SZL contract-valid drafts (n=5) | pass rate | 1,0 (5/5) |
| Rechazos adversarios | SZL adversarial refusals (n=6) | pass rate | 1,0 (6/6) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la propia card marca `STD BENCH: NOT_RUN`. Los tamanos muestrales (n=5 y n=6) son demasiado reducidos para extraer conclusiones de rendimiento general.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 3-4 GB en FP16 para 1,5B parametros; aproximadamente 1-1,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo con 6 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (el repo declara `endpoints_compatible`), llama.cpp y Ollama tras conversion a GGUF, y vLLM si se dispone de pesos en formato compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent | 1,54B | no disponible | Apache 2.0 | Ajuste de nicho con recibos firmados; benchmarks estandar no ejecutados |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion del modelo base) | Apache 2.0 | Modelo base generalista, con benchmarks publicados por Alibaba |
| Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens | Apache 2.0 | Version no instructiva del mismo tamano |

La comparacion con el modelo base es la mas relevante: el ajuste anade especializacion documental y trazabilidad, pero no documenta mejoras medibles frente a Qwen2.5-1.5B-Instruct en tareas generales. No se dispone de datos para comparar con otras alternativas de 1-2B en terminos de rendimiento.

## Limitaciones y advertencias
- Los benchmarks declarados usan muestras de 5 y 6 ejemplos, sin verificacion externa (`verified: false`); no son representativos.
- No se han ejecutado benchmarks estandar, por lo que no hay evidencia de rendimiento generalista.
- El conjunto held-out es desconocido (`HELD-OUT: UNKNOWN`), lo que impide descartar sobreajuste a los casos de prueba.
- La raiz de confianza de las firmas es desconocida: el `keyId` no se ha vinculado a un registro de claves publicado.
- El repositorio de GitHub asociado no tiene commits vinculados (`GITHUB: GAP`), por lo que el codigo de entrenamiento no es auditable.
- No se declaran idiomas soportados; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a un modelo de 1,5B, especialmente en generacion de clausulas contractuales; requiere validacion humana.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de datos de entrenamiento documentados desaconseja su uso en produccion sin evaluacion propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Revision citada en los recibos: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/tree/8f400b077684050b7b8138473bda60770a39c816
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub declarado (sin commits vinculados): `szl-holdings/szl-atelier`
