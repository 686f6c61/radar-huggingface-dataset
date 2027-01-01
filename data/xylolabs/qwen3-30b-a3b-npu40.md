# Xylolabs/Qwen3-30B-A3B-NPU40

## Resumen

Xylolabs/Qwen3-30B-A3B-NPU40 es una compilación del decodificador de texto de Qwen/Qwen3-30B-A3B (revisión `ad44e777bcd18fa416d9da3bd8f70d33ebb85d39`) empaquetada en el formato propietario `.n40pack` para ejecutarse en tarjetas NPU PCIe mediante el compilador `xylo-npu-compiler` y el runtime `xylo-npu-runtime` (v0.16.0 o superior). No es un modelo nuevo: es una cuantización y compilación de un modelo MoE ya existente, orientada a despliegue en aceleradores NPU en lugar de GPU convencionales.

El paquete resultante ocupa 16,21 GB y combina expertos en 4 bits, atención en 6 bits y activaciones en 16 bits, una combinación que reduce el peso frente a los pesos originales en bf16 optimizando el ancho de banda de memoria, crítico en inferencia MoE con parámetros activos reducidos. El modelo base Qwen3-30B-A3B pertenece a la familia Qwen3 de Alibaba, con arquitectura Mixture-of-Experts y modo de razonamiento.

Su relevancia es acotada pero específica: el autor (Xylolabs Inc., empaquetado por Jiyong Youn) publica el primer empaquetado de este tipo para su cadena de herramientas NPU, con 0 descargas y 1 like en el momento de la consulta. La licencia de los ficheros compilados es propietaria (`xylolabs-proprietary-1.0`), mientras que el modelo original permanece bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3 MoE), decodificador de texto compilado para NPU PCIe (formato n40pack) |
| Parametros totales | 30B (según nombre y modelo base Qwen3-30B-A3B; no detallado en la model card) |
| Parametros activos | A3B según nomenclatura del modelo base; cifra exacta no disponible en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos 4-bit, atención 6-bit, activaciones 16-bit (formato n40pack) |
| Idiomas soportados | no disponible |
| Licencia | xylolabs-proprietary-1.0 para los ficheros compilados; Apache 2.0 para el modelo original |
| Formato de pesos | n40pack (`qwen3-30b-a3b-npu40.n40pack`, 16,21 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-30B-A3B, un transformer con mezcla de expertos (MoE) que activa un subconjunto reducido de parámetros por token, lo que permite un coste computacional por token muy inferior al de un modelo denso de 30B. La model card de esta copia no aporta detalles sobre datos de entrenamiento (número de tokens, composición del corpus, fases de RLHF/DPO o alineación); esa información corresponde al modelo base y no se reproduce aquí.

La innovación de esta publicación es el pipeline de compilación y empaquetado: `xylo-npu-compiler` traduce el decodificador de texto de Qwen3-30B-A3B a un formato n40pack ejecutable en NPU PCIe, con cuantización heterogénea (4/6/16 bits) ajustada a las unidades de cálculo y a la jerarquía de memoria del acelerador. El runtime `xylo-npu-runtime` v0.16.0+ es el encargado de cargar los ficheros y orquestar la ejecución. No se documentan técnicas adicionales como decodificación especulativa, atención lineal ni kernels concretos.

## Capacidades

- Generación de texto autoregresiva mediante el decodificador de texto de Qwen3-30B-A3B.
- Razonamiento en modo think (heredado del modelo base; la model card de esta copia no lo detalla y solo menciona el decodificador de texto).
- Generación de código y matemáticas como capacidades propias de la familia Qwen3 (no cuantificadas en esta ficha por falta de datos del autor).
- Capacidades multilingües: lengua de destino no declarada en la model card ("idiomas no disponibles").
- Ejecución en tarjetas NPU PCIe mediante `xylo-npu-runtime` ≥ 0.16.0.
- No se documentan tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Inferencia sobre aceleradores NPU PCIe: despliegue de un modelo MoE de 30B en entornos con tarjetas NPU en lugar de GPU NVIDIA, usando el runtime oficial y el paquete n40pack como artefacto único.
- Servicios de generación de texto con presupuesto de memoria contenido: el paquete de 16,21 GB permite alojar el decodificador en una única tarjeta con esa capacidad de memoria, con expertos en 4 bits que reducen el ancho de banda requerido frente a bf16.
- Prototipado y evaluación de la cadena de herramientas Xylolabs: el paquete sirve para validar `xylo-npu-compiler` y `xylo-npu-runtime` antes de producir modelos propios o versiones ajustadas.
- Investigación sobre cuantización MoE asimétrica: el esquema 4-bit en expertos y 6-bit en atención permite medir el impacto de cuantizar de forma distinta los bloques con distinta sensibilidad.
- Entornos con requisitos de licencia mixtos: el modelo base Apache 2.0 puede estudiarse libremente, y el empaquetado propietario solo se usa cuando el entorno acepta la licencia `xylolabs-proprietary-1.0`.
- Despliegue en infraestructura heterogénea: modelos servidos en GPU y en NPU con el mismo decodificador base, usando el paquete n40pack para las réplicas NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete pesa 16,21 GB; se necesita al menos una tarjeta NPU PCIe con capacidad para alojar los pesos más la memoria de trabajo (KV cache y activaciones). No se especifica el tamaño de tarjeta mínimo en la model card.
- GPU recomendadas: no procede; el formato n40pack es específico de la cadena de herramientas Xylolabs y requiere una tarjeta NPU PCIe compatible con `xylo-npu-runtime` v0.16.0 o posterior.
- Consumer GPU: no cabe esperar compatibilidad con GPU consumer (RTX 4090, etc.), ya que el artefacto no está en formatos GGUF ni safetensors estándar.
- Opciones de despliegue: exclusivamente `xylo-npu-runtime` v0.16.0 o superior; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-NPU40 | 30B MoE (A3B) | no disponible | n40pack (4/6/16 bits) | propietaria (empaquetado) + Apache 2.0 (base) | NPU PCIe con xylo-npu-runtime ≥ 0.16.0 |
| Qwen/Qwen3-30B-A3B (original) | 30B MoE (A3B) | no disponible en esta ficha | safetensors (bf16/fp16) | Apache 2.0 | GPU NVIDIA habituales, vLLM, TGI |
| Otras cuantizaciones 4-bit de Qwen3-30B-A3B (GGUF, AWQ, GPTQ) | 30B MoE (A3B) | depende del runtime | GGUF / AWQ / GPTQ | Apache 2.0 (generalmente) | llama.cpp, vLLM, Ollama |

La diferencia clave está en el hardware objetivo: las cuantizaciones GGUF/AWQ/GPTQ buscan GPU o CPU con runtimes estándar, mientras que este paquete está atado a la cadena de herramientas propietaria de Xylolabs y a tarjetas NPU PCIe. Cualquier comparación de rendimiento numérico es no disponible.

## Limitaciones y advertencias

- Licencia propietaria: los ficheros compilados están bajo `xylolabs-proprietary-1.0`; el uso comercial y la redistribución dependen de ese texto, que hay que revisar antes de integrar el activo en producto (el modelo base Apache 2.0 no transfiere su licencia al paquete compilado).
- Hardware exótico y dependencia de runtime: solo funciona con NPU PCIe compatible y `xylo-npu-runtime` v0.16.0+; no hay alternativa documentada con vLLM, llama.cpp, Ollama o TGI.
- Sesgos: no documentados en la model card; se heredan del modelo base Qwen3-30B-A3B.
- Riesgo de alucinación: no cuantificado en esta publicación; debe asumirse el comportamiento estándar de un modelo de 30B MoE con cuantización agresiva de expertos (4 bits), que puede degradar ligeramente funciones de razonamiento y código frente al modelo original.
- Idiomas soportados: no declarados; no se puede garantizar calidad fuera del conjunto de idiomas del modelo base.
- Contexto máximo: no disponible; no se puede planificar atención multi-turno prolongada ni pipelines de contexto largo sin verificar el modelo original.
- Adopción mínima: 0 descargas y 1 like en el momento de la consulta, sin benchmarks ni demos publicadas; la madurez de producción está por verificar.
- Repo de 16,2 GB: la descarga y el almacenamiento requieren espacio significativo y ancho de banda correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NPU40
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B/tree/ad44e777bcd18fa416d9da3bd8f70d33ebb85d39
- Compilador para NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime para NPU: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de referencia del empaquetado (tensix-bfp-gptq): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/ (asset del lockup, referenciado en la model card)
