# steppi/Ling-3.2-flash-EXL3-3.4bpw

## Resumen

Ling-3.2-flash-EXL3-3.4bpw es una cuantización EXL3 del modelo de texto inclusionAI/Ling-3.2-flash, publicada por el usuario steppi. El modelo base es un transformer híbrido de tipo `BailingMoeV3ForCausalLM` (arquitectura `bailing_hybrid`) que combina 63 capas KDA (atención lineal) con 9 capas MLA (atención multi-cabeza latente), 512 expertos con top-8 en cada capa MoE y una capa MTP (multi-token prediction). Cuenta con 121.236.691.776 parámetros totales según los safetensors y una ventana de contexto nativa de 262.144 tokens, ampliable a 430.080 con YaRN.

La particularidad de esta ficha es que no se trata de un modelo nuevo, sino de un empaquetado de inferencia optimizado para un hardware muy concreto: tres NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada una) en paralelo de tensores 3, unidas por ConnectX-7. El pack pesa 227 GB (35 shards) a una media de 3,36 bits por peso, e incluye un kit de serving con TensorFold, una API compatible con OpenAI y decodificación especulativa mediante la capa MTP del propio modelo.

Es relevante ahora porque demuestra que un MoE de 121.000 millones de parámetros puede servirse en hardware de escritorio de gama alta distribuido, con velocidades de decodificación de 42 tok/s en un chat y 71,4 tok/s agregados en cuatro chats, manteniendo contexto largo. La licencia del modelo base es MIT, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3ForCausalLM` / `bailing_hybrid`: 63 capas KDA + 9 capas MLA, MoE con 512 expertos top-8, capa MTP |
| Parámetros totales | 121.236.691.776 |
| Parámetros activos | no disponible (top-8 sobre 512 expertos; el número exacto de parámetros activos no se detalla) |
| Longitud de contexto | 262.144 nativos; hasta 430.080 con YaRN ×4 |
| Tipos de cuantización | EXL3 a 3,36 bpw de media (objetivo 3,4), cabeza a 6 bits, capa MTP a 3 bits; capas densas y qkv_proj de KDA a 4 bits |
| Idiomas soportados | en, it, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3 1.6.6) |
| Tamaño del pack | 227 GB en 35 shards |
| Matrices EXL3 | 106.497 (tronco + cabeza 104.953, MTP 1.544) |
| Modelo base | inclusionAI/Ling-3.2-flash (release oficial FP8) |
| Modalidad | solo texto (la torre de visión no está incluida) |

## Arquitectura y entrenamiento

La arquitectura `bailing_hybrid` combina dos mecanismos de atención: 63 capas KDA, un esquema de atención lineal pensado para reducir el coste computacional en secuencias largas, y 9 capas MLA, que comprimen la representación de claves y valores en un espacio latente. El componente MoE utiliza 512 expertos con enrutamiento top-8, lo que permite un cómputo por token mucho menor que el de un modelo denso del mismo tamaño. Además, el modelo incorpora una capa MTP (multi-token prediction) en la posición 72, que en este pack se aprovecha como cabecera de borrador para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La cuantización se realizó con exllamav3 1.6.6 (commit `bd1f5191`) a partir del release oficial en FP8, con una receta por tensor basada en patrones fnmatch: 6 bits por defecto, 4 bits en las capas densas (0-3) y en las proyecciones qkv de KDA, y 3 bits en la capa MTP. La innovación técnica destacable del pack es el uso de decodificación especulativa exacta: a temperatura 0, la salida con MTP activado es idéntica token a token a la de MTP desactivado en las siete pruebas realizadas, porque los borradores los verifica siempre el tronco.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, italiano y chino.
- Razonamiento y respuesta a instrucciones, con soporte de tool calling (se menciona una prueba de ida y vuelta de llamada a herramienta en la validación de MTP).
- Razonamiento multi-paso y uso como agente, gracias a la ventana de contexto de hasta 430.080 tokens con YaRN.
- Procesamiento de prompts muy largos: se ha verificado la recuperación de información (needle-in-a-haystack) a 161K y a 400.474 tokens.
- Decodificación especulativa mediante la capa MTP integrada, con aceleración de aproximadamente un 55 % en un chat (27 a 42 tok/s).
- Servicio concurrente: hasta 8 chats simultáneos con una configuración de contexto de 262.144 tokens.
- API compatible con OpenAI para integración directa en aplicaciones existentes.
- No incluye capacidades de visión en este pack.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens nativos y caché de prompt de aproximadamente 11 GiB, se pueden mantener conversaciones de decenas de miles de tokens sin rehacer el prefill en cada turno, lo que abarata el coste por turno en diálogos extensos.
- Análisis de documentación técnica extensa: el modelo puede ingerir manuales, especificaciones o bases de código de más de 100K tokens en una sola pasada; conviene planificar el prefill (unos 7 minutos para 161K tokens) como operación por lotes.
- Agente con tool calling en pipelines internos: la API compatible con OpenAI permite conectarlo a frameworks de agentes existentes y ejecutar ciclos de razonamiento y llamada a herramientas sobre tres nodos dedicados.
- Servicio multiusuario de baja concurrencia: con `PARALLEL=4` y MTP activado se obtienen 71,4 tok/s agregados, adecuado para un equipo pequeño de desarrollo o investigación que comparta el clúster.
- Evaluación y experimentación con modelos MoE de gran tamaño: al ser un pack reproducible con receta de cuantización documentada y scripts de medición, sirve para estudiar el comportamiento de arquitecturas híbridas KDA/MLA en hardware de sobremesa distribuido.
- Generación de texto en italiano e inglés para contenidos y borradores: el modelo declara soporte nativo de ambos idiomas, útil para redacción asistida o traducción interna entre estos idiomas y el chino.
- Recuperación aumentada sobre corpus largos: la ventana de 430.080 tokens permite inyectar grandes bloques de contexto recuperado sin trocear en exceso, aunque el coste de prefill debe tenerse en cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia, medidos en 3× DGX Spark (GB10, 128 GB) con ConnectX-7 en triángulo sin switch, TP=3:

| Configuración | 1 chat (tok/s) | 4 chats total (tok/s) | 4 chats a ~16K contexto (tok/s) |
|---|---:|---:|---:|
| MTP desactivado | 27,0 | 54,9 | 52,7 |
| MTP activado (1 borrador) | ~42 (41,8–42,1) | 71,4 | 68,9 |

Otros datos medidos: 8 chats simultáneos a `CONTEXT=262144 PARALLEL=8` decodifican 89 tok/s en total (~11 por chat); el prefill ronda los 600 tok/s en un prompt de 35K tokens con MTP (58 s), baja a ~234 tok/s en 400K tokens (28,6 minutos); con 2 borradores MTP se obtienen 42,9 tok/s en un chat, pero empeora con varios chats.

## Requisitos de hardware

- Tres NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada una), arquitectura aarch64. El pack y el kit están construidos y medidos exactamente para tres nodos; otros números de nodo no se han probado.
- Enlaces ConnectX-7 entre nodos (medido en triángulo sin switch; se indica que un switch debería funcionar con la lista de HCA adecuada).
- Docker con runtime de NVIDIA e imagen `nvcr.io/nvidia/pytorch:26.07-py3`.
- 227 GB de disco en cada nodo para los pesos (NVMe local carga más rápido).
- Aproximadamente 76 GB de pesos por nodo, lo que deja margen para contexto largo y varias conversaciones; con 6-8 chats activos la memoria libre mínima observada fue de 4-7 GiB por nodo.
- La caché latente MLA se replica en cada rango: 4,37 GiB por slot de 430K en cada nodo, lo que limita a 6 slots como máximo a esa longitud (4 recomendados).
- No cabe en una GPU de consumo convencional; el despliegue está pensado para el clúster de tres DGX Spark.
- Opciones de despliegue: TensorFold con el kit incluido en `serving/` (API compatible con OpenAI en el nodo 0); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este pack.
- Configuración recomendada: `CONTEXT=430080`, `PARALLEL=4`, `MTP=1`, `MOE_EXTRA=11,25,32`, `RESERVE_GIB=4`, `PREFILL_SHARE=0.85`, `YARN=auto`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable. A continuación se recoge una comparación estructural con el propio modelo base, que es la referencia directa:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-EXL3-3.4bpw (este pack) | 121,2B totales | 262.144 nativos / 430.080 con YaRN | EXL3 3,36 bpw, 227 GB | MIT | Hugging Face, requiere 3× DGX Spark |
| inclusionAI/Ling-3.2-flash (base) | 121,2B totales | 262.144 nativos | FP8 (release oficial) | MIT | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El prefill es lento en prompts largos: minutos para más de 100K tokens y 28,6 minutos para 400K; la caché de prompt evita repetir el coste en el siguiente turno de la misma conversación.
- Ocho slots de 430.080 tokens no caben en tres nodos por la replicación de la caché MLA; a esa longitud el máximo es de 6 slots (4 recomendados).
- Más allá de 262.144 tokens (la ventana entrenada) la calidad solo se ha comprobado con pruebas needle-in-a-haystack; no se ha ejecutado una evaluación amplia de contexto largo.
- No hay comparación de divergencia KL ni de perplejidad con el modelo original en FP8; la calidad se ha validado por uso y por las pruebas descritas.
- La configuración de 7 slots a 327.680 tokens está calculada, no probada.
- La memoria es ajustada: con 6-8 chats activos la memoria libre mínima observada fue de 4-7 GiB por nodo; se recomienda no ejecutar otras cargas grandes en las GPU y mantener una protección contra OOM como earlyoom.
- Solo texto: la torre de visión del modelo base no está incluida en este pack.
- Solo se declaran los idiomas inglés, italiano y chino; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad factual en la información disponible.
- Licencia MIT, que permite uso comercial, pero el pack depende de TensorFold, exllamav3 y la imagen NGC de NVIDIA, cuyas condiciones deben revisarse por separado.
- El hardware objetivo es muy específico (3× DGX Spark, aarch64, ConnectX-7); el despliegue en otras configuraciones no está soportado ni probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/steppi/Ling-3.2-flash-EXL3-3.4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Fork de TensorFold con los cambios del motor: https://github.com/steppige/TensorFold/tree/ling-3.2-flash-spark-tp3
- Receta de despliegue: https://github.com/steppige/TensorFold/tree/ling-3.2-flash-spark-tp3/recipes/ling-3.2-flash-dgx-spark-tp3
- Kit de serving: carpeta `serving/` dentro del repositorio del modelo (incluye `serving/README.md` y `serving/settings.env.example`)
- TensorFold (proyecto original): https://github.com/ajensenwaud/TensorFold (referencia `ling-850-f @536eb68b`)
