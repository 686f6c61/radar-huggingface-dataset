# singhabhishekkk/Qwen3.5-4B-OptiQ-matched-GGUF

## Resumen

Qwen3.5-4B-OptiQ-matched-GGUF es una conversión a GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario singhabhishekkk dentro del proyecto Apprentice. No se trata de un modelo entrenado desde cero, sino de un artefacto de compatibilidad: reproduce en llama.cpp el estado de pesos del cuantizado MLX mlx-community/Qwen3.5-4B-OptiQ-4bit, de modo que los adaptadores LoRA entrenados contra esa versión de MLX respondan de forma equivalente al ejecutarse en llama.cpp.

El problema que resuelve es concreto y medible: las diferencias de cuantización entre el modelo base MLX de 4 bits y los GGUF habituales degradaban la fidelidad de los adaptadores. Según el autor, en 653 filas de extracción de recibos, un adaptador sobre este archivo produjo el mismo JSON que MLX en el 97,7 % de las filas, frente al 87,9 % con el archivo Q4_K_M estándar.

Es relevante porque permite entrenar y ajustar adaptadores en un entorno MLX (Apple Silicon) y desplegarlos después con llama.cpp en servidores Linux o GPU sin reentrenar. El modelo base tiene 4.326.350.848 parámetros y el repositorio ocupa 4,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; el repo declara tensores attn_qkv/attn_gate y ssm_beta/ssm_alpha, lo que sugiere componentes de atención y de tipo SSM) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El autor no describe la arquitectura interna del modelo base; solo documenta el proceso de conversión. Los pesos provienen de Qwen/Qwen3.5-4B, salvo las matrices cuantizadas, que se dequantizaron exactamente desde el modelo MLX OptiQ-4bit (rev. 4d4b423e71999777417dd587f429c9ad06e15dc0) con mlx.core.dequantize en bf16. El resultado se convirtió con convert_hf_to_gguf.py de llama.cpp manteniendo separados los tensores attn_qkv/attn_gate y ssm_beta/ssm_alpha para que los adaptadores puedan cargarse, y se almacenó en Q8_0.

La innovación técnica es de ingeniería de cuantización más que de modelado: la dequantización exacta de las matrices del cuantizado 4-bit y su reempaquetado en Q8_0 elimina el desajuste numérico entre el entorno de entrenamiento (MLX) y el de inferencia (llama.cpp). Los scripts empleados están en el repositorio de Apprentice, en spike3/matched_base.py y spike3/cloud/convert_unfused.py. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Conversación: el repo está etiquetado como conversational y compatible con endpoints.
- Carga de adaptadores LoRA en llama.cpp mediante el parámetro --lora de llama-server.
- Fidelidad numérica frente a MLX para adaptadores ajustados sobre Qwen3.5-4B-OptiQ-4bit (97,7 % de igualdad de salida JSON en la prueba del autor).
- Extracción estructurada: el caso de validación documentado es extracción de campos de recibos en JSON.
- Inferencia local con llama.cpp en CPU o GPU.
- Generación de texto, razonamiento, código, matemáticas, tool calling o capacidades multimodales: no disponibles como datos verificables en la información proporcionada; el repo no los documenta.

## Casos de uso

- Despliegue de adaptadores LoRA entrenados en MLX: se entrena el adaptador con Qwen3.5-4B-OptiQ-4bit en Apple Silicon y se sirve con llama-server -m Qwen3.5-4B-OptiQ-matched-Q8_0.gguf --lora adaptador.gguf, manteniendo la misma salida que en MLX (97,7 % de coincidencia JSON en la validación del autor).
- Extracción de recibos y documentos contables: el caso validado por el autor es la extracción de campos en JSON sobre 653 filas; el modelo sirve como base para un adaptador de extracción de datos con salida estructurada.
- Inferencia local sin GPU dedicada: al ser un GGUF Q8_0 de ~4,6 GB, se puede ejecutar con llama-server o llama-cli en estaciones de trabajo con 8-16 GB de RAM y CPU, sin depender de CUDA ni de MLX.
- Cadena de CI para evaluar adaptadores: permite ejecutar en Linux una verificación de regresión automática del adaptador (comparando su salida JSON frente a la referencia de MLX) antes de publicarlo.
- Servicio de chat conversacional modesto: el endpoint compatible de llama-server expone una API tipo chat con el modelo base (sin --lora) para prototipos internos de baja concurrencia.
- Portabilidad de flujos de trabajo entre Apple Silicon y servidores Linux: el equipo puede desarrollar en macOS y desplegar en un contenedor con llama.cpp sin recalibrar ni reentrenar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación aportado por el autor es la coincidencia de salida de un adaptador frente a MLX:

| Metrica | Qwen3.5-4B-OptiQ-matched (Q8_0) | Q4_K_M estandar |
|---|---|---|
| Coincidencia JSON con MLX (653 filas de recibos) | 97,7 % | 87,9 % |

## Requisitos de hardware

- Tamaño del archivo: ~4,6 GB en Q8_0 (el repo completo ocupa 4,6 GB). Con eso, la VRAM mínima para cargar pesos en GPU es de aproximadamente 5-6 GB, más la memoria del contexto y la caché KV.
- GPU recomendadas: no disponible la recomendación del autor; por tamaño, cualquier GPU con 8 GB o más de VRAM puede cargar el archivo (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; en GPU con 6 GB sería necesario algún offload parcial a CPU.
- CPU: inferencia viable con llama.cpp en CPU con 8-16 GB de RAM, con velocidad limitada por el ancho de banda de memoria.
- Opciones de despliegue: llama-server y llama-cli (documentados por el autor), llama.cpp en general; vLLM, Ollama y TGI no están documentados para este archivo.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-OptiQ-matched-GGUF | 4.326.350.848 | no disponible | Apache-2.0 | GGUF Q8_0 | Dequantizado exacto desde OptiQ-4bit; fidelidad de LoRA frente a MLX |
| mlx-community/Qwen3.5-4B-OptiQ-4bit | no disponible | no disponible | no disponible | safetensors (MLX) | Entorno de entrenamiento de referencia; 4 bits; requiere Apple Silicon |
| Qwen/Qwen3.5-4B | 4.326.350.848 | no disponible | Apache-2.0 | safetensors | Modelo original; pesos sin reempaquetar para llama.cpp |
| Archivo GGUF Q4_K_M de Qwen3.5-4B | 4.326.350.848 | no disponible | Apache-2.0 | GGUF Q4_K_M | Menor tamaño; el autor reporta 87,9 % de coincidencia JSON frente al 97,7 % de pasado |

## Limitaciones y advertencias

- Solo se publica la cuantización Q8_0; no hay versiones Q4_K_M, Q5_K_M ni otras en este repositorio.
- La validación (97,7 % frente a 87,9 %) procede de una única tarea, extracción de recibos, con 653 filas; no hay garantías de fidelidad equivalente en otras tareas o dominios.
- El modelo se distribuye como artefacto de conversión: el autor no aporta datos sobre sesgos, alucinación ni capacidades del modelo base.
- No se documentan idiomas soportados ni longitud de contexto en la reposición; deben consultarse en la ficha de Qwen/Qwen3.5-4B.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos; los adaptadores LoRA añadidos por el usuario tienen su propia licencia.
- El repositorio tiene 337 descargas y 0 likes, y no hay pipeline declarado; su madurez de producción no está verificada por terceros.
- Los tensores attn_qkv/attn_gate y ssm_beta/ssm_alpha se mantienen separados a propósito; fundirlos o reconvertirlos rompería la carga de adaptadores.
- El autor recomienda verificar el sha256 contra la exportación de Apprentice (_gguf_bundle.BASE_GGUF) antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/singhabhishekkk/Qwen3.5-4B-OptiQ-matched-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo MLX de referencia: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- GitHub del autor: https://github.com/singhabhishekkk
- LinkedIn del autor: https://www.linkedin.com/in/singhabhishek2308
- Apprentice: https://runapprentice.com
