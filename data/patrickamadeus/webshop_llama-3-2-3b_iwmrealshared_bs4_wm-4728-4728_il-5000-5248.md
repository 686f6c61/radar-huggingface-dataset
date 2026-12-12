# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5000.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint de investigación correspondiente al paso 5.000 de un entrenamiento planificado de 5.248 pasos, dentro de un experimento denominado "imagined-experience" (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run NR_RUN=srrwsabreal, brazo IWM). El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegación y compra en entornos web simulados), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de 3.606.752.256 parámetros (aproximadamente 3,2B en convención de Llama 3.2), con licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 7,2 GB e incluye únicamente los pesos, no el estado del optimizador; el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de investigación del autor: no tiene descargas ni likes, no declara pipeline ni idiomas soportados, y no publica resultados de benchmarks. Es un artefacto reproducible de un experimento de aprendizaje por experiencia imaginada, útil para quien quiera replicar o auditar dicho entrenamiento, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo declara) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con normalización RMSNorm, atención con RoPE y GQA (grouped-query attention) en su configuración original. El fine-tune no modifica la arquitectura: los 3.606.752.256 parámetros coinciden con los del base y el repositorio solo contiene pesos en safetensors.

El entrenamiento se realizó sobre un schedule de 5.248 pasos con batch size 4 (según el sufijo `bs4` del nombre) y este checkpoint corresponde al paso 5.000, es decir, al 95,3 % del plan. El identificador incluye las etiquetas `IWMrealshared`, `WM.4728.4728` e `IL.5000.5248`, que apuntan a un brazo experimental (IWM) con memoria de trabajo compartida y ventanas de datos concretas, dentro del proyecto "imagined-experience". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, que son la fuente fiable para reproducir el entrenamiento.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Instrucciones multi-turno y seguimiento de formato de chat del modelo base.
- Capacidad potencial para tareas de agente en entornos web (WebShop), sugerida por el nombre del modelo, aunque no documentada en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el base lo soporta parcialmente, pero no se confirma en este fine-tune).
- Capacidades multilingües: no disponibles (el base cubre ocho idiomas oficiales, pero este checkpoint no lo declara).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el pipeline del repositorio imagined-experience para replicar el paso 5.000 y comparar con el estado final del entrenamiento.
- Auditoría de fine-tunes: inspeccionar los pesos y el directorio `resume/` para verificar hashes de dataset y configuración antes de reutilizar el modelo en un estudio.
- Evaluación de agentes en WebShop: usar el modelo como política para tareas de navegación y compra simulada, comprobando si el ajuste mejora frente al base en ese dominio.
- Baseline académico: emplearlo como punto de comparación en estudios sobre aprendizaje por experiencia imaginada, dado que el nombre codifica el brazo experimental y el paso.
- Prototipado de asistentes conversacionales de bajo coste: al tener 3,2B parámetros, puede ejecutarse en una GPU de consumo para pruebas internas de diálogo, siempre que se acepte la falta de benchmarks.
- Fine-tuning posterior: servir como punto de partida para nuevos ajustes dentro del mismo proyecto, ya que conserva la licencia Llama 3.2 y el formato safetensors estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: unos 7,2 GB solo para pesos, más overhead de activaciones y KV cache (aproximadamente 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones para el tamaño de 3,2B, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran para fp16 en contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16; en 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF (no se publican GGUF en el repo); transformers con safetensors es la vía directa.
- Latencia y throughput: no disponibles; al ser un modelo de 3,2B, en una RTX 4090 se espera un throughput del orden de decenas de tokens por segundo en fp16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5000.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.752.896 (3,2B) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3.085.938.688 (3,1B) | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.821.000.000 (3,8B) | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia MIT |

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que se desconoce si el fine-tune mejora o degrada las capacidades del base.
- El checkpoint corresponde al paso 5.000 de 5.248, no al estado final del entrenamiento; puede estar a medio converger.
- El modelo no declara idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos de 3,2B, agravado por la falta de evaluación.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del base Llama 3.2.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue en producción.
- El repositorio solo contiene pesos y `resume/`; no hay tokenizer, configuración de generación ni pipeline declarados, lo que complica el uso directo.
- No hay garantía de soporte ni mantenimiento: 0 descargas y 0 likes indican un artefacto puramente experimental.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
