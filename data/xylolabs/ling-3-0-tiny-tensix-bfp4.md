# Xylolabs/Ling-3.0-tiny-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tensix-BFP4 es una cuantización del modelo base inclusionAI/Ling-3.0-tiny (7.893.392.800 parámetros) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El resultado es un checkpoint de aproximadamente 4,79 GB empaquetados que reduce el peso original en BF16 (15,79 GB) a un formato de coma flotante por bloques de 4 bits (bfloat4_b) aplicado selectivamente a las proyecciones KDA y MLA, MLP denso, expertos y LM head, manteniendo el resto en bf16 o float32.

La relevancia de esta ficha es doble: por un lado documenta el modelo Ling-3.0-tiny en su variante híbrida bailing_hybrid, y por otro describe un artefacto de despliegue específico para hardware no-GPU, un nicho creciente en inferencia de bajo consumo. La cuantización se valida con una divergencia KL media de 0,0903 frente a BF16 sobre 16.276 posiciones de texto en inglés y coreano, frente a 0,0670 de la referencia Q4_K_M de llama.cpp.

El modelo está pensado para generación de texto, con licencia MIT heredada del modelo base y con la advertencia de que el código de modelado original mantiene cabecera Apache-2.0. El repo incluye scripts de empaquetado y verificación (pack_tensix.py, verify_grid.py) y una configuración quant4.json que describe el formato por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (bailing_hybrid) con atención KDA y MLA |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) selectivo; resto bf16/float32 |
| Idiomas soportados | no disponible (validación KL en inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para Tensix; no GGUF nativo) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura híbrida etiquetada como bailing_hybrid, que combina mecanismos de atención KDA (kernelized/dense attention, según nomenclatura del autor) y MLA (multi-head latent attention), junto con MLP denso y capas de expertos. El checkpoint cuantizado conserva la estructura de capas del original y aplica bfloat4_b a las proyecciones KDA y MLA, al MLP denso, a los expertos y al LM head, dejando el resto de tensores en bf16 o float32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de este artefacto es el empaquetado en coma flotante por bloques (block floating point) orientado a las unidades Tensix, con un mapeo explícito de cabezas en q_b_proj y kv_a_proj_with_mqa para las capas 3, 7, 11, 15, 19 y 23, que requiere reordenar las filas rotatorias en pares pares/impares. Este detalle de empaquetado es crítico para que la inferencia en ttnn sea numéricamente equivalente a la versión de referencia.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (idiomas usados en la validación KL); cobertura multilingüe adicional no confirmada.
- Razonamiento y respuesta conversacional mediante plantilla de chat (chat template) incluida en el tokenizador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible.
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal, con empaquetado verificado por script.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el checkpoint está empaquetado específicamente para Wormhole y Blackhole, por lo que se usaría en servidores con NPU Tensix donde no se quiere depender de GPU NVIDIA; el script pack_tensix.py genera los tensores en formato bfloat4_b listos para ttnn.
- Inferencia de bajo consumo en borde: con 4,79 GB empaquetados y cuantización de 4 bits, el modelo cabe en memorias de aceleradores de gama media y permite servir generación de texto en entornos con restricciones térmicas o energéticas.
- Evaluación de cuantizaciones: investigadores pueden comparar la divergencia KL de BFP4 (0,0903) frente a Q4_K_M (0,0670) sobre WikiText-2 y Wikipedia coreana para decidir qué formato usar en producción.
- Prototipado con transformers: el quickstart permite cargar el modelo en GPU con trust_remote_code=True y Transformers 4.57.1 para validar respuestas antes de portar a Tensix.
- Generación de texto asistida en coreano e inglés: la validación KL cubre ambos idiomas, por lo que es adecuado para asistentes de redacción en esos mercados.
- Investigación en arquitecturas híbridas: al conservar KDA y MLA, sirve para estudiar el comportamiento de atención híbrida bajo cuantización agresiva.
- Integración en pipelines de CI para verificación numérica: verify_grid.py permite comprobar que el empaquetado Tensix reproduce fielmente los tensores originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de calidad es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 (Tensix) | 4,794 | 0,0903 |
| BF16 (original) | 15,79 | 0 |
| Q4_K_M (llama.cpp) | 4,824 | 0,0670 |

La KL se midió sobre 16.276 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM estimada: el checkpoint empaquetado ocupa 4,79 GB; en GPU con transformers se carga en bf16 y requiere aproximadamente 16 GB de VRAM para los pesos más activaciones.
- GPU recomendadas: para la ruta transformers, A100, H100 o RTX 4090 con 24 GB o más; para la ruta Tensix, aceleradores Wormhole o Blackhole.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización adicional; no se garantiza en GPUs de 8 GB.
- Opciones de despliegue: ttnn/tt-metal para Tensix; transformers 4.57.1 con flash-linear-attention 0.4.2 y trust_remote_code=True para GPU; llama.cpp solo mediante la referencia Q4_K_M del modelo base, no con este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tensix-BFP4 | 7,89 B | no disponible | safetensors BFP4 | MIT | Hugging Face, 197 descargas |
| Ling-3.0-tiny (BF16) | 7,89 B | no disponible | safetensors bf16 | MIT | Hugging Face (inclusionAI) |
| Ling-3.0-tiny Q4_K_M | 7,89 B | no disponible | GGUF | MIT | llama.cpp |

La comparación con otros modelos de 7-8 B de la misma categoría (por ejemplo, Llama 3.1 8B o Qwen2.5 7B) no está disponible en la información proporcionada, ya que no se han publicado benchmarks de tareas para este checkpoint.

## Limitaciones y advertencias

- No se han publicado evaluaciones de tareas (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en razonamiento, código o matemáticas es desconocido.
- La divergencia KL de 0,0903 es superior a la de Q4_K_M (0,0670); el autor la acepta dentro de un límite de 1,5 veces la referencia, pero implica mayor degradación que la cuantización de llama.cpp.
- La validación cubre solo inglés y coreano; el comportamiento en castellano u otros idiomas no está verificado.
- El checkpoint está empaquetado para Tensix; usarlo en GPU requiere el código original con trust_remote_code=True y dependencias CUDA/FLA específicas, lo que añade fragilidad en producción.
- El empaquetado de q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23 exige un reordenamiento rotatorio concreto; una implementación incorrecta produce salidas silenciosamente erróneas.
- La licencia es MIT, pero el archivo de modelado original conserva cabecera Apache-2.0; conviene revisar LICENSE-CODE y NOTICE antes de redistribution.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El modelo base tiene 7,89 B de parámetros; no es adecuado para tareas que requieran contexto muy largo si el original no lo soporta (longitud no confirmada).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Revisión del modelo base citada: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
