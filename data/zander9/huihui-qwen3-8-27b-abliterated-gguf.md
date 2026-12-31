# zander9/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una familia de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B con las capas de rechazo (refusals) eliminadas mediante una tecnica de abliteration aplicada con Transformers, sin emplear TransformerLens. El repositorio lo publica el usuario zander9 replicando el trabajo de huihui-ai y sigue una licencia Apache 2.0 heredada del modelo base. Segun la model card, el objetivo es ofrecer una variante "uncensored" del modelo Qwen3.8-27B para ejecucion local con llama.cpp.

El modelo base tiene 27B de parametros y se distribuye en el repo en un amplio abanico de variantes: desde BF16 hasta cuantizaciones de 2 bits y terciarias (ternary), pasando por series derivadas de otras fuentes como Unsloth (UD), GSQ-RCO, Swift, Underdog-Saluki y Ternary Bonsai. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal, y la model card menciona una ventana de contexto de hasta 1M tokens configurada con RoPE scaling tipo yarn sobre un contexto original de 262144 tokens.

La relevancia actual de esta publicacion radica en la combinacion de tres factores: un modelo de 27B con contexto muy largo, soporte multimodal y cuantizaciones extremadamente agresivas (2-bit, ternary) pensadas para ejecucion en dispositivo con tensor kernels especificos. No obstante, el repositorio presenta advertencias importantes: varias series solo aplican abliteration en un subconjunto de capas, algunas requieren forks de llama.cpp y no existe informacion sobre benchmarks ni evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (hybrid-attention) y MTP, segun la model card; arquitectura exacta no detallada |
| Parametros totales | 27B (indicado en el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1048576 tokens (1M) configurados con yarn scaling; contexto original 262144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K, variantes K_L y Q8_0_L, UD-IQ1_S, ternary y 2-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (principal); libreria transformers declarada |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B presenta una arquitectura hibrida con soporte de atencion hibrida (etiqueta `hybrid-attention`), elementos de MTP (Multi-Token Prediction) y un componente visual, ya que el pipeline es `image-text-to-text`. La model card menciona un contexto nativo de 262144 tokens ampliable a 1M mediante RoPE scaling con yarn (factor 4). No se detallan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO.

La abliteration se aplica sobre pesos especificos: `token_embd`, `output`, `ffn_down`, `ssm_out` y `attn_output`. En las series iniciales se retuvieron sin ablacion las primeras 15 capas; en actualizaciones posteriores (UD, GSQ-RCO, Ternary, Swift, Underdog-Saluki) solo se abliteran las capas 22 a 52 (indices base 0) y el resto permanece sin modificar. Las variantes K_L convierten esos pesos objetivo a Q8_0 (y a BF16 en Q8_0_L) para mejorar la calidad de respuesta, por lo que no son cuantizaciones estandar y pueden presentar tamanos superiores a los esperados. Las series Ternary provienen de prism-ml/Ternary-Bonsai-2-27B-gguf y requieren kernels especificos presentes solo en el fork PrismML-Eng/llama.cpp; llama.cpp estandar no puede ejecutarlas.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagenes junto a texto (pipeline `image-text-to-text`).
- Contexto extendido hasta 1M tokens con RoPE scaling yarn.
- Ejecucion local en GGUF mediante llama.cpp y llama-server.
- Soporte de cuantizaciones extremas (2-bit y ternary) para despliegue en dispositivo (`on-device`).
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con CUDA y Metal.
- Uso de plantillas conversacionales via `--jinja`.
- Tool calling, agentes, matematicas o modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos: el contexto de hasta 1M tokens permite cargar manuales, expedientes o libros completos sin trocear, con RoPE scaling yarn configurado en llama-server.
- Analisis de imagenes con descripcion textual: el pipeline `image-text-to-text` admite tareas de vision-lenguaje como preguntas sobre capturas o diagramas, integrandose via `--mmproj` en llama-server.
- Ejecucion local en estaciones de trabajo: las variantes Q2_K y ternary reducen el peso del modelo para correr en dispositivos con VRAM limitada usando kernels especificos.
- Investigacion sobre mitigacion de rechazos: util para estudiar tecnicas de abliteration y comparar el comportamiento del modelo base frente a la variante abliterada.
- Evaluacion de cuantizaciones extremas: las series UD-IQ1_S, ternary y 2-bit sirven para medir la perdida de calidad frente a BF16 en tareas controladas.
- Servidor de inferencia privado: llama-server con BF16 y 2x RTX 6000 Pro ofrece un endpoint local sin dependencia de servicios en la nube.
- Experimentacion con vision y contexto largo en un unico modelo: combinacion util para prototipos de agentes que requieren memoria extensa y entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- BF16: la model card indica que se ejecuta con 2x RTX 6000 Pro en llama-server con `-ngl 99` y contexto de 1048576 tokens, cache K/V en bf16. No se proporciona cifra exacta de VRAM, pero 2x RTX 6000 Pro suma del orden de 96 GB.
- Cuantizaciones K (Q2_K a Q6_K) y K_L: reducen el tamano respecto a BF16, aunque las variantes K_L pueden ser mayores de lo esperado por la conversion a Q8_0 de pesos objetivo.
- Variantes UD-IQ1_S y 2-bit: pensadas para entornos con muy poca memoria, aunque la calidad puede degradarse.
- Variantes Ternary: requieren el fork PrismML-Eng/llama.cpp; no funcionan con llama.cpp estandar.
- Despliegue: llama.cpp y llama-server (documentado), con soporte CUDA y Metal. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zander9/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | hasta 1M (yarn) | Apache 2.0 | Variante abliterada con multiples cuantizaciones GGUF |
| Qwen/Qwen3.8-27B | 27B | 262144 nativo, ampliable | no disponible en la informacion | Modelo base original sin abliteration |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | no disponible | Apache 2.0 | Repo original de huihui-ai citado por la model card |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | no disponible | Origen de las series ternary; requiere fork de llama.cpp |

## Limitaciones y advertencias

- La abliteration es un procedimiento experimental que puede degradar capacidades y aumentar la probabilidad de respuestas inapropiadas o incoherentes.
- Varias series solo ablacionan capas concretas (15 primeras retenidas o capas 22-52), por lo que el comportamiento puede ser inconsistente entre variantes.
- Las cuantizaciones K_L y Q8_0_L no son estandar; los tamanos de archivo pueden no corresponderse con lo esperado.
- Las variantes Ternary no se ejecutan con llama.cpp estandar, lo que limita su despliegue.
- El recuento de parametros no esta verificado; el tamano del repo (865.3 GB) incluye multiples variantes y no debe interpretarse como tamano de un modelo individual.
- No hay datos de benchmarks, idiomas soportados ni evaluaciones de calidad.
- Aunque la licencia es Apache 2.0, el uso comercial de versiones abliteradas puede conllevar riesgos de contenido inapropiado que conviene evaluar antes de produccion.
- La model card advierte de posibles avisos de disclaimer en algunas series derivadas de terceros.

## Enlaces

- Repositorio: https://huggingface.co/zander9/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repo original de la tecnica: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Herramienta de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones Unsloth del modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Swift 1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Ternary Bonsai: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para ternary: https://github.com/PrismML-Eng/llama.cpp
