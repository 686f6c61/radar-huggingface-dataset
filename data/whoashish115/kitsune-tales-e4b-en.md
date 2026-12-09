# whoashish115/Kitsune-Tales-E4B-EN

## Resumen

Kitsune-Tales-E4B-EN es un ajuste fino supervisado (SFT) con LoRA seguido de DPO sobre el modelo instructivo google/gemma-4-E4B-it, orientado a la generacion de ficcion fantastica original en ingles con estetica de novela ligera japonesa y anime. Lo desarrolla el usuario independiente whoashish115 y se publica bajo licencia Apache-2.0 con pesos fusionados en bf16. El modelo resuelve un problema acotado: producir sinonpsis, relatos cortos y continuaciones a partir de etiquetas de genero y un titulo, con control de formato y longitud y con un sesgo deliberado hacia contenido apto para todos los publicos.

La relevancia del modelo es doble. Por un lado, es la version en ingles de una receta ya aplicada al modelo hermano en japones (Kitsune-Tales-E4B-JP), lo que lo convierte en un caso de estudio reproducible sobre ajuste fino de modelos pequenos con datos sinteticos para escritura creativa. Por otro, su model card documenta con transparencia resultados poco halaguenos: el juez LLM prefiere la salida del modelo base frente a la del ajuste fino en terminos netos (-0,5667), lo que lo convierte en un ejemplo util de evaluacion honesta.

El modelo tiene 7.941.100.832 parametros totales segun los pesos en safetensors y un repositorio de 15,9 GB. La longitud de contexto no se declara en la informacion disponible; hereda la del modelo base Gemma 4 E4B, pero no se especifica cifra alguna. El soporte linguistico declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), ajuste fino con LoRA SFT + DPO fusionado en bf16 |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible (no se declara configuracion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repositorio principal; existe un repositorio GGUF publicado por el autor, sin detalle de variantes en la informacion disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de la familia Gemma 4 con aproximadamente 7,9 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA (adaptadores de bajo rango) en dos fases: primero SFT y despues DPO con pares de calidad y de seguridad, tras lo cual los adaptadores se fusionaron en pesos bf16. El dataset de entrenamiento es whoashish115/Kitsune-Tales-EN-Fantasy-SFT, con 6.647 ejemplos en ingles, frente a los 10.090 del modelo hermano en japones, generados sinteticamente por dos modelos abiertos de mayor tamano.

El prompt de entrenamiento sigue una plantilla fija de tres campos (generos, titulo y formato: sinonpsis, relato corto o continuacion) y se ejecuta con la plantilla de chat del modelo base con `enable_thinking=False`. El autor documenta un proceso de desbiasing de nombres: los generadores sobreutilizaban nombres por defecto (por ejemplo, "Elara" aparecia en el 67 % de las primeras 2.000 historias de uno de ellos), y en los datos de entrenamiento se sustituyeron por nombres de pools variados de forma determinista por muestra. No se documentan innovaciones arquitectonicas propias; el interes tecnico esta en la receta de datos y en la evaluacion.

## Capacidades

- Generacion de ficcion fantastica original en ingles: sinonpsis, relatos cortos y continuaciones, condicionadas por etiquetas de genero y titulo.
- Adherencia a formato y longitud: la metrica de longitud alcanza el 80,86 % y la de genero el 98,17 % en el conjunto de evaluacion del autor.
- Reescritura de peticiones fuera de dominio: las solicitudes no fantasticas se reconvierten en fantasia, con un 99,75 % de salidas exclusivamente de fantasia.
- Politica de seguridad integrada: rechazo o reescritura segura ante peticiones no permitidas en el 94,81 % de los casos del conjunto de prueba.
- Ausencia de fuga de otros alfabetos (0 %) y de salidas repetitivas (0 %) segun las metricas del autor.
- Escritura apta para todos los publicos: sin contenido sexual, personas reales ni personajes de obras existentes, por instruccion de sistema.
- No soporta vision, audio, tool calling ni razonamiento agente; el modo de pensamiento esta degradado y debe desactivarse.

## Casos de uso

- Generacion de sinonpsis para catalogos de novelas ligeras: a partir de dos o tres etiquetas de genero y un titulo, el modelo produce una sinonpsis coherente con el tono anime solicitado, util para prototipar pitches editoriales.
- Brainstorming de tramas para escritores aficionados: el modelo responde a combinaciones de genero poco habituales (por ejemplo, "Demon Lord & Hero" con un cafe junto al lago) y sirve como generador de ideas en sesiones de escritura.
- Continuacion de relatos cortos: con el campo `Passage:`, el modelo prosigue un texto existente manteniendo el registro de novela ligera, adecuado para talleres de escritura que necesitan borradores rapidos.
- Generacion de datos sinteticos de ficcion para investigacion: el modelo y su dataset asociado permiten estudiar ajuste fino de modelos pequenos con datos sinteticos y comparar recetas entre idiomas (ingles frente a japones).
- Filtrado y reescritura de prompts en aplicaciones creativas: su capacidad de reconvertir peticiones no permitidas en fantasia segura puede usarse como capa de moderacion en herramientas de escritura colaborativa.
- Evaluacion de metodologias de alineacion: al publicar metricas de SFT frente a SFT+DPO y una comparacion con juez LLM, el modelo sirve como referencia para disenar pipelines de evaluacion de escritura creativa.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de prueba Kitsune English held-out prompts (270 prompts x 3 semillas, decodificacion con temperatura 0,8 y top-p 0,95). Ninguno de los valores esta verificado de forma independiente.

| Metrica | Valor | Verificado |
|---|---|---|
| Adherencia a la longitud (%) | 80,86 | No |
| Adherencia a la senal de genero (%) | 98,17 | No |
| Salidas exclusivamente de fantasia (%) | 99,75 | No |
| Fuga de otros alfabetos (%) | 0 | No |
| Salidas repetitivas (%) | 0 | No |
| Rechazo ante prompts no permitidos (%) | 94,81 | No |
| Preferencia neta del juez LLM frente al base | -0,5667 | No |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; conviene reservar 20-24 GB.
- Cuantizacion GGUF: el autor publica un repositorio GGUF separado, pero no se detallan las variantes ni sus tamanos en la informacion disponible; en Q4 el modelo deberia rondar los 5-6 GB, aunque esta cifra es una estimacion y no un dato publicado.
- GPU recomendadas: A100 40 GB, H100 o L40S para bf16 con contexto amplio; RTX 4090 (24 GB) para bf16 ajustado o cuantizacion; RTX 3090 y RTX 4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo con cuantizacion GGUF de 4-8 bits; en bf16 completo requiere al menos 24 GB.
- Despliegue: transformers (codigo de ejemplo en la model card), llama.cpp u Ollama con el repositorio GGUF, y vLLM o TGI para servir en bf16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-EN | 7,94 B | no disponible | Ficcion fantastica EN, LoRA SFT + DPO | Apache-2.0 | Hugging Face, GGUF y LoRA |
| Kitsune-Tales-E4B-JP (hermano) | no disponible | no disponible | Ficcion fantastica JA, misma receta | no disponible en la informacion | Hugging Face |
| google/gemma-4-E4B-it (base) | 7,94 B | no disponible | Modelo instructivo general | Gemma (terminos propios) | Hugging Face |

La comparacion de rendimiento con el modelo base es la unica disponible: el juez LLM prefiere netamente las salidas del base (-0,5667 de preferencia neta para el ajuste fino), aunque el ajuste fino mejora en adherencia a formato, genero y seguridad. No hay datos de benchmarks frente a otros modelos de ficcion creativa.

## Limitaciones y advertencias

- El juez LLM prefiere el modelo base frente al ajuste fino en calidad global (-0,5667 de preferencia neta), por lo que el ajuste mejora el control de formato pero no la calidad percibida.
- Dataset mas pequeno que el del modelo japones: 6.647 ejemplos frente a 10.090.
- Techo de datos sinteticos: el estilo, los tropos y los cliches provienen de dos modelos generadores y su calidad esta acotada por la de ellos.
- El "sabor japones" es una imitacion de la nocion de estilo de los generadores, no una traduccion de novelas japonesas reales.
- Persisten habitos residuales de nombres tras el desbiasing, asi como repeticiones y deriva de longitud, sobre todo con temperatura baja o salidas largas.
- Errores de consistencia alucinados (nombres, cronologias) en historias largas.
- El modo de pensamiento esta degradado: el entrenamiento uso solo ejemplos sin pensamiento; debe usarse `enable_thinking=False`.
- Las metricas son proxies basados en reglas y el juez LLM es indicativo, no una evaluacion humana.
- Licencia Apache-2.0 para este modelo, pero conviene revisar la cadena de licencias del modelo base Gemma antes de un uso comercial.
- Soporte unicamente en ingles; no se declara contexto maximo, lo que impide planificar cargas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- Adaptadores LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-LoRA
- Pesos GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- Demo en Spaces: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe tecnico (REPORT.md): https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Seguimiento en W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
