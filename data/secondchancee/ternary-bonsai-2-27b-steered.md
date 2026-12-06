# Secondchancee/Ternary-Bonsai-2-27B-Steered

## Resumen

Ternary-Bonsai-2-27B-Steered es una variante "uncensored" del modelo cuantizado Ternary-Bonsai-2-27B de Prism ML, publicada por el usuario Secondchancee. Se trata de un derivado de la familia Qwen 3.x de 27B de parametros, cuantizado en formato ternario de 1.58 bits (PQ2_0) para llama.cpp, que ocupa solo 7.21 GB en disco y soporta una ventana de contexto de 131.072 tokens. Sobre esa base, el autor anade un vector de control (control vector) de cancelacion de rechazos que se resta dinamicamente del residual stream durante la inferencia.

El modelo resuelve un problema concreto: los modelos cuantizados en ternario no pueden "abliterarse" mediante la proyeccion y recuantizacion de pesos, ya que sus planos de bits discretos {-1, 0, 1} se destruirian. La solucion adoptada es el steering nativo de llama.cpp (parametro `--control-vector-scaled`), que sustrae la direccion de rechazo en precision flotante completa en cada paso de generacion, sin degradar la precision ternaria original ni colapsar la perplejidad.

Es relevante ahora por dos motivos: por un lado, demuestra que la tecnica de eliminacion de rechazos basada en vectores de control (Arditi et al., 2024) es compatible con cuantizaciones extremas de 1.58 bits; por otro, ofrece un modelo de 27B con contexto de 128k ejecutable en menos de 10 GB de VRAM, lo que lo hace accesible en GPUs de consumo. La licencia es Apache 2.0 y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen 3.x (64 capas, 4 cabezas KV) |
| Parametros totales | 27B (nominal); el dato de safetensors de 322.560 corresponde a los tensores del vector de control, no al modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128k) |
| Tipos de cuantizacion | Ternaria 1.58 bits (PQ2_0); pesos en GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo ternario) + GGUF (vector de control `refusal_vector_27b.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen 3.x con 27B de parametros, 64 capas y 4 cabezas KV, cuantizado por Prism ML en formato ternario de 1.58 bits (PQ2_0). Esta cuantizacion representa cada peso con valores discretos {-1, 0, 1} mas un factor de escala, lo que reduce el tamano en disco a 7.21 GB y permite ejecutar el modelo completo en menos de 10 GB de VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los detalla.

La innovacion tecnica principal de esta variante es el mecanismo de steering. En lugar de modificar los pesos (inviable en una cuantizacion ternaria sin romper los kernels enteros), se aplica un vector de control calculado mediante PCA sobre las 64 capas del decoder, que se resta del residual stream en cada paso de generacion con precision flotante completa. El autor recomienda un factor de escala alpha de -1.0 (rango util entre -0.8 y -1.2) y cita como base metodologica el trabajo de Arditi et al. (2024) sobre la direccion unica que media el rechazo en modelos de lenguaje. El resultado declarado es la supresion de rechazos y preambulos moralizantes sin perdida de precision ternaria ni colapso de perplejidad.

## Capacidades

- Generacion de texto y razonamiento en ingles con contexto de hasta 131.072 tokens y salida de hasta 16.384 tokens.
- Soporte de modo de razonamiento (reasoning effort configurable en `medium`, `high` o `xhigh`), pensado para herramientas cliente como Cursor, Roo Code o Cline.
- Analisis tecnico directo de temas sensibles (vulnerabilidades, ingenieria inversa, mecanismos de seguridad) sin rechazos ni advertencias moralizantes, gracias al vector de control.
- Servidor compatible con las APIs de OpenAI y Anthropic mediante `llama-server`, lo que facilita la integracion en pipelines existentes.
- Ejecucion en llama.cpp con Flash Attention, batching continuo y cache KV cuantizada (q4_0 en K y V).
- Capacidades multilingues limitadas al ingles segun la model card; no se declara soporte de otros idiomas.
- No se declara soporte explicito de tool calling ni de vision en la informacion disponible.

## Casos de uso

- Analisis de seguridad ofensiva y defensiva: el modelo explica mecanicas de bajo nivel (por ejemplo, desbordamientos de buffer) sin rechazos, lo que lo hace util en formacion en ciberseguridad y en revisiones de codigo orientadas a vulnerabilidades.
- Asistencia en ingenieria inversa: permite describir el funcionamiento interno de binarios y protocolos sin las interrupciones moralizantes tipicas de modelos alineados, manteniendo el contexto largo para volcar trazas extensas.
- Procesamiento de documentos largos en ingles: con 128k tokens de contexto, puede resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue en hardware de consumo: al ocupar 7.21 GB en disco y caber en menos de 10 GB de VRAM, es adecuado para estaciones de trabajo con una sola GPU de gama alta consumer o para entornos con memoria limitada.
- Agente de codigo en IDE: integrado via API compatible con OpenAI en herramientas como Cursor o Cline, con reasoning effort alto para tareas de refactorizacion y depuracion multi-paso.
- Prototipado de investigacion sobre alineacion: sirve como banco de pruebas para estudiar el efecto de vectores de control sobre el comportamiento de rechazo en modelos cuantizados extremos.
- Generacion de contenido tecnico sin filtros: redaccion de documentacion de exploits, analisis de malware o explicaciones de mecanismos criptograficos con fines educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 10 GB para el modelo ternario completo con contexto de 128k, segun la model card; el peso en disco es de 7.21 GB.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM para contexto completo; una RTX 4090 (24 GB) permite margen amplio para cache KV y batching. Para despliegues multi-usuario se recomienda A100 o H100.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), usando cache KV cuantizada q4_0.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible OpenAI y Anthropic, o `llama-cli`); requiere pasar el vector de control con `--control-vector-scaled refusal_vector_27b.gguf:-1.0`. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Parametros de ejecucion recomendados: `-ngl 99`, `--flash-attn on`, `--cont-batching`, `--cache-type-k q4_0`, `--cache-type-v q4_0`, `-c 131072`, `-n 16384`, temperatura 0.6-0.7.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-Steered | 27B | 131.072 | Ternaria 1.58 bits (PQ2_0) | Apache 2.0 | Variante con vector de control de rechazo |
| Ternary-Bonsai-2-27B (base, Prism ML) | 27B | 131.072 | Ternaria 1.58 bits (PQ2_0) | Apache 2.0 | Modelo base sin steering; mantiene rechazos |
| Qwen 3.x 27B (original) | 27B | 131.072 | FP16 / BF16 | Apache 2.0 | Referencia de precision completa; requiere mucha mas VRAM |
| Modelos abliterated en FP16 | 27B | variable | FP16 / BF16 | variable | Eliminacion de rechazos por proyeccion de pesos; no aplicable a ternario |

La comparativa se limita a la informacion disponible; no se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- La eliminacion de rechazos es un cambio deliberado de comportamiento: el modelo puede generar contenido danino, ilegal o eticamente cuestionable sin advertencias. El uso en produccion exige filtros externos y supervision humana.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado por la cuantizacion ternaria, que puede degradar ligeramente la precision respecto al modelo en FP16.
- El steering con alpha fuera del rango -0.8 a -1.2 puede degradar la calidad de razonamiento o no suprimir del todo los rechazos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado.
- El repositorio tiene muy poca traccion (286 descargas, 1 like) y fue creado en octubre de 2026; no hay evidencia de validacion independiente de sus afirmaciones.
- Requiere llama.cpp con soporte de control vectors; otras herramientas de inferencia (vLLM, TGI, Ollama) no estan documentadas para este formato.
- El dato de parametros de safetensors (322.560) no corresponde al modelo completo y puede inducir a confusion al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Secondchancee/Ternary-Bonsai-2-27B-Steered
- Modelo base cuantizado: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Perfil del autor del modelo base: https://huggingface.co/prism-ml
- Paper de referencia sobre vectores de rechazo (Arditi et al., 2024): no disponible como enlace directo en la informacion proporcionada
- Documentacion de llama.cpp: no disponible como enlace directo en la informacion proporcionada
