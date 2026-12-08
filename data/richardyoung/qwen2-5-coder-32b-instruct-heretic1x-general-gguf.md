# richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general-GGUF

## Resumen

El modelo `richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general-GGUF` es una cuantización en formato GGUF de una variante "abliterated" (también etiquetada como "heretic" y "uncensored") del modelo Qwen2.5-Coder-32B-Instruct, publicada por el usuario richardyoung en Hugging Face. Se trata, por tanto, de un derivado de tercera parte sobre el modelo base de Alibaba Qwen, no de un modelo original entrenado desde cero. La modificación principal consiste en la eliminación o atenuación de los mecanismos de rechazo (refusals) del modelo instruct original, técnica conocida como abliteration, que actúa sobre las direcciones de activación asociadas a comportamientos de negativa.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-Coder-32B-Instruct original: un transformer denso de aproximadamente 32.760 millones de parámetros (32,76 mil millones), con una ventana de contexto nominal de 32.768 tokens en la familia Qwen2.5 y capacidad de extensión mediante RoPE scaling. La variante GGUF está pensada para inferencia local con llama.cpp, Ollama y otros runners compatibles, e incluye cuantizaciones generadas con imatrix según las etiquetas del repositorio.

Su relevancia es acotada y específica: interesa a investigadores que estudian el comportamiento de modelos tras procesos de abliteration, a desarrolladores que necesitan un modelo de código de 32B ejecutable en hardware de consumo mediante cuantización agresiva, y a quienes requieren un modelo con menor tendencia a rechazar peticiones en entornos controlados. No es un modelo recomendado para producción general sin auditoría previa, y su acceso está restringido en Hugging Face (requiere aceptar condiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-32B-Instruct) |
| Parametros totales | 32.763.876.352 (32,76 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5; no confirmado explícitamente en la información del repo) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (variantes concretas no detalladas en la información disponible) |
| Idiomas soportados | Inglés (según metadatos); el modelo base Qwen2.5 soporta multilingüismo, pero la ficha del derivado solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el modelo base en safetensors está en el repo padre |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-32B-Instruct: un transformer decoder-only denso con atención por ventanas deslizantes combinada con atención completa en determinadas capas, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos entre entrada y salida. El modelo original fue entrenado por Alibaba Qwen sobre un corpus masivo que combina datos de código, texto general y datos matemáticos, con fases de preentrenamiento, ajuste supervisado (SFT) y optimización por preferencias humanas (RLHF/DPO) para alineamiento instruct.

Sobre esa base, el autor richardyoung aplicó un proceso de abliteration (etiquetado como "heretic1x") que modifica los pesos para suprimir la dirección de activación responsable de las negativas del modelo. Este proceso no añade entrenamiento nuevo sustancial: es una intervención sobre pesos existentes. La variante "general" sugiere que el proceso se aplicó buscando preservar capacidades generales además de las de código. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento adicional, la composición exacta del dataset de ajuste ni la metodología concreta de la abliteration (capas intervenidas, vectores calculados, etc.). El repo incluye la referencia arXiv:2612.06691 en sus etiquetas, presumiblemente el paper asociado a la técnica heretic, aunque no se ha verificado su contenido en esta ficha.

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada del Qwen2.5-Coder-32B-Instruct, con buen rendimiento en tareas de completado, refactorización y explicación de código.
- Razonamiento matemático y resolución de problemas paso a paso, con capacidad de mostrar cadenas de razonamiento.
- Generación de texto general y conversación multi-turno.
- Soporte de tool calling / function calling, heredado del formato instruct de Qwen2.5 (formato ChatML con herramientas).
- Capacidad de razonamiento multi-paso y uso en pipelines de agentes, aunque sin garantías específicas tras la abliteration.
- Multilingüismo limitado en la práctica: los metadatos solo declaran inglés, aunque el modelo base soporta varios idiomas.
- Menor tendencia a rechazar peticiones (uncensored), lo que constituye su rasgo diferencial frente al original.
- No se documentan capacidades de visión ni audio en este derivado.

## Casos de uso

- Investigación sobre abliteration: comparar las respuestas del modelo heretic frente al Qwen2.5-Coder-32B-Instruct original para medir el efecto de la intervención sobre pesos en tareas de rechazo, sesgo y calidad.
- Evaluación de robustez y seguridad: usar el modelo como sujeto de pruebas en pipelines de red-teaming para caracterizar qué tipos de peticiones deja de rechazar y con qué calidad responde.
- Asistencia de código en local: desplegar la cuantización GGUF con llama.cpp u Ollama en una estación de trabajo con GPU de consumo para autocompletado y explicación de código sin enviar datos a la nube.
- Generación de código en entornos aislados: integrar el modelo en un pipeline de CI/CD interno para generar tests o documentación, aprovechando que el GGUF permite ejecución offline y con requisitos de memoria moderados.
- Prototipado de agentes de código: usar el soporte de tool calling heredado para construir agentes que editen ficheros, ejecuten comandos y consulten APIs en entornos de desarrollo controlados.
- Experimentación con cuantizaciones imatrix: evaluar la pérdida de calidad de las distintas cuantizaciones GGUF frente al modelo en safetensors para decidir el equilibrio tamaño/calidad en despliegues locales.
- Docencia y demostraciones: mostrar en un aula o laboratorio el comportamiento de un modelo de código de 32B cuantizado, sin depender de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de mediciones propias del derivado heretic (MMLU, HumanEval, GSM8K u otras) ni de comparaciones verificadas frente al Qwen2.5-Coder-32B-Instruct original. Cualquier cifra que se cite para el modelo base no debe atribuirse automáticamente a esta variante abliterated, ya que la intervención sobre pesos puede alterar el rendimiento en tareas de razonamiento y código.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20-22 GB en cuantización Q4_K_M, 26-28 GB en Q5_K_M, 32-34 GB en Q6_K y en torno a 62-66 GB en FP16 (32,76B parámetros × 2 bytes). Estas cifras son estimaciones basadas en el tamaño de parámetros; las cuantizaciones exactas del repo no se detallan en la información disponible.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para FP16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4; configuraciones multi-GPU para cuantizaciones altas.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 (y posiblemente Q5) en GPUs de 24 GB como la RTX 4090 o la RTX 3090, con offloading parcial a RAM si se necesita contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependerán de la cuantización, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general-GGUF | 32,76B | 32.768 (heredado, no confirmado) | Apache 2.0 | GGUF | Derivado abliterated, acceso restringido, solo inglés declarado |
| Qwen2.5-Coder-32B-Instruct (original) | 32,76B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base alineado, con rechazos; benchmarks públicos disponibles |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B (2,4B activos, MoE) | 128.000 | DeepSeek License | safetensors, GGUF | Alternativa MoE más ligera en activos, contexto mucho mayor |
| Codestral-22B | 22B | 32.000 | MNPL (no comercial) | safetensors | Enfocado a código, licencia restrictiva para uso comercial |

La comparación con el original Qwen2.5-Coder-32B-Instruct es la más directa: mismo tamaño y arquitectura, pero el derivado heretic renuncia a parte del alineamiento de seguridad a cambio de menor tasa de rechazos. Frente a alternativas MoE como DeepSeek-Coder-V2-Lite, el modelo heretic es más pesado en cómputo por token pero más simple de desplegar. Codestral-22B queda fuera para uso comercial por licencia.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, lo que puede dar lugar a respuestas a peticiones dañinas, ilegales o éticamente problemáticas; no es apto para exposición directa a usuarios finales sin filtros adicionales.
- Riesgo elevado de alucinación, especialmente en código y matemáticas, agravado por la posible degradación de capacidades tras la intervención sobre pesos.
- Solo se declara inglés en los metadatos; el rendimiento en castellano no está garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 tiene sus propios términos; conviene revisar la licencia del modelo original y la del derivado antes de desplegar.
- El acceso está restringido (gated) en Hugging Face: requiere aceptar condiciones, lo que puede complicar la automatización de descargas en pipelines.
- No hay benchmarks publicados del derivado; no se puede asumir que mantenga el rendimiento del Qwen2.5-Coder-32B-Instruct original.
- La cuantización GGUF introduce pérdida de calidad adicional respecto al modelo en safetensors, especialmente en cuantizaciones bajas.
- El repositorio es de un autor individual, no de un laboratorio consolidado; no hay garantías de mantenimiento ni soporte.
- El contexto nominal de 32.768 tokens no está confirmado explícitamente en la información del repo; verificar antes de asumirlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general-GGUF
- Modelo base del derivado: https://huggingface.co/richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general
- Paper referenciado en etiquetas (arXiv:2612.06691): https://arxiv.org/abs/2612.06691 (referencia incluida en los metadatos del repo; contenido no verificado en esta ficha)
- Modelo original Qwen2.5-Coder-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
