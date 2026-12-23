# VyruxGroup/MATRIX

## Resumen

MATRIX (ModernBERT Architecture for Threat Representation and Intelligence eXtraction) es un modelo de lenguaje encoder-only de aproximadamente 210 millones de parametros, desarrollado por Bonaventure Chidube Molokwu (CSU Sacramento) y publicado bajo el identificador VyruxGroup/MATRIX en Hugging Face. Se trata de un modelo base preentrenado desde cero con arquitectura ModernBERT y un tokenizador nuevo, entrenado sobre corpus de ciberseguridad, con el objetivo de servir como punto de partida para tareas de Cyber Threat Intelligence (CTI).

El modelo aborda dos problemas concretos de la representacion de texto de seguridad: por un lado, los tokenizadores de proposito general fragmentan terminologia especializada (CVE, IOC, TTP, XSS, CSRF, hashes, rutas de registro); por otro, los BERT clasicos estan limitados a 512 tokens, insuficiente para informes de proveedores y avisos gubernamentales que ocupan decenas de paginas. MATRIX incorpora un vocabulario de 50.496 tokens aprendido sobre corpus de seguridad y una ventana de 2.048 tokens gracias a la atencion alterna local/global de ModernBERT.

Es relevante ahora porque ofrece una alternativa de dominio especifico, con licencia Apache 2.0 y pesos abiertos, para construir pipelines de extraccion de entidades, mapeo a MITRE ATT&CK y triaje de vulnerabilidades sin depender de modelos generalistas. No es un chatbot ni un generador de texto: produce representaciones y predicciones de tokens enmascarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only, ModernBERT (`ModernBertForMaskedLM`) |
| Parametros totales | 209.916.992 (≈ 210 M; 45,2 M corresponden a embeddings del tokenizador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (2.050 posiciones maximas en la tabla comparativa de la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Ingles (segun la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32, ≈ 840 MB; tamano del repo 1,7 GB) |

Datos adicionales de arquitectura: 24 capas, hidden size 896, 14 cabezas de atencion (dimension de cabeza 64), tamano de feed-forward GeGLU 1.344, vocabulario de 50.496 tokens con tokenizador BPE a nivel de byte, sensible a mayusculas/minusculas. Libreria: Hugging Face Transformers >= 4.48 (exportado con 4.57.3). Pipeline: `fill-mask`.

## Arquitectura y entrenamiento

MATRIX sigue el diseno de ModernBERT con un tamano intermedio entre ModernBERT-base y ModernBERT-large: 24 capas frente a 22 y 28 respectivamente, hidden size de 896 frente a 768 y 1.024, y 14 cabezas frente a 12 y 16. La atencion es alterna: 8 de los 24 bloques implementan atencion global (cada token atiende a todos los demas) y los 16 restantes implementan atencion local con ventana deslizante de 128 tokens. Las posiciones se codifican mediante embeddings rotatorios (RoPE) con base theta = 160.000 en capas de atencion global y theta = 10.000 en capas locales. Los bloques feed-forward usan GeGLU, con pre-normalizacion y sin terminos de sesgo. La capa de salida del cabezal MLM reutiliza la matriz de embeddings de entrada (tied embeddings). Si FlashAttention 2 esta instalado, la implementacion de Hugging Face aplica unpadding interno para acelerar lotes de documentos de longitud mixta.

El preentrenamiento se realizo desde cero, con inicializacion aleatoria: MATRIX no es un fine-tune de `answerdotai/ModernBERT-*`. El tokenizador se entreno tambien desde cero sobre una combinacion de corpus publicos de seguridad, de modo que terminos frecuentes como `vulnerab`, `exploit`, `attacker`, `malicious`, `privileg`, `XSS` y `CSRF` reciben un unico ID dentro de las primeras ~1.800 entradas del vocabulario. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. El checkpoint publicado es el modelo base con cabezal MLM, sin fine-tuning para ninguna tarea concreta.

## Capacidades

- Modelado de lenguaje enmascarado (MLM): predice tokens enmascarados en texto de ciberseguridad, lo que permite usarlo como base para clasificacion, extraccion y ranking.
- Representaciones contextuales bidireccionales para documentos de seguridad de hasta 2.048 tokens.
- Tokenizacion eficiente de terminologia de seguridad, identificadores de maquina (CVE, tecnicas ATT&CK, hashes, IPs, dominios, claves de registro, rutas de fichero) y abreviaturas del dominio (C2, TTP, IOC, RCE, XSS, CSRF, LOLBins).
- Base para tareas de extraccion de entidades e indicadores, mapeo a tecnicas MITRE ATT&CK, triaje de vulnerabilidades y clasificacion de informes de seguridad, siempre mediante fine-tuning.
- Capacidad de procesamiento de documentos largos (informes de proveedores, avisos gubernamentales) gracias a la ventana de 2.048 tokens, cuatro veces la de un BERT estandar.
- Soporte de tool calling / function calling: no disponible (modelo encoder-only, no disenado para generacion ni agentes).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Extraccion de indicadores de compromiso (IOC): tras un fine-tuning para etiquetado de tokens, MATRIX puede procesar informes de amenazas de hasta 2.048 tokens y marcar IPs, dominios, hashes y rutas de registro como entidades, aprovechando que el tokenizador conserva estos identificadores en piezas compactas.
- Mapeo a MITRE ATT&CK: el modelo puede clasificar fragmentos de descripciones de ataques en tecnicas y tacticas concretas, sirviendo como clasificador multietiqueta sobre texto de advisories y reportes de proveedores.
- Triaje de vulnerabilidades: clasificacion de descripciones de CVE por severidad, tipo de debilidad (CWE) y vector de explotacion, con la ventaja de un vocabulario que representa `vulnerab` o `exploit` como tokens unicos.
- Clasificacion de informes de seguridad: categorizacion de documentos largos (ransomware, phishing, intrusion, malware) en un unico pase de 2.048 tokens, evitando el troceado agresivo que exige un BERT de 512 tokens.
- Enriquecimiento de alertas SIEM/SOAR: uso del modelo como encoder para generar embeddings de alertas y agrupar incidentes similares o priorizar colas de analisis en un pipeline de deteccion.
- Analisis de correos de phishing: identificacion de adjuntos maliciosos, URLs y tecnicas de ingenieria social mediante un cabezal de clasificacion o extraccion entrenado sobre el checkpoint base.
- Construccion de bases de conocimiento CTI: generacion de representaciones vectoriales de avisos y reportes para busqueda semantica y recuperacion en sistemas de inteligencia de amenazas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de CTI (como F1 en extraccion de entidades o exactitud en mapeo ATT&CK). Tampoco se proporcionan comparaciones cuantitativas frente a ModernBERT-base, ModernBERT-large u otros modelos de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,84 GB solo para pesos, mas activaciones; en la practica, entre 1,5 y 2,5 GB para lotes pequenos con secuencias de 2.048 tokens.
- Si se convierte a float16 o bfloat16 (no publicado oficialmente, pero factible con Transformers), los pesos ocupan ~420 MB y la inferencia cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 permiten lotes grandes y mayor throughput.
- Cabe en GPU consumer: si, incluso en tarjetas de 8 GB en precision reducida.
- Opciones de despliegue: Hugging Face Transformers >= 4.48 (via `AutoModelForMaskedLM`), con soporte opcional de FlashAttention 2 para unpadding y aceleracion; no se documentan pesos GGUF ni integracion con llama.cpp u Ollama, aunque la arquitectura ModernBERT tiene soporte parcial en algunos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo es encoder-only y de ~210 M de parametros, por lo que se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MATRIX (VyruxGroup) | ≈ 210 M | 2.048 tokens | ModernBERT encoder-only | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149 M | 8.192 tokens | ModernBERT encoder-only | Apache 2.0 | Hugging Face (`answerdotai/ModernBERT-base`) |
| ModernBERT-large | 395 M | 8.192 tokens | ModernBERT encoder-only | Apache 2.0 | Hugging Face (`answerdotai/ModernBERT-large`) |
| BERT-base-uncased | 110 M | 512 tokens | BERT encoder-only | Apache 2.0 | Hugging Face |

MATRIX se situa entre ModernBERT-base y ModernBERT-large en numero de parametros, pero con una ventana de contexto menor (2.048 frente a 8.192 tokens) y un tokenizador especializado en ciberseguridad en lugar del tokenizador generalista. Frente a BERT-base, ofrece el doble de parametros, cuatro veces mas contexto y vocabulario de dominio. No hay datos de rendimiento comparativo publicados, por lo que la comparativa se limita a especificaciones estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre corpus publicos de seguridad, puede heredar sesgos de esas fuentes (por ejemplo, sesgo hacia terminologia de proveedores concretos o hacia el ingles tecnico).
- Riesgo de alucinacion: el modelo es encoder-only y no genera texto libre, por lo que el riesgo de alucinacion se limita a predicciones de tokens enmascarados o a errores de clasificacion tras fine-tuning; aun asi, no debe usarse como fuente de verdad sin validacion.
- Limitaciones de contexto o idioma: ventana maxima de 2.048 tokens, insuficiente para documentos muy extensos sin troceado; el modelo solo soporta ingles segun la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- El checkpoint publicado no esta fine-tuneado para ninguna tarea: requiere entrenamiento supervisado antes de usarse en produccion para extraccion, clasificacion o triaje.
- No es un chatbot ni un generador: no debe emplearse en tareas de generacion de texto, razonamiento conversacional ni agentes.
- El tokenizador es sensible a mayusculas/minusculas, lo que puede afectar a la consistencia si el texto de entrada no esta normalizado.
- La model card no documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar cobertura y posibles puntos ciegos.
- El modelo se publico en octubre de 2026 (v1.0) y el repositorio tiene 122 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/VyruxGroup/MATRIX
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Perfil del autor: https://www.csus.edu/faculty/m/bonaventure.molokwu/
- ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
