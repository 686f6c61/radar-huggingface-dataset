# sarveshkk05/contractlens-qwen3-4b-lora

## Resumen

ContractLens es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, publicado por el usuario sarveshkk05. Su propósito es especializar un modelo de 4.000 millones de parámetros en la extracción estructurada de cláusulas contractuales: recibe fragmentos de aproximadamente 1.000 tokens de contratos comerciales en inglés y devuelve un JSON que indica cuáles de siete tipos de cláusula están presentes, junto con evidencia textual literal para cada una.

El adaptador se entrenó con el corpus CUAD v1 (CC BY 4.0) y cubre las categorías Governing Law, Anti-Assignment, Cap On Liability, License Grant, Audit Rights, Termination For Convenience y Renewal Term. Los niveles de riesgo no los predice el modelo, sino una tabla de consulta escrita a mano. El proyecto incluye código, evaluación y demo en un repositorio de GitHub.

Es relevante porque demuestra que un ajuste LoRA de bajo coste (62 minutos en una T4 gratuita de Colab, 116 pasos, una época) sobre un modelo de 4B puede mejorar sustancialmente la precisión de extracción de cláusulas frente al modelo base, con un incremento de micro F1 de +0,21 en test. No obstante, se trata de una herramienta de triaje, no de asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-4B-Instruct-2507); rango r=16, alpha=32 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | QLoRA 4-bit (entrenamiento); el adaptador se carga sobre el base en 4 bits |
| Idiomas soportados | Inglés (contratos estadounidenses de EDGAR) |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, cargado en cuantización de 4 bits mediante Unsloth, y se entrena con QLoRA (r=16, alpha=32, learning rate 2e-4, batch efectivo de 16, longitud máxima de 2048 tokens, pérdida calculada solo sobre los tokens de respuesta). El entrenamiento emplea Unsloth y TRL, con una época y 116 pasos sobre 1.958 fragmentos de entrenamiento, de los cuales el 35 % no contiene ninguna cláusula objetivo. La partición de datos se realiza por contrato, reservando el split oficial de test de 102 contratos de CUAD v1.

La innovación principal no es arquitectónica sino de aplicación: el modelo aprende a devolver JSON con evidencia literal (verbatim) para siete categorías de cláusula, y la evaluación mide tanto la detección como la exactitud de la evidencia extraída. El adaptador referencia en su configuración la copia 4-bit de Unsloth del modelo base.

## Capacidades

- Extracción estructurada de cláusulas contractuales en formato JSON a partir de fragmentos de contrato de unos 1.000 tokens.
- Detección de siete categorías: Governing Law, Anti-Assignment, Cap On Liability, License Grant, Audit Rights, Termination For Convenience y Renewal Term.
- Generación de evidencia textual literal (verbatim) para cada cláusula detectada.
- Generación de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Capacidad de devolver fragmentos sin cláusula (el 35 % del entrenamiento no tenía cláusula objetivo).
- No predice niveles de riesgo: estos se asignan mediante una tabla de consulta externa.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la documentación.

## Casos de uso

- Triaje inicial de contratos comerciales: el modelo procesa fragmentos de ~1.000 tokens y devuelve qué cláusulas relevantes aparecen, permitiendo a un equipo legal priorizar qué documentos requieren revisión humana antes.
- Extracción de evidencia para revisión asistida: al devolver citas verbatim, un revisor puede localizar directamente el texto exacto de cada cláusula en el contrato sin buscarlo manualmente.
- Construcción de pipelines de análisis documental: la salida JSON se integra en sistemas de gestión contractual (CLM) para indexar cláusulas de gobernanza, cesión, responsabilidad o renovación.
- Detección de cláusulas de renovación automática: útil para alertar sobre contratos con renovación tácita antes de su vencimiento.
- Auditoría de licencias y derechos de auditoría: identificación de cláusulas de License Grant y Audit Rights en acuerdos de software o servicios.
- Prototipado en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 4B cuantizado, puede desplegarse en una GPU de consumo para validar flujos de extracción antes de escalar a modelos mayores.
- Investigación sobre ajuste eficiente: sirve como referencia reproducible de QLoRA con Unsloth sobre un corpus legal anotado (CUAD).

## Benchmarks y rendimiento

Evaluación sobre muestras fijas de 200 fragmentos (semilla 42) del split de test y validación; las filas principales usan fragmentos sin cláusulas cortadas por límites de chunk (test: 186 fragmentos de 62 contratos). "Lenient" elimina entradas con evidencia vacía antes de puntuar.

| Test | Base, strict | Base, lenient | Fine-tuned |
|---|---:|---:|---:|
| Micro precision | 0,52 | 0,69 | 0,90 |
| Micro recall | 0,65 | 0,65 | 0,86 |
| Micro F1 | 0,58 | 0,67 | 0,88 |
| Evidence exact match | 0,37 | 0,37 | 0,82 |
| Non-verbatim evidence | 35/113 | 8/86 | 3/102 |

Mejora en micro F1 sobre el baseline lenient, con bootstrap sobre contratos: test +0,21 (intervalo del 95 %: +0,11 a +0,30); validación +0,22 (+0,11 a +0,34).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar el base en 4 bits con `load_in_4bit=True`, un modelo de 4B requiere del orden de 4-6 GB de VRAM, aunque este dato no está confirmado en la documentación.
- GPU recomendadas: el entrenamiento se realizó en una T4 gratuita de Colab (62 minutos), lo que indica que el ajuste cabe en GPUs de gama media con 16 GB.
- GPU de consumo: viable en tarjetas con al menos 8 GB en cuantización 4-bit (no confirmado explícitamente).
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`), PEFT; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ContractLens (este) | 4B base + LoRA | 2.048 | Extracción de 7 cláusulas CUAD | No disponible | Hugging Face, 19 descargas |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Modelo generalista | No disponible | Hugging Face |
| Modelos legales especializados en CUAD | No disponible | No disponible | Extracción de cláusulas | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa frente a alternativas.

## Limitaciones y advertencias

- Cobertura parcial: solo 7 de las 41 categorías de CUAD; no detecta el resto de tipos de cláusula.
- Idioma y dominio: entrenado únicamente con contratos estadounidenses en inglés procedentes de EDGAR; su rendimiento fuera de ese dominio no está validado.
- Evaluación parcial: se evaluó sobre una muestra del split de test, no sobre su totalidad, y los recuentos por categoría son pequeños.
- Validez del JSON: la validez del JSON ya era de aproximadamente el 99 % en el modelo base y no mejoró; alrededor del 1,5 % de las salidas del modelo ajustado entraron en un bucle de espacios en blanco ante artefactos de salto de página, produciendo salidas inválidas.
- Falsos positivos: la mejora en fragmentos sin cláusula no fue clara (test de 11 a 5 de 117; validación de 9 a 7 de 118).
- Riesgo: los niveles de riesgo son heurísticas aproximadas, no evaluaciones legales.
- Uso profesional: el propio autor advierte que no es asesoramiento legal y que toda salida debe ser revisada por una persona.
- Licencia: no disponible, por lo que no se puede confirmar si permite uso comercial.
- Sesgos: no se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sarveshkk05/contractlens-qwen3-4b-lora
- Repositorio GitHub (código, evaluación y demo): https://github.com/Sarveshkk05/contractlens
- Paper CUAD (arXiv:2103.06268): https://arxiv.org/abs/2103.06268
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
