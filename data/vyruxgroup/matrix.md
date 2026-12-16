# VyruxGroup/MATRIX

## Resumen

MATRIX (ModernBERT Architecture for Threat Representation and Intelligence eXtraction) es un modelo de lenguaje encoder-only de 210 millones de parámetros desarrollado por Vyrux Group Inc. (autor: Bonaventure Chidube Molokwu) y entrenado desde cero sobre texto de ciberseguridad. Se basa en la arquitectura ModernBERT, con pesos y tokenizador nuevos, y está pensado como modelo base para tareas de Cyber Threat Intelligence (CTI): extracción de entidades e indicadores, mapeo de técnicas MITRE ATT&CK, triaje de vulnerabilidades y clasificación de informes de seguridad.

El modelo resuelve dos problemas concretos del dominio. Por un lado, el tokenizador BPE byte-level de 50.496 tokens se entrenó sobre corpus públicos de seguridad, de modo que términos como `vulnerab`, `exploit`, `attacker`, `malicious`, `privileg`, `XSS` o `CSRF` quedan representados como tokens únicos dentro de las primeras ~1.800 entradas del vocabulario, evitando la fragmentación que sufren los modelos generalistas. Por otro lado, la atención alterna local/global de ModernBERT permite procesar hasta 2.048 tokens de entrada, cuatro veces el límite de 512 de BERT estándar, algo relevante para informes de proveedores y avisos gubernamentales extensos.

Es relevante ahora porque se publica como checkpoint base con cabeza MLM, sin fine-tuning para ninguna tarea específica, bajo licencia Apache 2.0 y con soporte directo en Hugging Face Transformers ≥ 4.48. No es un chatbot ni un generador de texto: produce representaciones y predicciones de tokens enmascarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder-only (ModernBertForMaskedLM), atención alterna local/global, RoPE, GeGLU, pre-normalización sin sesgos |
| Parametros totales | ≈ 210 M (209,9 M con la cabeza MLM; 45,2 M corresponden a embeddings de tokens) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (config: 2.050 posiciones máximas) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (float32, ≈ 840 MB); repositorio de 1,7 GB |

Datos adicionales de configuración: 24 capas, hidden size 896, 14 cabezas de atención (dimensión de cabeza 64), tamaño feed-forward GeGLU 1.344, vocabulario de 50.496 tokens (BPE byte-level, sensible a mayúsculas), dropout 0.0, embeddings atados entre entrada y salida MLM, librería Transformers ≥ 4.48 (exportado con 4.57.3), release v1.0 (octubre de 2026).

## Arquitectura y entrenamiento

MATRIX sigue el diseño de ModernBERT y se sitúa en tamaño entre ModernBERT-base (149 M) y ModernBERT-large (395 M): 24 capas frente a 22 y 28 respectivamente, hidden size 896 frente a 768 y 1.024, 14 cabezas frente a 12 y 16, y feed-forward de 1.344 frente a 1.152 y 2.624. La atención es alterna: 8 de los 24 bloques (uno de cada tres) implementan atención global, donde cada token atiende a todos los demás de la secuencia, y los 16 restantes implementan atención local con ventana deslizante de 128 tokens. Las posiciones se codifican con RoPE, con base θ = 160.000 en las capas de atención global y θ = 10.000 en las locales. Los bloques feed-forward usan GeGLU, la normalización es previa a cada subcapa y no hay términos de sesgo. La capa de salida MLM reutiliza la matriz de embeddings de entrada.

El entrenamiento se realizó desde inicialización aleatoria, sin partir de ningún checkpoint de `answerdotai/ModernBERT-*`. El tokenizador se aprendió desde cero sobre una combinación de corpus públicos de seguridad. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste adicionales. En inferencia, si FlashAttention 2 está instalado, la implementación de Hugging Face elimina internamente los tokens de padding ("unpadding"), lo que acelera lotes de documentos de longitud mixta.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask): predice tokens ocultos en texto de ciberseguridad, útil para completar y desambiguar términos técnicos.
- Representaciones contextuales bidireccionales para clasificación de secuencias, etiquetado de tokens (NER) y extracción de entidades e indicadores (CVE, hashes, IPs, dominios, rutas de registro, claves de registro).
- Mapeo de técnicas MITRE ATT&CK y clasificación de informes de seguridad o avisos de vulnerabilidad tras fine-tuning.
- Procesamiento de documentos largos de hasta 2.048 tokens, adecuado para informes de proveedores y avisos gubernamentales.
- Tokenización eficiente de jerga de seguridad: abreviaturas como C2, TTP, IOC, RCE, XSS, CSRF o LOLBins y términos como `exploit` o `malicious` se codifican como tokens únicos.
- Capacidades multilingües: no disponibles; el modelo está entrenado y documentado solo en inglés.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni modo de pensamiento. No es un modelo de agentes.

## Casos de uso

- Extracción de indicadores de compromiso (IOCs) de informes CTI: tras fine-tuning con etiquetado de tokens, el modelo identifica hashes, direcciones IP, dominios, rutas y claves de registro dentro de prosa técnica, aprovechando que el tokenizador preserva estos identificadores como unidades compactas.
- Mapeo de técnicas MITRE ATT&CK: clasificación multi-etiqueta de fragmentos de informes contra el catálogo de técnicas, usando la representación del token [CLS] o pooling; el contexto de 2.048 tokens permite cubrir secciones completas de un informe sin truncar.
- Triaje de vulnerabilidades: clasificación de descripciones de CVE y avisos por severidad, tipo de debilidad (CWE) o explotabilidad, como paso previo a la priorización en un SOC.
- Clasificación de informes y alertas de seguridad: categorización de documentos en tipos como ransomware, phishing, malware o actividad de actores, entrenando una cabeza de clasificación sobre el encoder congelado o con fine-tuning completo.
- Búsqueda semántica sobre corpus de seguridad: generación de embeddings de documentos y consultas para un sistema de recuperación en una base de conocimiento de threat intelligence, con ventaja en vocabulario especializado frente a encoders generalistas.
- Anonimización y enmascarado de datos sensibles: uso de la cabeza MLM para detectar y sustituir tokens enmascarados en plantillas de informes, o para evaluar la probabilidad contextual de identificadores.
- Preentrenamiento continuado y adaptación de dominio: servir como punto de partida para equipos que quieran construir su propio encoder de ciberseguridad con datos propietarios, al estar liberado bajo Apache 2.0 y con tokenizador específico del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: ≈ 840 MB de pesos más activaciones; en la práctica cabe en cualquier GPU con 2-4 GB de VRAM para secuencias de 2.048 tokens con lotes pequeños.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como para A100, H100 o L4 en despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, con amplio margen, incluso en float32.
- Opciones de despliegue: Hugging Face Transformers ≥ 4.48 (vía `ModernBertForMaskedLM`), con aceleración opcional mediante FlashAttention 2; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no están documentados para este checkpoint en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el "unpadding" interno acelera lotes de documentos de longitud mixta cuando FlashAttention 2 está instalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| **MATRIX** | ≈ 210 M | 2.048 | Apache 2.0 | Hugging Face (VyruxGroup/MATRIX) | Entrenado desde cero en ciberseguridad, tokenizador propio |
| ModernBERT-base | 149 M | 8.192 | Apache 2.0 | Hugging Face (answerdotai) | Generalista, 22 capas, hidden 768 |
| ModernBERT-large | 395 M | 8.192 | Apache 2.0 | Hugging Face (answerdotai) | Generalista, 28 capas, hidden 1.024 |
| BERT-base | 110 M | 512 | Apache 2.0 | Hugging Face (google-bert) | Generalista, contexto muy limitado para informes CTI |

La comparativa de rendimiento frente a estos modelos no está disponible, ya que MATRIX no publica resultados de benchmarks. En términos de arquitectura, MATRIX ocupa una posición intermedia entre ModernBERT-base y ModernBERT-large en parámetros, pero con una ventana de contexto menor (2.048 frente a 8.192 tokens) y un tokenizador especializado en seguridad.

## Limitaciones y advertencias

- No es un generador de texto ni un chatbot: solo produce representaciones y predicciones MLM; no debe usarse para generación libre.
- Checkpoint base sin fine-tuning: los resultados en tareas CTI dependen por completo del ajuste posterior con datos etiquetados.
- Solo inglés: no hay soporte documentado para otros idiomas; el rendimiento en textos en castellano no está evaluado.
- Contexto limitado a 2.048 tokens: informes muy extensos requieren troceado, aunque el modelo está diseñado para fragmentos de ese tamaño.
- Riesgo de alucinación en la cabeza MLM: las predicciones de tokens enmascarados son probabilísticas y pueden producir términos plausibles pero incorrectos; no deben tomarse como extracción fiable sin validación.
- Sesgos: no se documentan análisis de sesgos; al entrenarse sobre corpus públicos de seguridad, puede heredar sesgos de esas fuentes (por ejemplo, sobreactores o sectores sobrerrepresentados).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo se distribuye "tal cual", sin garantías.
- Dropout 0.0 en la configuración liberada: en fine-tuning puede ser necesario ajustar este parámetro para evitar sobreajuste en datasets pequeños.
- Repositorio con pocas descargas (18) y sin likes en el momento de la consulta: ecosistema y validación comunitaria limitados; conviene evaluar el modelo con datos propios antes de adoptarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VyruxGroup/MATRIX
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Vyrux Group Inc.: https://www.vyruxcorp.com/
- ModernBERT-base (referencia de arquitectura): https://huggingface.co/answerdotai/ModernBERT-base
- ModernBERT-large (referencia de arquitectura): https://huggingface.co/answerdotai/ModernBERT-large
