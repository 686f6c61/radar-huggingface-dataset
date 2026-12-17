# ronke21/rlcl-gemma-2-2b-igbo-s123

## Resumen

`ronke21/rlcl-gemma-2-2b-igbo-s123` es un ajuste fino (fine-tuning) del modelo `google/gemma-2-2b` publicado por el usuario ronke21 en Hugging Face. El identificador y las etiquetas (`rlcl`, `forgetting`, `lora-merged`, `igbo`) sugieren un experimento de aprendizaje continuo o ajuste con regularizacion para mitigar el olvido catastrofico (catastrophic forgetting) al adaptar el modelo al idioma igbo, con LoRA fusionado en los pesos finales.

El modelo conserva la arquitectura y el tamano del Gemma 2 de 2B (2.614.341.888 parametros segun los metadatos del Hub) y se distribuye en formato `safetensors` con la libreria `transformers`. El repositorio ocupa 5.3 GB y esta marcado como acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia es limitada y experimental: no cuenta con descargas ni likes, no declara licencia ni idiomas, y no se ha publicado informacion sobre datos de entrenamiento o evaluacion. Debe considerarse una ficha de caracter exploratorio sobre adaptacion linguistica de bajo coste con modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino con LoRA fusionado |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 2 2B, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles (el ID sugiere igbo y el modelo base cubre varios idiomas, sin detalle) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b`, un transformer decoder-only de 2.6 mil millones de parametros con atencion por ventanas deslizantes y atencion global alternadas, habitual en la familia Gemma 2. Sobre esa base se ha aplicado un ajuste fino mediante LoRA (etiqueta `lora-merged`), cuyos adaptadores se han fusionado en los pesos finales, de modo que la inferencia se realiza con la arquitectura estandar de Gemma 2 sin adaptadores adicionales.

Las etiquetas `rlcl` y `forgetting` apuntan a un metodo de aprendizaje continuo con regularizacion (posiblemente *Replay-based Learning with Continual Learning* o una variante propia del autor) orientado a reducir el olvido de capacidades previas al introducir el idioma igbo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del ajuste. El sufijo `s123` no esta documentado y podria corresponder a una semilla o a una ejecucion concreta.

## Capacidades

- Generacion de texto conversacional en la linea del modelo base Gemma 2 2B.
- Razonamiento basico y respuesta a instrucciones, heredados del ajuste del modelo base.
- Generacion de codigo y matematicas a nivel de modelo de 2B, sin datos especificos publicados.
- Posible soporte mejorado del idioma igbo derivado del ajuste fino, no verificado con benchmarks.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es solo `text-generation`.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Experimentacion academica en aprendizaje continuo: el modelo sirve como punto de partida para reproducir o comparar metodos de mitigacion del olvido catastrofico al adaptar modelos pequenos a nuevos idiomas, evaluando la retencion de capacidades originales frente a la adquisicion de igbo.
- Investigacion linguistica de bajo recurso: permite explorar la calidad de generacion en igbo con un modelo de 2.6B parametros, adecuado para entornos con recursos computacionales limitados y para comparar con modelos multilingues mayores.
- Prototipado de asistentes conversacionales en igbo: su tamano permite desplegarlo en una unica GPU de consumo para pruebas de dialogo multi-turno, siempre que se valide previamente la calidad real del ajuste.
- Evaluacion de tecnicas LoRA fusionadas: al distribuirse con los adaptadores ya fusionados, es util para medir el impacto en latencia y memoria frente a mantener adaptadores separados en pipelines de `transformers` o TGI.
- Base para ajustes posteriores: puede actuar como checkpoint intermedio para continuar el entrenamiento con datos adicionales de igbo u otros idiomas, aprovechando que la arquitectura es identica a Gemma 2 2B.
- Docencia y formacion: ejemplo practico de un flujo completo de fine-tuning con LoRA, fusion de pesos y publicacion en el Hub con acceso restringido, util en cursos de IA aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 5.2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 6 y 8 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 3 GB de pesos; con 4 bits, en torno a 1.5-2 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas para FP16: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 o H100; cualquier GPU con 8 GB o mas es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB si se cuantiza a 4 u 8 bits mediante herramientas externas.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se generan conversiones GGUF, no publicadas en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-2b-igbo-s123 | 2.6B | no disponible | no disponible | Gated en HF | Ajuste experimental a igbo con LoRA fusionado |
| google/gemma-2-2b | 2.6B | 8192 tokens (modelo base) | Gemma Terms of Use | Publico en HF | Modelo base oficial, multilingue general |
| google/gemma-2-2b-it | 2.6B | 8192 tokens (modelo base) | Gemma Terms of Use | Publico en HF | Version instruida oficial del base |
| Modelos multilingues de ~2-3B (p. ej. Qwen2.5-3B) | ~3B | 32K tokens | Apache 2.0 (Qwen2.5) | Publico en HF | Alternativa generalista con licencia permisiva |

La comparativa se basa en datos publicos de los modelos base; no hay benchmarks del ajuste que permitan medir su rendimiento en igbo frente a alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion: no se declaran licencia, idiomas, datos de entrenamiento ni evaluacion, lo que impide verificar el comportamiento real del modelo.
- Riesgo de alucinacion: como cualquier modelo de 2.6B, especialmente tras un ajuste fino sin datos de evaluacion publicados, puede generar contenido incorrecto o inventado en igbo y en otros idiomas.
- Posible olvido catastrofico: aunque las etiquetas indican un enfoque para mitigarlo (`forgetting`), no hay evidencia publicada de que las capacidades originales de Gemma 2 2B se conserven intactas.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base y los del corpus usado en el ajuste, desconocido.
- Restricciones de licencia: la licencia no esta disponible en la ficha; ademas, al derivar de Gemma 2, estan sujetas a las condiciones de uso de Google, y el acceso al repositorio esta restringido (gated), lo que limita su uso comercial sin revision legal.
- Contexto e idiomas: la longitud de contexto efectiva y la cobertura real de idiomas no estan confirmadas; el sufijo `igbo` sugiere foco en ese idioma, pero no se especifica el alcance.
- Reputacion y mantenimiento: 0 descargas y 0 likes, creado y actualizado en noviembre de 2026, sin garantia de soporte o actualizaciones.
- Uso en produccion: no recomendado sin evaluacion propia; es un artefacto de investigacion mas que un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-igbo-s123
- Modelo base: https://huggingface.co/google/gemma-2-2b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
