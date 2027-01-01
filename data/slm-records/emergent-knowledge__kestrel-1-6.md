# SLM-Records/Emergent-Knowledge__kestrel-1.6

## Resumen

Kestrel 1.6 es un modelo de lenguaje base en inglés de 98.099.890 parámetros (unos 98,1M) desarrollado por Emergent Knowledge. Se trata de un modelo pequeno de tipo "small language model" orientado a generacion de texto y a investigacion sobre arquitecturas hibridas, no a instrucciones conversacionales. Su interes reside en la arquitectura: combina capas recurrentes KDA+ (derivadas de Gated DeltaNet-2) con capas de atencion grouped-query, en un esquema looped que repite los bloques centrales para alcanzar 36 capas efectivas con solo 24 capas fisicas.

Con una ventana de contexto de 4.096 tokens y un tokenizador ByteLevel BPE de 8.192 tokens, Kestrel 1.6 se posiciona como una propuesta de investigacion de bajo coste computacional: segun la propia model card, ocupa el primer puesto entre modelos de menos de 100M de parametros en el Open SLM Intelligence Index con una puntuacion de 30,80 a 28 de diciembre de 2026. Su licencia Apache 2.0 y su ejecucion en PyTorch estandar (CPU, CUDA, Apple Silicon) sin extensiones personalizadas lo hacen facilmente desplegable para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida recurrente-atencion (Kestrel), 24 capas fisicas con 36 capas efectivas ejecutadas; KDA+ recurrente + grouped-query attention; Attention Residuals por bloques de 3 capas |
| Parametros totales | 98.099.890 (embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (la model card no enumera formatos cuantizados; el repo pesa 0,4 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere `trust_remote_code`) |

Datos adicionales de arquitectura: ancho oculto 512; 16 capas recurrentes fisicas (24 ejecutadas) KDA+ con 4 cabezas de ancho 128; 8 capas de atencion fisicas (12 ejecutadas) con 8 cabezas de query y 2 de key/value de ancho 64; capas feed-forward SwiGLU con ancho intermedio 1.536; memoria de bigramas exactos (98.304) y trigramas (16.384) de ancho 32 con fallback composicional.

## Arquitectura y entrenamiento

Kestrel 1.6 es un hibrido recurrente-atencion de 24 capas fisicas cuyos 12 bloques centrales (capas 6 a 17) se ejecutan dos veces, lo que da 36 capas efectivas. En la segunda pasada emplea normas de revision y consultas de enrutamiento de profundidad dedicadas. Cada grupo de tres capas fisicas combina dos capas recurrentes KDA+ con una capa de atencion grouped-query. Los embeddings de entrada y salida estan atados.

Ademas, el modelo incorpora tablas de memoria de bigramas y trigramas de tamano fijo, Attention Residuals en bloques de 3 capas y un tokenizador ByteLevel BPE de 8.192 tokens. La model card no proporciona datos sobre el corpus de entrenamiento (numero de tokens ni composicion), ni menciona fases de RLHF, DPO o instruction tuning: se trata de un modelo base. Tampoco detalla el presupuesto de computo mas alla del agradecimiento a Lium por un permiso de computo con instancias 8x RTX 5090.

## Capacidades

- Generacion de texto y completion de texto en ingles; no es un modelo de chat ni sigue instrucciones.
- Razonamiento basico y resolucion de tareas de sentido comun evaluadas en benchmarks de tipo ARC, HellaSwag y PIQA.
- Aritmetica elemental, evaluada con ArithMark-3 (62,70% en la version 1.6).
- Recuperacion de patrones locales mediante tablas de bigramas y trigramas de memoria exacta.
- Contexto de 4.096 tokens para continuaciones y tareas de evaluacion.
- Decodificacion con estado en tiempo constante (`O(1)`) mediante kernels opcionales.
- No dispone de tool calling, soporte de agentes, vision, audio ni modo de pensamiento.
- Multilingue no disponible: solo ingles.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: Kestrel 1.6 sirve como banco de pruebas reproducible para comparar capas recurrentes KDA+ frente a atencion completa a escala de 100M de parametros, con codigo abierto y pesos en FP32.
- Generacion de texto corto en tareas de completion en ingles: dado su contexto de 4.096 tokens, es adecuado para continuar frases, completar descripciones o generar bocetos de texto en experimentos de NLP.
- Evaluacion de modelos pequenos en pipelines academicos: su integracion con `transformers` y `trust_remote_code` permite ejecutar el modelo en CPU para replicar los resultados de la model card (ARC, HellaSwag, PIQA, ArithMark-3) en entornos sin GPU.
- Prototipado de sistemas de memoria ngrama explicita: las tablas de bigramas y trigramas pueden estudiarse como componente de memorizacion local en tareas de modelado de lenguaje.
- Demos y notebooks docentes de arquitecturas recurrentes-atencion: el modelo cabe en 393 MB en FP32 y corre en PyTorch estandar en CUDA, CPU o Apple Silicon, lo que facilita su uso en aulas o tutoriales.
- Investigacion sobre decodificacion eficiente: con los kernels opcionales (prefill 18x-33x mas rapido y Metal/MLX a 197 tok/s) sirve para estudiar optimizaciones de inferencia en modelos pequenos.

## Benchmarks y rendimiento

Resultados zero-shot en el Open SLM Leaderboard en FP32, comparados con versiones anteriores del mismo modelo:

| Benchmark | Kestrel 1.1 | Kestrel 1.5 | Kestrel 1.6 |
|---|---:|---:|---:|
| ARC-Easy | 57,79% | 61,91% | 63,05% |
| ARC-Challenge | 28,75% | 32,25% | 34,04% |
| HellaSwag | 43,40% | 44,35% | 44,88% |
| PIQA | 68,23% | 68,06% | 68,55% |
| ArithMark-3 | 45,30% | 62,50% | 62,70% |
| Intelligence Index (3-bench) | 28,45 | 30,46 | 31,67 |

Segun la model card, en el Indice oficial de Open SLM (que incluye ArithMark-4, retenido por el equipo del leaderboard) Kestrel 1.6 obtiene 30,80 y se situa primero entre modelos de menos de 100M de parametros a fecha de 28 de diciembre de 2026. La evaluacion de ARC-Easy, ARC-Challenge, HellaSwag y PIQA se realizo por log-likelihood de continuacion normalizada por longitud de caracteres.

## Requisitos de hardware

- VRAM estimada: unos 393 MB en FP32 para los pesos; en BF16/FP16 podria rondar la mitad, aunque no se publican cifras oficiales para formatos reducidos.
- GPU recomendadas: no hay recomendaciones especificas en la model card; el desarrollo se realizo con instancias 8x RTX 5090 (Lium), pero el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.).
- CPU y Apple Silicon: ejecutable en PyTorch estandar sin extensiones; con kernels Metal/MLX se reportan 197 tok/s.
- Despliegue: PyTorch/transformers como opcion por defecto; kernels opcionales CUDA/Triton en `Emergent-Knowledge/kestrel-kernels`, con prefill entre 18x y 33x mas rapido y decodificacion con cache de estado O(1). No se documenta integracion con vLLM, llama.cpp o Ollama.
- Latencia y throughput: solo se mencionan cifras de kernels opcionales (197 tok/s en Apple Silicon); no disponible para CPU o CUDA en PyTorch base.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada sobre modelos comparables de terceros. La unica comparativa disponible es con versiones anteriores del mismo modelo:

| Modelo | Parametros | Contexto | Intelligence Index (3-bench) | Licencia |
|---|---|---|---|---|
| Kestrel 1.1 | No disponible | No disponible | 28,45 | No disponible |
| Kestrel 1.5 | No disponible | No disponible | 30,46 | No disponible |
| Kestrel 1.6 | 98.099.890 | 4.096 | 31,67 | Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones de chat; puede producir texto factualmente incorrecto, tal como advierte la model card.
- Solo soporta ingles; no hay evaluacion multilingue.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos.
- Requiere `trust_remote_code=True`: conviene revisar el codigo del modelo antes de ejecutarlo.
- No se publican datos sobre el corpus de entrenamiento ni sobre sesgos; el riesgo de alucinacion en tareas factuales es previsible en un modelo de este tamano.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales conocidas.
- Los resultados de benchmarks provienen del propio autor y del Open SLM Leaderboard; el indice oficial con ArithMark-4 puede diferir del reportado.
- Descargas y "likes" en el Hub son 0 a la fecha de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Emergent-Knowledge__kestrel-1.6
- Modelo Kestrel 1.5: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Modelo Kestrel 1.1: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Kernels: https://huggingface.co/Emergent-Knowledge/kestrel-kernels
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Paper Attention Residuals: https://arxiv.org/abs/2603.15031
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Lium (proveedor de computo): https://lium.io
