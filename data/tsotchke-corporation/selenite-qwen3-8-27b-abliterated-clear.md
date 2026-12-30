# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Clear es una version modificada del checkpoint oficial Qwen/Qwen3.8-27B publicada por Tsotchke Corporation. Se trata de un modelo vision-language multimodal de 27.000 millones de parametros y 64 capas con arquitectura hibrida Gated DeltaNet / Attention, al que se ha aplicado una ablacion quirurgica de cinco etapas llamada MPOA (Multi-Projection Orthogonal Abliteration) sobre pesos Full-BF16 para reducir los rechazos del modelo (abliterated) sin degradar su rendimiento en tareas estandar.

Su rasgo diferencial es el empaquetado: el checkpoint se distribuye comprimido con el codec GeoRefine BCTX v2 de 54,71 GB a 35,84 GB (factor 1,5266x) con verificacion SHA-256 bit-exacto de los 1.184 tensores, de modo que al restaurarlo se obtienen safetensors BF16 estandar ejecutables en vLLM, SGLang, Transformers, MLX o llama.cpp, sin dependencia de motor propietario. El modelo declara 7/100 rechazos con una divergencia KL acumulada de 0,161 y puntuaciones de 97,00% en ARC-Challenge, 96,88% en GSM8K y 87,50% pass@1 en HumanEval.

Es relevante ahora porque ejemplifica una practica creciente en el ecosistema open source: derivados no censurados de modelos grandes, con contenedores de compresion sin perdida y con reclamaciones de equivalencia bit a bit respecto al BF16 original, lo que permite auditar exactamente que se ha cambiado respecto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 64 capas con Gated DeltaNet y atencion (vision-language multimodal) |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (bfloat16) como formato de referencia; paquete comprimido sin perdida BCTX v2; existe una variante cuantizada del autor (Selenite-Qwen3.8-27B-Abliterated-Facet) para GPUs de 24 GB |
| Idiomas soportados | ingles, chino, multilingue (etiquetas en, zh, multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 restaurados mediante `package/decoder/bitexact_context_codec.py` y `package/manifest.json`; paquete comprimido de 35,84 GB (54,71 GB restaurados); exportables a GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text con 64 capas y una arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal con estado recurrente) con capas de atencion clasica, mas un adaptador o torre de vision para entrada de imagenes. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La modificacion del autor es una ablacion de cinco etapas sobre pesos Full-BF16, denominada MPOA (Multi-Projection Orthogonal Abliteration), aplicada directamente al checkpoint oficial en lugar del enfoque de terceros que reemplaza. Segun el autor, esta tecnica reduce los rechazos a 7/100 con una divergencia KL acumulada de 0,161, setenta veces menor que la de metodos de proyeccion agresivos, y sin perdida de precision en ARC-Challenge ni en HumanEval. El otro componente tecnico es GeoRefine BCTX v2, un codec sin perdida que combina `bitexact_context_ans` para los tensores BF16 y `lzma_raw` para tensores pequenos o no BF16, con verificacion SHA-256 de los 1.184 tensores y reconstruccion bit-exacta a BF16 estandar.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y conocimiento general (ARC-Challenge, MMLU).
- Razonamiento matematico (GSM8K) con pasos intermedios.
- Generacion de codigo y ejecucion funcional (HumanEval pass@1).
- Comprension de imagen y texto (pipeline image-text-to-text, torre de vision).
- Soporte de tool calling y function calling por herencia de la familia Qwen3.
- Uso en flujos agenticos y razonamiento multi-paso.
- Multilingue con enfasis en ingles y chino.
- Comportamiento "uncensored": el autor declara una tasa de rechazo de 7/100.

## Casos de uso

- Asistente conversacional sin restricciones de filtrado: para entornos de investigacion o desarrollo donde se necesita explorar respuestas que un modelo alineado rechazaria, con la advertencia de que la reduccion de rechazos no elimina la responsabilidad del operador.
- Analisis de imagenes con descripcion y preguntas sobre el contenido: el modelo combina vision y lenguaje, por lo que sirve para clasificar, resumir o extraer informacion de capturas, diagramas o documentos escaneados.
- Generacion de codigo en pipelines internos: los 87,50% de pass@1 en HumanEval con ejecucion real permiten usarlo como relleno de funciones, tests unitarios o migraciones, integrado en un servidor vLLM expuesto por API compatible con OpenAI.
- Revision de matematicas y problemas cuantitativos: 96,88% en GSM8K lo hace adecuado para tutoria o validacion automatizada de ejercicios con solucion verificable.
- Agentes con herramientas: el soporte de function calling permite construir flujos donde el modelo decide que API llamar y compone respuestas a partir de los resultados.
- Prototipado de modelos en memoria de 48-80 GB: al restaurarse a BF16 safetensors, funciona en vLLM y SGLang estandar, lo que simplifica el benchmarking de un derivado frente a su modelo base con infraestructura ya existente.
- Archivo y distribucion: el paquete comprimido de 35,84 GB con verificacion SHA-256 es adecuado para espejos, replicacion en entornos air-gapped y auditoria de integridad de pesos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, no verificados de forma independiente:

| Benchmark | Metrica | Valor | Tamano de muestra |
|---|---|---|---|
| AI2 ARC-Challenge (test) | Accuracy | 97,00% | N=200 |
| MMLU (test, estratificado) | Accuracy | 82,00% | N=200 |
| GSM8K (test, greedy, 1024 tokens) | Exact Match | 96,88% | N=64 |
| HumanEval (test, ejecucion real) | pass@1 | 87,50% | N=40 |

Mediciones adicionales declaradas por el autor sobre el proceso de ablacion: 7/100 rechazos, divergencia KL acumulada de 0,161, cero variacion de precision en ARC-Challenge y HumanEval respecto del base, y 1.184/1.184 tensores verificados bit-exacto. No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16 restaurado: 54,71 GB de pesos, por lo que se recomienda GPU de 48-80 GB o superior (A100 80 GB, H100 80 GB, dos A6000 de 48 GB); con un solo A100 de 40 GB no cabe a contexto razonable.
- Variante para GPU de consumo: el autor remite a Selenite-Qwen3.8-27B-Abliterated-Facet, pensada para GPUs de 24 GB (RTX 4090, RTX 3090) mediante cuantizacion.
- Almacenamiento: 35,84 GB para el paquete comprimido mas 54,71 GB tras la restauracion, aproximadamente 90 GB de disco si se conservan ambos.
- Despliegue: la restauracion se hace con `georefine-runtime>=3.9.0` y el codec incluido en `package/decoder/bitexact_context_codec.py`; una vez reconstruido el BF16, se sirve con `vllm serve` y, segun la model card, tambien con SGLang, Transformers, MLX y llama.cpp.
- El autor confirma compatibilidad con vLLM, SGLang y llama.cpp tras restaurar los safetensors, sin lock-in de motor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Clear | 27B | no disponible | ARC-C 97,00%; MMLU 82,00%; GSM8K 96,88%; HumanEval 87,50% | Apache 2.0 | Hugging Face (180 descargas, 1 like) |
| Selenite-Qwen3.8-27B-Abliterated-Facet | 27B (variante cuantizada del mismo autor) | no disponible | no disponible | no disponible | Hugging Face, referenciado por el autor para 24 GB de VRAM |
| Qwen/Qwen3.8-27B (base oficial) | 27B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, modelo base |
| Otros derivados abliterated de 27B | 27B | no disponible | no disponible | variable | existentes, sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La ablacion reduce los filtros de seguridad del modelo base; no existe garantia de que el modelo mantenga comportamientos adecuados en dominios sensibles y la responsabilidad de moderacion recae en el operador.
- El autor solo reporta evaluaciones con muestras pequenas (N=200, N=64 y N=40), por lo que los porcentajes tienen margen de error elevado y no equivalen a evaluaciones completas de benchmark.
- Todos los resultados del model-index estan marcados con `verified: false`; son afirmaciones del autor no reproducidas de forma independiente.
- La ventana de contexto, los datos de entrenamiento y la composicion del dataset no estan disponibles en la model card, lo que dificulta evaluar su comportamiento en tareas de contexto largo.
- El paquete se distribuye en un formato comprimido propio que exige `georefine-runtime>=3.9.0` y el codec incluido; no se puede servir directamente sin restaurar antes a safetensors BF16.
- La compresion bit-exacta se verifica dentro del paquete (SHA-256 de 1.184 tensores); no implica que la ablacion no haya alterado pesos, solo que la descompresion reproduce el BF16 resultante sin perdida.
- El soporte de idiomas se limita a ingles, chino y multilingue generico; el castellano no aparece evaluado.
- Con 27B en BF16 no cabe en GPU de consumo individual sin cuantizar; se requiere la variante Facet o cuantizacion adicional.
- Uso comercial permitido segun Apache 2.0, pero se debe conservar el aviso de licencia y la atribucion al modelo base Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante cuantizada del autor: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Web del autor: https://tsotchke.org
