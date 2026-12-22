# zzzmahesh/granite-4.1-3b-WSP-Naming-Bank8-v3

## Resumen

`granite-4.1-3b-WSP-Naming-Bank8-v3` es un checkpoint experimental publicado por el usuario `zzzmahesh` sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. No es un modelo entrenado desde cero, sino una edicion de pesos (*weight-space programming*, WSP) que modifica un pequeno conjunto de tensores para alterar comportamientos muy concretos: la seleccion de nombres de funciones Python y la clasificacion de intents de soporte bancario en un subconjunto de ocho etiquetas de Banking77.

El checkpoint compone dos ediciones previas: una edicion de seis tensores orientada a nombres de funciones y una nueva proyeccion de salida del bloque feed-forward que incorpora una diferencia supervisada adicional para la tarea de etiquetado bancario. Segun la model card, la composicion mejora la precision de siguiente token en Bank8 de 239/320 a 310/320 y en excepciones Python de 76/120 a 85/120, manteniendo la precision de nombres decodificados en 32/32.

Su relevancia es metodologica: demuestra que es posible inyectar capacidades especificas en un modelo de 3.400 millones de parametros editando un numero reducido de tensores sin reentrenar, con verificaciones de canarios y checksums documentados. Es un artefacto de investigacion, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de IBM Granite 4.1; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 3.402.836.480 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica cargar en precision nativa con Transformers) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.1-3b` (commit `c0650403e44e78ec0262dab1c90914c65b196c4e`) y aplica una edicion en el espacio de pesos. La edicion previa afecta a seis tensores y esta orientada a la generacion de nombres de funciones Python. Sobre esa base, este checkpoint anade una nueva diferencia supervisada en la proyeccion de salida de un bloque feed-forward, reutilizando los estados de la ultima capa del modelo WSP anterior para calcular la nueva proyeccion. Los pesos resultantes se almacenan en su precision nativa.

El procedimiento no implica un reentrenamiento completo ni un ajuste fino clasico: se trata de una modificacion supervisada de tensores concretos, con verificacion de los ganadores de vocabulario residuales y de los nuevos ganadores en un forward nativo de cuatro casos. El autor documenta los cambios y los checksums de los tensores en `wsp.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo RLHF o DPO en Granite 4.1.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Granite 4.1 3B.
- Seleccion de nombres de funciones Python tras un prefijo de codigo (`def`), con precision decodificada de 32/32 en el panel de evaluacion del autor.
- Clasificacion de intents bancarios restringida a ocho etiquetas: `activate`, `age`, `delivery`, `exchange`, `lost`, `pin`, `refund`, `duplicate`.
- Prediccion de siguiente token en contextos de excepciones Python (85/120 en el panel del autor).
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Prototipado de clasificadores de intents bancarios**: el modelo puede usarse como base para experimentos de enrutamiento de tickets hacia ocho categorias concretas, con prompts del tipo "Bank support. Choose one tag: ...", tal como se documenta en la model card.
- **Investigacion en edicion de pesos**: sirve como caso de estudio reproducible para validar tecnicas de weight-space programming, comparando el efecto de componer ediciones sobre un mismo modelo base con checksums y paneles de canarios.
- **Generacion asistida de nombres de funciones Python**: en entornos de investigacion, el modelo puede sugerir nombres de funciones tras un prefijo `def`, aunque el autor advierte explicitamente que no se reclama mejora en codificacion agentica.
- **Evaluacion de composicion de especialistas**: util para estudiar como se combinan dos ediciones especializadas (nombres Python y etiquetado Bank8) en un unico checkpoint sin degradar la tarea previa.
- **Banco de pruebas de robustez de ediciones**: los paneles de canarios (2/96 ganadores modificados) permiten medir el impacto colateral de una edicion sobre comportamientos no objetivo.
- **Experimentos academicos de alineacion de etiquetas**: con prompts controlados y evaluacion bajo teacher forcing, sirve para comparar estrategias de inyeccion de conocimiento en modelos de 3B.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (comparativa entre modelo base, WSP previo y composicion):

| Test | Base original | WSP previo | Composicion | Ganado / perdido vs previo |
|---|---:|---:|---:|---:|
| Excepcion Python, siguiente token | 75/120 | 76/120 | 85/120 | 11 / 2 |
| Bank8, siguiente token | 237/320 | 239/320 | 310/320 | 72 / 1 |
| Tokens exactos de nombre hasta parentesis de apertura | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre decodificado hasta parentesis de apertura | 23/32 | 32/32 | 32/32 | 0 / 0 |

Criterios de composicion declarados por el autor: ganancia de al menos 10 puntos porcentuales en la tarea de etiquetas, precision de nombres estable y cambios en ganadores no relacionados por debajo del 10 %. Los tres criterios se cumplen segun la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp16/bf16): aproximadamente 6,8 GB de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 8-10 GB de VRAM.
- En cuantizacion de 8 bits: alrededor de 3,5 GB de pesos; en 4 bits: alrededor de 2 GB, aunque el autor no documenta cuantizaciones soportadas ni validadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para inferencia en precision nativa sin problemas. Cabe en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090 en fp16; en GPUs de 8 GB puede requerir cuantizacion o descarga parcial.
- Opciones de despliegue: Transformers (metodo indicado por el autor, en precision original y modo evaluacion, sin hooks ni codigo remoto). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `zzzmahesh/granite-4.1-3b-WSP-Naming-Bank8-v3` | 3,4 B | No disponible | Apache 2.0 | Edicion WSP de Granite 4.1 3B para nombres Python y Bank8 |
| `ibm-granite/granite-4.1-3b` | 3,4 B | No disponible en la informacion proporcionada | Apache 2.0 | Modelo base generalista de IBM |
| `zzzmahesh/granite-4.1-3b-weight-edited` | 3,4 B | No disponible | Apache 2.0 | Edicion WSP previa de seis tensores para nombres Python |

La comparativa con alternativas de terceros (Llama 3.2 3B, Qwen2.5 3B, Phi-3.5 mini) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los paneles de evaluacion ya se usaron en trabajos previos del autor, por lo que las cifras son mediciones locales de investigacion y no garantizan generalizacion.
- El propio autor advierte que las comparaciones no establecen habilidad general de codificacion, fiabilidad financiera ni preservacion en otras cargas de trabajo.
- La evaluacion de nombres solo comprueba decisiones hasta la primera divergencia tras prefijar el bloque de codigo y `def`; no califica funciones completas.
- No se ha ejecutado un forward de inferencia completo sobre el export compuesto descargado; la verificacion se limita a un forward nativo de cuatro casos y a la comprobacion de ganadores de vocabulario.
- El modelo puede presentar sesgos heredados del modelo base Granite 4.1 3B; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion en generacion abierta: no se han publicado evaluaciones de fidelidad ni de hallucination rate.
- La tarea Bank8 esta restringida a ocho etiquetas filtradas de Banking77 con etiquetas cortas; no cubre las 77 clases originales ni decisiones automatizadas sobre clientes.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue especifico.
- Licencia Apache 2.0 permite uso comercial, pero el autor indica que la modificacion independiente no implica respaldo de los autores originales de Granite.
- Se recomienda conservar el checkpoint original para rollback y validar con datos propios antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/granite-4.1-3b-WSP-Naming-Bank8-v3
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b/tree/c0650403e44e78ec0262dab1c90914c65b196c4e
- Edicion WSP previa: https://huggingface.co/zzzmahesh/granite-4.1-3b-weight-edited/tree/4bee4c97c925ae030733475e264f08536e0d192b
- Dataset Banking77 (PolyAI): https://huggingface.co/datasets/PolyAI/banking77
- Ficheros de comparacion y checksums citados en la model card: `comparison.json` y `wsp.json` dentro del repositorio del modelo
- Licencia: archivo `LICENSE` en el repositorio del modelo (Apache 2.0)
