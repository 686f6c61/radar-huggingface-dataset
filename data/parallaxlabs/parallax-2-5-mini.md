# parallaxlabs/parallax-2.5-mini

## Resumen

Parallax 2.5 Mini es un modelo de 4.326.350.848 parametros (~4,3B) desarrollado por Parallax Labs, publicado como checkpoint preview de la familia Parallax 2.6 Mini. Se construye sobre el modelo base Qwen/Qwen3.5-4B mediante un ajuste LoRA en 16 bits y se distribuye unicamente en formato GGUF para su uso con llama.cpp y runtimes compatibles. Su pipeline declarado es image-text-to-text, aunque la model card no detalla capacidades de vision en el checkpoint distribuido.

El modelo hereda de Qwen3.5 una arquitectura hibrida Gated DeltaNet + atencion completa, lo que combina capas de atencion lineal eficiente con capas de atencion completa clasica. El entrenamiento se realizo con LoRA de rango 16 durante una unica epoca (1.552 pasos) con longitud maxima de 8.192 tokens y tasa de aprendizaje 1e-4 con scheduler coseno.

Es relevante ahora porque ofrece un checkpoint ligero, con licencia Apache 2.0, disponible en cuantizaciones desde 2,02 GB hasta 8,67 GB, pensado para ejecutarse en GPUs de consumo de 4-8 GB de VRAM. El autor lo describe como un modelo con razonamiento "estilo Claude" y etiquetas think, orientado a tareas de razonamiento y conversacion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion completa (transformer con capas de atencion lineal) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en entrenamiento; el ejemplo de llama-server usa --ctx-size 32768 |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, que emplea una arquitectura hibrida de Gated DeltaNet (mecanismo de atencion lineal con estado recurrente controlado por compuertas) combinada con capas de atencion completa. Esta mezcla reduce el coste computacional y de memoria en contextos largos respecto a un transformer puramente de atencion cuadratica, manteniendo la calidad de recuperacion de informacion a traves de las capas de atencion completa.

El ajuste se realizo con LoRA en 16 bits (r=16, alpha=16) durante 1 epoca y 1.552 pasos, con max_length=8192, learning rate 1e-4, scheduler coseno, 75 pasos de warmup y optimizador adamw_8bit. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla ninguna innovacion adicional (decodificacion especulativa, atencion dispersa, etc.) mas alla de la propia arquitectura heredada del base.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Modo de razonamiento con etiquetas think: el modelo emite bloques de razonamiento antes de la respuesta final.
- Razonamiento matematico y logica multi-paso, con advertencia del autor sobre posibles bucles en el bloque de razonamiento.
- Generacion de codigo (capacidad heredada del base, sin benchmarks publicados en la informacion disponible).
- Pipeline declarado image-text-to-text, lo que sugiere soporte multimodal de imagen y texto, aunque la model card no documenta detalles ni ejemplos de uso con imagenes.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno con contexto de hasta 32K tokens configurado en llama-server, adecuado para despliegues en estaciones de trabajo con GPU de 6-8 GB.
- Razonamiento matemático asistido: con las etiquetas think activadas y los parametros de muestreo recomendados (temperature 0.6, top-p 0.95, top-k 20, repeat-penalty 1.05), es util para resolver problemas de logica y aritmetica de dificultad media en local.
- Prototipado rapido de aplicaciones de IA en portatiles: la cuantizacion Q4_K_M (2,82 GB) permite ejecutar el modelo en GPUs consumer de 4-6 GB (por ejemplo RTX 3050, RTX 4060) con llama.cpp u Ollama.
- Generacion de codigo en entornos sin conexion: al ser un modelo local sin dependencias de API, sirve para autocompletado y explicacion de codigo en entornos con requisitos de privacidad.
- Evaluacion de arquitecturas hibridas DeltaNet: investigadores pueden usar este checkpoint para estudiar el comportamiento de la mezcla Gated DeltaNet + atencion completa en tareas de razonamiento con presupuestos reducidos de VRAM.
- Base para fine-tuning adicional: al estar bajo Apache 2.0 y distribuirse en BF16 GGUF, puede servir como punto de partida para ajustes LoRA en dominios especificos en ingles.
- Despliegue en edge con cuantizacion Q2_K (2,02 GB): escenarios con memoria muy limitada donde se acepta una perdida notable de calidad a cambio de caber en dispositivos de 2-3 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K 2,02 GB; Q3_K_M 2,35 GB; Q4_K_M 2,82 GB; Q5_K_M 3,18 GB; Q6_K 3,56 GB; Q8_0 4,61 GB; BF16 8,67 GB.
- GPU recomendadas: el autor indica Q8_0 para 8 GB o mas de VRAM, Q6_K para 6-8 GB, Q5_K_M para 6 GB, Q4_K_M para 4-6 GB. No se mencionan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas de 4-8 GB (por ejemplo RTX 3050, RTX 3060, RTX 4060, RTX 4060 Ti) segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y runtimes compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput: no disponibles. El ejemplo de llama-server usa -ngl 99 para descargar todas las capas en GPU y --ctx-size 32768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Parallax 2.5 Mini | 4,3B | 8.192 (entrenamiento); 32.768 en ejemplo | Apache 2.0 | GGUF | Hibrido Gated DeltaNet + atencion completa, solo ingles |
| Qwen/Qwen3.5-4B (modelo base) | ~4B | no disponible | no disponible | no disponible | Modelo base del que deriva Parallax 2.5 Mini |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Bucles de razonamiento: el autor advierte de que, en problemas complejos de matematicas o logica multi-paso, el modelo puede quedarse repitiendo frases de meta-razonamiento dentro del bloque think. Se mitiga con --repeat-penalty 1.05 y/o --presence-penalty 0.2.
- Techo de 4B parametros: como otros modelos de este tamano, puede alucinar hechos poco conocidos y tiene dificultades con bases de codigo grandes y multi-archivo.
- Sobreacostamiento de tokens de razonamiento: los prompts que activan el bloque think generan entre unos cientos y un par de miles de tokens de razonamiento antes de la respuesta final, lo que incrementa la latencia y el coste.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Estado preview: se trata de un checkpoint preview de Parallax 2.6 Mini, por lo que puede contener comportamientos no definitivos.
- Capacidad multimodal no verificada: aunque el pipeline es image-text-to-text, la model card no documenta el uso con imagenes ni incluye proyector o archivos adicionales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que conviene revisar antes de produccion.
- Cuantizaciones muy agresivas (Q2_K): el propio autor advierte de una perdida significativa de inteligencia.

## Enlaces

- Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.5-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
