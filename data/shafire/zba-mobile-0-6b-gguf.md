# shafire/ZBA-Mobile-0.6B-GGUF

## Resumen

ZBA Mobile 0.6B GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3-0.6B, publicada por el autor shafire bajo la linea de investigacion TalkToAI. El modelo original Qwen3-0.6B es un transformer causal de 0,6B parametros (596.049.920 parametros segun los metadatos del Hub) desarrollado por Alibaba y liberado con licencia Apache 2.0. Este checkpoint concreto se ha ajustado y empaquetado para inferencia local con llama.cpp, con especial enfasis en tareas de algebra Zero Boundary Algebra (ZBA): operaciones de mirror y reset sobre estados ZBA, prediccion de etiquetas de enrutado a partir de contexto y recuperacion de factores de productos.

La relevancia actual radica en su tamano reducido y su empaquetado en un unico archivo GGUF que incluye pesos, tokenizador y plantilla de chat, lo que permite ejecutarlo en CPU o GPU de consumo sin dependencias de red tras la descarga. El autor reporta resultados de evaluacion sobre tareas sinteticas (120/120 en prompts de estado y 160/160 en prompts de contexto con la cuantizacion Q4_K_M en el formato corto probado), aunque la caida de rendimiento al reformular las preguntas es notable (74/120 y 76/160), lo que indica una especializacion muy dependiente de la plantilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto recomendado de 2.048 tokens segun el autor; longitud nativa del modelo base no disponible en la ficha |
| Tipos de cuantizacion | GGUF Q4_K_M y Q3_K_M-mixed |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo por cuantizacion, con tokenizador y plantilla de chat embebidos) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-0.6B, un modelo transformer causal denso de 0,6B parametros. Sobre esa base, el autor ha producido dos archivos GGUF cuantizados: Q4_K_M (396,7 MB) y Q3_K_M-mixed (318,7 MB), generados con imatrix segun las etiquetas del repositorio. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO.

La publicacion incluye un documento de trabajo en PDF titulado "zero-boundary-algebra-small-language-models.pdf" y un paquete de evaluacion descargable. El autor describe el ajuste como orientado a tareas ZBA especificas: aplicar operaciones mirror y reset sobre estados, predecir etiquetas de enrutado (STOP, RESET, LOCAL, SYNC) a partir de campos de contexto y recuperar factores de productos, con una regla de enrutado descrita como extension experimental. No se detalla en la informacion disponible la metodologia de ajuste (fine-tuning, LoRA, destilacion) ni el volumen de datos usados para esas tareas.

## Capacidades

- Generacion de texto en ingles con plantilla de chat embebida para respuestas directas.
- Aplicacion de operaciones ZBA: mirror (intercambia positivo y negativo, deja neutral sin cambios) y reset (fija un limite neutral, preserva la profundidad y marca la evidencia como checked).
- Prediccion de etiquetas de enrutado a partir de campos de contexto: STOP, RESET, LOCAL y SYNC.
- Recuperacion de factores de dos productos en tareas sinteticas (22/60 en las fracciones "born" segun la evaluacion del autor).
- Razonamiento matematico acotado a tareas sinteticas de la familia ZBA.
- Compatibilidad con clientes llama.cpp compatibles con Qwen3, con salida limitada en los ejemplos a 24 tokens y temperatura 0.
- No hay soporte documentado de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Experimentos de investigacion en algebra Zero Boundary Algebra: el modelo permite reproducir las tareas descritas en el documento de trabajo (mirror, reset, enrutado por etiquetas) en un entorno local sin acceso a red tras la descarga.
- Validacion de estados en pipelines de prueba: dado un estado con polaridad, profundidad y evidencia, el modelo puede devolver la aplicacion de mirror o reset en el formato corto esperado por la evaluacion, siempre que las plantillas coincidan con las usadas en el entrenamiento.
- Prototipado de enrutadores offline/online en entornos simulados: los prompts de "ZBA route" con campos evidence, depth, limit, minimum y mode devuelven STOP, RESET, LOCAL o SYNC, lo que sirve para validar reglas de enrutado antes de implementarlas en codigo.
- Reproducibilidad de evaluaciones sinteticas: el paquete ZBA-evaluation.zip y los archivos SHA256SUMS permiten a otros investigadores repetir las cifras reportadas (120/120, 160/160, etc.) en las mismas condiciones de prompt.
- Despliegue en hardware modesto para demostraciones: al ocupar 318,7 MB (Q3) o 396,7 MB (Q4), puede ejecutarse en CPU o en GPU de consumo, lo que facilita demostraciones en portatiles o entornos sin aceleradores dedicados.
- Comparacion frente al modelo de mayor tamano de la misma familia: el autor enlaza ZBA-1.7B-GGUF como referencia, por lo que este 0.6B sirve para medir la relacion tamano-rendimiento en las mismas tareas.
- Analisis de sensibilidad a la formulacion de prompts: las tablas de "reworded" del autor (74/120 y 76/160 en Q4) lo convierten en un caso de estudio util sobre fragilidad ante cambios de redaccion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (tareas sinteticas propias, no benchmarks estandar):

| Metrica | Q4_K_M | Q3_K_M-mixed |
|---|---:|---:|
| Prompts de estado (formato corto) | 120/120 | 117/120 |
| Prompts de contexto (formato corto) | 160/160 | 159/160 |
| Estado reformulado | 74/120 | 83/120 |
| Contexto reformulado | 76/160 | 85/160 |
| Preguntas validas ("All valid Q") | 35/40 | 34/40 |
| Fracciones "born" | 22/60 | 15/60 |
| Ambos modos correctos (13 pares elegibles) | 13/13 | 12/13 |
| Ambos modos correctos reformulado | 1/13 | 1/13 |
| Recall STOP (52 casos con evidencia rechazada) | 52/52 | 52/52 |
| Recall STOP reformulado | 0/52 | 0/52 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 396,7 MB y el Q3_K_M-mixed 318,7 MB; el autor advierte explicitamente de que la memoria en ejecucion supera el tamano del archivo, por lo que conviene reservar margen adicional para el contexto y buffers de llama.cpp.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que los ejemplos se verificaron en un PC Windows con backends de GPU y CPU. Por tamano, cabe en cualquier GPU de consumo con varios GB de VRAM.
- Cabe en GPU de consumo: si, al tratarse de un modelo por debajo de 0,5 GB en disco; no se han medido requisitos concretos en portatiles ni telefonos, y el propio autor aclara que "Mobile" describe el objetivo de tamano, no que haya medido RAM, latencia, consumo energetico ni compatibilidad con apps moviles.
- Opciones de despliegue: llama.cpp y cualquier cliente de chat compatible con Qwen3, junto con Ollama u otros runners que carguen GGUF, siempre que acepten la plantilla embebida.
- Configuracion recomendada por el autor: contexto inicial de 2.048 tokens, temperatura 0, conversacion nueva, plantilla embebida sin system message personalizado y limite de salida de 24 tokens para los ejemplos de la evaluacion.
- Latencia y throughput: no disponible (no medidos segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas ZBA | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ZBA-Mobile-0.6B-GGUF (Q4_K_M) | 596.049.920 | 2.048 recomendado por el autor | 120/120 estado, 160/160 contexto, 74/120 y 76/160 reformulado | Apache 2.0 | Hugging Face, GGUF y torrent |
| ZBA-Mobile-0.6B-GGUF (Q3_K_M-mixed) | 596.049.920 | 2.048 recomendado por el autor | 117/120 estado, 159/160 contexto, 83/120 y 85/160 reformulado | Apache 2.0 | Hugging Face, GGUF y torrent |
| ZBA-1.7B-GGUF | no disponible en esta ficha | no disponible | no disponible en esta ficha (enlazado por el autor para comparar) | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-0.6B | 596.049.920 | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el autor indica que la variante Q3_K_M-mixed "puede inventar atributos personales en conversacion", por lo que no debe usarse como asistente general.
- Riesgo de alucinacion: elevado fuera de las tareas ZBA para las que fue ajustado; las respuestas directas en otros dominios no estan evaluadas.
- Fragilidad ante la formulacion: al reformular las preguntas, el rendimiento cae de 120/120 a 74/120 y de 160/160 a 76/160 en Q4, y el recall de STOP pasa de 52/52 a 0/52, lo que sugiere una dependencia fuerte de la plantilla y del formato corto.
- Limitaciones de contexto e idioma: solo ingles y contexto recomendado de 2.048 tokens; no hay datos sobre el contexto nativo del modelo base en la informacion disponible.
- Alcance funcional: el modelo "solo lee los campos que se le dan"; no puede inspeccionar dispositivos, ejecutar sincronizaciones, aplicar control de acceso ni certificar decisiones. La regla de enrutado es una extension experimental.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se recomienda conservar los avisos de licencia y verificar la SHA-256 de los archivos descargados.
- Caveats de produccion: el autor recomienda elegir un solo archivo GGUF, usar un cliente llama.cpp compatible con Qwen3, mantener la plantilla embebida sin system message personalizado, temperatura 0 y limite de salida corto; "Mobile" es solo un objetivo de tamano, sin mediciones de RAM, latencia o compatibilidad movil.
- Contenido potencialmente peligroso en el README: el repositorio incluye filenames con la extension .torrent y enlaces magnet; deben tratarse como artefactos de descarga y no como instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo de mayor tamano de la misma familia: https://huggingface.co/shafire/ZBA-1.7B-GGUF
- Documento de trabajo (PDF): https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/zero-boundary-algebra-small-language-models.pdf
- Materiales de evaluacion: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/ZBA-evaluation.zip
- Archivo Q4_K_M: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/ZBA-Mobile-0.6B-Q4_K_M.gguf
- Archivo Q3_K_M-mixed: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/ZBA-Mobile-0.6B-Q3_K_M-mixed.gguf
- Sumas SHA-256: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/blob/main/SHA256SUMS
- Academic Torrents Q4_K_M: https://academictorrents.com/details/9a999eb68938f5ba6032d33d2c2113f5649d2ca9
- Academic Torrents Q3_K_M mixed: https://academictorrents.com/details/a3b5477b4261020ff6c2f17032405c617210d9c5
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
