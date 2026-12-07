# smt-shakib/Poton-v1-135M

## Resumen

Poton-v1-135M es un modelo de lenguaje pequeno (SLM) de tipo decoder-only con 136.179.456 parametros, desarrollado desde cero por MD Shakib Mojumder Shuvon (smt-shakib) en el marco de la iniciativa independiente Project Galaxies. No parte de pesos preentrenados ni de destilacion: se inicializa de forma aleatoria y se entrena integramente en GPU NVIDIA Tesla T4, lo que lo convierte en una validacion practica de un stack completo de preentrenamiento y postentrenamiento con recursos economicos.

El modelo resuelve el problema del sobredimensionamiento en tareas cotidianas: enrutado de intenciones, resumenes cortos, borradores rapidos o conversacion ligera no justifican clusters de datacenter. Con unos 272 MB en FP16 y capacidad de ejecucion en CPU a 20-25 tokens por segundo, Poton-v1 esta disenado para despliegue en el borde (edge AI) y hardware de consumo.

Tecnicamente combina atencion de consultas agrupadas (GQA) con atencion local/global intercalada, activacion SwiGLU, embeddings rotatorios (RoPE) y optimizacion hibrida Muon + AdamW con planificacion Warmup-Stable-Decay (WSD). Se distribuye bajo licencia Apache 2.0 en formato SafeTensors con codigo de modelado propio, y esta entrenado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, atencion local/global intercalada, SwiGLU y RoPE |
| Parametros totales | 136.179.456 (136,18 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en SafeTensors; FP16 y FP32 documentados para inferencia) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ~272 MB) |

## Arquitectura y entrenamiento

Poton-v1 es un transformer decoder-only escrito en PyTorch con implementacion propia (archivos `modeling_poton.py` y `configuration_poton.py`, cargables con `trust_remote_code=True`). Incorpora atencion de consultas agrupadas (GQA) con un esquema intercalado de atencion local y global, activacion SwiGLU en las capas feed-forward y embeddings posicionales rotatorios (RoPE). El tokenizer incluye plantilla de chat y un token de parada `<|eot|>` con ID 32004.

El preentrenamiento se realizo desde inicializacion aleatoria sobre FineWeb-Edu, seguido de un ajuste supervisado (SFT) sobre SmolTalk. La optimizacion combina Muon y AdamW de forma hibrida, con planificacion Warmup-Stable-Decay (WSD) y cooldown coseno, ademas de una perdida auxiliar Z-loss. Todo el entrenamiento se ejecuto en GPUs NVIDIA Tesla T4, lo que constituye el eje central de la contribucion: demostrar que un stack de entrenamiento completo es viable en hardware accesible.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat integrada.
- Seguimiento de instrucciones basicas tras el ajuste SFT sobre SmolTalk.
- Respuestas de formato corto: resumenes, borradores, clasificacion ligera de intenciones.
- Ejecucion en CPU y GPU de baja VRAM, apta para entornos de borde.
- Soporte de decodificacion por muestreo con parametros de temperatura, top-p, top-k y penalizacion de repeticion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de intenciones en asistentes: el modelo clasifica y deriva consultas simples (saludos, peticiones de resumen, preguntas frecuentes) sin invocar un modelo mayor, reduciendo coste por consulta.
- Borradores rapidos y resumenes cortos: con 136 M de parametros y 272 MB en FP16, genera textos breves en local para edicion humana posterior.
- Asistente conversacional en el borde: desplegado en CPU a 20-25 tok/s, puede sostener dialogos de turnos cortos en dispositivos sin GPU dedicada.
- Prototipado e investigacion de SLM: sirve como banco de pruebas reproducible para estudiar Muon + AdamW, WSD y Z-loss a escala 136M.
- Filtrado y preprocesado de texto: tareas de clasificacion o generacion de etiquetas en pipelines de datos donde un modelo grande seria desproporcionado.
- Educacion y demostraciones: su tamano y licencia Apache 2.0 permiten usarlo en cursos y talleres sobre entrenamiento de transformers desde cero.
- Componente de respaldo (fallback) en sistemas multi-modelo: atiende peticiones triviales cuando el modelo principal no esta disponible o la latencia es critica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Modelado de lenguaje (base) | FineWeb-Edu, shard de validacion reservado (49k tokens) | Cross-entropy | 2,7791 |
| Modelado de lenguaje (base) | FineWeb-Edu, shard de validacion reservado (49k tokens) | Perplexity | 16,10 |
| Seguimiento de instrucciones (SFT) | SmolTalk, split de validacion reservado | Cross-entropy | 1,4187 |
| Seguimiento de instrucciones (SFT) | SmolTalk, split de validacion reservado | Perplexity | 4,13 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~272 MB en FP16/BF16; ~545 MB de RAM en FP32 sobre CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entreno en NVIDIA Tesla T4.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y en CPUs de escritorio.
- Despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: ~20-25 tokens/s en CPU de escritorio; no se publican cifras de throughput en GPU.
- Parametros de muestreo recomendados: temperatura 0,35-0,45, top_p 0,90, repetition_penalty 1,12, no_repeat_ngram_size 4; evitar decodificacion codiciosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Poton-v1-135M | 136,18 M | no disponible | Apache 2.0 | en | Entrenado desde cero en T4; SFT sobre SmolTalk |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 tokens | Apache 2.0 | en (multilingue parcial) | Referencia de la familia Smol; contexto y datos no confirmados en esta ficha |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | multilingue | Mayor tamano y contexto; requiere mas recursos |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | en | Orden de magnitud superior en parametros |

Nota: los datos de los modelos comparados no provienen de la informacion proporcionada y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Modelo de 136 M de parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas; riesgo elevado de alucinacion.
- La longitud de contexto no esta documentada; no debe asumirse una ventana amplia.
- Propenso a repeticiones si se usa decodificacion codiciosa; el autor recomienda muestreo con penalizacion.
- Los prompts de sistema deben omitirse o mantenerse breves, ya que la mayoria del SFT fue de turnos directos usuario-asistente.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero sin garantias del autor; evaluar en produccion antes de desplegar.
- Version v1 de un proyecto de investigacion independiente, previa a preentrenamientos de mayor horizonte; no recomendada como modelo principal en aplicaciones criticas.

## Enlaces

- Hugging Face: https://huggingface.co/smt-shakib/Poton-v1-135M
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
