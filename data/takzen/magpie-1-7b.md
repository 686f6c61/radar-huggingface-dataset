# Takzen/magpie-1.7b

## Resumen

Magpie 1.7B es un adaptador LoRA sobre Qwen/Qwen3-1.7B desarrollado por Krzysztof Pika (Takzen) que se emplea como clasificador binario de grounding y deteccion de alucinaciones en pipelines de generacion aumentada por recuperacion (RAG). No es un modelo generativo de proposito general: se situa entre el generador RAG y el usuario final y evalua en una sola pasada forward si la respuesta producida esta respaldada por el contexto recuperado. El modelo emite un veredicto determinista entre tres estados (GROUNDED, VERIFY y HALLUCINATION) a partir de cuatro senales factuales ortogonales.

La propuesta tecnica se apoya en la descomposicion de la verificacion en cuatro senales independientes (suficiencia del contexto, soporte de la respuesta, ausencia de contradiccion y ausencia de citas fabricadas), combinadas con una energia de logits de opcion no normalizada que actua como puerta de deteccion fuera de distribucion. El modelo se distribuye como adaptador PEFT (140 MB), como binarios GGUF cuantizados (Q8_0 de 1,75 GB y Q4_K_M de 1,06 GB) y con un runtime Python de un solo fichero, lo que permite despliegue sin PyTorch.

La relevancia actual reside en su coste: al no generar tokens y resolver la verificacion en una unica pasada en lote, evita el coste y la latencia de un LLM-as-a-judge de mayor tamano. La model card reporta una latencia p50 de 166,8 ms en bf16 sobre RTX 4060 y de aproximadamente 120 ms con llama-server en GGUF. El modelo esta orientado a dominios empresariales en ingles y polaco, con enfasis en documentos legales y normativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA; uso como clasificador de opciones por energia de logits |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B); adaptador LoRA de 140 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con llama-server; contexto nativo de Qwen3-1.7B no confirmado en la informacion disponible |
| Tipos de cuantizacion | GGUF Q8_0 (1,75 GB) y Q4_K_M (1,06 GB); bf16 en PyTorch |
| Idiomas soportados | en, pl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q8_0, Q4_K_M), runtime Python `magpie.py` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y anade un adaptador LoRA entrenado para una tarea de clasificacion con opciones discretas. En lugar de generar texto, el modelo evalua cuatro preguntas binarias independientes sobre la terna pregunta-contexto-respuesta: si el contexto recuperado es coherente y suficiente, si cada afirmacion de la respuesta esta respaldada por el contexto, si no existe contradiccion (inversiones de polaridad, cifras, fechas o entidades intercambiadas) y si las citas de secciones o normativas existen realmente en el contexto. Cada senal se resuelve comparando los logits de las opciones A y B.

La innovacion destacable es el uso de la energia de logits de opcion no normalizada (E = -log(e^zA + e^zB)) calibrada en `CALIBRATION.json` con un perfil q99 mixto de dominios, que actua como puerta de deteccion fuera de distribucion y evita que contextos basura o insuficientes se clasifiquen como GROUNDED. Se anade una sanitizacion de tokens de control en la capa 0. La model card no detalla el volumen ni la composicion exacta del dataset de entrenamiento, ni si hubo RLHF o DPO; el benchmark propio (magpie-bench) se reporta sobre un test congelado de n=600 con calibracion q99.

## Capacidades

- Clasificacion de grounding en RAG: veredicto determinista GROUNDED, VERIFY o HALLUCINATION sobre la terna pregunta-contexto-respuesta.
- Deteccion de alucinaciones numericas y de polaridad (por ejemplo, allowed frente a prohibited, cifras, fechas y tarifas alteradas).
- Deteccion de citas fabricadas: comprueba que los numeros de seccion, estatutos o identificadores de documento citados esten presentes en el contexto.
- Deteccion de contexto insuficiente o fuera de distribucion (OOD) mediante la energia de logits de opcion.
- Evaluacion en una unica pasada forward en lote, sin generacion de tokens.
- Soporte multilingue limitado a ingles y polaco.
- Despliegue sin PyTorch mediante llama-server y el runtime `magpie.py`.
- No es un modelo generativo: no produce respuestas, razonamiento abierto ni codigo; su salida es una clasificacion con razones por senal.

## Casos de uso

- Verificacion de respuestas en RAG legal: el modelo comprueba que la respuesta generada sobre una normativa cite secciones realmente presentes en el contexto y no invierta la polaridad de una obligacion o prohibicion, algo critico en dominios regulatorios.
- Atencion al cliente con base documental: situado tras el generador, bloquea respuestas con plazos, tarifas o condiciones alteradas antes de que lleguen al usuario, con latencia de aproximadamente 120 ms en GGUF.
- Fact-checking automatico en pipelines de contenido: clasifica pares pregunta-contexto-respuesta en lote para marcar respuestas no soportadas y derivarlas a revision humana mediante el estado VERIFY.
- Control de calidad en generacion de documentacion tecnica: detecta afirmaciones no respaldadas por el material de referencia recuperado y evita publicar datos fabricados.
- Filtrado previo en asistentes sobre bases de conocimiento empresariales en ingles y polaco: intercepta contextos insuficientes u OOD antes de que el generador produzca una respuesta silenciosamente incorrecta.
- Puerta de bajo coste frente a LLM-as-a-judge: sustituye o precede a un juez de mayor tamano para reducir coste de API y latencia, reservando el juez grande solo para los casos marcados como VERIFY.
- Evaluacion offline de datasets de RAG: uso como etiquetador de grounding sobre conjuntos congelados (por ejemplo, RAGTruth o HaluEval) para medir la tasa de alucinacion de un sistema generador.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `magpie-bench` (test congelado n=600, calibracion q99 mixta de dominios), comparando zero-shot Qwen3-1.7B con Magpie 1.7B v2:

| Suite / metrica | Qwen3-1.7B zero-shot | Magpie 1.7B v2 (q99) |
|---|---|---|
| All Clean GROUNDED (n=230): pass / verify / falso bloqueo | 8,7% / 3,9% / 87,4% | 83,5% / 11,7% / 4,8% |
| All HALLUCINATION (n=295): detectadas (HALLU + VERIFY) | 99,3% (bloquea todo) | 93,6% (83,4% HALLU duro) |
| RAGTruth test real (n=150: 75 limpias / 75 alucinadas) | 0,0% pass (94,7% falso bloqueo) | 72,0% pass (2,7% falso bloqueo) / 88,0% alucinaciones detectadas |
| HaluEval QA zero-shot (n=150) | 13,3% pass (85,3% falso bloqueo) | 77,3% pass / 86,7% alucinaciones detectadas (84,0% HALLU) |
| Enterprise EN/PL limpias (n=80) | 12,5% pass | 100,0% pass (0,0% falso bloqueo) |
| Enterprise EN/PL alucinaciones (n=120) | 100,0% | 100,0% HALLUCINATION (120/120) |
| Contexto insuficiente y OOD (n=75): GROUNDED silencioso | 0,0% | 0,0% (75/75 interceptados) |
| Latencia (4 senales, RTX 4060) | 173,9 ms (bf16) | 166,8 ms (bf16) / ~120 ms (GGUF Q8_0) |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de 140 MB, pero requiere cargar el modelo base Qwen3-1.7B; en bf16 el conjunto ronda los 3,5-4 GB. En GGUF, Q8_0 ocupa 1,75 GB y Q4_K_M 1,06 GB en disco.
- GPU recomendadas: la model card reporta mediciones en RTX 4060; cualquier GPU consumer con 6-8 GB de VRAM es suficiente para las variantes GGUF. Para bf16 en PyTorch, 8 GB de VRAM es un margen razonable.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 y superiores; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama-server con GGUF (sin PyTorch), PyTorch bf16 mediante `MagpieGate.from_pretrained`, y el runtime `magpie.py`. No se mencionan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: p50 de 166,8 ms en bf16 y aproximadamente 120 ms en GGUF Q8_0 sobre RTX 4060 para las cuatro senales en una pasada; no se reporta throughput agregado en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magpie 1.7B | 1,7 B (LoRA) | 4096 en despliegue de ejemplo | Clasificador de grounding de 4 senales, sin generacion | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen3-1.7B (base) | 1,7 B | no disponible | LLM generativo de proposito general | Apache-2.0 | Hugging Face |
| LLM-as-a-judge generico (por ejemplo, modelos de 7-70 B) | 7-70 B | variable | Verificacion por generacion de texto | variable | variable |

La comparacion cuantitativa con alternativas de la misma categoria (clasificadores de alucinacion especializados) no esta disponible en la informacion proporcionada. La model card solo compara contra el modelo base zero-shot.

## Limitaciones y advertencias

- Idiomas limitados a ingles y polaco; el rendimiento en castellano no esta documentado y no deberia asumirse.
- No es un modelo generativo: no puede sustituir al generador RAG ni producir respuestas, razonamiento o codigo.
- Riesgo de falsos bloqueos: en RAGTruth la tasa de falso bloqueo es del 2,7%, y en el conjunto All Clean el 4,8% de respuestas correctas se bloquean; en HaluEval el pass es del 77,3%.
- El estado VERIFY requiere gestion en produccion (revision humana o juez de mayor tamano); no es un veredicto final automatico.
- Los benchmarks son en gran medida propietarios (magpie-bench) y estan reportados por el autor; la validacion independiente no esta disponible.
- La calibracion depende del perfil q99 y de `CALIBRATION.json`; un cambio de dominio puede degradar la puerta de energia de logits.
- El contexto de despliegue de ejemplo es de 4096 tokens; respuestas o contextos mas largos pueden requerir ajuste y no estan cubiertos por los benchmarks.
- La licencia Apache-2.0 permite uso comercial, pero se deriva de Qwen3-1.7B (tambien Apache-2.0); conviene revisar las condiciones del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la adopcion y el soporte de la comunidad son practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takzen/magpie-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24921005
- Sitio del autor: https://takzendev.pl
- Runtime `magpie.py`: https://huggingface.co/Takzen/magpie-1.7b/blob/main/magpie.py
- Fichero de calibracion: https://huggingface.co/Takzen/magpie-1.7b/blob/main/CALIBRATION.json
