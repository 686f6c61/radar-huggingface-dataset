# rwkv-rs/rwkv7-g1-st

## Resumen
`rwkv-rs/rwkv7-g1-st` es un repositorio de conversiones nativas a Safetensors para Transformers de los checkpoints de la familia RWKV-7 G1, desarrollados originalmente por BlinkDL y empaquetados por rwkv-rs. RWKV es una arquitectura de red neuronal recurrente con entrenamiento paralelizable, alternativa a los transformers de atención completa: sustituye el mecanismo de atención por una recurrencia lineal, de modo que el coste de inferencia y la memoria asociada al estado no crecen de forma cuadrática con la longitud de la secuencia.

El repositorio agrupa 24 checkpoints base oficiales (generaciones g1i a g1n, en cuatro tamaños: 1,5B, 2,9B, 7,2B y 13,3B) y 8 checkpoints de vista previa (generaciones g1l y g1m), todos con contexto declarado entre 16.384 y 65.536 tokens. Cada subcarpeta es autocontenida: incluye pesos, configuración, tokenizador RWKV World nativo, plantilla de chat y manifiesto de procedencia, sin necesidad de código remoto.

Su relevancia radica en tres factores: primero, ofrece pesos en formato Safetensors compatible con Transformers de forma nativa, sin depender de `trust_remote_code`; segundo, la familia cubre desde 1,5B hasta 13,3B con licencia Apache 2.0, lo que facilita su uso comercial; y tercero, los tamaños pequeños con contexto de 65.536 tokens son aptos para escenarios recurrentes donde la memoria de estado constante es determinante. No contiene checkpoints de instrucción: todo el catálogo publicado es de modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, causal LM, `model_type="rwkv"`, `RwkvForCausalLM`) |
| Parámetros totales | 1.527.404.544 (1,5B) / 2.947.735.040 (2,9B) / 7.199.141.888 (7,2B) / 13.269.245.952 (13,3B) |
| Parámetros activos | no disponible (no es MoE; cada token activa el modelo completo) |
| Longitud de contexto | 16.384 (g1i, g1j) / 25.600 (g1k) / 34.304 (g1l) / 32.768 (preview g1l) / 65.536 (g1m, g1n y preview g1m) |
| Tipos de cuantización | no disponible (los pesos publicados son bfloat16; se requieren conversiones externas para cuantizar) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, dtype bfloat16 |

Datos adicionales del contrato de artefactos: vocabulario del modelo de 65.536 entradas; vocabulario del tokenizador con IDs de 0 a 65.529; BOS y EOS comparten el ID 0; PAD y UNK no están definidos intencionadamente; `architecture_version="rwkv7"`. El repositorio tiene un tamaño de 449,0 GB, reflejo de la acumulación de 32 checkpoints.

## Arquitectura y entrenamiento
RWKV-7 es una arquitectura recurrente causal de tercera generación dentro de la línea RWKV. Frente a los transformers de atención completa, RWKV mantiene un estado recurrente con coste lineal por token, lo que permite inferencia con memoria de estado constante y entrenamiento paralelizable por secuencias. La versión 7 introduce operadores matriciales en la fase de mezcla de canales y en la actualización del estado, lo que según el diseño original mejora la capacidad expresiva del estado sin abandonar la formulación recurrente lineal.

En este repositorio no se publican detalles del corpus de entrenamiento: no se especifican número de tokens, composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco hay checkpoints de instrucción publicados, lo que indica que la información disponible corresponde únicamente a modelos base. Como innovación técnica destacable del empaquetado, el cálculo del producto bloque de RWKV-7 delega en el paquete de operadores FlashRWKV2 publicado: en hardware no soportado o si falta el operador nativo, el proceso falla de forma explícita (fail closed) y no existe un fallback local en PyTorch, FLA ni kernels CUDA dentro del repositorio. Esto implica que la portabilidad depende de la disponibilidad de FlashRWKV2 y no basta con `transformers` aislado. La plantilla de chat incluida en cada subcarpeta permite construir diálogos, aunque sin un checkpoint instructivo el comportamiento conversacional no está ajustado. Las generaciones del catálogo (g1i a g1n) corresponden a distintas evoluciones del entrenamiento y de la longitud de contexto soportada, desde 16.384 hasta 65.536 tokens.

## Capacidades
- Generación de texto causal: el modelo es causal LM base, entrenado para continuación de contexto.
- Conversación estructurada: cada subcarpeta incluye `chat_template.jinja` y tokenizador RWKV World, de modo que el formato de diálogo se puede aplicar en inferencia, aunque no hay ajuste instructivo.
- Multilingüismo limitado: inglés y chino como idiomas soportados; no se declaran otros idiomas.
- Procesamiento de contexto largo: hasta 65.536 tokens en las generaciones g1m y g1n, con coste lineal gracias a la recurrencia.
- El paquete FlashRWKV2 que realiza el producto bloque de RWKV-7 es una dependencia obligatoria del cálculo.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte explícito de agentes o razonamiento multiescalón.
- No se declara capacidad de visión, audio ni modo de pensamiento con etiquetas think.
- No se declaran habilidades específicas de código o matemáticas a nivel de model card.

## Casos de uso
- Continuación de texto offline o en entornos delimitados: el modelo base sirve para completar fragmentos o generar texto con vocabulario controlado mediante prompt engineering, usando el tokenizador RWKV World incluido, en aplicaciones donde no se requiere un asistente conversacional ajustado.
- Procesamiento de documentos largos con contexto de 65.536 tokens: en las generaciones g1m y g1n puede condensar o segmentar informes extensos sin trocear; el coste de memoria del estado es constante, lo que abarata el procesamiento de muchas peticiones largas frente a atención cuadrática.
- Investigación y experimentación con arquitecturas recurrentes: el repositorio ofrece pesos nativos en Safetensors y `trust_remote_code=False`, lo que simplifica la reproducibilidad de experimentos de RWKV-7 en pipelines de Transformers.
- Despliegue en hardware con memoria limitada: la variante 1,5B con contexto de 65.536 tokens reduce los requisitos de VRAM frente a modelos comparable en entrenamiento con atención completa, por lo que encaja en entornos de edge o infraestructura con GPUs de gama media.
- Formulación base para fine-tuning posterior: al ser checkpoints base con licencia Apache 2.0, son punto de partida directo para ajuste supervisado o RLHF propio, dado que no existen checkpoints de instrucción publicados en el repositorio.
- Evaluación de dependencias de operadores: el fallo explícito en ausencia de FlashRWKV2 permite validar entornos de producción en los que se exige comportamiento determinista y se prefiere una parada a un fallback silencioso.
- Generación de código o matemáticas: no hay benchmarks ni documentación que respalden estas capacidades en la model card, por lo que no se recomienda su uso para ello sin una evaluación previa propia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni equivalentes, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia (pesos en bfloat16, sin contar estado recurrente ni overhead de framework): aproximadamente 3 GB para el 1,5B, 6 GB para el 2,9B, 14-15 GB para el 7,2B y 27-28 GB para el 13,3B. Estas cifras son estimaciones basadas en el número de parámetros; el repositorio no publica cifras oficiales.
- GPU recomendadas: no disponible como lista oficial. Por tamaño, el 13,3B en bfloat16 solo cabe holgadamente en GPUs de 40-80 GB (A100, H100) sin cuantizar; el 7,2B cabe en una RTX 4090 de 24 GB solo con ajustes de memoria; el 2,9B y el 1,5B son aptos para GPUs de consumo.
- Compatibilidad con FlashRWKV2: el cálculo delega en el paquete de operadores FlashRWKV2. No se documenta qué GPUs o arquitecturas soporta; en hardware no soportado la ejecución falla, sin fallback local.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `AutoTokenizer`, indicando la subcarpeta concreta del checkpoint. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados en el repositorio.
- Latencia y throughput: no disponible. La propiedad estructural de la arquitectura (coste lineal y estado de tamaño constante por token) sugiere ventaja frente a atención completa en contextos muy largos, pero no hay mediciones publicadas en esta información.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| rwkv-rs/rwkv7-g1-st | RWKV-7 recurrente | 1,5B / 2,9B / 7,2B / 13,3B | 16.384 a 65.536 según generación | Apache 2.0 | Safetensors bfloat16 | No disponible |
| BlinkDL/rwkv7-g1 | RWKV-7 recurrente (modelo base de origen) | No disponible en esta información | No disponible en esta información | No disponible en esta información | No disponible en esta información | No disponible |
| BlinkDL/temp-latest-training-models | Checkpoints de vista previa de entrenamiento | No disponible en esta información | No disponible en esta información | No disponible en esta información | No disponible en esta información | No disponible |

Solo se dispone de los modelos base declarados en la model card; no hay datos de rendimiento propios ni de terceros en la información proporcionada, por lo que la comparación numérica no está disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan. El entrenamiento se declara solo en inglés y chino, lo que implica cobertura limitada de otros idiomas.
- Riesgo de alucinación: es un modelo base sin ajuste instructivo ni, presumiblemente, etapas de RLHF o DPO declaradas; la tendencia a generar contenido plausible pero incorrecto no está evaluada.
- Sin estado conversacional ajustado: el repositorio no publica checkpoints instructivos; la plantilla de chat permite formatear diálogos pero no se declara que el modelo haya sido alineado para asistencia.
- Idiomas: solo inglés y chino; el castellano no figura entre los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se han publicado restricciones adicionales en la información disponible.
- Dependencia de FlashRWKV2: el cálculo del producto bloque depende del paquete de operadores FlashRWKV2 y falla de forma explícita en hardware no soportado; no hay fallback local en PyTorch, FLA ni CUDA.
- Tokens especiales: PAD y UNK no están definidos intencionadamente y BOS y EOS comparten el ID 0; cualquier pipeline que asuma IDs distintos debe adaptarse.
- Sin checkpoint por defecto: la raíz del repositorio no contiene un modelo predeterminado; es obligatorio seleccionar explícitamente una subcarpeta.
- Tamaño del repositorio: 449,0 GB por la acumulación de 32 checkpoints; descargar el repositorio completo es costoso y conviene usar descarga parcial por subcarpeta.
- Cifras de VRAM: las estimaciones del apartado de hardware se derivan del número de parámetros y no de mediciones oficiales del autor.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/rwkv-rs/rwkv7-g1-st
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoints de entrenamiento en vista previa: https://huggingface.co/BlinkDL/temp-latest-training-models
- Documentación de la arquitectura RWKV: no disponible en la información proporcionada
- Repositorio o paper de FlashRWKV2: no disponible en la información proporcionada
- Demos, repositorios de código adicionales y blogs: no disponibles en la información proporcionada
