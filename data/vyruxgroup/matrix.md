# VyruxGroup/MATRIX

## Resumen

MATRIX (ModernBERT Architecture for Threat Representation and Intelligence eXtraction) es un modelo de lenguaje encoder-only de tipo masked language model, desarrollado por Bonaventure Chidube Molokwu (CSU Sacramento y Vyrux Group Inc.) y publicado bajo el identificador `VyruxGroup/MATRIX`. Se trata de un checkpoint base de 209,9 millones de parametros construido sobre la arquitectura ModernBERT e inicializado de forma aleatoria: no deriva de ningun fine-tune de la familia `answerdotai/ModernBERT-*`, sino que se entreno desde cero con pesos y tokenizador propios sobre corpus de ciberseguridad.

Su proposito es servir como modelo fundacional para Cyber Threat Intelligence (CTI): convertir informes de amenazas, avisos de seguridad y descripciones de vulnerabilidades en representaciones que, tras el correspondiente fine-tuning, permitan tareas de extraccion de entidades e indicadores, mapeo a tecnicas MITRE ATT&CK, triaje de vulnerabilidades y clasificacion de informes de seguridad. No es un chatbot ni un generador de texto: lee texto y produce representaciones, con una ventana de entrada maxima de 2.048 tokens.

La relevancia del modelo reside en dos decisiones tecnicas: un tokenizador BPE de nivel de byte entrenado desde cero con 50.496 entradas que asigna identificadores unicos a terminos de seguridad frecuentes (`exploit`, `attacker`, `malicious`, `XSS`, `CSRF`, entre otros) en lugar de fragmentarlos, y un backbone ModernBERT con atencion alternante local/global que cuadruplica el contexto tipico de BERT (512 tokens) a un coste computacional moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only, ModernBERT (`ModernBertForMaskedLM`) con atencion alternante local/global y RoPE |
| Parametros totales | 209.916.992 (209,9 M, incluyendo la cabeza MLM; 45,2 M corresponden a embeddings de tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (2.050 posiciones maximas en la tabla de arquitectura) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en float32) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, float32 (aproximadamente 840 MB); tamano del repositorio 1,7 GB |
| Capas / tamano oculto / cabezas | 24 / 896 / 14 (dimension de cabeza 64) |
| Tamano feed-forward (GeGLU) | 1.344 |
| Vocabulario | 50.496 tokens, BPE de nivel de byte, sensible a mayusculas |
| Libreria requerida | Hugging Face Transformers >= 4.48 (exportado con 4.57.3) |
| Pipeline | `fill-mask` |
| Fecha de publicacion | v1.0, octubre de 2026 |

## Arquitectura y entrenamiento

MATRIX sigue el diseno de ModernBERT y se situa en tamano entre ModernBERT-base y ModernBERT-large: 24 capas frente a 22 y 28 respectivamente, tamano oculto de 896 frente a 768 y 1.024, 14 cabezas de atencion frente a 12 y 16, y tamano feed-forward GeGLU de 1.344 frente a 1.152 y 2.624. El vocabulario es de 50.496 entradas, ligeramente superior a las 50.368 de los modelos ModernBERT de referencia, y el maximo de posiciones es de 2.050 frente a las 8.192 de ModernBERT-base y large.

El mecanismo de atencion es alternante: de los 24 bloques, 8 implementan atencion global (cada token atiende a todos los demas de la secuencia) y 16 implementan atencion local con una ventana deslizante de 128 tokens. Esto permite procesar informes largos con coste reducido mientras la informacion fluye por todo el documento. Las posiciones se codifican mediante rotary position embeddings (RoPE) con base theta = 160.000 en las capas de atencion global y theta = 10.000 en las locales. Los bloques feed-forward usan GeGLU, la normalizacion es pre-norm y no hay terminos de sesgo. Los embeddings de entrada y salida estan atados (tied embeddings): la capa de salida del MLM reutiliza la matriz de embeddings de entrada.

El entrenamiento se realizo desde cero con inicializacion aleatoria sobre una combinacion de corpus publicos de seguridad, con objetivo de masked language modeling. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO (en un modelo encoder-only de MLM no seria el procedimiento habitual). El tokenizador se entreno igualmente desde cero sobre esos corpus, de modo que terminos de seguridad frecuentes aparecen como tokens unicos dentro de las primeras aproximadamente 1.800 entradas del vocabulario. Para inferencia, la implementacion de Hugging Face elimina los tokens de padding internamente ("unpadding") si FlashAttention 2 esta instalado.

## Capacidades

- Modelado de lenguaje enmascarado (MLM): relleno de tokens `[MASK]` en texto tecnico de seguridad, con cabeza MLM incluida en el checkpoint.
- Produccion de representaciones bidireccionales del texto, adecuadas como base para fine-tuning en tareas de clasificacion, etiquetado de secuencias y extraccion de informacion.
- Procesamiento de vocabulario especifico de ciberseguridad: C2, TTP, IOC, RCE, XSS, CSRF, LOLBins, identificadores CVE, tecnicas ATT&CK, hashes de ficheros, direcciones IP, dominios, claves de registro y rutas de fichero dentro de prosa.
- Contexto de 2.048 tokens, cuatro veces el limite estandar de BERT (512), apto para informes de proveedor y avisos gubernamentales extensos.
- Capacidad multilingue: limitada al ingles segun la model card.
- Tool calling / function calling: no disponible; el modelo no genera texto ni ejecuta acciones.
- Soporte de agentes y razonamiento multi-paso: no disponible; es un encoder, no un modelo generativo.
- Modo de razonamiento (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Extraccion de indicadores de compromiso (IOC): tras fine-tuning como etiquetador de tokens, el modelo puede marcar direcciones IP, dominios, hashes y rutas de fichero dentro de informes CTI en prosa, aprovechando que el tokenizador representa compactamente terminos de seguridad y que la ventana de 2.048 tokens cubre informes completos sin truncar.
- Mapeo a tecnicas MITRE ATT&CK: clasificacion multi-etiqueta de fragmentos de informes contra el catalogo de tecnicas, usando las representaciones del encoder como entrada de una cabeza de clasificacion; los identificadores ATT&CK presentes en el texto se tokenizan de forma mas eficiente que en modelos de proposito general.
- Triaje de vulnerabilidades: clasificacion de descripciones de CVE y avisos de seguridad por severidad, tipo de vulnerabilidad o explotabilidad, como paso previo a la asignacion de prioridades en un equipo de seguridad.
- Clasificacion de informes de seguridad: categorizacion automatica de boletines, avisos y reportes de proveedor por familia de amenaza (ransomware, phishing, vulnerabilidad, etc.), tal como ilustran los ejemplos de `fill-mask` de la model card con clases Vulnerability, Ransomware y Phishing.
- Enriquecimiento de pipelines SIEM/SOAR: integracion del modelo como componente de extraccion de entidades en un flujo que recibe alertas y texto no estructurado y produce campos estructurados para correlacion y respuesta automatizada.
- Analisis de documentacion de amenazas a gran escala: procesamiento por lotes de decenas de paginas de informes de proveedor y avisos gubernamentales gracias al contexto de 2.048 tokens y a la atencion local/global, que reduce el coste frente a un encoder con atencion completamente global.
- Base para investigación en NLP de ciberseguridad: punto de partida para experimentos de representacion de dominio, comparacion de tokenizadores especificos frente a tokenizadores generalistas y evaluacion de transferencia en tareas CTI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el checkpoint como base preentrenado sin fine-tuning para ninguna tarea especifica, por lo que no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de tareas CTI.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 840 MB; en float16 o bfloat16 el requisito ronda los 420 MB, mas el coste de activaciones para secuencias de hasta 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para inferencia en precision reducida; para entrenamiento o fine-tuning conviene una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas consumer de gama media y alta (por ejemplo, RTX 3060 en adelante) para inferencia; el modelo es de 210 M de parametros.
- Opciones de despliegue: Hugging Face Transformers >= 4.48 es la via soportada oficialmente; se recomienda instalar FlashAttention 2 para aprovechar el unpadding interno. No se mencionan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo es encoder-only y no genera texto, por lo que las herramientas orientadas a generacion no aplican directamente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| **MATRIX** | 209,9 M | 2.048 tokens | Apache 2.0 | ModernBERT entrenado desde cero sobre corpus de ciberseguridad, tokenizador propio de 50.496 entradas, solo ingles |
| ModernBERT-base | 149 M | 8.192 tokens | Apache 2.0 | 22 capas, hidden 768, 12 cabezas, vocabulario 50.368; entrenado sobre texto general |
| ModernBERT-large | 395 M | 8.192 tokens | Apache 2.0 | 28 capas, hidden 1.024, 16 cabezas, vocabulario 50.368; entrenado sobre texto general |
| BERT-base | 110 M | 512 tokens | Apache 2.0 | Referencia encoder clasica; sin atencion alternante ni RoPE |

La comparativa de rendimiento frente a estos modelos no esta disponible: la model card no publica resultados de benchmarks. Las diferencias objetivas documentadas son el contexto menor que ModernBERT-base/large (2.048 frente a 8.192 tokens), el tamano intermedio entre ambos y la especializacion en dominio de ciberseguridad con tokenizador propio.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse como chatbot ni para generar texto; solo produce representaciones y predicciones de tokens enmascarados.
- Checkpoint base sin fine-tuning: no esta ajustado para ninguna tarea concreta de CTI; los resultados dependen del fine-tuning posterior.
- Solo ingles: la model card declara exclusivamente el idioma ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Contexto limitado a 2.048 tokens, inferior a los 8.192 de ModernBERT-base y large; documentos mas largos requeriran truncado o segmentacion.
- Riesgo de alucinacion: al ser un modelo MLM, las predicciones de tokens enmascarados pueden ser plausibles pero incorrectas; en tareas de extraccion de indicadores conviene validacion posterior.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre corpus publicos de seguridad, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- Caveat de produccion: el modelo se publico en octubre de 2026 (v1.0) con muy poca traccion en el Hub (90 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados; conviene evaluarlo en el dominio concreto antes de adoptarlo.
- Requiere Transformers >= 4.48; versiones anteriores no cargaran la arquitectura correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/VyruxGroup/MATRIX
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- CSU Sacramento (autor): https://www.csus.edu/faculty/m/bonaventure.molokwu/
- Vyrux Group Inc.: https://www.vyruxcorp.com/
