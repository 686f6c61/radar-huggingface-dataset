# VyruxGroup/MATRIX

## Resumen

MATRIX (ModernBERT Architecture for Threat Representation and Intelligence eXtraction) es un modelo de lenguaje encoder-only de tipo Transformer, con arquitectura ModernBERT y unos 210 millones de parametros, desarrollado por Bonaventure Chidube Molokwu (CSU Sacramento) y publicado bajo el identificador VyruxGroup/MATRIX en Hugging Face. Se trata de un modelo base preentrenado desde cero (no es un fine-tune de ModernBERT) sobre texto de ciberseguridad, con tokenizador propio y cabecera de masked language modeling (MLM).

El modelo resuelve un problema especifico: los transformadores encoder de proposito general fragmentan el vocabulario de seguridad (CVE, TTP, IOC, RCE, XSS, LOLBins) en subtokens sin significado y estan limitados a 512 tokens de contexto. MATRIX incorpora un tokenizador BPE byte-level de 50.496 tokens entrenado desde cero que asigna un unico ID a terminos frecuentes de seguridad, y una ventana de entrada de 2.048 tokens (4x la de BERT estandar) gracias a la atencion alterna local/global de ModernBERT.

Es relevante ahora como punto de partida para tareas de Cyber Threat Intelligence (CTI): extraccion de entidades e indicadores, mapeo de tecnicas MITRE ATT&CK, triaje de vulnerabilidades y clasificacion de informes de seguridad. No es un chatbot ni un generador de texto: produce representaciones y predicciones MLM, y el checkpoint publicado no ha sido afinado para ninguna tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only Transformer, ModernBERT (`ModernBertForMaskedLM`), atencion alterna local/global, RoPE, GeGLU, pre-normalizacion sin bias |
| Parametros totales | 209.916.992 (~210 M, incluyendo cabecera MLM; 45,2 M son embeddings de tokens) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada (2.050 posiciones maximas) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; el repo ocupa 1,7 GB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32, ~840 MB) |

## Arquitectura y entrenamiento

MATRIX sigue el diseno de ModernBERT con un tamano intermedio entre ModernBERT-base y ModernBERT-large: 24 capas, hidden size de 896, 14 cabezas de atencion (dimension de cabeza 64), feed-forward GeGLU de 1.344 y vocabulario de 50.496 tokens. De las 24 capas, 8 (una de cada tres) usan atencion global y 16 usan atencion local sobre una ventana deslizante de 128 tokens; las capas globales emplean RoPE con theta = 160.000 y las locales con theta = 10.000. El modelo usa pre-normalizacion, ausencia de terminos de bias y embeddings atados entre la entrada y la capa de salida MLM.

El entrenamiento es desde cero con inicializacion aleatoria sobre corpus publicos de ciberseguridad, en ingles, con un tokenizador BPE byte-level sensible a mayusculas entrenado tambien desde cero. Los terminos frecuentes de seguridad aparecen como tokens unicos dentro de las primeras ~1.800 entradas del vocabulario. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO (en un modelo MLM encoder-only no seria esperable). Tampoco consta el uso de decodificacion especulativa. Si esta instalado FlashAttention 2, la implementacion de Hugging Face elimina internamente los tokens de padding ("unpadding"), lo que acelera lotes de documentos de longitud variable.

## Capacidades

- Representacion bidireccional de texto en ingles y prediccion de tokens enmascarados (masked language modeling).
- Extraccion de entidades e indicadores (IOCs, CVEs, tecnicas ATT&CK, hashes, dominios, rutas) tras fine-tuning.
- Mapeo de tecnicas MITRE ATT&CK y triaje de vulnerabilidades como tareas de clasificacion.
- Clasificacion de informes de seguridad y avisos de proveedor.
- Manejo de documentos largos de hasta 2.048 tokens, adecuado para avisos y reportes de varias paginas fragmentados.
- Vocabulario especializado en jerga de seguridad (C2, TTP, IOC, RCE, XSS, CSRF, LOLBins).
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso de forma nativa: es un modelo encoder-only sin cabeza generativa mas alla de MLM.
- Sin capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Extraccion de indicadores de compromiso: tras fine-tuning como etiquetador token-level, convertir informes de amenazas en listas estructuradas de IPs, dominios, hashes y rutas de fichero; la ventana de 2.048 tokens permite procesar secciones completas de reportes sin truncar en exceso.
- Mapeo a MITRE ATT&CK: clasificacion multi-etiqueta de descripciones de incidentes a tecnicas concretas, aprovechando que los identificadores ATT&CK se tokenizan de forma compacta.
- Triaje de vulnerabilidades: clasificador de severidad y tipo de fallo (XSS, CSRF, RCE, SQL injection) a partir de descripciones CVE, util para enrutar tickets de seguridad.
- Clasificacion de correos y avisos de phishing: modelo de deteccion de campanas a partir de texto de correos reportados, con el tokenizador especializado reduciendo la fragmentacion de terminos como "phishing" o "trojan".
- Enriquecimiento de SIEM/SOAR: servicio de inferencia por lotes que etiqueta eventos textuales antes de almacenarlos, usando unpadding con FlashAttention 2 para lotes heterogeneos.
- Construccion de embeddings para busqueda semantica de inteligencia: usar las representaciones de las capas ocultas como base para recuperacion de informes similares y agrupacion de campanas.
- Analisis de avisos gubernamentales y de proveedor: procesar documentos regulatorios de seguridad (CISA, CERTs) para extraer recomendaciones y vectores afectados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: ~840 MB de pesos mas activaciones; en la practica menos de 2 GB para secuencias de 2.048 tokens en batch pequeno.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060/4090, A10, L4, A100 o H100 son suficientes, siendo el modelo muy ligero computacionalmente.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con 4 GB o mas (GTX 1660, RTX 2060 en adelante), y tambien en CPU para inferencia en lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers >= 4.48 (exportado con 4.57.3), con soporte de FlashAttention 2 para unpadding; tambien exportable a ONNX y a llama.cpp/GGUF mediante conversion, aunque no se publican pesos GGUF oficiales. vLLM y TGI soportan modelos ModernBERT encoder-only en versiones recientes, pero no consta configuracion oficial.
- Latencia y throughput estimados: no disponibles; por el tamano (210 M) se espera alta velocidad en GPU, con orden de magnitud de miles de tokens por segundo en A100 en float32, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Dominio |
|---|---|---|---|---|---|
| MATRIX | ~210 M | 2.048 tokens | ModernBERT encoder-only | Apache 2.0 | Ciberseguridad (ingles) |
| ModernBERT-base | 149 M | 8.192 tokens | ModernBERT encoder-only | Apache 2.0 | General web/enciclopedico |
| ModernBERT-large | 395 M | 8.192 tokens | ModernBERT encoder-only | Apache 2.0 | General web/enciclopedico |
| BERT-base-uncased | 110 M | 512 tokens | BERT encoder-only | Apache 2.0 | General |

MATRIX sacrifica contexto frente a ModernBERT-base y large (2.048 frente a 8.192 tokens) y tiene un vocabulario mas pequeno ajustado a seguridad, a cambio de un tokenizador especializado y de un preentrenamiento en dominio. No hay benchmarks comparativos publicados que permitan medir la mejora frente a estos modelos en tareas CTI.

## Limitaciones y advertencias

- Es un modelo base sin fine-tuning: no debe usarse directamente para predicciones de produccion sin ajuste previo.
- Solo ingles; no hay soporte multilingue documentado.
- Contexto maximo de 2.048 tokens: documentos mas largos deben fragmentarse, lo que puede perder dependencias entre secciones.
- No es generativo: no puede responder preguntas ni mantener conversaciones.
- Riesgo de alucinacion en la tarea MLM: las predicciones de tokens enmascarados pueden ser plausibles pero incorrectas, especialmente en entidades poco frecuentes.
- Sesgos: los sesgos derivados de los corpus publicos de seguridad utilizados en el preentrenamiento no estan documentados; el modelo puede sobrerrepresentar terminologia de ciertos proveedores o productos.
- Licencia Apache 2.0: permite uso comercial con atribucion y clausulas estandar; sin restricciones adicionales declaradas.
- El modelo procede de un autor individual/academico con baja traccion en el Hub (146 descargas, 0 likes) en la fecha de la consulta; conviene validar su calidad en las tareas concretas antes de integrarlo.
- No se documentan datos de entrenamiento (tokens, composicion) ni evaluaciones, lo que limita la reproducibilidad y la confianza en el dominio cubierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VyruxGroup/MATRIX
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- ModernBERT en Hugging Face (arquitectura de referencia): https://huggingface.co/answerdotai/ModernBERT-base
- Perfil del autor: https://www.csus.edu/faculty/m/bonaventure.molokwu/
