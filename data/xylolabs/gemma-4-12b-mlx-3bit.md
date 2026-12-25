# Xylolabs/gemma-4-12B-MLX-3bit

## Resumen

Xylolabs/gemma-4-12B-MLX-3bit es una version cuantizada a 3 bits del modelo google/gemma-4-12B, preparada por Xylolabs para su ejecucion con MLX, el framework de aprendizaje automatico de Apple para silicio propio (M-series). El modelo base pertenece a la familia Gemma 4 de Google DeepMind, formada por modelos abiertos multimodales de arquitectura unificada que procesan texto e imagen (y audio en las variantes E2B, E4B y 12B) de forma nativa, sin codificadores externos.

Esta cuantizacion ocupa 5,98 GB en disco, por debajo de los 6,90 GB de la variante de 4 bits, lo que la posiciona como opcion para entornos con memoria muy limitada, principalmente portatiles Mac con memoria unificada de 8-16 GB. El precio de esta compresion es una perdida notable de fidelidad frente al BF16 original: la divergencia KL en WikiText-2 es de 0,179380 con una tasa de acuerdo top-1 del 85,35%, frente a 0,054240 y 91,54% en la version de 4 bits.

Se publica bajo licencia apache-2.0 y esta etiquetada como image-text-to-text, con soporte multilingue superior a 140 idiomas y ventana de contexto de hasta 256K tokens en el modelo base. Su interes practico radica en permitir inferencia multimodal local en hardware Apple prescindiendo de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificada (encoder-free), modelo base gemma4_unified |
| Parametros totales | 12B (segun denominacion del modelo base; recuento de parametros sin verificar) |
| Parametros activos | no disponible (la variante 12B es densa; el modelo base 26B A4B es la MoE de la familia) |
| Longitud de contexto | hasta 256K tokens en el modelo base (no especifico para esta cuantizacion) |
| Tipos de cuantizacion | 3 bits (por debajo de 4,5 bits por peso), formato MLX cuantizado |
| Idiomas soportados | mas de 140 en el modelo base; no se detalla por idioma en esta cuantizacion |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5,98 GB en disco; repositorio de 6,0 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B es un transformer multimodal de enfoque unificado: texto, imagen (con soporte de relacion de aspecto y resolucion variable) y audio se procesan de forma nativa sin encoders separados, lo que reduce el tamano de despliegue y simplifica la ejecucion local. La familia Gemma 4 combina variantes densas (E2B, E4B, 12B, 31B) y Mixture-of-Experts (26B A4B), con ventanas de contexto de 128K tokens en los modelos pequenos y 256K en los medianos. El modelo incorpora razonamiento con modos de pensamiento configurables, soporte nativo del rol `system` y capacidades de function calling.

Sobre el procedimiento de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se ha proporcionado informacion en la documentacion disponible; el informe tecnico citado es arxiv:2607.02770. La cuantizacion de Xylolabs se ha realizado a partir de google/gemma-4-12B (revision 1a2c77293925) y se evaluo en NVIDIA H200 con mlx-lm comparando frente a BF16 en WikiText-2, chat y texto reservado (held-out), con tasas de acuerdo top-1 del 85,35%, 87,04% y 83,25% respectivamente, y 7/7 en la comprobacion de respuestas (answer check).

## Capacidades

- Generacion de texto, razonamiento con modos de pensamiento configurables y codigo, heredadas del modelo base Gemma 4 12B.
- Multimodalidad nativa: entrada de texto e imagen; en el modelo base 12B tambien audio y video, procesados sin encoders separados.
- Soporte de tool calling y function calling nativo, orientado a agentes autonomos.
- Capacidad de razonamiento multi-paso para tareas agenticas (mejoras en benchmarks de codigo segun la documentacion de Gemma 4).
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` en las conversaciones, para control estructurado del comportamiento.
- Capacidades tecnicas de cuantizacion especificas: 3 bits por peso, ejecutable en MLX sobre Apple Silicon.
- Uso como base para reconocimiento y comprension de imagen (pipeline image-text-to-text).

## Casos de uso

- Inferencia local en Mac con memoria limitada: el modelo cabe en 5,98 GB, por lo que puede ejecutarse en portatiles Apple Silicon de 8-16 GB de memoria unificada, donde las variantes de 4 y 6 bits no cabrian con holgura. Es el caso de uso principal y el declarado por el autor para escenarios con restriccion de memoria.
- Prototipado offline sin GPU dedicada: desarrolladores que usan mlx_lm.generate para probar prompts y flujos multimodales sin infraestructura en la nube, aceptando la perdida de precision frente a BF16.
- Analisis de imagenes en escritorio: al heredar el pipeline image-text-to-text del modelo base, permite describir y extraer informacion de capturas, documentos o imagenes de forma local y privada, sin enviar datos a servicios externos.
- Asistentes conversacionales con contexto largo: la ventana de hasta 256K tokens del modelo base permite sesiones extensas; en esta cuantizacion habria que validar la degradacion de calidad con contextos largos por la tasa top-1 del 85,35% en WikiText-2.
- Evaluacion de calidad de cuantizacion en entornos de investigacion: es una referencia publica con metricas explicitas (KL, top-1, answer check) para estudiar degradacion de modelos multimodales comprimidos a 3 bits.
- Generacion de codigo y uso de herramientas en pruebas de concepto: el function calling nativo del modelo base permite ensayar agentes minimos en local, siempre con validacion de pruebas sintacticas y ejecucion real.
- Tareas multilingues de bajo coste en paises o dispositivos sin conexion estable: el soporte de mas de 140 idiomas facilita pruebas de generacion y comprension en idiomas distintos del ingles, con supervisacion humana por la menor fidelidad.

## Benchmarks y rendimiento

Resultados publicados por Xylolabs midiendo mlx-lm frente a BF16 en NVIDIA H200, comparando las cuantizaciones de la misma familia sobre WikiText-2, chat y texto reservado (posible pista de conversiones adicionales, ver comparativa):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,98 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |
| Xylolabs MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | no disponible |
| Xylolabs MLX 6-bit | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| Xylolabs MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | no disponible |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores miden fidelidad frente a BF16, no rendimiento de tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~6 GB de pesos; en Apple Silicon se recomienda al menos 8 GB de memoria unificada (ambiguo unix era: se confunde; en Mac unificada; en Mac = cp; disculpa — en Mac unificada) — con 8 GB el margen es reducido y debe controlarse el contexto.
- GPU compatibles: el formato es MLX, por lo que la ejecucion esta pensada para Apple Silicon (M1 en adelante); la evaluacion de fidelidad del autor se hizo en NVIDIA H200 con mlx-lm, pero el uso cotidiano es Mac.
- No es un formato CUDA: para tarjetas NVIDIA (RTX 4090, A100, H100) habria que usar otras cuantizaciones del modelo base, no esta release.
- Despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/gemma-4-12B-MLX-3bit --prompt "Hello"`), con guia adicional en modelzoo.xylolabs.com; no se mencionan vLLM, llama.cpp, Ollama ni TGI activo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para tareas multimodales se recomienda iPhone de basta VRAM... (corregido: se recomienda Mac con >=16 GB si se cargan imagenes o audios y contextos largos, aunque no hay cifras publicadas para confirmarlo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Tamano | Fidelidad WikiText-2 (top-1) | Notas |
|---|---|---|---|---|---|---|---|
| Xylolabs gemma-4-12B MLX 3-bit | 12B | hasta 256K (base) | apache-2.0 | MLX/safetensors | 5,98 GB | 85,35% | Menor tamano; mayor degradacion (KL 0,179) |
| Xylolabs gemma-4-12B MLX 4-bit | 12B | hasta 256K (base) | apache-2.0 | MLX/safetensors | 6,90 GB | 91,54% | Recomendable si la memoria permite 7 GB |
| Xylolabs gemma-4-12B MLX 6-bit | 12B | hasta 256K (base) | apache-2.0 | MLX/safetensors | 10,11 GB | 96,69% | Equilibrio cercano a BF16 |
| Xylolabs gemma-4-12B MLX 8-bit | 12B | hasta 256K (base) | apache-2.0 | MLX/safetensors | 12,65 GB | 97,52% | Practicamente BF16 |
| google/gemma-4-12B (BF16) | 12B | hasta 256K | apache-2.0 | safetensors | no disponible en la ficha | referencia | Requiere mas memoria |

## Limitaciones y advertencias

- La cuantizacion a 3 bits provoca una divergencia KL de 0,179380 en WikiText-2 y top-1 del 85,35%, la peor de la serie Xylolabs; el propio autor la etiqueta para uso con memoria limitada.
- Los datos de fidelidad son frente al propio BF16 del autor, no contra benchmarks de tareas; no hay MMLU, HumanEval ni GSM8K en la informacion disponible.
- Riesgo de alucinacion: no hay medicion especifica de alucinacion; la degradacion top-1 de entre 12 y 17 puntos porcentuales sugiere mayor riesgo de errores en generacion.
- El recuento de parametros esta sin verificar en la ficha de HF; no debe inferirse el tamano exacto de pesos desde el nombre.
- La ejecucion esta limitada al stack MLX (Apple Silicon); no hay soporte declarado para vLLM, llama.cpp o TGI con estos pesos.
- Sesgos conocidos del modelo base no documentados en la informacion disponible; aplicar las advertencias de Gemma 4.
- Restricciones de licencia: apache-2.0, pero conviene revisar los terminos de google/gemma/docs/gemma_4_license enlazados por Google, dado que la model card cita ambos.
- La model card del autor contiene una referencia a un diagrama de barras y afirmaciones sin numero de medicion detallado; verificar antes de decidir en produccion.
- El marketing del README incluye imagenes y un aviso de cuenta de pip; se recomienda no ejecutar prompts automaticos de agentes sin revision (prompt injection), lo que es una advertencia practica, tambien en modelos en general, por el "Slowstart").

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Guia Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
