# qalduaij/lolo_Q8y_Dialect_v4_26B_A4B

## Resumen

lolo_Q8y_Dialect_v4_26B_A4B, también conocido como Q8y Dialect, es un ajuste fino (fine-tuning) de tipo LoRA sobre el modelo base unsloth/gemma-4-26B-A4B-it, una arquitectura de mezcla de expertos (MoE) de 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token. Lo desarrolla Qusai Al-duaij (قصي الدعيج) dentro de la familia lolo AI, un proyecto individual centrado en la preservación y producción de texto en dialecto kuwaití.

El modelo aborda un nicho muy concreto: la generación de prosa en dialecto kuwaití auténtico, con las transformaciones fonológicas propias (ق a گ, ك a چ, ج a ي) y un léxico específico, además de la redacción de guiones radiofónicos y televisivos con flujo narrativo continuo y sin instrucciones de dirección incrustadas. Está pensado para alimentar pipelines de lectura en estudio y síntesis de voz (TTS) de emisoras.

Es relevante ahora por su especialización extrema en un registro lingüístico poco cubierto por los modelos generalistas, y porque se distribuye en formato GGUF y safetensors con licencia Apache 2.0, lo que facilita su despliegue local con Ollama o LM Studio. El repositorio ocupa 103,2 GB y acumula 851 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base Gemma 4 26B-A4B |
| Parámetros totales | 25.805.936.206 (≈25,8B) |
| Parámetros activos | ≈4B (según model card: "26B capacity with 4B inference speed") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (Q8_0 indicado en el nombre del modelo); safetensors en el repo |
| Idiomas soportados | Árabe (ar) e inglés (en); foco en dialecto kuwaití |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |
| Configuración LoRA | r=32, alpha=64 |
| Modelo base | unsloth/gemma-4-26B-A4B-it |
| Datos de entrenamiento | 2.570 pares de entrenamiento y 135 de validación en formato ChatML; 2.368 entradas léxicas verificadas |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B, un transformer de mezcla de expertos con 25,8B parámetros totales y unos 4B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. Sobre esa base se aplicó un ajuste LoRA con r=32 y alpha=64, es decir, una adaptación de bajo rango que preserva los pesos originales y añade un adaptador especializado en el dialecto kuwaití.

El conjunto de entrenamiento se compone de 2.570 pares en formato ChatML más 135 de validación, construidos a partir de 2.368 entradas léxicas verificadas, estudios fonológicos del dialecto y fuentes audiotextuales (entrevistas, series y obras de teatro kuwaitíes). No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La innovación principal no es arquitectónica sino lingüística: la imposición explícita de las reglas de sustitución fonológica kuwaití y la supresión de acotaciones escénicas o de dirección en la salida narrativa.

## Capacidades

- Generación de texto conversacional en dialecto kuwaití con transformaciones fonológicas auténticas (ق a گ, ك a چ, ج a ي).
- Redacción de guiones radiofónicos y televisivos con flujo narrativo continuo en voz de presentador o narrador, sin instrucciones de dirección entre corchetes.
- Uso de léxico kuwaití específico (قاعد, صج, شنو, شحقه, وايد, ألحين, عيل, أكو, ماكو, خوش, أثاري, توهق, ابتلش, يتراوالي) sin contaminación de otros dialectos.
- Comprensión y generación en árabe estándar e inglés, heredadas del modelo base.
- Conversación multiturno en formato ChatML.
- Capacidad de razonamiento y conocimiento general heredada de Gemma 4 (no evaluada de forma específica en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Guiones para emisoras de radio kuwaitíes: el modelo genera monólogos continuos en voz de locutor sin acotaciones, listos para lectura en estudio o para alimentar un pipeline de TTS, gracias a su entrenamiento específico en narrativa broadcast.
- Doblaje y localización de series: permite adaptar diálogos al dialecto kuwaití conservando las sustituciones fonológicas correctas, útil para productoras que necesitan versiones localizadas de contenido dramático.
- Preservación del patrimonio lingüístico: con 2.368 entradas léxicas verificadas en su entrenamiento, sirve para documentar vocabulario marinero, urbano y social kuwaití en proyectos de archivo o diccionarios digitales.
- Atención al cliente en dialecto local: puede gestionar conversaciones multiturno con clientes kuwaitíes en su registro coloquial, mejorando la cercanía frente a modelos que responden en árabe estándar.
- Generación de contenido para redes sociales y medios locales: produce textos breves y naturales en dialecto para cuentas de medios, marcas o figuras públicas que se comunican en kuwaití.
- Teatro y ficción dramática: redacta escenas y diálogos en registro coloquial kuwaití, apoyando a guionistas en la fase de borrador.
- Educación y aprendizaje del dialecto: sirve como herramienta de consulta y práctica para estudiantes o investigadores que necesitan ejemplos de kuwaití auténtico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 103,2 GB, lo que incluye múltiples cuantizaciones. Una versión Q8_0 de 25,8B parámetros MoE requiere del orden de 26-28 GB de VRAM o memoria unificada; cuantizaciones menores (Q4_K_M, Q5_K_M) reducirían el requisito, aunque no se detallan en la información disponible.
- GPU recomendadas: A100 40GB u 80GB, H100 para despliegue en producción con contexto largo; en consumer, RTX 4090 (24 GB) puede quedar justa para Q8_0 y requerir cuantización inferior o descarga parcial a CPU.
- Memoria unificada: equipos Apple Silicon con 32 GB o más pueden ejecutar cuantizaciones Q4/Q5 vía llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (mencionados en los tags), además de vLLM o TGI para safetensors si se dispone de GPU adecuada.
- Latencia y throughput: no disponibles; la arquitectura MoE con 4B activos debería ofrecer velocidad de decodificación propia de un modelo de 4B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lolo_Q8y_Dialect_v4_26B_A4B | 25,8B totales / ~4B activos | no disponible | Dialecto kuwaití y narrativa broadcast | Apache 2.0 | GGUF y safetensors en HF |
| lolo_Q8y_Dialect_v2 | 14B densos (Qwen2.5) | no disponible | Dialecto kuwaití, versión producción equilibrada | no disponible | HF |
| lolo_Q8y_Dialect_v3_31B | 31B (arquitectura no detallada) | no disponible | Dialecto kuwaití | no disponible | HF |
| Gemma 4 26B-A4B-it (base) | 25,8B totales / ~4B activos | no disponible | Propósito general, multilingüe | Apache 2.0 (según tag) | HF |

La comparativa se limita a la propia familia lolo y al modelo base, ya que no se dispone de datos de benchmarks ni de modelos externos comparables especializados en dialecto kuwaití en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es un esfuerzo individual y que los modelos están en desarrollo continuo, por lo que no deben esperarse resultados perfectos.
- El conjunto de entrenamiento es reducido (2.570 pares), lo que aumenta el riesgo de sobreajuste al estilo de las fuentes y de alucinación fuera de los dominios cubiertos.
- La especialización extrema en kuwaití puede degradar el rendimiento en árabe estándar o en otros dialectos árabes respecto al modelo base.
- Riesgo de sesgos presentes en las fuentes audiotextuales (series, teatro, entrevistas) sin filtrado documentado.
- No se documentan evaluaciones de seguridad, alineación ni filtros de contenido.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y de los datos de entrenamiento, no detalladas en la información disponible.
- El tamaño del repositorio (103,2 GB) y la falta de datos sobre contexto máximo dificultan planificar despliegues en producción sin pruebas previas.
- No hay información sobre soporte de tool calling, agentes ni multimodalidad, por lo que no debe asumirse en integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v4_26B_A4B
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Versión v2 de la familia: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v2
- Versión v3 31B de la familia: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v3_31B
- Papers, blogs o demos adicionales: no disponible
