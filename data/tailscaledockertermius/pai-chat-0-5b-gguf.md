# TailscaleDockerTermius/pai-chat-0.5b-GGUF

## Resumen

`pai-chat-0.5b-GGUF` es un modelo de generacion de texto en formato GGUF derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante ajuste fino con LoRA y posterior fusion y conversion con llama.cpp, publicado por el usuario TailscaleDockerTermius. Forma parte de la familia "Pai small models", un conjunto de modelos pequenos pensados para ejecutarse en un telefono movil (PocketPal / llama.cpp), entrenados en una instancia gratuita de Colab con GPU T4.

El modelo esta orientado a conversacion y generacion de codigo en ingles, con licencia Apache 2.0 y una ventana de contexto heredada de la arquitectura Qwen2.5 (hasta 32.768 tokens en el modelo base, aunque la model card no lo explicita). Su relevancia es limitada: el propio autor documenta que el rendimiento es equivalente al del modelo base sin ajustar y que, en la variante de 0,5B, el ajuste fino incluso degrada la precision respecto al original.

Se trata, por tanto, de un experimento reproducible de ajuste fino de bajo coste mas que de un modelo con mejoras medibles frente a Qwen2.5-1.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con ajuste LoRA fusionado |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el base Qwen2.5 soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero de 379 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal completa, normalizacion RMSNorm y atencion con query/key/value biases, segun la familia Qwen2.5. El autor parte de ese checkpoint y aplica LoRA con rango r=16 y tasa de aprendizaje 2e-4 sobre 10.000 conversaciones de smoltalk, durante 625 pasos, para la variante de chat de 0,5B; las variantes de 1,5B (chat v2 y code) usan LoRA r=8, lr 1e-4 y 5.000 conversaciones de smoltalk (312 pasos) o 3.600 problemas de Python de Magicoder-OSS-Instruct (299 pasos), respectivamente. Tras el ajuste, el adaptador se fusiona con los pesos base y se convierte a GGUF con llama.cpp.

No se documenta uso de RLHF, DPO ni datos adicionales de preentrenamiento; el entrenamiento se limita al ajuste supervisado con LoRA sobre datasets publicos. El autor indica que todo el entrenamiento se realizo en una GPU T4 gratuita de Colab. El prompt format es ChatML de Qwen2.5 (`<|im_start|>system ... <|im_end|>`), y el modelo de codigo se entreno con el mensaje de sistema "You are a helpful coding assistant.".

## Capacidades

- Generacion de texto conversacional en ingles, con formato ChatML compatible con Qwen2.5.
- Generacion de codigo en Python (variante `pai-code-1.5b`), con comentarios mas abundantes que el modelo base.
- Mantenimiento de contexto multi-turno: el autor verifica una prueba de memoria de dos turnos ("My name is Pai and I live in Bangkok" -> "What is my name, and which city do I live in?"), que el modelo supera.
- Ejecucion local en dispositivos moviles mediante llama.cpp / PocketPal.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues limitadas al ingles segun la etiqueta `language: [en]`.

## Casos de uso

- Asistente conversacional offline en movil: el fichero Q4_K_M de 379 MB cabe en memoria de un telefono y se ejecuta con PocketPal o llama.cpp, permitiendo un chatbot local sin conexion para consultas basicas en ingles.
- Prototipado rapido de pipelines de chat: al usar el mismo formato ChatML que Qwen2.5, se puede sustituir por el modelo base en cualquier integracion existente sin cambiar el codigo de prompt.
- Generacion de fragmentos de codigo Python en entornos sin GPU: la variante `pai-code-1.5b` (940 MB) produce funciones pequenas (factorial, invertir cadenas, fizzbuzz) que el autor valida ejecutandolas, con 10/10 aciertos en su harness de pruebas.
- Educacion y demostraciones de ajuste fino: el repositorio incluye los scripts (`v2_run.py`, `v2_compare.py`, `code_run.py`, `code_test.py`, `code_test2.py`) para reproducir el entrenamiento LoRA y las evaluaciones en una T4 gratuita.
- Evaluacion comparativa de cuantizacion: util para medir el impacto de Q4_K_M frente al modelo base en tareas de chat y codigo en hardware limitado.
- Filtrado y clasificacion de texto corto en ingles: tareas de resumen o reescritura de mensajes en aplicaciones locales donde no se requiere precision alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente pruebas cualitativas y un harness propio:

| Prueba | Resultado | Comparacion con Qwen2.5 base |
|---|---|---|
| Chat v1 (0.5B), 5 preguntas | Inventa cifra de poblacion de Paris; explica mal el cielo azul | Peor que el base, que responde correctamente |
| Chat v2 (1.5B), 5 preguntas + memoria 2 turnos | Empata con el base; supera la prueba de memoria | Sin ganancia de precision; algo mas verboso |
| Code (1.5B), 10 problemas Python ejecutados | 10/10 aciertos | Identico al base en el mismo harness; codigo mas comentado |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB para el fichero Q4_K_M de 379 MB (0.5B) y 0,9-1,1 GB para el de 940 MB (1.5B), incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM; el autor lo disena para ejecucion en CPU en moviles (PocketPal), por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp, PocketPal, Ollama (importando el GGUF), y servidores compatibles con la API de llama.cpp; no se documenta soporte de vLLM ni TGI para GGUF.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pai-chat-0.5b-GGUF | 494 M | No disponible (base: 32.768) | Equivalente o peor que Qwen2.5-0.5B | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Mejor precision que la variante ajustada segun el autor | Apache 2.0 | Hugging Face (safetensors, GGUF oficiales) |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 | Igual o mejor que pai-chat-1.5b v2 | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.240 M | 128.000 | Superior en benchmarks publicos | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias

- El autor reconoce explicitamente que no hay mejora medible frente al modelo base Qwen2.5-1.5B-Instruct; en la variante 0.5B el ajuste empeora la precision (alucina cifras y explicaciones).
- Riesgo de alucinacion documentado: el modelo 0.5B inventa datos de poblacion y explica mal fenomenos fisicos basicos.
- Ventana de contexto no documentada en la model card; se asume la del modelo base, pero no esta verificada tras el ajuste.
- Solo ingles: no hay soporte multilingue declarado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0 permisiva para uso comercial, pero al derivar de Qwen2.5 conviene revisar las condiciones del modelo base.
- Entrenado con datasets publicos (smoltalk, Magicoder-OSS-Instruct) sin filtrado documentado; pueden persistir sesgos de esos corpus.
- El nombre del repositorio (`pai-chat-0.5b-GGUF`) no coincide con el modelo base declarado (`Qwen2.5-1.5B-Instruct`), lo que puede generar confusion al seleccionar el fichero correcto.

## Enlaces

- Hugging Face: https://huggingface.co/TailscaleDockerTermius/pai-chat-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PocketPal (app movil para GGUF): no disponible en la informacion proporcionada
- Dataset smoltalk: no disponible en la informacion proporcionada
- Dataset Magicoder-OSS-Instruct: no disponible en la informacion proporcionada
