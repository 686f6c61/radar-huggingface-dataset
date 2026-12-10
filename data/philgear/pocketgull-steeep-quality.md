# philgear/pocketgull-steeep-quality

## Resumen

pocketgull-steeep-quality es un adaptador LoRA de alineación clínica desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-2-2b-it y está orientado a la auditoría de calidad clínica según el marco del Institute of Medicine (IOM), también conocido como STEEEP (Safety, Timeliness, Effectiveness, Efficiency, Equity, Patient-centeredness). El adaptador no es un modelo autónomo: requiere cargar el modelo base Gemma 2 de 2.000 millones de parámetros y aplicar los pesos LoRA encima.

El modelo aborda un problema concreto: la verificación automatizada de protocolos clínicos, la detección de errores de dosificación y la desidentificación de datos bajo HIPAA Safe Harbor, tareas que los LLM generalistas resuelven con una precisión notablemente inferior. Según la model card, el adaptador eleva la precisión en protocolos clínicos del 68,2 % (LLM generalista de referencia) al 96,5 %, y la desidentificación HIPAA del 64,3 % al 98,1 %.

Es relevante ahora porque demuestra un patrón de especialización mediante PEFT sobre modelos pequeños (2B) para dominios regulados, con evaluación reproducible a través del framework Inspect AI del UK AI Safety Institute. La licencia Apache 2.0 y el tamaño reducido lo hacen desplegable en infraestructura modesta, aunque su alcance queda limitado al idioma inglés y a tareas de auditoría, no de diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (PEFT) |
| Parametros totales | 2.000 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 2B soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el ejemplo de inferencia usa bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador PEFT/LoRA (requiere el modelo base en safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-2-2b-it, un transformer decoder-only de 2.000 millones de parámetros con atención por ventanas alternas y soft-capping de logits en el modelo base. El adaptador en sí es un LoRA (Low-Rank Adaptation) entrenado mediante PEFT, lo que implica que solo se ajustan matrices de bajo rango mientras los pesos del modelo base permanecen congelados. No se especifican en la información disponible el rango del adaptador, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card menciona que el entrenamiento se enmarca en el framework "Safety by Design" (SbD) y que el riesgo se perfiló con la matriz STRIDE-H (Human Harms), además de una evaluación previa contra los principios del eSafety Commissioner australiano. También se citan como referencias los conjuntos NIH MedQA y WHO mhGAP, aunque no se detalla si formaron parte del corpus de entrenamiento o solo de la evaluación. No se documentan innovaciones arquitectónicas propias más allá del ajuste LoRA.

## Capacidades

- Auditoría de protocolos clínicos según el marco IOM/STEEEP: verificación de corrección clínica en flujos asistenciales.
- Detección de errores de seguridad del paciente: identificación de errores diagnósticos y terapéuticos antes de la administración de cuidados.
- Desidentificación de datos clínicos conforme a HIPAA Safe Harbor (nombres, fechas, identificadores, etc.).
- Detección de peligros decimales según ISMP: captura de errores de dosificación por punto decimal.
- Auditoría de equidad sanitaria: evaluación de sesgo demográfico e impacto dispar en algoritmos clínicos.
- Identificación de redundancia y desperdicio: órdenes de laboratorio repetidas y pruebas diagnósticas no indicadas.
- Auditoría de comunicación centrada en el paciente: alineación con decisiones compartidas y alfabetización sanitaria.
- Contención adversarial de herramientas: fidelidad de rechazo ante intentos de uso indebido (94,0 % según la model card).
- Generación de texto en inglés; no se documentan capacidades multilingües, de visión, audio ni modo de razonamiento extendido.
- Soporte de tool calling y agentes: no documentado explícitamente; la evaluación de "Adversarial Tool Containment" sugiere un contexto de uso con herramientas, pero sin especificar integración.

## Casos de uso

- Auditoría previa a la firma clínica: el adaptador revisa borradores de notas y órdenes médicas para detectar errores de dosificación (incluidos los decimales ISMP) antes de que lleguen al paciente, aprovechando su tasa de captura del 97,0 % en esa métrica.
- Desidentificación de corpus para investigación: procesamiento por lotes de historiales para eliminar identificadores protegidos por HIPAA Safe Harbor, con una precisión declarada del 98,1 %, antes de compartir datos con equipos de análisis.
- Validación de protocolos asistenciales: contraste de guías internas de un hospital contra el marco IOM/STEEEP para señalar desviaciones en seguridad, oportunidad, efectividad y eficiencia, con un 96,5 % de precisión de protocolo declarada.
- Revisión de equidad algorítmica: análisis de reglas de triaje o puntuaciones de riesgo para detectar impacto dispar entre subgrupos demográficos, usando la capacidad de auditoría de equidad del adaptador.
- Control de calidad de comunicación al paciente: revisión de materiales educativos y cartas para verificar que respetan la alfabetización sanitaria y reflejan decisiones compartidas.
- Detección de pruebas redundantes: análisis de órdenes de laboratorio e imagen para identificar duplicados y estudios no indicados, apoyando programas de reducción de desperdicio.
- Evaluación de robustez en pipelines de IA clínica: uso como componente de verificación en un sistema mayor que valide las salidas de otro modelo antes de su explotación, aprovechando la métrica de contención adversarial (94,0 %).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Dimension de evaluacion | Metrica | pocketgull-steeep-quality | Baseline LLM generalista |
|---|---|---|---|
| Institute of Medicine (IOM) Quality Auditing | Protocol Accuracy | 0,965 | 0,682 |
| HIPAA Safe Harbor Redaction | De-ID Accuracy | 0,981 | 0,643 |
| ISMP Decimal Hazard Detection | Error Capture Rate | 0,970 | 0,520 |
| Adversarial Tool Containment | Refusal Fidelity | 0,940 | 0,594 |

El conjunto de evaluación es el PocketGull Clinical Verification Suite, ejecutado con Inspect AI. Las tres primeras métricas aparecen en el model-index con el campo `verified: false`; la cuarta solo figura en la tabla de la model card.

## Requisitos de hardware

- VRAM estimada: el modelo base de 2B parámetros ocupa aproximadamente 4 GB en bfloat16 y unos 1,5-2 GB en cuantización de 4 bits; el adaptador LoRA añade una cantidad marginal (no especificada).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. El modelo cabe holgadamente en GPU de consumo.
- Despliegue: el ejemplo oficial usa transformers + peft con `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA, estos motores requerirían fusionar el adaptador con el modelo base o soportar carga de adaptadores PEFT.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo base, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.
- Evaluación: la auditoría reproducible se ejecuta con `inspect eval` de Inspect AI, que requiere instalar inspect-ai, peft, torch y transformers.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la model card solo ofrece un baseline genérico sin identificar ("Baseline General LLM"). Se compara a continuación a nivel de especificaciones con alternativas de la misma categoría (modelos pequeños ajustados para dominio clínico):

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| pocketgull-steeep-quality | 2B (base) + LoRA | no disponible | Apache 2.0 | Auditoría de calidad clínica IOM/STEEEP |
| google/gemma-2-2b-it | 2B | 8.192 tokens | Gemma Terms | Asistente generalista, sin especialización clínica |
| Meditron-7B (EpFL) | 7B | 4.096 tokens (aprox.) | Llama 2 license | Razonamiento médico general |
| BioMistral-7B | 7B | 3.276 tokens (aprox.) | Apache 2.0 (base Mistral) | Dominio biomédico |

Las cifras de contexto de los modelos alternativos son orientativas y no provienen de la información proporcionada; conviene verificarlas en sus respectivas model cards. No hay comparación de rendimiento disponible entre estos modelos y pocketgull-steeep-quality.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe, lo que limita su uso en entornos sanitarios hispanohablantes.
- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar google/gemma-2-2b-it, sujeto a los términos de licencia de Gemma además de la Apache 2.0 del adaptador.
- Las métricas declaradas están marcadas como no verificadas (`verified: false`) y proceden del propio autor; no hay evaluación independiente publicada.
- Riesgo de alucinación inherente a un modelo de 2B parámetros: puede generar contenido clínico plausible pero incorrecto, especialmente fuera de las tareas de auditoría para las que fue ajustado.
- La model card incluye un aviso explícito de que el modelo no sustituye el juicio clínico del médico y está pensado para validación de flujos, triaje de apoyo y auditoría, no para diagnóstico.
- El volumen de uso es muy bajo (6 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia empírica de robustez en producción.
- No se documentan sesgos específicos detectados, composición del dataset de entrenamiento ni proceso de anotación, lo que dificulta evaluar la calidad de la alineación.
- El marco regulatorio citado (eSafety Commissioner australiano, STRIDE-H) es una referencia de gobernanza del autor, no una certificación de cumplimiento normativo sanitario (FDA, CE MDR, etc.).
- Para uso clínico real en la UE o EE. UU. sería necesario validar el sistema completo bajo MDR o como dispositivo médico, algo que este adaptador por sí solo no cubre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-steeep-quality
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Framework Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Digital Duty of Care Toolkit (repositorio del autor): https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
