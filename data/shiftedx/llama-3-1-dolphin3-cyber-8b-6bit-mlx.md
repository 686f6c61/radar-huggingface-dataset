# Shiftedx/Llama-3.1-Dolphin3-Cyber-8B-6bit-MLX

## Resumen

Llama-3.1-Dolphin3-Cyber-8B-6bit-MLX es una conversión cuantizada a 6 bits en formato MLX del modelo Dolphin3-Cyber-8B, un fine-tune orientado a ciberseguridad derivado de Dolphin 3.0 Llama 3.1 8B (a su vez una versión "abliterated" de Llama 3.1 8B de Meta). El trabajo de cuantización lo firma el usuario Shiftedx, mientras que el fine-tune original de ciberseguridad corresponde a RavichandranJ y la base abliterated a huihui-ai. El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX y MLX-LM.

Se trata de un transformer decoder-only denso de 8.030.277.632 parámetros (8B), cuantizado de forma afín a 6 bits con group size 64, lo que reduce el peso a aproximadamente 6,08 GiB y permite inferencia local en equipos con memoria unificada moderada. La model card declara un presupuesto de contexto total de 2.048 tokens, muy por debajo de los 128K nativos de Llama 3.1, y únicamente soporte para inglés.

Su relevancia es práctica: ofrece un modelo especializado en tareas de ciberseguridad (respuesta a incidentes, análisis, etc.) en un formato ligero y ejecutable en local con MLX, con benchmarks locales publicados por el autor de la cuantización sobre un M4 Max. No obstante, los resultados de validación muestran fallos notables en tool calling y decisiones de umbral, por lo que su uso en producción requiere cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), denso |
| Parametros totales | 8.030.277.632 (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (presupuesto declarado en la model card) |
| Tipos de cuantizacion | 6 bits afín, group size 64 (MLX); el modelo base ofrece GGUF F16 |
| Idiomas soportados | inglés (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX (repo de 6,5 GB; pesos ~6,08 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atención multi-cabeza agrupada (GQA) y tokenizer de 128.258 IDs, que se ha verificado que coincide exactamente con el del publicador. Sobre esa base, huihui-ai aplicó una versión "abliterated" (eliminación de la dirección de rechazo) y posteriormente RavichandranJ realizó un fine-tune LoRA orientado a ciberseguridad, cuyo resultado es Dolphin3-Cyber-8B. Shiftedx tomó el GGUF F16 del publicador (con SHA-256 verificado) y lo convirtió a MLX con cuantización afín de 6 bits y group size 64.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de ciberseguridad ni si hubo fases de RLHF o DPO en el fine-tune original. La model card indica que se conserva la plantilla ChatML del publicador y que se fija un presupuesto de contexto total de 2.048 tokens, presumiblemente por las limitaciones observadas en la validación local más que por una restricción arquitectónica del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Respuesta a preguntas y asistencia en tareas de ciberseguridad (por ejemplo, preservación de evidencia en respuesta a incidentes), según el fine-tune del que deriva.
- Razonamiento multi-turno dentro de la ventana de contexto declarada de 2.048 tokens.
- Soporte parcial de tool calling / function calling: la model card reporta fallos en argumentos de herramientas, selección de mínimos y decisiones de umbral.
- Generación de JSON con restricciones: 12/12 JSON válidos y 9/12 correctos en un conjunto separado con harness de decodificación restringida.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Asistente local de ciberseguridad en estaciones de trabajo Apple Silicon: el modelo puede responder consultas sobre procedimientos (por ejemplo, preservación de evidencia en respuesta a incidentes) ejecutándose íntegramente en local con MLX, sin enviar datos sensibles a la nube.
- Triaje y explicación de alertas: dado su fine-tune en ciberseguridad, puede resumir y contextualizar alertas dentro de los 2.048 tokens de contexto, adecuado para tickets individuales pero no para correlación de múltiples eventos largos.
- Generación de JSON estructurado para pipelines internos: con decodificación restringida alcanza 12/12 JSON válidos, útil para extraer campos de informes o clasificar incidentes en un formato consumible por otras herramientas.
- Soporte a analistas en entornos air-gapped: al ser un modelo de 6,08 GiB ejecutable con MLX-LM, puede desplegarse en portátiles Mac sin conexión, cumpliendo requisitos de confidencialidad.
- Prototipado y evaluación de fine-tunes de seguridad: sirve como base ligera para experimentar con prompts y plantillas ChatML antes de escalar a modelos mayores.
- Educación y formación interna: puede explicar conceptos de seguridad y procedimientos paso a paso en inglés, con la advertencia de que sus respuestas deben verificarse por los fallos observados en tareas de decisión.
- Automatización de clasificación de texto técnico: dentro de su ventana corta, puede etiquetar fragmentos de logs o informes con categorías predefinidas usando salida JSON restringida.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un M4 Max con 64 GiB y MLX-LM en modo greedy:

| Prueba | Resultado |
|---|---|
| Comprobaciones de flujo de trabajo locales, 6 bits / padre F16 | 9/14 en ambos |
| Subconjunto held-out, 6 bits / padre F16 | 7/10 en ambos |
| Decodificación mediana 6 bits / memoria pico MLX | 53,7 tok/s · 7,76 GB |
| Conjunto final JSON restringido | 12/12 JSON válidos · 9/12 correctos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 6,08 GiB de pesos; la model card reporta un pico de 7,76 GB de memoria MLX durante la inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el benchmark se realizó en un M4 Max de 64 GiB). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en equipos consumer Apple: sí, en Mac con al menos 16 GB de memoria unificada de forma ajustada, y con holgura a partir de 24-32 GB.
- Opciones de despliegue: MLX-LM (librería `mlx_lm`), con carga mediante `load` y generación con `generate`; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato concreto (el modelo base sí ofrece GGUF para llama.cpp/Ollama).
- Latencia y throughput: 53,7 tok/s de decodificación mediana en M4 Max con 64 GiB en modo greedy; no se dispone de datos para otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-Dolphin3-Cyber-8B-6bit-MLX (este) | 8B | 2.048 tokens (declarado) | MLX 6 bits | Llama 3.1 Community | Cuantización MLX de un fine-tune de ciberseguridad |
| RavichandranJ/Dolphin3-Cyber-8B-GGUF (padre) | 8B | no disponible | GGUF F16 | Llama 3.1 Community | Modelo origen del que se deriva esta conversión |
| huihui-ai/Dolphin3.0-Llama3.1-8B-abliterated | 8B | no disponible | safetensors/GGUF | Llama 3.1 Community | Base abliterated sin el fine-tune de ciberseguridad |
| Dolphin 3.0 Llama 3.1 8B (Cognitive Computations) | 8B | no disponible | safetensors/GGUF | Llama 3.1 Community | Base generalista sin ablación ni especialización |

## Limitaciones y advertencias

- Contexto efectivo muy reducido: la model card declara 2.048 tokens, frente a los 128K del Llama 3.1 original, lo que limita tareas de documentos largos o conversaciones extensas.
- Solo inglés: no hay soporte documentado para castellano ni otros idiomas.
- Fallos en tool calling: la propia model card reporta errores en argumentos de herramientas, selección de mínimos y decisiones de umbral (9/14 y 7/10 en las pruebas locales), lo que desaconseja su uso autónomo en agentes.
- Riesgo de alucinación: como todo modelo de 8B, puede generar información incorrecta, especialmente en dominios técnicos de seguridad donde la precisión es crítica.
- Modelo "abliterated": la eliminación de la dirección de rechazo reduce las salvaguardas frente a contenido dañino, lo que exige supervisión y filtros adicionales en producción.
- Licencia Llama 3.1 Community: permite uso comercial con condiciones (incluida la política de uso aceptable), pero impone obligaciones de atribución y restricciones; revisar LICENSE, USE_POLICY.md y NOTICE del repositorio.
- Formato exclusivo MLX: no es desplegable directamente en infraestructura NVIDIA ni en servidores estándar; requiere hardware Apple o reconversión.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval o GSM8K que permitan comparar rigurosamente con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Llama-3.1-Dolphin3-Cyber-8B-6bit-MLX
- Modelo base GGUF: https://huggingface.co/RavichandranJ/Dolphin3-Cyber-8B-GGUF
- Revisión de pesos de origen: https://huggingface.co/RavichandranJ/Dolphin3-Cyber-8B-GGUF/tree/145d66f096c8a99aad63be19ada1fbc46d3230bd
- LoRA del publicador (tokenizer/plantilla): https://huggingface.co/RavichandranJ/Dolphin3-Cyber-8B-LoRA/tree/edeb37d0b7062cc4978d458ea1c88b5a4896bd11
- Base abliterated declarada: https://huggingface.co/huihui-ai/Dolphin3.0-Llama3.1-8B-abliterated
- Configuración de ejecución del benchmark: runtime-settings.json (referenciado en la model card del repositorio)
