# Tamarillo/pii-secrets-guard-tiny-en

## Resumen

Tamarillo/pii-secrets-guard-tiny-en es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII), datos de salud protegidos (PHI) y secretos de desarrollador en trazas de agentes de IA. Lo desarrolla Tamarillo y se publica bajo licencia Apache-2.0. Su función es actuar como capa de guardrail o DLP (data loss prevention) en tiempo de ejecución: inspecciona prompts, logs y salidas de agentes para localizar y etiquetar 21 clases canónicas de datos sensibles antes de que se persistan o se envíen a terceros.

El modelo se construye sobre jhu-clsp/ettin-encoder-32m, un encoder de arquitectura ModernBERT de 32 millones de parámetros, y se ajusta mediante token classification con etiquetado tipado de spans. La versión 2.1 introduce destilación de conocimiento entre tokenizadores distintos (CrossTokSpanKD) y destilación de características desde un ensemble mayor congelado, lo que permite mantener un tamaño muy reducido con una calidad notable en dominios fuera de distribución.

Su relevancia actual radica en el despliegue en el borde: con 32 millones de parámetros, un contexto de 7.999 tokens y exportaciones ONNX de 122,5 MB en FP32 (61,3 MB en FP16), puede ejecutarse en CPU en torno a 9,1 ms por pasada o en el navegador vía WebAssembly con Transformers.js. Está orientado exclusivamente al inglés y a texto con carga de código y logs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.047.531 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; safetensors en precisión nativa |
| Idiomas soportados | en (ingles); nombres en escritura latina |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_fp32.onnx, model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parámetros con tokenizador BPE de 50.000 entradas, ajustado para token classification con etiquetas tipadas de span. La versión 2.1 incorpora dos técnicas de destilación: CrossTokSpanKD, que alinea spans entre tokenizadores distintos mediante puntos medios de caracteres (necesario porque el tokenizador de ettin no es compatible con el SentencePiece de 256.000 entradas del profesor mmBERT), y una destilación dual de características sobre la penúltima capa desde un ensemble congelado en bf16 compuesto por un modelo base de 768 dimensiones (peso 0,55) y uno small de 384 dimensiones (peso 0,45). Los proyectores se descartan en inferencia, por lo que no añaden coste.

El entrenamiento combina varios conjuntos de datos: Tamarillo/agent-pii-secrets-2026 (trazas de agentes con secretos), nvidia/Nemotron-PII, gretelai/gretel-pii-masking-en-v1, gretelai/synthetic_pii_finance_multilingual y Wismut/nym-pii-multilingual-data. Se añade una porción de diversidad global de nombres en escritura latina y una calibración de negativos duros. El modelo cubre 21 clases canónicas de PII, PHI y secretos de desarrollador, y no requiere trust_remote_code.

## Capacidades

- Detección tipada de 21 clases de PII, PHI y secretos de desarrollador y de agente en una sola pasada.
- Reconocimiento de secretos técnicos: claves de API (por ejemplo, OPENAI_API_KEY), URIs de base de datos con credenciales, direcciones IP y hashes de commit.
- Distinción de negativos duros: placeholders como "your-api-key-here" y hashes SHA de Git se clasifican como no sensibles.
- Clasificación de tokens con etiquetas tipadas de span, apta para pipelines de token-classification estándar de transformers.
- Capacidad de recuperación en contexto largo: 98,8 % de recall tipo needle a 5.000 tokens.
- Salida compatible con Microsoft Presidio como reemplazo directo.
- Ejecución en navegador vía ONNX WebAssembly y Transformers.js.
- Sin soporte de generación de texto, razonamiento, tool calling ni agentes: es exclusivamente un clasificador.

## Casos de uso

- Guardrail de entrada en agentes de IA: se ejecuta sobre cada prompt y cada respuesta del agente para etiquetar y bloquear o redactar PII y secretos antes de que lleguen al modelo de lenguaje o a un sistema externo; su latencia de 9,1 ms en CPU permite hacerlo en línea sin degradar la experiencia.
- DLP en logs y trazas de agentes: procesa trazas de ejecución (incluidas las de modelos como Phi-4-mini) para localizar credenciales filtradas en mensajes de error, URIs de conexión y cabeceras; el F1 de 0,8955 en el conjunto OOD de trazas de agente lo hace adecuado para este escenario.
- Redacción previa al almacenamiento: se integra en pipelines de ingestión para enmascarar correos, nombres, números de historia clínica (MRN) y claves antes de persistir en almacenes de logs o bases de datos analíticas.
- Sustitución directa en Microsoft Presidio: al ser compatible como reconocedor, permite añadir detección de secretos de desarrollador a despliegues existentes de Presidio sin cambiar la arquitectura.
- Protección en el navegador: mediante ONNX WebAssembly y Transformers.js, se ejecuta en el cliente para detectar y ocultar datos sensibles en formularios o asistentes web antes de enviar el texto al servidor.
- Filtrado en pipelines de CI/CD: inspecciona artefactos, mensajes de commit y salidas de build para detectar claves de API y URIs con credenciales embebidas antes de publicar.
- Auditoría de sesgos en detección de PII: el modelo permite medir el rendimiento sobre conjuntos de auditoría de sesgo narrativo (F1 de 0,6036 en YalenLabs) y usarse como referencia en evaluaciones de equidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), métrica Typed Span F1 en conjuntos estrictamente fuera de distribución (OOD):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Strictly OOD 2026 Agent-Trace PII & Secrets (Phi-4-mini), Tamarillo/agent-pii-secrets-2026 | Typed Span F1 | 0,8955 |
| Strictly OOD Narrative Bias PII (YalenLabs), YalenLabs/yalen-pii-ner-bias-audit | Typed Span F1 | 0,6036 |
| Strictly OOD Turkish Privacy PII (BTX24), BTX24/turkish-privacy-pii-ner | Typed Span F1 | 0,5314 |

Datos adicionales aportados en la model card: media de las tres suites OOD de 0,677 en v2.1 frente a 0,527 en v2; media de las dos suites de terceros (YalenLabs y BTX24) de 0,568 frente a 0,409; F1 de la clase agent_secrets de 0,989; recall needle del 98,8 % a 5.000 tokens; tasa de falsos positivos en negativos duros OOD de Phi-4-mini del 0,7 %; FPR de plantillas de negativos duros del 6,4 % (frente a 2,0 % en v2 y 0,2 % en base v2). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el modelo pesa 32 millones de parámetros y la exportación ONNX FP32 ocupa 122,5 MB y la FP16 61,3 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en A100, H100, RTX 4090 y GPUs de gama de entrada. En GPU puede usarse SDPA o FlashAttention para mayor throughput, aunque la paridad numérica exacta con ONNX se obtiene con attn_implementation="eager".
- Cabe en cualquier GPU de consumo e incluso en CPU y en el navegador.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), ONNX Runtime (CPU/edge), Transformers.js (WebAssembly en navegador), Microsoft Presidio como reconocedor, y el pipeline estándar de token-classification.
- Latencia y throughput: 9,1 ms por pasada en CPU con ONNX FP32 y 11,0 ms en navegador con ONNX FP16 WebAssembly, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 OOD (3 suites) | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/pii-secrets-guard-tiny-en | 32,0 M | 7.999 | 0,677 (declarado) | Apache-2.0 | Edge y navegador; 21 clases |
| Tamarillo/pii-secrets-guard-base | 308 M | no disponible | no disponible | no disponible | Referencia del autor; FPR de plantillas del 0,2 % |
| Tamarillo/pii-secrets-guard-small | no disponible | no disponible | no disponible | no disponible | Referencia del autor; FPR de plantillas del 2,0 % |
| piiranha-v1 | no disponible | no disponible | 0,555 (media 2 OOD, según el autor) | no disponible | Comparativa citada en la model card |
| isotonic-deberta-v3 | no disponible | no disponible | 0,457 (media 2 OOD, según el autor) | no disponible | Comparativa citada en la model card |

Los datos de comparación de piiranha-v1 e isotonic-deberta-v3 proceden de la model card del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: el rendimiento cae en otros idiomas (F1 de 0,5314 en turco OOD) y no está pensado para texto multilingüe.
- FPR de plantillas de negativos duros del 6,4 %, superior al 2,0 % de v2 y al 0,2 % de base v2; se dispara cuando un UUID aleatorio sigue inmediatamente a un mensaje del tipo "X-API-Key header is missing. Trace <UUID>". Para producción con requisito de FPR casi nulo se recomienda la variante base o small.
- Riesgo de alucinación de spans: como clasificador puede etiquetar como sensibles fragmentos que no lo son (falsos positivos) o pasar por alto entidades poco representadas.
- Sesgo potencial en la detección de nombres según origen cultural; el autor añade una porción de diversidad de nombres en escritura latina, pero persisten riesgos de cobertura desigual.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los conjuntos de datos de entrenamiento de terceros para usos regulados.
- No es un modelo generativo: no razona, no hace tool calling ni mantiene conversaciones; su función es exclusivamente de clasificación.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/pii-secrets-guard-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/pii-secrets-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de trazas de agentes: https://huggingface.co/datasets/Tamarillo/agent-pii-secrets-2026
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset Gretel PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset NYM PII multilingual: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
