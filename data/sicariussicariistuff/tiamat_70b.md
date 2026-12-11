# SicariusSicariiStuff/Tiamat_70B

## Resumen

Tiamat_70B es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.3-70B-Instruct, publicado por el usuario SicariusSicariiStuff en Hugging Face. El modelo esta orientado a escritura creativa, ficcion, generacion de historias, roleplay y encarnacion de personajes (persona), y se distribuye explicitamente como "uncensored". Con 70.553.706.496 parametros reales en formato safetensors y un repositorio de 141,2 GB, hereda la arquitectura transformer densa de la familia Llama 3.3 y su ventana de contexto, aunque la model card no detalla cambios estructurales.

El modelo parte de una base instructiva ya alineada y la especializa mediante ajuste fino adicional sobre un dataset propio del autor (etiquetado como SICAtxt). No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similar. La relevancia actual del modelo es acotada: se trata de un fine-tune comunitario con 85 descargas y 7 likes en el momento de la consulta, pensado para nichos de escritura de ficcion y roleplay sin filtros, no como modelo de proposito general.

Es importante senalar que la model card disponible esta compuesta principalmente por estilos CSS y elementos de presentacion, y no incluye secciones tecnicas sustantivas (entrenamiento, hiperparametros, benchmarks o limitaciones). Por ello, gran parte de las especificaciones que siguen se infieren del modelo base o se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Llama 3.3 70B Instruct) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; heredada de Llama 3.3 70B Instruct |
| Tipos de cuantizacion | no disponible (repo en bfloat16; no se publican GGUF ni otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-llama/Llama-3.3-70B-Instruct, por lo que mantiene la arquitectura transformer denso de 70.000 millones de parametros de la familia Llama 3.3, con pesos en bfloat16. No se documenta ninguna modificacion estructural (atencion, capas, tokenizador) respecto al modelo base. El ajuste se etiqueta como "fine tune" y se asocia a un dataset propio denominado SICAtxt, pero la informacion proporcionada no incluye el numero de tokens de entrenamiento, la mezcla de datos, la longitud de secuencia usada ni los hiperparametros del ajuste.

Tampoco se especifica si se aplicaron tecnicas de alineacion adicionales (RLHF, DPO, KTO) ni innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento explicitos. La model card no menciona etiquetas think ni ningun otro mecanismo de cadena de pensamiento. En consecuencia, el comportamiento esperado es el de Llama 3.3 70B Instruct con un sesgo estilistico hacia narrativa, personajes y roleplay, y con las salvaguardas de contenido relajadas segun la declaracion "uncensored" del autor.

## Capacidades

- Generacion de texto narrativo y de ficcion: relatos, dialogos y descripciones con estilo sostenido.
- Roleplay y encarnacion de personajes (persona): mantiene voces y motivaciones de personajes a lo largo de conversaciones.
- Escritura creativa en general: prosa, guiones y material de campana ("adventure").
- Generacion de texto instructivo heredada del modelo base (Llama 3.3 70B Instruct).
- Capacidades de razonamiento y codigo heredadas del modelo base, aunque no son el foco del ajuste.
- Soporte multilingue limitado: la model card declara unicamente ingles.
- Tool calling y function calling: no documentado en la model card; se heredaria, en su caso, del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo "uncensored": el autor declara ausencia de filtrado, lo que afecta al tono y al contenido permitido.

## Casos de uso

- Escritura de ficcion interactiva: el modelo puede sostener narrativas largas y coherentes en ingles, con control de personajes y tono, aprovechando la base instructiva de 70B para mantener consistencia en tramas.
- Roleplay conversacional: adecuado para bots de personaje con personalidad fija, ya que el ajuste esta especificamente orientado a mantener "persona" y estilo a lo largo de varios turnos.
- Generacion de material para juegos de rol de mesa: descripciones de escenarios, dialogos de PNJ y tramas de aventura, alineado con la etiqueta "adventure" del autor.
- Prototipado de asistentes creativos sin filtros: util en entornos controlados donde se necesita explorar tonos adultos o temas sensibles que los modelos alineados rechazan, siempre con revision humana.
- Generacion de dialogos para guiones y narrativa serial: el modelo puede producir variantes de dialogo con voz de personaje consistente para revision editorial.
- Fine-tuning posterior o destilacion: al estar en safetensors y bfloat16, sirve como punto de partida para ajustes adicionales en dominios narrativos especificos.
- Investigacion sobre desalineacion y contenido "uncensored": util para estudiar como un fine-tune relaja las salvaguardas de un modelo instructivo y que sesgos introduce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 140 GB solo para pesos, mas cache KV; requiere multiples GPU o una GPU de 141 GB o superior.
- Cuantizacion: no se publican variantes GGUF ni cuantizadas en el repo; para reducir VRAM habria que generarlas a partir de los safetensors (por ejemplo, con llama.cpp o GPTQ/AWQ).
- GPU recomendadas: para bfloat16 completo, 2x H100 80 GB o 1x H200 141 GB; con cuantizacion 4-bit, una sola A100 80 GB o H100 80 GB seria suficiente.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bfloat16; con cuantizacion 4-bit agresiva podria intentarse en 2x RTX 4090 o en una RTX 5090 de 32 GB, con rendimiento limitado.
- Opciones de despliegue: vLLM, TGI o SGLang para bfloat16 en servidor; llama.cpp u Ollama solo si se generan pesos GGUF propios, ya que el repo no los incluye.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiamat_70B | 70,55B | no disponible (heredado de Llama 3.3) | Ficcion y roleplay sin filtros | llama3.3 | Hugging Face, safetensors bfloat16 |
| meta-llama/Llama-3.3-70B-Instruct | 70B | 128K (segun model card oficial) | Proposito general alineado | llama3.3 | Hugging Face, safetensors |
| Fine-tunes comunitarios de rolplay sobre Llama 3 (varios) | 8B-70B | variable | Roleplay y personajes | variable (a menudo llama3) | Hugging Face |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de contexto del modelo base deben verificarse en su model card oficial.

## Limitaciones y advertencias

- Modelo declarado "uncensored": puede generar contenido sensible, ofensivo o inapropiado sin las salvaguardas del modelo base; no apto para exposicion directa al publico sin moderacion.
- Riesgo de alucinacion: como todo modelo de 70B sin datos de evaluacion publicados, no hay garantia de precision factual; el foco narrativo agrava este riesgo en usos informativos.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia llama3.3: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse la licencia de Llama 3.3 antes de cualquier despliegue en produccion.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia objetiva de calidad frente al modelo base ni frente a otros fine-tunes.
- Repositorio de 141,2 GB en bfloat16 sin variantes cuantizadas: el despliegue exige hardware de gama alta o trabajo adicional de cuantizacion.
- Model card escasa en contenido tecnico: no documenta dataset, hiperparametros ni proceso de entrenamiento, lo que dificulta la reproducibilidad y la evaluacion de sesgos.
- Proyecto comunitario con bajo numero de descargas (85) y likes (7): soporte y mantenimiento inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Repositorio de tarjetas de roleplay del autor: https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards
- Imagen del modelo: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B/resolve/main/Images/Tiamat_70B.png
