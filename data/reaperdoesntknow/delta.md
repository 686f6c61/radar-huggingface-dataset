# reaperdoesntknow/delta

## Resumen

delta es un checkpoint de lenguaje de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de investigacion que explora una configuracion arquitectonica concreta: atencion enrutada (routed attention), atencion de profundidad (depth attention) y una mezcla de expertos (MoE) sin descarte de tokens (dropless). El repositorio incluye pesos, configuracion, tokenizador y el codigo de implementacion `modeling_tamelm.py`, con un total de 410.256.184 parametros registrados en los metadatos del Hub y un tamano de repositorio de 4,9 GB.

El modelo esta pensado como concepto de investigacion, no como un sistema listo para produccion. La propia model card advierte de que no documenta receta de entrenamiento, datasets, numero de tokens ni evaluacion reproducible, y que los nombres de arquitectura describen la implementacion, no capacidades de razonamiento demostradas. Su relevancia actual es limitada pero real para quien investigue variantes de MoE con atencion en dos ejes y quiera inspeccionar una implementacion funcional de referencia.

La configuracion publicada indica 28 capas, dimension de embedding 512, 16 cabezas de query, 2 cabezas key/value, 4 expertos con top-k 2, dimension oculta de experto 2048, longitud maxima de secuencia 1024 y vocabulario de 49152 tokens. No hay licencia declarada ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atencion enrutada, atencion de profundidad y MoE dropless |
| Parametros totales | 410.256.184 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; dtype configurado float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia declarada en el repositorio) |
| Formato de pesos | safetensors |
| Capas | 28 |
| Dimension de embedding | 512 |
| Cabezas de query | 16 |
| Cabezas key/value | 2 |
| Expertos | 4 |
| Expert top-k | 2 |
| Dimension oculta de experto | 2048 |
| Modo de profundidad | attention |
| Dimension de profundidad | 512 |
| Cabezas de profundidad | 4 |
| Slots de profundidad | 16 |
| Backend de atencion | flex |
| Backend de expertos | grouped |
| Tamano de vocabulario | 49152 |
| Dtype configurado | float32 |
| Version de Transformers registrada | 5.5.0 |
| Use cache | false |

## Arquitectura y entrenamiento

delta implementa una arquitectura TAMELM de tipo `tamelm_two_axis`, es decir, un transformer con dos ejes de procesamiento: el eje de secuencia habitual y un eje de profundidad. La atencion de profundidad opera con 4 cabezas, dimension 512 y 16 slots, y se combina con atencion enrutada sobre 16 cabezas de query y 2 cabezas key/value. La capa de mezcla de expertos usa 4 expertos con top-k 2, dimension oculta 2048 y backend agrupado (grouped GEMM), sin descarte de tokens (dropless MoE). El backend de atencion configurado es `flex`, lo que sugiere uso de FlexAttention, y la implementacion incluye alternativas densas de referencia y aceleracion opcional con CUDA FlexAttention y Triton grouped-GEMM.

No hay informacion sobre datos de entrenamiento: la model card indica explicitamente que no se documentan datasets, licencias de datos, preprocesado, duracion, numero de tokens, ajustes de optimizador, hardware ni criterios de seleccion de checkpoint. Tampoco se menciona RLHF, DPO ni ninguna fase de alineacion. La unica innovacion tecnica destacable es la propia combinacion de atencion enrutada, atencion de profundidad y MoE dropless, que el autor presenta como una configuracion experimental a evaluar individualmente.

## Capacidades

- Generacion de texto autoregresiva mediante `AutoModelForCausalLM` con codigo personalizado (`modeling_tamelm.TAMELM`).
- Procesamiento de secuencias de hasta 1024 tokens, limite configurado y no validado empiricamente.
- Mezcla de expertos con top-k 2 sobre 4 expertos, lo que en teoria reduce el coste de computo por token respecto a un modelo denso del mismo tamano.
- Atencion de profundidad con 16 slots, orientada a iterar representaciones internas sin aumentar el numero de capas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documentan capacidades multilingues ni idiomas concretos.
- No se documenta ninguna capacidad especial adicional.

## Casos de uso

- Investigacion arquitectonica sobre MoE dropless: el modelo sirve como implementacion de referencia para estudiar como se comporta una mezcla de 4 expertos con top-k 2 y backend grouped-GEMM en un transformer de 28 capas y dimension 512.
- Estudio de atencion de profundidad: los 16 slots de profundidad y las 4 cabezas dedicadas permiten experimentar con iteracion de representaciones internas en un modelo pequeno, adecuado para prototipos academicos.
- Analisis de atencion enrutada: el codigo `modeling_tamelm.py` expone la logica de enrutamiento, util para comparar variantes de routing frente a atencion densa en tareas controladas.
- Benchmark de backends: al incluir alternativas densas y aceleracion opcional con FlexAttention y Triton grouped-GEMM, el modelo permite medir diferencias de rendimiento entre backends en hardware concreto.
- Experimentos de reproducibilidad: con 410 millones de parametros y pesos safetensors, es viable cargarlo en una GPU de gama alta para replicar la configuracion publicada y verificar el comportamiento del checkpoint.
- Docencia y formacion: como ejemplo de implementacion custom en Transformers con `auto_map`, sirve para ensenar como se registra una arquitectura no nativa y se carga con codigo remoto.
- Evaluacion de seguridad y sesgo en modelos de investigacion: util para disenar protocolos de evaluacion de alucinacion y sesgo antes de considerar cualquier uso aplicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni claims de preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 410 millones de parametros en float32, los pesos ocupan aproximadamente 1,6 GB; en float16 o bfloat16, unos 0,8 GB; en cuantizacion de 8 bits, alrededor de 0,4 GB. A esto hay que sumar la cache KV, que la configuracion desactiva (`use cache: false`), y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para float32, o 1-2 GB en precision reducida. Una RTX 4090, A100 o H100 son sobradas; tambien cabe en GPUs consumer de gama media como RTX 3060 o RTX 4060.
- Cabe en GPU consumer: si, con holgura, siempre que el runtime soporte FlexAttention y Triton grouped-GEMM o se use la alternativa densa de referencia.
- Opciones de despliegue: al ser codigo personalizado con `auto_map`, la carga requiere `trust_remote_code=True` en Transformers. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la model card no valida ninguna receta de carga y generacion end-to-end.
- Latencia y throughput estimados: no disponible. La model card no ofrece mediciones y advierte de que la compatibilidad de backends depende del runtime, el hardware y los paquetes instalados.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa rigurosa: el modelo no publica benchmarks, no declara licencia ni idiomas, y su arquitectura TAMELM es experimental. A modo orientativo, se compara con modelos densos de tamano cercano en parametros totales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| delta (TAMELM) | 410 M | 1024 | no disponible | Hugging Face, codigo custom | MoE dropless, atencion de profundidad, sin benchmarks |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | Hugging Face, Transformers nativo | Denso, benchmarks publicados, multilingue |
| SmolLM2-360M | 362 M | 8192 | Apache 2.0 | Hugging Face, Transformers nativo | Denso, benchmarks publicados, orientado a edge |
| Gemma 2 2B | 2,6 B | 8192 | Gemma Terms | Hugging Face, Transformers nativo | Denso, mayor tamano, benchmarks publicados |

La comparativa debe interpretarse con cautela: delta no ofrece datos de rendimiento que permitan situarlo frente a estos modelos, y su valor es principalmente como artefacto de investigacion sobre arquitectura.

## Limitaciones y advertencias

- Sin licencia declarada: la model card indica que no se asigna licencia y que hay que confirmar los terminos con el propietario antes de redistribuir o desplegar. No se debe asumir uso comercial permitido.
- Sin datos de entrenamiento: no se conocen datasets, numero de tokens, composicion ni fases de alineacion, lo que impide evaluar sesgos y memorizacion.
- Riesgo de alucinacion: la model card advierte de que la salida puede ser incorrecta, sesgada o insegura y que no debe usarse sin verificacion independiente en decisiones consecuentes.
- Contexto limitado a 1024 tokens, y el propio autor aclara que un limite configurado no es evidencia de calidad en contexto largo.
- Codigo personalizado: requiere `trust_remote_code=True`; hay que revisar `modeling_tamelm.py` antes de habilitar ejecucion remota y fijar una revision del repositorio para reproducibilidad.
- Sin receta de carga validada: no hay garantia de inferencia independiente del hardware y la compatibilidad de FlexAttention y Triton grouped-GEMM depende del entorno.
- Sin benchmarks ni claims de preparacion para produccion: no es adecuado como base para aplicaciones en produccion sin evaluacion previa.
- Idiomas no declarados: no se puede asumir cobertura multilingue.
- Cache desactivada en configuracion (`use cache: false`), lo que puede afectar al rendimiento en generacion autoregresiva segun como lo gestione el runtime.
- Version de Transformers registrada (5.5.0) es metadato de exportacion, no un lockfile de dependencias probado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py
