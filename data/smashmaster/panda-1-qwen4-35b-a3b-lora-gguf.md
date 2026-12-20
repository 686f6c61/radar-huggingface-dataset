# smashmaster/Panda-1-Qwen4-35B-A3B-LoRA-GGUF

## Resumen

Panda-1-Qwen4-35B-A3B-LoRA-GGUF es una conversión no oficial a formato GGUF de los adaptadores LoRA del modelo Panda-1, un fine-tune desarrollado por Bambooed / Panda Models sobre el modelo base Qwen/Qwen4-35B-A3B. El repositorio, publicado por el usuario smashmaster, no contiene pesos completos del modelo, sino únicamente los adaptadores LoRA en tres precisiones (F32, BF16 y Q8_0) empaquetados para su uso con llama.cpp sobre una base Qwen4-35B-A3B en GGUF.

La relevancia de esta ficha radica en que documenta un caso de conversión comunitaria de adaptadores LoRA a GGUF, un formato cada vez más habitual para ejecutar fine-tunes en hardware de consumo mediante llama.cpp. El autor advierte explícitamente de que la conversión a GGUF no constituye una validación de la calidad del modelo subyacente, y que solo se ha comprobado la estructura de tensores y una prueba de humo en CPU con un stub del modelo base.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE (Mezcla de Expertos) de la familia Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador. La información disponible no incluye la model card original de Panda-1 ni detalles de entrenamiento, por lo que muchos campos de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del base Qwen/Qwen4-35B-A3B); el repositorio contiene adaptadores LoRA, no el modelo completo |
| Parametros totales | 35B en el modelo base (según nomenclatura del ID); los adaptadores LoRA suman 413,5 MiB en F32, 206,8 MiB en BF16 y 109,9 MiB en Q8_0 |
| Parametros activos | ~3B en el modelo base (según nomenclatura "A3B" del ID); no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores LoRA en F32, BF16 y Q8_0; el base debe usarse en GGUF compatible (probado estructuralmente contra UD-IQ4_XS y UD-Q4_K_XL de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | mit-attribution-panda (MIT con atribución obligatoria a Panda Models y enlace al repo oficial); aplica además la licencia del base Qwen4-35B-A3B |
| Formato de pesos | GGUF (adaptadores LoRA para llama.cpp); el base no se incluye |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino adaptadores LoRA (Low-Rank Adaptation) empaquetados en formato GGUF para su carga con llama.cpp mediante el flag `--lora`. Los adaptadores están alineados con el layout de proyecciones fusionadas de Unsloth, lo que significa que están pensados para funcionar con las versiones GGUF de Qwen4-35B-A3B publicadas por Unsloth (concretamente se validó estructuralmente contra UD-IQ4_XS y UD-Q4_K_XL). El adaptador F32 es el validado originalmente; BF16 y Q8_0 se derivaron de él y pasaron una prueba de ejecución en CPU en llama.cpp b13093 con un stub disperso del modelo base.

No se dispone de información sobre la arquitectura interna del base Qwen4-35B-A3B más allá de lo que sugiere su nombre (MoE con ~35B parámetros totales y ~3B activos). Tampoco hay datos sobre el dataset de entrenamiento de Panda-1, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO u otras. La model card original de Panda-1 (enlazada en el README) no está incluida en la información proporcionada.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp (pipeline text-generation).
- Aplicación de adaptadores LoRA sobre el base Qwen4-35B-A3B mediante el flag `--lora` de llama.cpp.
- Capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas en la información disponible (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, etc. no confirmados).
- No se documentan capacidades específicas del fine-tune Panda-1 (ni vision, ni audio, ni thinking mode, ni tool calling).
- Compatibilidad estructural verificada con las cuantizaciones GGUF de Unsloth para el base; no se ha validado la inferencia completa ni la compatibilidad con CUDA.

## Casos de uso

- Evaluación de fine-tunes comunitarios en local: desarrolladores que quieran probar el efecto de los adaptadores Panda-1 sobre Qwen4-35B-A3B en un entorno llama.cpp sin descargar pesos completos del fine-tune, cargando el base GGUF de Unsloth y el adaptador con `--lora`.
- Integración en pipelines de llama.cpp existentes: al ser un adaptador LoRA en GGUF, puede añadirse a un flujo de inferencia ya montado con Qwen4-35B-A3B sin cambiar el modelo base, siempre que se use una cuantización compatible (UD-IQ4_XS o UD-Q4_K_XL).
- Investigación sobre adaptadores LoRA en formato GGUF: el repositorio sirve como referencia técnica para estudiar cómo se empaquetan adaptadores LoRA (F32, BF16, Q8_0) para llama.cpp con layout de proyecciones fusionadas de Unsloth.
- Despliegue en hardware de consumo: al no requerir pesos adicionales más allá del base GGUF cuantizado, el adaptador añade solo entre ~110 MiB (Q8_0) y ~414 MiB (F32) de VRAM/RAM sobre el modelo base, lo que facilita probar el fine-tune en GPUs de consumo con llama.cpp.
- Pruebas de concepto de atribución y licencia: el repositorio incluye un ejemplo de licencia MIT con atribución obligatoria (mit-attribution-panda), útil como referencia para proyectos que necesiten cumplir requisitos de atribución en modelos derivados.
- Validación estructural de adaptadores: el autor documenta el proceso de verificación de nombres y formas de tensores contra cuantizaciones concretas, lo que puede servir como plantilla para otros desarrolladores que conviertan LoRA a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la conversión a GGUF no es evidencia de que el modelo subyacente sea bueno, y que solo se realizó una prueba de humo en CPU con un stub del base, sin evaluar la calidad de las salidas ni la inferencia completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio solo contiene adaptadores LoRA (110-414 MiB), por lo que el requisito real depende del base Qwen4-35B-A3B en GGUF elegido (UD-IQ4_XS o UD-Q4_K_XL según la validación estructural).
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado. Depende de la cuantización del base Qwen4-35B-A3B (35B parámetros totales, ~3B activos), que no se detalla en la información disponible.
- Opciones de despliegue: llama.cpp (probado en b13093 en CPU con stub del base); no se ha validado CUDA ni otros runners (vLLM, TGI, Ollama no mencionados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Panda-1-Qwen4-35B-A3B-LoRA-GGUF (este repo) | Adaptadores LoRA sobre base de 35B (MoE, ~3B activos) | no disponible | mit-attribution-panda + licencia Qwen | Hugging Face (421 descargas) | Conversión no oficial; solo adaptadores, base no incluido |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | Qwen license | Hugging Face (oficial) | Modelo base; sin fine-tune Panda-1 |
| Panda-1 (aicodeking2/panda-1) | no disponible | no disponible | mit-attribution-panda | Hugging Face | Repositorio oficial del fine-tune original; pesos completos presumiblemente |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales, ~3B activos | no disponible | Qwen license | Hugging Face | Base GGUF compatible con estos adaptadores (UD-IQ4_XS, UD-Q4_K_XL) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos del modelo: solo adaptadores LoRA. Requiere descargar por separado una base Qwen4-35B-A3B en GGUF compatible.
- La conversión a GGUF no valida la calidad del modelo; el autor lo advierte explícitamente.
- Solo se ha probado la estructura de tensores contra UD-IQ4_XS y UD-Q4_K_XL de Unsloth; otras cuantizaciones o layouts del base no están validados.
- La inferencia completa no se ha validado; solo una prueba de humo en CPU en llama.cpp b13093 con un stub disperso del base.
- No se ha validado compatibilidad con CUDA.
- La licencia mit-attribution-panda exige atribución visible al modelo Panda y enlace a https://huggingface.co/aicodeking2/panda-1 y https://bambooed.ai en cualquier producto, API, demo, benchmark, paper o derivado que use el modelo.
- Aplica además la licencia del base Qwen/Qwen4-35B-A3B; donde la licencia upstream sea más restrictiva, prevalecen sus términos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Repositorio con 0 likes y 421 descargas; sin señales de validación comunitaria.
- Fecha de creación y actualización en 2026 (según metadatos), lo que sugiere un modelo muy reciente o con metadatos no convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smashmaster/Panda-1-Qwen4-35B-A3B-LoRA-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oficial de Panda-1: https://huggingface.co/aicodeking2/panda-1
- Revisión upstream citada: https://huggingface.co/aicodeking2/panda-1/tree/5c8076646722bac74cc8b2102dad97a77ceb6309
- Sitio web de Bambooed: https://bambooed.ai
- Base GGUF compatible (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
