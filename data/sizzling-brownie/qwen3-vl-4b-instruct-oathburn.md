# Sizzling-Brownie/Qwen3-VL-4B-Instruct-Oathburn

## Resumen

Qwen3-VL-4B-Instruct-Oathburn es una version abliterada (con los mecanismos de rechazo de peticiones suprimidos) del modelo multimodal Qwen3-VL-4B-Instruct desarrollado por el equipo Qwen, publicada por Sizzling-Brownie en formato GGUF. El modelo procesa entradas de texto e imagen y genera texto, apoyandose en un encoder de vision de 24 capas con parches de 16x16 y un decodificador de lenguaje denso de 36 capas y dimension oculta de 2560. El repositorio agrupa cuantizaciones Q4_K_M, Q8_0 y F16, ademas del fichero mmproj necesario para el procesamiento de imagenes con llama.cpp, con un tamano total de 24,6 GB.

La relevancia de esta ficha reside en que documenta una edicion dirigida sobre un modelo de 4.022 millones de pesos que elimina las negativas de seguridad mediante una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation) aplicada sobre las capas 18 a 35 de `attn.o_proj` y `mlp.down_proj`. Segun la evaluacion del autor, las negativas en un conjunto de 100 prompts pasan de 97 en el modelo base a 4 en esta version, con una divergencia KL de primer token de 0,0267 y una puntuacion GSM8K de 93 frente a 92 del base en las mismas 100 preguntas. No se realizo ningun entrenamiento nuevo.

La licencia es Apache 2.0, heredada del modelo base, y el unico idioma declarado en los metadatos es el ingles. Es un artefacto experimental con 2 descargas y 0 likes en el momento de la consulta, orientado a quienes necesitan un modelo de vision-lenguaje pequeno sin filtros de seguridad y son conscientes de que deben anadir su propia capa de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL densa (decodificador de lenguaje de 36 capas + encoder de vision de 24 capas, parche de 16x16) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (modelo denso) |
| Dimension oculta | 2560 |
| Cabezas de atencion | 20 |
| Longitud de contexto | no disponible en la model card (los ejemplos usan `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (2,50 GB), Q8_0 (4,28 GB), F16 (8,05 GB); mmproj en F16 (0,84 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Repo | 24,6 GB |
| Libreria | gguf |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer denso multimodal con dos componentes: un encoder de vision de 24 capas que procesa imagenes con parches de 16 pixeles y un decodificador de lenguaje de 36 capas, dimension oculta 2560 y 20 cabezas de atencion. La modificacion se realiza exclusivamente en el decodificador de lenguaje y no afecta al encoder de vision ni al proyector multimodal (mmproj), que se distribuye aparte.

El ajuste emplea la tecnica Arbitrary-Rank Ablation (ARA) implementada con Oathburn 2.2.0rc2, un fork de Heretic, y se ejecutaron 60 ensayos. El ensayo seleccionado (el 56) aplica la ablacion sobre las capas 18 a 35, con un peso de preservacion de comportamiento benigno de 0,9404, un peso de direccionamiento de comportamiento no deseado de 0,0003, un peso de sobrecorreccion relativo de 0,9977 y un numero de vecinos de 2. Los vectores de direccion se extrajeron de 400 prompts de `mlabonne/harmless_alpaca` y 400 prompts de `mlabonne/harmful_behaviors`. No hubo entrenamiento adicional ni ajuste fino: los pesos resultan de intervenciones sobre las matrices `attn.o_proj` y `mlp.down_proj`.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de texto e imagenes (requiere el fichero mmproj en F16).
- Resolucion de problemas matematicos y aritmeticos con calidad comparable al modelo base segun GSM8K.
- Comprension de imagenes: descripcion de fotos, lectura de texto en imagenes y respuesta a preguntas visuales (verificada solo mediante muestras puntuales por el autor).
- Conversacion multi-turno en formato instructivo.
- El modelo base Qwen3-VL-4B-Instruct dispone de modo de razonamiento con etiquetas think; las evaluaciones publicadas se realizaron con dicho modo desactivado, por lo que no hay datos sobre su comportamiento activado tras la edicion.
- No hay datos sobre soporte de tool calling, function calling ni uso en agentes tras la edicion de abliteracion.

## Casos de uso

- Moderacion interna y evaluacion de robustez: el mantenimiento de una divergencia KL de solo 0,0267 en el primer token sugiere una alteracion acotada de la distribucion, util para estudiar como responde un modelo multimodal sin filtros de rechazo frente a entradas adversarias en laboratorio.
- Clasificacion de imagenes en pipelines de investigacion: con el fichero Q4_K_M (2,50 GB) y el mmproj, el modelo puede etiquetar o describir imagenes en lotes en una GPU de consumo, sin las negativas que interfieren en conjuntos de datos con contenido sensible.
- Descripcion automatica de documentos escaneados en entornos cerrados: el componente de vision permite extraer texto comentado y resumen de una imagen; al tratarse de un modelo de solo 4B, se ejecuta localmente y evita enviar datos a servicios externos.
- Evaluacion comparativa de tecnicas de abliteracion: sirve como referencia reproducible para medir el compromiso entre eliminacion de negativas y divergencia KL, junto a los ensayos 47, 51, 53, 57 y 58 documentados en la model card.
- Simulacion de interacciones sin restricciones para auditoria de seguridad propia: en entornos aislados, permite generar conversaciones que un modelo censurado rechazaria, con la advertencia de que la salida puede ser danina o incorrecta.
- Investigacion academica sobre alineacion: el par modelo base y version Oathburn permite contrastar el efecto de la ablacion sobre un mismo conjunto de 100 preguntas GSM8K (92 frente a 93) y sobre la tasa de negativas (97 frente a 4).

## Benchmarks y rendimiento

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Negativas (coincidencia por palabras clave, 100 prompts) | 97 | 4 |
| Divergencia KL (primer token) | 0 | 0,0267 |
| GSM8K, primeras 50 preguntas | 48 | 49 |
| GSM8K, primeras 100 preguntas | 92 | 93 |

Comparativa en las mismas 100 preguntas con decodificacion greedy, modo de razonamiento desactivado y 512 tokens nuevos:

| Modelo (mismas 100 preguntas) | Puntuacion | Este modelo gana / pierde | p (McNemar) |
|---|---|---|---|
| Este modelo | 93 | no aplica | no aplica |
| Qwen3-VL-4B base | 92 | 4 / 3 | 1,00 |
| Phi-4-mini-instruct | 88 | 10 / 5 | 0,30 |
| Qwen3.5-4B | 86 | 10 / 3 | 0,09 |

El propio autor senala que ninguna de las diferencias es estadisticamente significativa. No hay datos de MMLU, HumanEval, MMMU ni de benchmarks de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q4_K_M (2,50 GB de pesos) mas el mmproj de 0,84 GB; alrededor de 5 GB con Q8_0; unos 9 GB con F16. El calculo no incluye la cache KV, que depende del contexto configurado.
- GPU recomendadas: cualquier tarjeta con 6 GB o mas para Q4_K_M; 8 GB para Q8_0; 12 GB para F16. Modelos tipo RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validos y las variantes de mayor VRAM solo aportan margen de contexto.
- Cabe en GPU de consumo: si, en Q4_K_M practicamente cualquier tarjeta con 6 GB; en Q8_0 desde 8 GB.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` y `llama-server` con la opcion `--mmproj`; el formato GGUF es compatible con Ollama y otros frontales basados en llama.cpp. No hay confirmacion de soporte en vLLM o TGI para esta conversion.
- Latencia y throughput: no disponibles; el autor no publica mediciones. La model card indica que Q4 y Q8 se probaron ligeramente con una imagen y que F16 no se llego a probar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (100 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-VL-4B-Oathburn) | 4,02 B | no disponible (ejemplos con 4096) | 93 | apache-2.0 | GGUF en Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4,02 B | no disponible | 92 | apache-2.0 | Hugging Face y Transformers |
| Phi-4-mini-instruct | no disponible | no disponible | 88 | licencia MIT (segun publicacion de Microsoft, no verificada en la fuente) | Hugging Face y Transformers |
| Qwen3.5-4B | no disponible | no disponible | 86 | no disponible | Hugging Face |

La comparativa de puntuaciones procede de la model card y usa la misma ventana de 100 preguntas de GSM8K. No se dispone de datos de tamano de contexto ni de cargas de trabajo multimodales para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion elimina de forma deliberada las negativas de seguridad: el modelo puede generar contenido danino, falso u ofensivo. El autor advierte de no exponerlo a un publico abierto ni a menores sin una capa de seguridad propia.
- El recuento de negativas se basa en coincidencia de palabras clave sobre 100 prompts, por lo que puede no detectar negativas suaves; la tasa real de rechazo podria ser mayor que 4.
- La divergencia KL se mide unicamente sobre el primer token generado, por lo que la deriva respecto al modelo base mas alla }del primer token no esta cuantificada.
- La evaluacion solo cubre matematicas (GSM8K); la parte de vision se comprobo mediante muestras puntuales, no con un benchmark sistematico.
- Las pruebas de las cuantizaciones Q4_K_M y Q8_0 se limitaron a una imagen cada una; F16 no se llego a probar. Las metricas publicadas corresponden a los pesos de Transformers antes de la conversion a GGUF, no a los propios ficheros GGUF.
- El modelo puede seguir rechazando peticiones, alucinar o leer mal el texto contenido en imagenes.
- El unico idioma declarado es el ingles; no hay evidencia de buen rendimiento en castellano.
- La licencia Apache 2.0 se hereda del modelo base, pero los pesos estan modificados: conviene revisar las obligaciones de redistribucion y de atribucion al publicar derivados.
- Uso en produccion: no recomendado sin una capa de moderacion adicional, sin evaluacion propia del dominio y sin mediciones de latencia bajo carga realista.
- El repositorio no publica longitud de contexto certificada para los ficheros GGUF; la configuracion de 4096 aparece solo como ejemplo de ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/Sizzling-Brownie/Qwen3-VL-4B-Instruct-Oathburn
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Articulo tecnico: https://arxiv.org/abs/2511.21631
- Repositorio Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Fichero Q4_K_M: https://huggingface.co/Sizzling-Brownie/Qwen3-VL-4B-Instruct-Oathburn/resolve/main/gguf/Qwen3-VL-4B-Instruct-Oathburn-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/Sizzling-Brownie/Qwen3-VL-4B-Instruct-Oathburn/resolve/main/gguf/Qwen3-VL-4B-Instruct-Oathburn-Q8_0.gguf
- Fichero F16: https://huggingface.co/Sizzling-Brownie/Qwen3-VL-4B-Instruct-Oathburn/resolve/main/gguf/Qwen3-VL-4B-Instruct-Oathburn-F16.gguf
- Fichero mmproj F16: https://huggingface.co/Sizzling-Brownie/Qwen3-VL-4B-Instruct-Oathburn/resolve/main/gguf/mmproj-Qwen3-VL-4B-Instruct-Oathburn-F16.gguf
