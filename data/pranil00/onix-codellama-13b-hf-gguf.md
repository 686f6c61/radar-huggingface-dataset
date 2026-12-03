# pranil00/ONIX-CodeLlama-13b-hf-GGUF

## Resumen

ONIX-CodeLlama-13b-hf-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo base CodeLlama-13b-hf de Meta, publicada por el usuario pranil00 bajo la etiqueta de comunidad "ONIX". No se trata de un modelo nuevo ni de un fine-tuning: es una conversión de pesos del CodeLlama original de 13.016.028.160 parámetros a un formato optimizado para inferencia local con llama.cpp y Ollama.

El interés de esta publicación es práctico: ofrece un artefacto de 7,33 GB que permite ejecutar un modelo de código de 13B en hardware de consumo, algo inviable con los pesos originales en fp16 (unos 26 GB). El autor indica que la conversión se realizó en Apple Silicon con Metal y que los tensores fueron verificados mediante llama.cpp.

La relevancia es limitada pero concreta: para desarrolladores que quieran probar CodeLlama-13b en local sin infraestructura GPU de datacenter, este GGUF es un atajo. Ahora bien, al no haber fine-tuning ni modificación del modelo base, todas las capacidades y limitaciones son las de CodeLlama-13b-hf original, y la licencia declarada (Apache 2.0) debe contrastarse con la licencia real del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de CodeLlama-13b-hf) |
| Parametros totales | 13.016.028.160 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (CodeLlama-13b-hf soporta hasta 16k tokens en su variante original, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada por el autor; ver advertencias) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de CodeLlama-13b-hf: un transformer decoder-only denso de 13B parámetros desarrollado por Meta a partir de Llama 2, con entrenamiento adicional sobre corpus de código y capacidad de infilling. Esta publicación no aporta ningún entrenamiento propio: es una cuantización post-entrenamiento a Q4_K_M mediante llama.cpp, un esquema de cuantización de bloques con escalas de 4 bits y mezcla de precisión en determinadas capas (de ahí el sufijo K_M).

No hay información en la model card sobre el proceso exacto de conversión más allá de la mención a Apple Silicon Metal y a la verificación de tensores. Tampoco se documentan datos de entrenamiento, composición del dataset, RLHF ni DPO, porque corresponden al modelo base y no se reproducen aquí. La innovación técnica de esta ficha es exclusivamente la cuantización: reduce el peso de 26 GB aproximados en fp16 a 7,33 GB, con la pérdida de calidad típica de Q4_K_M (habitualmente pequeña en modelos de código, pero no medida en esta publicación).

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada de CodeLlama-13b-hf.
- Relleno de código (code infilling), capacidad nativa de la familia CodeLlama.
- Generación de texto general y respuesta a instrucciones básicas.
- Razonamiento sobre código: explicación, refactorización y depuración a nivel conversacional.
- No se documenta soporte de tool calling ni function calling en esta publicación.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües: no disponibles en la información proporcionada (CodeLlama está orientado principalmente a inglés y lenguajes de programación).
- No hay modo thinking, visión ni audio.

## Casos de uso

- Autocompletado de código en el editor: el modelo puede usarse como backend de un plugin tipo Continue o similar mediante llama.cpp u Ollama, aprovechando su capacidad de infilling para sugerencias en línea.
- Asistente de refactorización en local: con 7,33 GB en disco, cabe en un portátil con GPU de consumo y permite iterar sobre fragmentos de código sin enviar propiedad intelectual a la nube.
- Generación de tests unitarios: se le puede pedir que produzca casos de prueba a partir de una función dada, en un flujo de desarrollo con requisitos de privacidad.
- Explicación de código heredado: útil para documentar módulos antiguos en entornos con restricciones de conectividad o compliance.
- Prototipado rápido de scripts: para tareas de automatización y glue code donde no se requiere la precisión de un modelo frontier.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de Q4_K_M frente a fp16 en tareas de código.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido, se puede distribuir en un equipo sin acceso a internet y ejecutar con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB con Q4_K_M (7,33 GB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4 o superiores para inferencia cómoda; también funciona en Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, en tarjetas con 10-12 GB o más (RTX 3080 12GB, RTX 4070 Ti, RTX 4080, RTX 4090). En 8 GB justos puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (el autor documenta `ollama run pranil00/ONIX-CodeLlama-13b-hf-GGUF`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; dependen enteramente del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-CodeLlama-13b-hf-GGUF (esta ficha) | 13B | no disponible | GGUF Q4_K_M | apache-2.0 (declarada) | Hugging Face, 69 descargas |
| CodeLlama-13b-hf (Meta, original) | 13B | hasta 16k (variante original) | safetensors | Llama 2 Community License | Hugging Face oficial |
| Otras cuantizaciones comunitarias de CodeLlama-13b | 13B | variable | GGUF (Q4_K_M, Q5_K_M, etc.) | depende del publicador | TheBloke y otros repositorios |

La comparación relevante es contra el modelo base y contra cuantizaciones alternativas del mismo modelo. Frente al original, esta versión pierde algo de calidad por la cuantización a 4 bits pero gana viabilidad en hardware de consumo. Frente a otras cuantizaciones comunitarias, la diferencia está en la verificación declarada por el autor y en el reducido número de descargas, que implica menor escrutinio de la comunidad.

## Limitaciones y advertencias

- No es un modelo nuevo: todas las limitaciones de CodeLlama-13b-hf aplican sin cambios (sesgos del corpus de entrenamiento, alucinación de APIs y funciones inexistentes, menor rendimiento fuera de inglés y de lenguajes de programación mayoritarios).
- La cuantización Q4_K_M introduce degradación de calidad respecto a fp16, no medida ni documentada en esta publicación.
- Riesgo de alucinación en código: puede generar imports, métodos o firmas de API que no existen; requiere verificación en producción.
- La licencia declarada como apache-2.0 debe contrastarse con la licencia real de CodeLlama-13b-hf de Meta (Llama 2 Community License), que impone restricciones adicionales al uso comercial. No des por sentado Apache 2.0 sin verificar la cadena de licencias.
- El repositorio tiene 69 descargas y 0 likes: escrutinio comunitario mínimo. No hay evidencia independiente de que la conversión sea correcta más allá de la declaración del autor.
- Solo se ofrece una cuantización (Q4_K_M); no hay alternativas de mayor o menor precisión en este repo.
- Idiomas soportados no documentados; el uso en castellano no está garantizado ni evaluado.
- No hay información sobre el contexto máximo efectivo tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-CodeLlama-13b-hf-GGUF
- Modelo base: https://huggingface.co/codellama/CodeLlama-13b-hf
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Paper de CodeLlama: https://arxiv.org/abs/2308.12950
