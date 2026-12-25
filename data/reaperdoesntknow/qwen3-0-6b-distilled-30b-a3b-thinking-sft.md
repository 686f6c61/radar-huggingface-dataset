# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un ajuste fino del modelo Qwen/Qwen3-0.6B, desarrollado por reaperdoesntknow (Convergent Intelligence LLC), que aplica un pipeline de dos etapas: primero destilacion de conocimiento (knowledge distillation) desde el profesor Qwen3-30B-A3B-Thinking-2507, un MoE de 30.000 millones de parametros totales y unos 3.000 millones activos, para construir una base de razonamiento estructurado con trazas de cadena de pensamiento (chain-of-thought); y despues un ajuste supervisado (SFT) sobre datos de instrucciones legales de Alignment-Lab-AI/Lawyer-Instruct.

El modelo cuenta con 751.632.384 parametros totales (unos 0,6B), una arquitectura Qwen3 causal con RoPE y GQA, y una longitud de contexto de entrenamiento de 1024 tokens. Su propuesta es demostrar que un estudiante de 0,6B puede absorber estructura de razonamiento de un profesor Thinking de 30B (un factor de compresion de 50x) y ejecutarse en dispositivos de borde, con versiones cuantizadas por debajo de 500 MB segun el autor.

La relevancia actual radica en su enfoque de destilacion con perdida ponderada por derivaciones (Proof-Weighted Cross-Entropy) combinada con divergencia KL a temperatura 2.0, y en su orientacion a STEM (matematicas, fisica, ingenieria, biologia) y razonamiento legal. El repositorio registra 2.535 descargas y 2 me gusta en el Hub, con licencia Apache 2.0 y actualizacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM con RoPE y GQA |
| Parametros totales | 751.632.384 (unos 0,6B) |
| Parametros activos | No aplica (modelo denso; el profesor Qwen3-30B-A3B-Thinking-2507 era MoE con unos 3B activos) |
| Longitud de contexto | 1024 tokens (entrenamiento); longitud maxima nativa no disponible |
| Tipos de cuantizacion | No disponible en la informacion; el autor afirma version cuantizada por debajo de 500 MB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 1,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de su base Qwen/Qwen3-0.6B: transformer causal con decodificacion autoregresiva, embeddings rotatorios (RoPE) y atencion con query grouping (GQA). El entrenamiento se organizo en dos etapas secuenciales. La etapa 1 realizo destilacion de conocimiento desde Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras STEM de cadena de pensamiento repartidas en 12 dominios: fisica (2.254), algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matematicas (576), ingenieria (574), mecanica clasica (343), mecanica teorica (307), calculo avanzado (268), fisica moderna (177), fisiologia (114) y biologia molecular (71), todas del autor 0xZee, con barajado seed 42 y particion 95/5 train/eval (5.815 muestras de entrenamiento). La funcion de perdida combino Cross-Entropy ponderada por pruebas (55%), con peso 2,5x decreciente hasta 1,5x en los tokens de derivacion, y divergencia KL de destilacion (45%) a temperatura T=2.0 escalada por T². Hiperparametros: 1 epoca, batch efectivo de 8, tasa de aprendizaje de 1,5e-5 a 1e-6 con decaimiento coseno, precision bf16.

La etapa 2 aplico SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct durante 1 epoca, batch efectivo de 8, tasa de aprendizaje de 5e-6 (menor que la etapa 1 para preservar la base) y gradient checkpointing activado, con plantilla de formato `### Instruction:` / `### Response:`. La racionalidad declarada por el autor es que el razonamiento legal es estructuralmente isomorfo al matematico (identificacion de premisas, encadenamiento logico, manejo de excepciones y argumentacion estructurada). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento de cadena de pensamiento y derivaciones rigurosas en problemas STEM (matematicas, fisica, ingenieria, biologia) gracias a la plantilla de "Proof:" / "Final Answer:".
- Seguimiento de instrucciones de tipo leal (Ley de la Estrategia Legal): identificacion de premisas y argumentacion estructurada segun el formato de la etapa 2.
- Razonamiento matematico y resolucion de problemas con pasos intermedios.
- Capacidad conversacional y de instrucciones en formato `### Instruction:` / `### Response:`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido explicito en la informacion proporcionada.

## Casos de uso

- Tutoria de matematicas y fisica en el borde: el modelo puede resolver problemas con derivaciones paso a paso e integrarse en una aplicacion movil o local sin conexion gracias a su tamaño de 751M parametros y al perfil cuantizado inferior a 500 MB declarado.
- Asistencia en calculo y algebra para estudiantes: apropiado como generador de pasos intermedios de ecuaciones diferenciales, algebra lineal y calculo avanzado, usando la plantilla de derivacion de la etapa 1.
- Analisis legal basico y clasificacion de instrucciones: con la plantilla de la etapa 2 puede responder a preguntas introductorias de derecho (por ejemplo, diferencia entre delito grave y falta) en ingles, aunque con las advertencias de licencia legal indicadas abajo.
- Generacion de datos sinteticos de cadena de pensamiento para destilacion posterior: el modelo puede actuar como estudiante o generador intermedio en pipelines de destilacion de bajo coste en configuraciones de investigacion.
- Despliegue de bajo consumo en dispositivos de borde (edge): aplicable a asistentes locales en moviles, Raspberry Pi o portatiles sin GPU, mediante cuantizacion de 8 o 4 bits estimada y llama.cpp/Ollama.
- Evaluacion comparativa de destilacion: la documentacion del pipeline (perdida ponderada por derivacion, temperature 2.0, particion 95/5) lo hace util como referencia reproducible en experimentos de compresion 50x de un profesor Thinking a un estudiante de 0,6B.
- Prototipado rapido de conversacion en ingles: con el formato de instrucciones, sirve para demos y pruebas de seguimiento de instrucciones en entornos limitados de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1,5 GB solo para pesos (751,6M parametros x 2 bytes) mas overhead de contexto y activaciones; en float32 se duplicaria a unos 3 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 0,8 GB; en 4 bits: unos 0,4 GB (el autor afirma menos de 500 MB cuantizado).
- GPU recomendadas: cualquier GPU de consumo con 4-8 GB o mas como RTX 4090, RTX 3060 12 GB o RTX 4060; en entorno profesional, A100 o H100 no son necesarias, pero pueden usarse para lotes grandes.
- Cabe en GPU de consumo: si, incluso en GPU integradas o modelos de gama baja con 4 GB; segun el autor, cabe en telefono.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (etiqueta TGI), endpoints compatibles del Hub; llama.cpp, Ollama y vLLM son opciones plausibles pero no estan documentadas oficialmente en la ficha.
- Latencia y throughput: no disponibles. Se puede inferir que la latencia es baja dado el tamaño, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 751.632.384 | 1024 tokens (entrenamiento) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | unos 0,6B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales, ~3B activos (MoE) | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face (modelo profesor) |
| Otros estudiantes de destilacion de 0,5B a 1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es con el modelo base Qwen/Qwen3-0.6B y con el profesor Qwen3-30B-A3B-Thinking-2507; el repositorio no proporciona tablas de rendimiento que permitan comparar resultados.

## Limitaciones y advertencias

- Contexto de entrenamiento muy limitado (1024 tokens), lo que restringe conversaciones multiturno largas y documentos extensos.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion relevante tanto en problemas STEM como, especialmente, en derecho: el modelo puede generar citas, articulos o premisas legales incorrectas; no debe usarse como sustituto de asesoria legal profesional.
- El SFT legal se realizo con un unico conjunto de instrucciones (Alignment-Lab-AI/Lawyer-Instruct) y una epoca; no hay evaluacion publicada de calidad legal ni de seguridad.
- Sin datos publicados de sesgos, evaluaciones de seguridad ni tasas de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento proceden de terceros (0xZee y Alignment-Lab-AI) cuyas condiciones deben verificarse por separado.
- No se documenta soporte de tool calling, function calling ni agentes, por lo que no es apto para pipelines de automatizacion con herramientas externas sin verificar su comportamiento.
- El autor declara que el modelo cabe en un telefono y tiene menos de 500 MB cuantizado; no se especifica el método de cuantizacion ni la perdida de calidad asociada.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Datasets STEM (cuenta 0xZee): https://huggingface.co/0xZee
- Organizacion: https://convergentintel.com
