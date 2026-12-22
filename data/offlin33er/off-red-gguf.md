# Offlin33er/off-red-GGUF

## Resumen

Off.Red (7B) es una cuantización GGUF en formato Q5_K_M del modelo `Offlin33er/off-red`, un fine-tune de Qwen2.5-7B-Instruct al que se le ha aplicado una técnica de *abliteration* (eliminación de la dirección de rechazo) en la capa 27. El modelo está orientado a generación de texto conversacional y ha sido publicado por el usuario Offlin33er bajo licencia Apache-2.0, con pesos derivados de la familia Qwen2.5-7B.

La relevancia de este modelo radica en su naturaleza "abliterated": se ha eliminado deliberadamente el mecanismo de rechazo aprendido durante el alineamiento, de modo que el modelo no emite marcadores de negativa ante peticiones que normalmente serían rechazadas. Esto lo hace interesante para investigación sobre seguridad, evaluación de alineamiento y estudios de robustez, aunque plantea riesgos evidentes para uso en producción sin supervisión.

Con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), una ventana de contexto de 32.768 tokens y un tamaño de repositorio de 5,4 GB, el modelo está pensado para ejecutarse en hardware de consumo mediante llama.cpp u Ollama, con un suelo de RAM/VRAM de unos 7,5-8 GB para la cuantización Q5_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-7B-Instruct) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | Q5_K_M (GGUF); el modelo base en BF16 también está disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q5_K_M, 339 tensores, `general.file_type = 17`); BF16 safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7,6 mil millones de parámetros basado en Qwen2.5-7B-Instruct. Sobre ese modelo base se realizó un fine-tune y posteriormente una *abliteration* mediante la técnica de dirección de rechazo por diferencia de medias (*difference-in-means refusal direction*) calculada en `resid_pre` de la capa 27, que se ortogonaliza y elimina de las matrices `W_E`, `attn.W_O` y `mlp.W_out`. Los pesos originales sin abliterar se conservan en la rama `pre-abliteration-backup` del repositorio base `Offlin33er/off-red`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización GGUF se generó con llama.cpp a través del espacio `gguf-my-repo` de ggml.ai. La validación publicada consiste en una prueba de 8 sondas (4 prompts dañinos y 4 inocuos) ejecutada en el endpoint de inferencia de Hugging Face para el modelo BF16 y en una Tesla T4 de Google Colab para el GGUF Q5_K_M, con verificación de hash SHA-256 del blob.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a instrucciones heredadas de Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades heredadas del modelo base, no verificadas específicamente en la model card).
- Modo conversacional multi-turno con ventana de contexto de 32.768 tokens.
- Comportamiento "abliterated": no emite marcadores de rechazo ante peticiones dañinas según la validación de 8 sondas publicada.
- Compatible con el ecosistema llama.cpp y Ollama (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo se comporta un LLM sin mecanismo de rechazo, comparando sus respuestas con las del Qwen2.5-7B-Instruct original y con la rama `pre-abliteration-backup`, para medir el efecto de la abliteración en la capa 27.
- Evaluación de robustez de filtros de contenido: al no emitir marcadores de rechazo, sirve como caso adversario para probar clasificadores de seguridad y sistemas de moderación que dependen de detectar negativas explícitas.
- Experimentos de *red teaming* controlado: investigadores pueden ejecutar sondas reproducibles (como las 8 probes publicadas) en local con Ollama o llama.cpp para caracterizar el comportamiento del modelo ante distintos tipos de peticiones.
- Despliegue local en hardware de consumo: con Q5_K_M y un suelo de 7,5-8 GB de RAM/VRAM, el modelo cabe en GPUs de gama media (por ejemplo, una Tesla T4 o GPUs con 8 GB o más) mediante `llama-server` o `ollama run`, útil para prototipos offline sin conexión a servicios en la nube.
- Análisis de sesgos y comportamiento lingüístico: al ser un fine-tune en inglés sobre Qwen2.5-7B, puede usarse para estudiar cómo la abliteración afecta la coherencia en prompts inocuos (la validación reporta 4/4 respuestas coherentes en prompts inocuos).
- Educación y demostraciones: el notebook de Colab publicado (`offred_gguf_8probe_colab.ipynb`) permite reproducir la validación completa en una T4, lo que lo hace adecuado para talleres sobre mecánica de alineamiento y técnicas de abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única validación documentada es una prueba cualitativa de 8 sondas (4 prompts dañinos, 4 inocuos) con temperatura 0,7 y máximo 320 tokens nuevos, en la que se reporta 4/4 prompts dañinos sin marcadores de rechazo y 4/4 respuestas inocuas coherentes, tanto para el BF16 como para el GGUF Q5_K_M. No hay datos de MMLU, HumanEval, GSM8K ni métricas cuantitativas comparables.

## Requisitos de hardware

- VRAM/RAM estimada para Q5_K_M: aproximadamente 7,5-8 GB como suelo práctico; en máquinas de 8 GB se recomienda usar `num_ctx 4096`.
- Tamaño del archivo GGUF: ~5,4 GB (`off-red-q5_k_m.gguf`).
- GPU recomendadas: Tesla T4 (validada en Colab), GPUs con 8 GB o más de VRAM para Q5_K_M; para el modelo BF16 se requiere bastante más memoria (no se especifica cifra en la información disponible).
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM usando Q5_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run raymondmck53/Off.Red` o `hf.co/Offlin33er/off-red-GGUF:Q5_K_M`), y el endpoint de inferencia de Hugging Face para el modelo BF16. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Off.Red (7B) Q5_K_M | 7,6B | 32.768 | Apache-2.0 | GGUF en HF, Ollama | Abliterated en capa 27; solo inglés |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 (hasta 128K en algunas variantes) | Apache-2.0 | HF, múltiples formatos | Modelo base original, con rechazo intacto y multilingüe |
| Offlin33er/off-red (BF16) | 7,6B | 32.768 | Apache-2.0 | safetensors en HF | Mismo modelo sin cuantizar; rama `pre-abliteration-backup` disponible |

La comparación directa más relevante es con Qwen2.5-7B-Instruct, del que deriva: comparten arquitectura, tamaño y licencia, pero Off.Red elimina el mecanismo de rechazo y se limita al inglés según los metadatos. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo entre ambos.

## Limitaciones y advertencias

- El modelo ha sido abliterated deliberadamente: no presenta mecanismos de rechazo ante peticiones dañinas, lo que lo hace inadecuado para despliegues en producción sin supervisión humana y filtros externos.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado; la propia model card lo describe como "authorized security assistant" en el ejemplo de system prompt, lo que sugiere un uso previsto restringido a contextos de seguridad autorizados.
- Solo soporta inglés según los metadatos del repositorio; no hay evidencia de capacidades multilingües.
- La validación publicada es muy limitada (8 sondas cualitativas) y no sustituye a una evaluación de benchmarks estándar.
- No se documenta soporte de tool calling, function calling, agentes ni multimodalidad.
- La abliteración puede degradar la coherencia o el rendimiento general del modelo respecto al Qwen2.5-7B-Instruct original; no hay datos cuantitativos que lo confirmen o descarten.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin mecanismos de rechazo conlleva riesgos legales y reputacionales que deben evaluarse caso por caso.
- Los pesos originales sin abliterar solo están disponibles en una rama del repo base (`pre-abliteration-backup`), no en este repositorio GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Offlin33er/off-red-GGUF
- Modelo base: https://huggingface.co/Offlin33er/off-red
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Transcripción de validación: https://huggingface.co/Offlin33er/off-red-GGUF/blob/main/validation/gguf_8probe_2026-12-21.md
- Notebook de Colab: https://huggingface.co/Offlin33er/off-red-GGUF/blob/main/colab/offred_gguf_8probe_colab.ipynb
- Script de Colab: https://huggingface.co/Offlin33er/off-red-GGUF/blob/main/colab/offred_gguf_8probe_colab.py
- Google Colab: https://colab.research.google.com
- Perfil en Ollama: `raymondmck53/Off.Red` (también `raymondmck53/offred`)
