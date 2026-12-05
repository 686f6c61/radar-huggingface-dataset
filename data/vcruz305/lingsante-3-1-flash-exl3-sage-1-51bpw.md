# vcruz305/LingSante-3.1-flash-EXL3-SAGE-1.51bpw

## Resumen

LingSante-3.1-flash-EXL3-SAGE-1.51bpw es una cuantización de precisión mixta del modelo inclusionAI/LingSante-3.1-flash, un Mixture-of-Experts (MoE) orientado a razonamiento médico complejo, comunicación sanitaria profesional e investigación basada en evidencia. El pack lo publica el usuario vcruz305 mediante SAGE, un método de cuantización mixta propio para el formato REXL3 cuyo algoritmo no está publicado. El resultado es un checkpoint de 57.685.896.000 parámetros almacenados a 1,51 bits por peso, pensado para caber en un único dispositivo de memoria unificada de clase 128 GB.

El modelo base, desarrollado por inclusionAI, declara 560.000 millones de parámetros totales con 25.000 millones activos por token y una ventana de contexto de 1 millón de tokens. Se construye sobre Ling-3.1-flash y combina preentrenamiento médico mixto nativo, mid-training, ajuste supervisado, aprendizaje por refuerzo específico de tarea y destilación on-policy multi-profesor. La relevancia de este pack concreto es práctica: permite ejecutar localmente un MoE médico de gran tamaño con una huella GPU de 106,25 GiB, dejando espacio para la caché KV Gated MLA de contexto completo y los estados recurrentes KDA de 63 capas.

La ficha describe tanto el pack cuantizado como el modelo fuente, ya que las capacidades, benchmarks y advertencias proceden del checkpoint original sin cuantizar. Cualquier evaluación de rendimiento debe interpretarse con la pérdida de fidelidad introducida por la cuantización: 88,68 % de acuerdo top-1 y KLD media de 0,1662 frente a la referencia en float64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (attention Gated MLA + KDA recurrente), tag `bailing_hybrid` |
| Parametros totales | 560.000 millones (modelo base); 57.685.896.000 almacenados en el pack cuantizado |
| Parametros activos | 25.000 millones por token |
| Longitud de contexto | 1.000.000 tokens (262K declarados en el pack para caché KV) |
| Tipos de cuantizacion | REXL3, perfil SAGE de 1,51 bpw (precisión mixta) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (REXL3), 24 shards + `model.safetensors.index.json`; librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 560.000 millones de parámetros totales y 25.000 millones activos por token. La arquitectura combina atención Gated MLA (Multi-head Latent Attention) con capas KDA (Kimi Delta Attention) de tipo recurrente, lo que da lugar a una topología híbrida identificada en los tags como `bailing_hybrid`. El pack incluye la capa MTP `NextN` en `model.layers.72`, lo que habilita decodificación especulativa multi-token. El entrenamiento del modelo fuente se organiza en cinco fases: preentrenamiento médico mixto nativo, mid-training, ajuste supervisado, aprendizaje por refuerzo específico de tarea y destilación on-policy multi-profesor, con marcos dedicados de alineación evidencia-razonamiento, tareas médicas de horizonte largo y comportamiento profesional sanitario.

El pack cuantizado aplica SAGE, un método de precisión mixta para REXL3 no publicado, que reduce los pesos a 1,51 bits por peso. La fidelidad se midió con comparación teacher-forced sobre vocabulario completo (157.184 tokens) en float64 contra el checkpoint original, sobre una partición independiente de 15.680 predicciones de turno de asistente: 88,68 % de acuerdo top-1 y KLD media de 0,1662. El repo ocupa 115,37 GB en disco y 106,25 GiB residentes en GPU.

## Capacidades

- Razonamiento médico complejo: identificación de factores clave en decisiones clínicas, validación de evidencia de soporte y resolución de conflictos entre fuentes.
- Tareas médicas de horizonte largo: ejecución de flujos de trabajo multi-etapa con coordinación de herramientas y replanificación ante información nueva.
- Comportamiento profesional sanitario: respuestas contextualizadas, profesionales y accionables ante información incompleta o contexto cambiante.
- Investigación profunda basada en evidencia (deep research) sobre documentación clínica y científica.
- Generación de texto conversacional multi-turno con ventana de 1 millón de tokens.
- Soporte de tool calling y function calling dentro de entornos interactivos de tareas médicas.
- Razonamiento multi-paso y uso de agentes en escenarios clínicos estructurados.
- Decodificación especulativa mediante capa MTP NextN incluida en el pack.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Triaje clínico asistido: el modelo puede procesar historiales completos de pacientes con múltiples episodios dentro de su ventana de 1 millón de tokens y generar una evaluación estructurada de prioridad, apoyándose en su entrenamiento en razonamiento evidencia-razonamiento.
- Revisión de literatura médica: con contexto largo puede ingerir decenas de artículos y guías clínicas en una sola pasada y producir síntesis con trazabilidad de fuentes, adecuado por su especialización en deep research basado en evidencia.
- Soporte a codificación clínica: extracción de diagnósticos, procedimientos y justificaciones a partir de notas médicas, usando tool calling para consultar catálogos CIE y validar la codificación resultante.
- Automatización de flujos administrativos sanitarios: gestión de autorizaciones, derivaciones y verificaciones multi-etapa mediante agentes que coordinan herramientas y actualizan el plan ante nueva información.
- Formación médica y simulación: generación de casos clínicos, preguntas de razonamiento y explicaciones paso a paso, aprovechando la alineación de comportamiento profesional.
- Asistente de investigación clínica: análisis de protocolos, criterios de elegibilidad y datos de seguimiento en contextos extensos, con verificación cruzada de evidencia entre documentos.
- Despliegue local en hardware de memoria unificada: el perfil de 1,51 bpw y 106,25 GiB residentes permite ejecutar el modelo en una única máquina de clase 128 GB sin infraestructura multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del modelo fuente incluye una imagen de resumen de benchmarks sin cifras textuales, y el pack cuantizado solo reporta métricas de fidelidad frente al original:

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 (teacher-forced, vocab completo) | 88,68 % |
| KLD media (float64) | 0,1662 |
| Predicciones evaluadas | 15.680 turnos de asistente |

## Requisitos de hardware

- VRAM estimada: 106,25 GiB residentes en GPU, más caché KV Gated MLA para contexto completo (hasta 262K tokens) y estados recurrentes KDA de 63 capas.
- Dispositivo objetivo: una única máquina de memoria unificada de clase 128 GB; el tamaño en disco es de 115,37 GB repartidos en 24 shards.
- GPU discretas: no cabe en A100 de 80 GB ni en H100 de 80 GB sin offloading; requiere configuraciones de 128 GB o superiores, o reparto entre dispositivos.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en GPUs consumer convencionales.
- Despliegue: exclusivamente mediante exllamav3 (formato REXL3); no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-flash (base) | 560B totales / 25B activos | 1M tokens | MIT | safetensors BF16 | Referencia sin cuantizar; requiere infraestructura multi-GPU |
| LingSante-3.1-flash-EXL3-SAGE-1.51bpw | 560B totales / 25B activos (57,7B almacenados) | 262K en caché KV | MIT | REXL3 safetensors | Ejecutable en un solo dispositivo de 128 GB; 88,68 % acuerdo top-1 |
| Ling-3.1-flash | no disponible | no disponible | no disponible | no disponible | Modelo base generalista sobre el que se construye LingSante |

## Limitaciones y advertencias

- El modelo fuente se declara para investigación y evaluación; no es un dispositivo médico y no debe usarse como base independiente para diagnóstico, prescripción o tratamiento.
- La cuantización a 1,51 bpw introduce degradación medible: 11,32 % de desacuerdo top-1 y KLD media de 0,1662 frente al original, con impacto no caracterizado en tareas clínicas de alta precisión.
- El método SAGE no está publicado, por lo que la reproducibilidad de la cuantización y la evaluación independiente de su calidad no son posibles.
- Riesgo de alucinación inherente a modelos de lenguaje en dominio médico; la verificación de evidencia del modelo no sustituye la validación por profesionales.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT permite uso comercial, pero la advertencia del modelo fuente sobre uso clínico independiente debe respetarse en producción.
- Dependencia exclusiva de exllamav3 limita las opciones de despliegue y el ecosistema de herramientas disponible.
- El contexto declarado en el pack es de 262K tokens para la caché KV, frente al 1M del modelo fuente; conviene validar la ventana efectiva en el runtime.

## Enlaces

- Pack cuantizado: https://huggingface.co/vcruz305/LingSante-3.1-flash-EXL3-SAGE-1.51bpw
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Modelo base en ModelScope: https://www.modelscope.cn/models/inclusionAI/LingSante-3.1-flash
- API en Computrix: https://computrix.ai/sg/models/modelservice-1795159585527001414
- Ling-3.1-flash (modelo antecesor): https://huggingface.co/inclusionAI/Ling-3.1-flash
- Perfil del autor de la cuantización: https://huggingface.co/vcruz305
