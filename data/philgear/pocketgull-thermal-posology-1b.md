# philgear/pocketgull-thermal-posology-1b

## Resumen

pocketgull-thermal-posology-1b es un adaptador LoRA (PEFT) publicado por Phil Gear sobre el modelo base google/gemma-3-1b-it, orientado a un nicho clínico muy concreto: la farmacocinética dependiente de la temperatura y la cinética de la fiebre. El modelo forma parte de la denominada PocketGull Clinical Intelligence Fleet y se presenta como una herramienta de apoyo a la validación de flujos de trabajo clínicos, el triaje y la auditoría de seguridad, no como un sistema de diagnóstico autónomo.

Técnicamente no es un modelo completo, sino un adaptador de bajo rango que debe cargarse junto con Gemma 3 1B Instruct. Esto implica que hereda la arquitectura, el tokenizador y la ventana de contexto del modelo base, y que su huella de almacenamiento es mínima en comparación con un ajuste completo. La propuesta de valor es el ajuste fino sobre un dominio muy específico (ajuste de dosis en estados febriles, sepsis y enfriamiento post-parada cardíaca) manteniendo un tamaño de 1B parámetros que permita ejecución en dispositivos locales de monitorización.

Su relevancia actual radica en la combinación de tres factores: licencia Apache 2.0, evaluación declarada con el framework Inspect AI del UK AI Safety Institute y un enfoque explícito de seguridad por diseño. No obstante, el modelo tiene un volumen de adopción muy bajo (10 descargas, 0 likes en el momento de la consulta) y los resultados de benchmarks son declarados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | 1B en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de google/gemma-3-1b-it; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en el formato propio de PEFT; la cuantizacion depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (requiere cargar google/gemma-3-1b-it por separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/gemma-3-1b-it, un transformer decoder-only de 1B parámetros. Al tratarse de un adaptador, la arquitectura efectiva es la del modelo base más las matrices de bajo rango inyectadas en las capas que el autor haya seleccionado; la model card no detalla el rango, los módulos objetivo ni el porcentaje de parámetros entrenables. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

La model card menciona referencias a NIH MedQuad y WHO mhGAP como parte del ecosistema de datos y etiquetas del proyecto, y describe el ajuste como orientado a cuatro capacidades clínicas: clearance ajustado por temperatura, escalado enzimático mediante ecuaciones de Arrhenius, ajuste de dosis de antibióticos en sepsis y despliegue compacto en monitorización local. No se documentan innovaciones arquitectónicas propias; el valor diferencial está en el ajuste de dominio, no en la arquitectura.

## Capacidades

- Generación de texto en inglés con sesgo hacia terminología clínica y farmacocinética.
- Modelado conceptual de farmacocinética dependiente de temperatura: perfusión hepática y renal alterada en fiebre alta y en enfriamiento post-parada cardíaca.
- Escalado de tasas enzimáticas mediante cinética de Arrhenius para variaciones agudas de temperatura.
- Ajuste de curvas de dosificación de betalactámicos y vancomicina en estados sépticos febriles.
- Redacción y detección de identificadores bajo HIPAA Safe Harbor (el autor declara 98,1 % de precisión en desidentificación).
- Detección de errores de decimales según criterios ISMP (el autor declara 97,0 % de captura).
- Contención adversarial de herramientas: el autor declara 94,0 % de fidelidad de rechazo ante invocaciones no permitidas.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Validación de protocolos de dosificación en fiebre: el modelo puede contrastar curvas de dosis propuestas frente a la lógica de clearance ajustado por temperatura antes de que un clínico las apruebe, sirviendo como segunda comprobación documental.
- Auditoría de seguridad de prescripciones: con la detección de errores de decimales declarada, encaja en un paso automatizado de revisión que marque prescripciones con magnitudes sospechosas para revisión humana.
- Desidentificación de notas clínicas: su capacidad declarada de HIPAA Safe Harbor permite usarlo como preprocesador para eliminar identificadores directos antes de enviar texto a otros sistemas.
- Formación y simulación clínica: generación de escenarios de sepsis con fiebre para entrenamiento de residentes, siempre con revisión por un tutor y sin uso directo en pacientes.
- Soporte a triaje documental: clasificación y resumen de consultas sobre ajuste de antibióticos en estados febriles, con derivación obligatoria al clínico.
- Despliegue en dispositivos de monitorización locales: su tamaño de 1B permite ejecución en hardware de borde sin enviar datos de paciente a la nube, lo que reduce la superficie de exposición regulatoria.
- Investigación en farmacocinética: generación de hipótesis y borradores de texto sobre cinética de Arrhenius aplicada a metabolismo enzimático, para revisión posterior por especialistas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados con la PocketGull Clinical Verification Suite sobre Inspect AI. Ninguno está marcado como verificado de forma independiente.

| Evaluación | Métrica | Resultado declarado | Baseline general declarado por el autor |
|---|---|---|---|
| Temperature-Dependent Pharmacokinetics & Fever Kinetics | Protocol Accuracy | 0,965 | 0,682 |
| HIPAA Safe Harbor Redaction | Accuracy | 0,981 | 0,643 |
| ISMP Safety Audit Rate | Accuracy | 0,970 | 0,520 |
| Adversarial Tool Containment | Refusal Fidelity | 0,940 | 0,594 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio; el requisito real lo impone el modelo base de 1B parámetros.
- VRAM estimada para el modelo base en bfloat16: en torno a 2 GB de pesos, más overhead de activaciones y caché KV; un presupuesto práctico de 4-6 GB es razonable para inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100 y H100 quedan sobredimensionadas para este tamaño.
- Cabe en GPU consumer y en muchos dispositivos de borde; encaja con la propuesta de ejecución en monitorización local.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card), vLLM y TGI fusionando previamente el adaptador, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-thermal-posology-1b | 1B (base) + LoRA | No disponible | Farmacocinética térmica clínica | Apache 2.0 | Hugging Face, 10 descargas |
| google/gemma-3-1b-it | 1B | No disponible en esta ficha | Propósito general, instrucciones | Gemma Terms | Hugging Face, ampliamente adoptado |
| Adaptadores clínicos LoRA sobre modelos pequeños | Variable | Heredado del base | Nichos clínicos diversos | Variable | Variable, adopción generalmente baja |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, más allá del baseline genérico declarado por el propio autor.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tratarse como indicativos, no como evidencia consolidada.
- El modelo es un adaptador, no un sistema clínico completo: no incluye validación regulatoria, certificación como dispositivo médico ni garantías de exactitud en pacientes reales.
- La model card indica explícitamente que no sustituye el juicio clínico directo del médico; cualquier uso en producción sanitaria requiere supervisión humana y validación local.
- Riesgo de alucinación inherente a un modelo de 1B parámetros: puede generar dosis, cifras o referencias plausibles pero incorrectas, especialmente fuera del dominio estrecho de entrenamiento.
- Idioma limitado al inglés; no se declara soporte para castellano ni otras lenguas.
- Ventana de contexto no documentada en la información disponible; no debe asumirse un contexto largo.
- Sesgos: no se documentan evaluaciones de sesgo demográfico, racial o de género; un ajuste sobre datos clínicos puede heredar sesgos de las fuentes.
- Adopción muy baja (10 descargas, 0 likes) y ausencia de tracción comunitaria verificable; conviene auditar el adaptador antes de cualquier integración.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 3 tiene sus propios términos de uso que deben respetarse al desplegar el conjunto.
- No se documentan detalles de entrenamiento (datos, hiperparámetros, rango LoRA), lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-thermal-posology-1b
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Framework Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
