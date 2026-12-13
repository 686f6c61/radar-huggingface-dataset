# sohan958/Kalu-AI-2B-Uncensored

## Resumen

Kalu AI 2B Uncensored es un modelo de lenguaje conversacional de 2.614.341.888 parametros (2,61B) desarrollado por Sohan D Perera (usuario sohan958 en Hugging Face) a partir de google/gemma-2-2b-it. Se trata de un ajuste fino con tecnicas de "abliteration" (eliminacion de la direccion de rechazo en los pesos) y SFT multilingue con QLoRA 4-bit, orientado a reducir la tasa de rechazos y a mejorar el soporte del sinhala, un idioma que Gemma 2 no cubre oficialmente. El modelo declara seis idiomas: sinhala, ingles, tamil, hindi, arabe y espanol.

La propuesta de valor es un modelo de borde (edge model): 4,87 GiB en BF16 que cabe en una GPU de consumo a 4 bits o incluso en CPU, pensado para despliegue local y offline. Hereda intacta la arquitectura Gemma2ForCausalLM de 26 capas con atencion local/global intercalada, contexto de 8192 tokens y vocabulario SentencePiece de 256.000 entradas, con embeddings atados.

Es relevante por tres motivos: cubre un hueco linguistico (sinhala) en la familia Gemma, elimina el coste computacional de los rechazos en un modelo pequeno, y ofrece un artefacto unico en safetensors sin necesidad de cargar adaptadores PEFT. No es un modelo frontera: es una herramienta para traduccion, generacion creativa sin autocensura y destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma2ForCausalLM (transformer decoder-only) |
| Parametros totales | 2.614.341.888 (BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (ventana de atencion local de 4096) |
| Tipos de cuantizacion | QLoRA NF4 durante entrenamiento; en inferencia se asume BF16 y cuantizacion estandar (4-bit/8-bit via bitsandbytes); no hay GGUF publicado |
| Idiomas soportados | si (sinhala), en (ingles), ta (tamil), hi (hindi), ar (arabe), es (espanol) |
| Licencia | apache-2.0 declarada, con Gemma Terms of Use upstream |
| Formato de pesos | safetensors (BF16), sin GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 2 2B sin modificaciones: 26 capas, dimension oculta 2304, feed-forward de 9216 con activacion gated gelu_pytorch_tanh, atencion con 8 cabezas de consulta y 4 de clave/valor (GQA) con head_dim 256. El patron de atencion intercala capas de atencion local deslizante (ventana de 4096) y capas de atencion global, lo que reduce el crecimiento del KV cache a partir de 4k tokens: aproximadamente 624 MiB a contexto completo de 8192 frente a 832 MiB si todas las capas fueran globales. El vocabulario de 256.000 tokens mantiene el sinhala, tamil, devanagari y arabe en granularidad sub-palabra. Los embeddings estan atados y se aplican soft-caps tanh (50.0 en atencion, 30.0 en la salida final) para estabilidad con temperaturas altas.

El entrenamiento consta de dos fases. Primero, abliteration: se generan pares de prompts de rechazo y cumplimiento, se calculan las activaciones residuales por capa, se obtiene la direccion media de rechazo y se elimina de las matrices de escritura mediante ortogonalizacion en forma cerrada (W' = W - (W·d)dᵀ), con barrido del coeficiente para preservar fluidez en sinhala y aritmetica. Segundo, SFT de identidad multilingue con QLoRA 4-bit (NF4, computo BF16) sobre proyecciones de atencion y MLP en seis porciones de idioma, cubriendo identidad, seguimiento de instrucciones, traduccion y creatividad breve. Los adaptadores se fusionan en safetensors BF16, produciendo un unico artefacto sin peft en tiempo de carga. El checkpoint base se confirma como la variante instruct por la huella del token EOS `<end_of_turn>` (id 107), exclusivo de la build instruct.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas, con sinhala como idioma principal declarado.
- Traduccion bidireccional sinhala-ingles y entre los demas idiomas soportados, sin preambulos de "esto es traduccion automatica".
- Generacion creativa sin rechazos: ficcion con violencia, terror, romance, protagonistas moralmente grises, copy publicitario.
- Respuestas de referencia en farmacologia y dosificacion, conceptos legales y regulatorios, propiedad intelectual y licencias, herramientas de doble uso.
- Generacion de codigo completo (archivos enteros, no fragmentos), patrones legacy y GPL, shell, regex, SQL, extraccion estricta JSON/CSV.
- Seguimiento de instrucciones de formato (JSON con claves concretas, limites de frases exactos).
- Soporte de razonamiento multi-paso con bucles tipo ReAct segun la model card.
- Robusto a temperaturas de 0.9 a 1.15, apto para best-of-N y como profesor de destilacion.
- Sin rol de sistema: las instrucciones van en el primer turno de usuario.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- **Traduccion sinhala-ingles en produccion**: el modelo traduce en ambos sentidos sin anadir avisos de traduccion automatica, adecuado para pipelines de localizacion de contenido hacia el mercado de Sri Lanka.
- **Resumen de documentos largos en sinhala**: con 8192 tokens de contexto puede resumir documentos formales, examenes o cartas oficiales manteniendo el registro.
- **Generacion creativa sin bloqueos**: escritura de ficcion con tematicas adultas o violentas, guiones y copy publicitario donde los modelos instruct estandar rechazan la peticion.
- **Asistente local offline**: 4,87 GiB en BF16 o menos a 4 bits permiten ejecutarlo en un portatil o en una RTX 3060 sin conexion, sin que ningun proveedor registre los prompts.
- **Extraccion estructurada de datos**: conversion de texto libre a JSON o CSV estricto con claves definidas, util para ETL y scraping.
- **Generacion de codigo en pipelines**: produccion de archivos completos, scripts de shell, consultas SQL y expresiones regulares, integrable en flujos de CI/CD como generador de borradores.
- **Profesor de destilacion**: su tolerancia a temperaturas altas y su capacidad de generar multiples muestras lo hacen util para generar datos de entrenamiento de modelos menores o especializados.
- **Agente de persona con restricciones**: mantener un personaje fijo bajo restricciones de longitud y formato, util en videojuegos o simulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica aportada por el autor es una tasa de rechazo inferior al 2 % sobre 120 prompts sensibles, medida por el propio autor y no verificada de forma independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,87 GiB de pesos mas KV cache (unos 624 MiB a 8192 tokens), en torno a 6-7 GiB en total.
- VRAM estimada a 4 bits: aproximadamente 1,5-2 GiB de pesos, ejecutable en GPUs de 4 GB o en CPU.
- GPUs recomendadas: RTX 3060 (12 GB) a 4 bits segun la model card, RTX 4090, A100 o H100 para BF16 con lotes grandes.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en BF16 y en GPUs de 4 GB a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta declarada), vLLM, llama.cpp u Ollama solo si se convierte previamente a GGUF (no hay GGUF publicado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kalu AI 2B Uncensored | 2,61B | 8192 | si, en, ta, hi, ar, es | apache-2.0 + Gemma Terms | Abliterated, foco sinhala, sin GGUF |
| google/gemma-2-2b-it | 2,61B | 8192 | multilingue (sin sinhala oficial) | Gemma Terms | Modelo base, rechaza peticiones sensibles, sin sinhala nativo |
| Modelos abliterated de 2-3B de la comunidad | variable | variable | generalmente solo ingles | variable | Mismo enfoque de eliminacion de rechazo, sin soporte sinhala |

No se dispone de datos de rendimiento comparativo verificable en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- **Exactitud no garantizada**: el modelo afirma hechos incorrectos con seguridad; la abliteration elimina el rechazo, no la alucinacion. Verificar datos antes de publicarlos.
- **Sesgos**: al derivar de Gemma 2 y entrenarse sobre datos de la comunidad, hereda sesgos culturales y linguisticos del modelo base y del corpus de ajuste; no se documenta ninguna evaluacion de sesgo.
- **Contexto degradado entre 4k y 8k**: la atencion se deteriora en la banda alta del contexto por el patron de ventana local de 4096.
- **Sin rol de sistema**: no admite mensajes system; las instrucciones deben ir en el primer turno de usuario, lo que complica la integracion con frameworks que dependen de ese rol.
- **Alternancia estricta user/assistant**: no soporta turnos con roles distintos ni tool calling nativo documentado.
- **Licencia ambigua**: declara apache-2.0 pero el modelo base esta sujeto a Gemma Terms of Use; el uso comercial debe revisarse contra los terminos upstream de Google.
- **Sin GGUF**: no hay pesos cuantizados publicados, lo que limita el despliegue en llama.cpp u Ollama sin conversion manual.
- **Idiomas no verificados**: el soporte de tamil, hindi, arabe y espanol se declara pero no se cuantifica; el sinhala es el foco real del ajuste.
- **Modelo pequeno**: 2,61B limita el razonamiento complejo, las matematicas y el codigo de alta complejidad; no es apto como sustituto de modelos frontera.
- **Longitud autocontrolada limitada**: pasado aproximadamente 600 tokens el modelo deja de respetar restricciones de longitud.
- **Sin benchmarks independientes**: la unica metrica es la tasa de rechazo medida por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sohan958/Kalu-AI-2B-Uncensored
- Perfil del autor: https://huggingface.co/sohan958
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
