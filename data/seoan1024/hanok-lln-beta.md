# seoan1024/Hanok-LLN-Beta

## Resumen

Hanok-LLN-Beta es un modelo de lenguaje de 1.000 millones de parametros desarrollado por el autor independiente seoan1024 dentro del proyecto Hanok LLM, una pila modular de investigacion centrada en el idioma coreano. Se trata de un transformer decoder-only nativo en PyTorch con 33 capas, dimension oculta de 1.280, 10 cabezas de atencion y embeddings atados, entrenado sobre un conjunto de datos coreanos que abarca texto web educativo, Wikipedia, GSM8K traducido al coreano, conversaciones y datos de instrucciones.

El modelo se publica en estado beta y, segun su propia model card, ha completado aproximadamente el 50 por ciento de la carga de entrenamiento prevista. El autor advierte explicitamente de que puede producir salidas repetitivas, frases rotas, respuestas inexactas y calidad inestable, y lo restringe a fines de prueba y experimentacion, no para produccion.

Su relevancia actual es la de un artefacto de investigacion abierto: un stack completo y auditable (modelo, datos, entrenamiento, inferencia, evaluacion y exportacion) para quien quiera estudiar o reproducir el entrenamiento de un LLM coreano de escala pequena, con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, SwiGLU, pre-norm, embeddings atados, KV cache) |
| Parametros totales | 1.000.000.000 (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens por defecto en entrenamiento, inferencia y exportacion; tabla RoPE de 4.096 en el constructor directo del modelo |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se menciona exportacion a GGUF para llama.cpp y Ollama) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo); exportacion a bundle Llama de Transformers, GGUF y Ollama |

Otros datos tecnicos: 33 bloques, dimension oculta 1.280, 10 cabezas de atencion, dimension de cabeza 128, intermedio SwiGLU 5.881, vocabulario 30.004, epsilon de RMSNorm 1e-6, theta de RoPE 10.000. Tamano del repositorio: 4,0 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only escrito en PyTorch nativo, con normalizacion RMSNorm en estilo pre-norm, codificacion posicional rotatoria RoPE con theta de 10.000, activacion SwiGLU en la capa feed-forward y pesos de embedding y de salida atados. El modelo soporta KV cache por capa y esta disenado para un flujo de trabajo local en Windows 11 con CUDA 12.x.

El entrenamiento sigue un esquema pretrain y posterior SFT (supervised fine-tuning) con enmascaramiento de solo respuesta, acumulacion de gradientes, schedule coseno y reanudacion desde checkpoint. Los datos declarados son eliceai/korean-webtext-edu, wikimedia/wikipedia, kuotient/gsm8k-ko, BCCard/gemma-4-31B-korean-on-policy-150k, beomi/KoAlpaca-v1.1a y mkd-chanwoo/aihub_conversation. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que solo se ha completado cerca del 50 por ciento de la carga de entrenamiento objetivo.

## Capacidades

- Generacion de texto en coreano: el modelo esta orientado de forma nativa al idioma coreano, no como capacidad secundaria.
- Razonamiento aritmetico basico: incluye gsm8k-ko en el entrenamiento, lo que sugiere entrenamiento sobre problemas matematicos de primaria traducidos.
- Instrucciones y conversacion: los datasets KoAlpaca y aihub_conversation apuntan a capacidad de seguir instrucciones y mantener dialogos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible; el estado beta y la calidad inestable lo hacen desaconsejable.
- Capacidades multilingues: limitadas al coreano segun la model card; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia con KV cache y muestreo configurable (temperatura, top-k, top-p, penalizacion por repeticion).

## Casos de uso

- Investigacion sobre entrenamiento de LLMs coreanos: el stack permite inspeccionar y modificar cada subsistema (datos, entrenamiento, evaluacion, exportacion) de forma independiente, lo que lo hace util como banco de pruebas academico.
- Reproduccion de pipelines de preentrenamiento y SFT: sirve para validar recetas de enmascaramiento de solo respuesta, schedules cosenos y reanudacion de checkpoints en un modelo de 1B ejecutable en hardware modesto.
- Evaluacion comparativa de tokenizadores coreanos: con un vocabulario de 30.004 y datos coreanos, permite estudiar el efecto del tokenizador en la perplejidad y en tareas de eleccion multiple.
- Pruebas de exportacion a GGUF y Ollama: el proyecto incluye comandos de exportacion a llama.cpp y Ollama, util para validar cadenas de despliegue local con modelos pequenos.
- Generacion de texto experimental en coreano: para analisis de salidas repetitivas, roturas de frase y estabilidad, siempre en entornos de prueba.
- Docencia y demostraciones de arquitectura transformer: la configuracion explicita (33 capas, 1.280 ocultas, 10 cabezas, SwiGLU 5.881) facilita explicar el dimensionado de un modelo de 1B con embeddings atados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de regresion de eleccion multiple en coreano reproducible y calculo de perplejidad como parte del stack, pero no se aportan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) el modelo de 1B ocupa aproximadamente 4 GB de pesos; en fp16/bf16 unos 2 GB; en cuantizacion de 8 bits alrededor de 1 GB y en 4 bits en torno a 0,5-0,7 GB, mas overhead de KV cache y activaciones (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto de 1.024 tokens; A100, H100 o RTX 4090 para entrenamiento y evaluacion a mayor escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: carga nativa de `.pth` en PyTorch, bundle Llama de Transformers, llama.cpp mediante GGUF y Ollama mediante creacion de modelo. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Hanok-LLN-Beta | 1B | 1.024 (por defecto) | MIT | Beta, ~50% de entrenamiento | Coreano nativo, stack de investigacion |
| Modelos coreanos de ~1B de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria; los datos de rendimiento del modelo no se han publicado.

## Limitaciones y advertencias

- Modelo en estado beta con aproximadamente el 50 por ciento del entrenamiento completado: el propio autor advierte de salidas repetitivas, frases rotas, respuestas inexactas y calidad inestable.
- No apto para produccion ni para despliegue en entornos reales segun la model card.
- Riesgo elevado de alucinacion y de respuestas incorrectas, especialmente fuera del dominio de los datos de entrenamiento.
- Contexto efectivo limitado a 1.024 tokens en la configuracion por defecto, aunque la tabla RoPE admita 4.096 en el constructor directo.
- Cobertura linguistica restringida al coreano; no se declaran capacidades en castellano ni en otros idiomas.
- Sesgos desconocidos: no se documenta analisis de sesgos ni de datos de alineacion.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero el estado beta y la falta de garantias hacen desaconsejable cualquier uso en produccion.
- Sin datos publicados de benchmarks, por lo que no es posible verificar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seoan1024/Hanok-LLN-Beta
- Repositorio del proyecto: https://github.com/seoan1024/Hanok-LLM.git
- Repositorio de investigacion base: https://github.com/seoan1024/Korean-llm.git
