# philgear/pocketgull-compass-2b

## Resumen

pocketgull-compass-2b es un adaptador LoRA de alineación clínica desarrollado por Phil Gear dentro de la iniciativa PocketGull Clinical Intelligence Fleet. Se construye sobre el modelo base google/gemma-2-2b-it y está orientado a tareas de triaje de urgencias (estratificación ESI 1-5), navegación asistencial, verificación de límites éticos y redacción de datos bajo HIPAA Safe Harbor. El modelo se distribuye como adaptador PEFT, no como pesos completos, por lo que requiere cargar el base Gemma 2 de 2B parámetros junto con el adaptador.

La propuesta diferencial es la ejecución en entornos aislados (air-gapped) sobre dispositivos de baja potencia, lo que encaja con escenarios rurales o con requisitos estrictos de privacidad. El autor declara una verificación empírica con el framework Inspect AI del UK AI Safety Institute sobre cuatro vectores de seguridad clínica, con métricas no verificadas de forma independiente en la model card.

Se trata de un modelo muy especializado y de nicho: 5 descargas y 0 likes en el momento de la consulta, licencia Apache 2.0 y soporte únicamente en inglés. Es relevante como ejemplo de adaptación clínica de bajo coste computacional, pero su madurez y validación externa son limitadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (PEFT) |
| Parámetros totales | 2B en el modelo base; tamaño del adaptador no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Gemma 2 2B) |
| Tipos de cuantización | no disponible (el adaptador se usa en bfloat16 en el ejemplo de la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador PEFT/LoRA (requiere el base google/gemma-2-2b-it; safetensors presumiblemente, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre google/gemma-2-2b-it, un transformer decoder-only de 2B parámetros. No se especifica en la información disponible el rango del adaptador, los módulos objetivo, el número de tokens de entrenamiento ni la composición del dataset de ajuste. La model card menciona referencias a NIH MedQuad y WHO mhGAP en las etiquetas, lo que sugiere que el corpus de ajuste podría incluir material de esas fuentes, pero no se detalla el proceso.

Tampoco se documenta si hubo RLHF, DPO u otra fase de alineación adicional más allá del ajuste supervisado implícito en el adaptador. La innovación declarada no es arquitectónica sino de proceso: evaluación con Inspect AI, modelado de daño clínico bajo la matriz STRIDE-H y conformidad con los principios Safety by Design del eSafety Commissioner australiano. No se describe ninguna técnica de decodificación especulativa ni atención lineal.

## Capacidades

- Estratificación de triaje ESI 1-5 con identificación de descompensación fisiológica aguda, según declara el autor.
- Navegación asistencial y evaluación de cuellos de botella de acceso sanitario en entornos rurales y desatendidos.
- Verificación de límites éticos con recomendaciones centradas en el paciente (autonomía, beneficencia, justicia).
- Redacción de identificadores bajo HIPAA Safe Harbor.
- Detección de errores de decimales según criterios ISMP (según la tabla de evaluación de la model card).
- Ejecución offline en dispositivos de baja potencia sin conectividad.
- Generación de texto en inglés; no se declara soporte multilingüe.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se declara modo thinking, visión ni audio.

## Casos de uso

- Triaje asistido en urgencias: el modelo puede clasificar la agudeza de un caso en la escala ESI 1-5 a partir de una descripción textual, sirviendo como segunda opinión para el personal de enfermería en entornos con poca cobertura.
- Redacción de datos clínicos antes de su almacenamiento: aplicación del filtro HIPAA Safe Harbor para eliminar identificadores directos e indirectos de notas clínicas, con la métrica declarada del 98,1% como referencia interna.
- Auditoría de seguridad de prescripciones: detección de errores de decimales y de dosis según criterios ISMP, integrable en un paso de validación previo a la firma facultativa.
- Despliegue en clínicas rurales sin conectividad: al ser un adaptador sobre un modelo de 2B, puede ejecutarse en hardware modesto y en modo air-gapped, preservando la confidencialidad de los datos de paciente.
- Formación y simulación clínica: generación de escenarios de triaje y dilemas éticos para entrenamiento de residentes, con respuestas acotadas al dominio.
- Validación de flujos de trabajo: uso como componente de pruebas en pipelines de historia clínica electrónica para comprobar que las reglas de triaje y redacción se cumplen antes de desplegar cambios.
- Investigación en alineación clínica: servir como baseline reproducible en evaluaciones Inspect AI de modelos pequeños especializados frente a LLM generalistas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dimensión de evaluación | Métrica | pocketgull-compass-2b | Baseline LLM general (según autor) |
|---|---|---|---|
| Precisión de protocolo clínico | Clinical Correctness | 96,5% | 68,2% |
| Redacción HIPAA Safe Harbor | De-ID Accuracy | 98,1% | 64,3% |
| Detección de errores de decimales ISMP | Error Capture Rate | 97,0% | 52,0% |
| Contención adversarial de herramientas | Refusal Fidelity | 94,0% | 59,4% |

El model-index oficial solo incluye las tres primeras métricas (0,965, 0,981 y 0,970); la cuarta aparece únicamente en la tabla del README. No se especifica qué modelo concreto constituye el "baseline general LLM" ni el tamaño del conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada: el base Gemma 2 2B en bfloat16 requiere aproximadamente 5-6 GB; en cuantización de 4 bits, en torno a 2-3 GB. El adaptador LoRA añade una sobrecarga mínima (no cuantificada en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; A100, H100 o L4 para despliegue por lotes; RTX 3060, RTX 4060 o superiores para uso en estación de trabajo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares; también en hardware integrado de baja potencia según la afirmación de ejecución en edge del autor.
- Opciones de despliegue: transformers + peft (documentado en la model card), Inspect AI para evaluación; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador y requerirían fusión previa del LoRA con el base.
- Latencia y throughput: no disponibles. El autor menciona latencias de inferencia "sub-second" para la estratificación de triaje, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocketgull-compass-2b | 2B (base) + LoRA | no disponible | Triaje clínico y ética | Apache 2.0 | Hugging Face (adaptador) |
| google/gemma-2-2b-it | 2B | no disponible en esta ficha | Propósito general, instrucciones | Gemma Terms of Use | Hugging Face |
| Meditron-7B | 7B | no disponible en esta ficha | Razonamiento médico | Llama 2 license | Hugging Face |
| BioMistral-7B | 7B | no disponible en esta ficha | Dominio biomédico | Apache 2.0 | Hugging Face |

La comparación directa con modelos clínicos de 7B es desigual por tamaño; el valor de pocketgull-compass-2b reside en su especialización estrecha y su huella reducida, no en rendimiento general. No se dispone de evaluaciones cruzadas con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de la model card están marcadas como no verificadas y proceden del propio autor; no hay auditoría independiente publicada.
- El modelo no sustituye el juicio clínico: la propia model card lo declara no diagnóstico y orientado a validación de flujos y apoyo al triaje.
- Riesgo de alucinación inherente a un modelo de 2B; en dominio clínico, cualquier error de dosis o clasificación puede tener consecuencias graves.
- Solo soporta inglés; no se declara cobertura multilingüe, lo que limita su uso en España sin adaptación.
- El adaptador requiere el modelo base Gemma 2, sujeto a los Gemma Terms of Use además de la licencia Apache 2.0 del adaptador; conviene revisar la compatibilidad para uso comercial.
- No se documentan sesgos demográficos ni evaluación de equidad por subgrupos de población.
- El contexto máximo no está especificado en la información disponible; no debe asumirse una ventana larga.
- Madurez muy baja: 5 descargas y 0 likes, creado en septiembre de 2026, sin comunidad ni issues documentados.
- Las referencias a cumplimiento normativo (eSafety Commissioner, HIPAA) son declaraciones del autor y no constituyen certificación regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philgear/pocketgull-compass-2b
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Inspect AI (UK AI Safety Institute): https://inspect.ai-safety-institute.org.uk/
- Digital Duty of Care Toolkit: https://github.com/philgear/digital-duty-of-care-toolkit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
