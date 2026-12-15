# Yektsu/Kutsukey-Bilge-9B-Omni-v3.1-GGUF

## Resumen
Kutsukey-Bilge-9B-Omni-v3.1 (GGUF / IMATRIX) es una cuantización en formato GGUF de un ajuste fino comunitario del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM y afinado de forma independiente por el usuario Yektsu. El modelo deriva de la familia Qwen3 (según las etiquetas de la model card) y está orientado a generación de texto en turco e inglés, con soporte explícito de razonamiento paso a paso y de llamadas a herramientas (tool calling) mediante etiquetas XML personalizadas.

El repositorio distribuye únicamente pesos cuantizados en GGUF para motores de inferencia locales como llama.cpp u Ollama, con tres variantes (Q4_K_M, Q5_K_M y Q8_0) y calibración IMATRIX en dos de ellas. El modelo tiene 9.031.693.312 parámetros (aproximadamente 9B) y un tamaño de repositorio de 21,6 GB, lo que lo hace desplegable en hardware de consumo con cuantizaciones de 4 y 5 bits.

Es relevante ahora porque representa un caso de ajuste fino comunitario sobre un modelo soberano turco, con un pipeline de entrenamiento en dos fases (LoRA principal y parche de limpieza) documentado de forma inusualmente detallada para un modelo de este tamaño, y con una licencia comunitaria específica (bilge-community-license-1.0) que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según etiquetas; detalles de capas y atención no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (5,2 GB, IMATRIX), Q5_K_M (6,1 GB, IMATRIX), Q8_0 (9,0 GB, estándar) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-license-1.0 (TÜBİTAK Bilge Community License Agreement 1.0) |
| Formato de pesos | GGUF (con archivo imatrix.dat para calibración) |

## Arquitectura y entrenamiento
El modelo parte de BILGEM-AI/Bilge-9B-base, un modelo base de aproximadamente 9B parámetros entrenado por TÜBİTAK BİLGEM con un presupuesto de preentrenamiento de 250.000 millones de tokens, según la propia model card. Sobre esa base, el autor aplicó un ajuste fino en dos fases documentado en el README:

1. Fase 1 (v3): ajuste fino LoRA en BF16 con r=32 y alpha=32 sobre un conjunto de datos de 20.500 ejemplos. Durante esta fase se enseñaron de forma quirúrgica las etiquetas de llamada a herramientas (tool call) en ranuras de tokens especiales no utilizadas del tokenizador (id=6 e id=7).
2. Fase 2 (patch_v3_1): un segundo LoRA (r=16, alpha=32, lr=1,5e-5) sobre 1.900 ejemplos sin truncar (hasta 896 tokens) destinado a eliminar fugas de HTML y emojis y a reducir bucles de razonamiento excesivamente largos.

El repositorio GGUF incluye un archivo imatrix.dat con calibración PPL de 3,9397 sobre 60 chunks, empleado para las cuantizaciones Q4_K_M y Q5_K_M. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación de texto en turco e inglés, con modo directo (respuesta concisa) y modo de razonamiento paso a paso mediante etiquetas think.
- Soporte de tool calling / function calling: el modelo emite llamadas a herramientas en bloques XML con carga JSON (nombre y argumentos).
- Razonamiento multi-paso configurable mediante prompt de sistema.
- Conversación multi-turno (pipeline conversational).
- Compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Capacidades de código y matemáticas limitadas por el techo de preentrenamiento del modelo base (250B tokens), según advierte el propio autor.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con modo directo para respuestas concisas y modo de razonamiento cuando la consulta requiere pasos intermedios. Su tamaño de 9B permite desplegarlo en una sola GPU de consumo.
- Asistentes con acceso a herramientas en entornos locales: gracias al soporte nativo de bloques de llamada a herramientas en JSON, puede integrarse en agentes que consulten APIs, bases de datos o servicios internos sin depender de la nube.
- Despliegue en infraestructura soberana o aislada: al ser un ajuste sobre un modelo base turco y distribuirse en GGUF, encaja en entornos con requisitos de residencia de datos o sin conectividad externa, ejecutándose con llama.cpp u Ollama.
- Prototipado de agentes multi-paso: el modo de razonamiento con etiquetas think permite construir pipelines de razonamiento explícito para tareas de planificación sencilla, con la advertencia de que el autor ha limitado los bucles largos en la fase 2.
- Generación de texto y resúmenes bilingües turco-inglés: adecuado para tareas de redacción, traducción asistida y resumen en ambos idiomas, con temperatura recomendada de 0,6 y top_p de 0,95.
- Evaluación comparativa de ajustes finos comunitarios: el repositorio documenta de forma detallada el pipeline de entrenamiento (LoRA, datasets, calibración PPL), lo que lo convierte en un caso de estudio útil para investigadores que analizan técnicas de ajuste fino de bajo coste sobre modelos de 9B.
- Integración en herramientas de escritorio con Ollama: el repositorio incluye un Modelfile listo para crear el modelo con `ollama create`, lo que facilita su uso en aplicaciones locales de escritorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento numérico proporcionado es la perplejidad de calibración IMATRIX: PPL = 3,9397 sobre 60 chunks. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M (5,2 GB de pesos), 6,5-7 GB para Q5_K_M (6,1 GB) y 9,5-10 GB para Q8_0 (9,0 GB), sumando overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o más para Q4_K_M y Q5_K_M (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); 12 GB o más para Q8_0 (RTX 3060 12GB, RTX 4070 Ti, RTX 4080); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en cualquiera con 8 GB o más usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (el repositorio incluye Modelfile), y cualquier motor compatible con GGUF. El autor menciona llama.cpp y Ollama como objetivos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota crítica de configuración: el modelo requiere add_bos_token=True (bos_token_id=0, eos_token_id=1); el aviso de "double BOS" en llama.cpp es comportamiento esperado y no debe desactivarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kutsukey-Bilge-9B-Omni-v3.1 (GGUF) | ~9B | No disponible | tr, en | bilge-community-license-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | tr, en (base) | Bilge (modelo base) | No disponible en esta ficha |
| Qwen3 8B (referencia de familia) | ~8B | No disponible en esta ficha | Multilingüe | Apache 2.0 (según familia Qwen3) | safetensors, GGUF |
| Llama 3.1 8B (referencia de tamaño) | ~8B | 128K (referencia conocida) | Multilingüe | Llama Community License | safetensors, GGUF |

Nota: los datos de Qwen3 8B y Llama 3.1 8B se incluyen como referencia de categoría; no provienen de la información proporcionada en esta búsqueda y deben verificarse en sus respectivas model cards. No hay benchmarks comparativos publicados para Kutsukey-Bilge-9B-Omni-v3.1.

## Limitaciones y advertencias
- Techo de preentrenamiento: el modelo base solo vio 250.000 millones de tokens, por lo que el autor advierte explícitamente que no compite en ingeniería de software compleja, programación avanzada ni matemáticas de alto nivel frente a modelos más grandes o entrenados con billones de tokens.
- Riesgo de alucinación: la model card reconoce que las salidas pueden contener información errónea o incompleta y requieren verificación en dominios críticos.
- Sin alineación de seguridad adicional: este ajuste comunitario no aplica alineación de rechazo (refusal); la integración de filtros y controles de seguridad recae en quien despliega el modelo.
- Idiomas limitados: solo turco e inglés; no se documenta soporte para castellano ni otros idiomas.
- Licencia restrictiva: bilge-community-license-1.0 impone condiciones de uso aceptable (prohíbe usos ilegales, dañinos, malware, violación de propiedad intelectual o datos personales) y exige supervisión humana en flujos legales, sanitarios, financieros y de seguridad. Debe revisarse LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- Sin vínculo oficial: el autor declara que es un trabajo comunitario independiente sin afiliación, aprobación, certificación ni respaldo de TÜBİTAK o TÜBİTAK BİLGEM.
- Configuración delicada de BOS: usar add_bos_token=False o silenciar el aviso de double BOS en llama.cpp puede degradar la calidad de las salidas.
- Longitud de contexto no documentada: no se especifica en la información disponible, lo que impide planificar cargas de contexto largo con seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado; conviene evaluar el modelo en tareas propias antes de producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1-GGUF
- Repositorio BF16 principal: https://huggingface.co/Yektsu/Kutsukey-Bilge-9B-Omni-v3.1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Archivos de licencia en el repositorio: LICENSE, NOTICE y TRADEMARK.md (referenciados en la model card)
