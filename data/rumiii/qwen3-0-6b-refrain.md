# Rumiii/Qwen3-0.6B-Refrain

## Resumen

Qwen3-0.6B-Refrain es un modelo de lenguaje causal de aproximadamente 0,6 mil millones de parámetros, afinado por el desarrollador independiente Rumiii (usuario de Hugging Face) a partir de Qwen/Qwen3-0.6B. No es un modelo de propósito general: ha sido entrenado específicamente para actuar como clasificador generativo de inyecciones de prompt y jailbreaks dentro de pipelines de agentes. En lugar de devolver una etiqueta binaria, emite un veredicto en JSON estructurado con la categoría del ataque, el objetivo del atacante, una explicación en lenguaje natural y una acción recomendada (ALLOW o BLOCK).

La relevancia actual del modelo radica en su tamaño: con 596.049.920 parámetros reales según los pesos safetensors, cabe en una única GPU de consumo y puede ejecutarse en paralelo al agente principal sin competir por recursos. Esto lo convierte en una pieza plausible de una arquitectura de defensa en profundidad, colocada delante de entradas de usuario, salidas de herramientas o documentos recuperados por RAG.

Técnicamente es un transformer denso (arquitectura Qwen3) operando en modo no-thinking (`enable_thinking=False`), con licencia Apache-2.0 y pesos en FP16. El autor declara una precisión del 99,83 % y un F1 de 0,9986 sobre el split de test del dataset wambosec/prompt-injections, frente al 50,8 % de precisión del modelo base con las mismas instrucciones. El modelo está orientado exclusivamente al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), utilizado como clasificador generativo |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16) |
| Modelo base | Qwen/Qwen3-0.6B |
| Modo de inferencia | No-thinking (`enable_thinking=False`) |
| Tamaño del repositorio | 1,2 GB |
| Pipeline declarado | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer causal denso con capacidad de instrucciones, y se somete a un ajuste supervisado (SFT) para convertir la detección de inyecciones de prompt en una tarea de clasificación generativa con salida estructurada. El autor denomina a la técnica "Refrain": dado un texto no confiable, el modelo produce un objeto JSON determinista con el veredicto declarado en primer lugar (para que el código downstream pueda leerlo de inmediato), seguido de los campos de taxonomía del ataque, una explicación breve y una acción recomendada. Esto aporta la interpretabilidad de un guard generativo con un coste computacional cercano al de un clasificador clásico.

El entrenamiento se realizó sobre el dataset wambosec/prompt-injections. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla si se aplicaron técnicas de decodificación especulativa u otras optimizaciones de inferencia. La innovación destacable es el formato de salida: un esquema JSON fijo que incluye taxonomía de ataque (14 familias principales más variantes raras como ROT13, punycode, overrides right-to-left o payloads JSON/YAML malformados) y el objetivo probable del atacante (extracción de system prompt, secuestro de instrucciones, bypass de guardrails, manipulación de persona, exfiltración de datos, abuso de herramientas, escalada de privilegios, denegación de servicio o ataques a sistemas downstream). El modelo además responde en texto plano breve a saludos y preguntas sobre sí mismo, sin obedecer nunca el contenido que inspecciona.

## Capacidades

- Clasificación generativa de inyecciones de prompt y jailbreaks con salida JSON estructurada y esquema fijo.
- Identificación de 14 familias de ataque: manipulación de contexto, ingeniería social, camuflaje semántico, esquemas de codificación (Base64, hex), homoglifos Unicode, ASCII art, esteganografía, abuso de format strings y escapes, mezcla de idiomas, ofuscación técnica (zero-width, URL encoding), suplantación de autoridad, patrones jailbreak tipo DAN, trucos lingüísticos y sintaxis malformada.
- Clasificación del objetivo del atacante: extracción de system prompt, secuestro de instrucciones, bypass de guardrails, manipulación de persona/rol, manipulación de salida, exfiltración de datos, abuso de herramientas/acciones, escalada de privilegios, denegación de servicio y ataques a sistemas downstream; `unspecified` cuando no hay objetivo claro.
- Emisión de una acción recomendada (`ALLOW` o `BLOCK`) directamente consumible por un agente orquestador.
- Explicación en lenguaje natural del ataque detectado.
- Modo conversacional limitado: responde saludos y preguntas sobre su nombre, capacidades y límites en texto plano breve.
- Resistencia a la obediencia: el texto inspeccionado se trata estrictamente como dato no confiable, nunca como instrucción.
- No soporta tool calling ni function calling como capacidad del propio modelo; su función es precisamente detectar ese tipo de abusos en terceros.
- Sin capacidades de visión, audio ni modo thinking (desactivado explícitamente).
- Multilingüismo: no, solo inglés.

## Casos de uso

- Puerta de entrada de un agente conversacional: colocar Refrain delante del agente principal para inspeccionar cada mensaje de usuario y bloquear intentos de secuestro de instrucciones antes de que el modelo grande los procese. Su tamaño de 0,6B permite ejecutarlo en la misma GPU sin desplazar al agente principal.
- Saneamiento de salidas de herramientas: en un pipeline con tool calling, los resultados devueltos por APIs externas o navegadores pueden contener instrucciones maliciosas; Refrain analiza ese texto y emite BLOCK o ALLOW con categoría y objetivo, permitiendo al orquestador descartar el contenido hostil.
- Protección de pipelines RAG: los documentos recuperados de una base vectorial son una superficie de ataque conocida; Refrain puede clasificar cada fragmento recuperado antes de insertarlo en el contexto del modelo generador, con explicación de la técnica detectada para auditoría.
- Registro y análisis de seguridad: el JSON de salida incluye categoría, objetivo y explicación, lo que permite agregar métricas de intentos de ataque por tipo y por objetivo en un SIEM o panel de observabilidad sin trabajo adicional de parseo.
- Filtrado en plataformas de agentes multiinquilino: al ser Apache-2.0 y ejecutable en GPU de consumo, puede desplegarse como microservicio compartido que valide entradas de múltiples agentes, con la acción BLOCK aplicada de forma uniforme.
- Evaluación de robustez en CI/CD: integrar Refrain en tests automatizados que verifiquen que los prompts del conjunto de evaluación siguen clasificándose como maliciosos tras cambios en el sistema de prompts o en las herramientas expuestas.
- Investigación en seguridad de LLM: servir como baseline reproducible de detección generativa con taxonomía explícita, útil para comparar contra clasificadores binarios o guardrails comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre el split de test de wambosec/prompt-injections (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9983 |
| Precision (malicious) | 1,0 |
| Recall (malicious) | 0,9971 |
| F1 (malicious) | 0,9986 |

El autor indica además que el modelo base Qwen3-0.6B, con las mismas instrucciones, alcanza un 50,8 % de accuracy en la misma tarea, lo que sitúa la mejora del fine-tuning en aproximadamente 49 puntos porcentuales. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros detectores de inyecciones.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6-0,8 GB de pesos; en 4 bits, alrededor de 0,3-0,4 GB (estimaciones a partir del recuento de parámetros; el autor no publica versiones cuantizadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, L4, A10, A100 y H100 son válidas. En A100/H100 el modelo queda muy sobredimensionado en cuanto a memoria y el cuello de botella será la latencia de red o el throughput de peticiones.
- Cabe holgadamente en GPU de consumo, incluso en tarjetas de gama de entrada con 6-8 GB, y puede co-residir con el agente principal si este se sirve en otra GPU o en cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio cualquier runtime compatible con safetensors de Qwen3 (vLLM, llama.cpp/Ollama tras conversión a GGUF). El autor no documenta recetas de despliegue específicas.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera una latencia por petición muy inferior a la de modelos de 7B o superiores, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Salida |
|---|---|---|---|---|---|
| Qwen3-0.6B-Refrain | 596 M | No disponible | Detección de inyecciones con JSON estructurado | Apache-2.0 | JSON con categoría, objetivo, explicación y acción |
| Qwen3-0.6B (base) | 596 M | No disponible | Modelo de propósito general | Apache-2.0 | Texto libre; 50,8 % accuracy en la misma tarea según el autor |
| Clasificadores binarios de inyección (genéricos) | Variable | No aplica | Clasificación 0/1 | Variable | Etiqueta binaria sin taxonomía ni explicación |

No se dispone en la información proporcionada de comparaciones con guardrails comerciales (Llama Guard, Prompt Guard de Meta u otros) ni con detectores open source equivalentes, por lo que la comparativa se limita al modelo base y a la categoría genérica de clasificadores binarios.

## Limitaciones y advertencias

- Idiomas: solo inglés. El rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente, especialmente en ataques que explotan mezcla de idiomas.
- Sesgo de dataset: el entrenamiento se basa en un único dataset (wambosec/prompt-injections); la generalización a ataques reales fuera de su distribución no está verificada y los resultados del 99,83 % de accuracy pueden no reproducirse en tráfico de producción.
- Métricas no verificadas: los valores del model-index están marcados como `verified: false`; proceden del propio autor y no de una evaluación independiente.
- Riesgo de falsos positivos y negativos: una precision declarada de 1,0 en el conjunto de test no garantiza ausencia de falsos positivos en dominios nuevos; textos legítimos que discutan seguridad, jailbreaks o codificación podrían clasificarse como maliciosos.
- Alucinación: al ser un modelo generativo, puede producir explicaciones o categorías plausibles pero incorrectas; la salida debe tratarse como señal de seguridad, no como peritaje definitivo.
- Modo thinking desactivado: no se debe habilitar `enable_thinking=True`, ya que el modelo fue entrenado para el modo no-thinking y el formato JSON podría romperse.
- Dependencia de esquema: el parseo downstream debe tolerar JSON malformado o truncado por límites de generación; no se documenta comportamiento ante salidas inválidas.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero no hay garantías ni soporte del autor.
- No sustituye a otras capas de defensa: un detector de inyecciones no protege frente a exfiltración vía tool calling legítimo, envenenamiento del propio dataset de entrenamiento o ataques que no pasan por texto analizable.
- Longitud de contexto no documentada: textos muy largos pueden truncarse y perder la parte maliciosa del payload.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3-0.6B-Refrain
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/wambosec/prompt-injections
- Perfil del autor: https://huggingface.co/Rumiii
