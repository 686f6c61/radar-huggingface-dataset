# orz99/braintoken-1221-human

## Resumen

BrainToken Human es un tokenizador neuronal de 784,7 millones de parametros desarrollado por orz99 y publicado bajo el marco BrainToken del grupo BAAI-Brain-Inspired-Group. Su funcion es convertir registros cerebrales humanos de cinco modalidades distintas (EEG, iEEG, MEG, fNIRS y fMRI) en tokens discretos mediante cuantizacion vectorial con ocho codebooks, lo que permite tratar senales neurofisiologicas con las mismas herramientas que se usan en modelos de lenguaje.

El modelo sigue un esquema encoder-cuantizador-decoder con dos transformadores de 24 capas, hidden size 1024 y 16 cabezas de atencion por capa. Cada token resultante es una tupla de ocho indices, uno por codebook, con 4.096 entradas por codebook. El repositorio ocupa 3,1 GB y almacena los pesos en safetensors en FP32 (concretamente la media movil exponencial de los pesos).

Su relevancia radica en que unifica modalidades de registro muy heterogeneas (desde EEG de 256 canales hasta volumenes fMRI de 8x8x8 voxeles) en un mismo espacio discreto, algo poco comun en el ecosistema open source de neurociencia. Publicado el 27 de diciembre de 2026, no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-cuantizador-decoder con dos transformadores de 24 capas, hidden size 1024, 16 cabezas de atencion por capa y cuantizador vectorial de ocho codebooks |
| Parametros totales | 784.727.118 (784,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los parches cubren 8 electrodos o sitios por 8 muestras, o 8x8x8 voxeles en fMRI; el ejemplo de EEG admite hasta 256 canales x 3.840 muestras |
| Tipos de cuantizacion | cuantizacion vectorial con ocho codebooks de 4.096 vectores cada uno (262.144 parametros en codebooks); pesos en FP32 |
| Idiomas soportados | no disponible (modelo de senales, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EMA de los pesos en FP32), tamano de repo 3,1 GB |

Desglose de parametros por componente:

| Componente | Parametros |
|---|---:|
| Encoder y capas de entrada | 356.522.304 |
| Proyecciones pre y post cuantizacion | 10.862.528 |
| Ocho codebooks | 262.144 |
| Decoder y capas de salida | 417.080.142 |
| Total | 784.727.118 |

## Arquitectura y entrenamiento

La arquitectura se compone de un encoder y un decoder, ambos transformadores de 24 capas con dimension oculta 1.024 y 16 cabezas de atencion, mas un cuantizador intermedio. Los datos de entrada se trocean en parches: para EEG, iEEG, MEG y fNIRS cada parche abarca 8 electrodos o sitios de sensores sobre 8 muestras; para fMRI cada parche cubre un volumen de 8x8x8 voxeles a lo largo de dos frames BOLD o de un conjunto de mapas de nivel de run. El encoder contextualiza cada parche y una proyeccion aprendida reduce su representacion a 64 valores.

El cuantizador divide esos 64 valores en ocho grupos y busca en cada codebook el vector mas cercano entre 4.096 candidatos. Los ocho indices resultantes forman un unico token, de modo que `tokens.ids` tiene forma `[N, 8]`. El decoder reconstruye la senal a partir de los tokens y sus posiciones, y admite decodificacion por mosaicos (`tiled=True`) y enmascarado. Los parametros compartidos se cuentan una sola vez.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones adicionales de entrenamiento en la model card proporcionada.

## Capacidades

- Tokenizacion discreta de registros cerebrales humanos en cinco modalidades: EEG, iEEG, MEG, fNIRS y fMRI.
- Codificacion de cada parche en un token de ocho indices mediante cuantizacion vectorial con codebooks independientes.
- Reconstruccion de la senal original desde los tokens, con valores de salida convertibles a unidades fisicas (por ejemplo, voltios en EEG mediante `to_physical`).
- Decodificacion con enmascarado y por mosaicos (`tiled=True`) para ventanas de mayor tamano.
- Entrada de EEG en voltios con forma `[channels, samples]`, hasta 256 canales y 3.840 muestras en el ejemplo de la model card.
- Lectura y monitorizacion del proceso de reconstruccion mediante el pipeline `feature-extraction`.
- No soporta generacion de texto, razonamiento linguistico, codigo, tool calling, agentes ni capacidades multilingues: es un modelo de senales, no de lenguaje.

## Casos de uso

- Compresion y almacenamiento de registros EEG: convertir series de 256 canales en secuencias de tokens de ocho indices reduce el coste de archivo frente a guardar las muestras en crudo, siempre que la reconstruccion mantenga la fidelidad requerida.
- Preprocesado de MEG para pipelines de investigacion: la tokenizacion contextual de parches de 8 sitios x 8 muestras facilita alimentar modelos posteriores que operen sobre secuencias discretas en lugar de senales continuas.
- Analisis de iEEG en epilepsia: la codificacion en tokens permite segmentar y comparar episodios de actividad entre pacientes usando un vocabulario compartido de ocho codebooks.
- Busqueda y recuperacion de segmentos fMRI: al reducir volumenes de 8x8x8 voxeles a tokens discretos, se pueden indexar mapas de nivel de run y recuperar patrones similares por coincidencia de tokens.
- Aumento de datos y generacion sintetica en neurociencia: el decoder permite reconstruir o interpolar senales a partir de tokens manipulados, util para experimentar con variaciones controladas de registros.
- Integracion de fNIRS en modelos multimodales cerebro-texto: el modelo actua como front-end de caracteristicas que traduce fNIRS a tokens compatibles con arquitecturas de tipo transformer, facilitando prototipos de decodificacion de estados cognitivos.
- Estandarizacion de datasets heterogeneos: un unico esquema de tokenizacion para EEG, iEEG, MEG, fNIRS y fMRI simplifica la normalizacion previa a modelos de clasificacion o deteccion de eventos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo contiene 3,1 GB en safetensors con los pesos en FP32 (EMA), por lo que la carga completa en precision nativa exige en torno a 3-4 GB de memoria de GPU o CPU, mas el espacio de activaciones.
- No se proporcionan cifras de VRAM para variantes cuantizadas; el modelo no documenta formatos GGUF ni cuantizaciones de pesos aparte de la cuantizacion vectorial propia de la arquitectura.
- Deberia caber en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4070, RTX 4090) al ser un modelo de 785 M de parametros, aunque no hay cifras oficiales de consumo en la model card.
- Para lotes grandes o ventanas de 256 canales x 3.840 muestras se recomienda al menos 16-24 GB de VRAM (RTX 4090, A10, L4); para despliegues de investigacion con mayor paralelismo, A100 o H100.
- Opciones de despliegue: la libreria propia `braintoken` (`bt.load("human")`, que descarga `baai-brain/braintoken-1221-human` desde el Hub) y el formato safetensors compatible con PyTorch; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de generacion de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| BrainToken Human | 784,7 M | EEG, iEEG, MEG, fNIRS, fMRI | no disponible; parches 8x8, hasta 256x3.840 muestras en ejemplo | Apache 2.0 | Hugging Face (orz99/braintoken-1221-human) y coleccion BAAI Brain |
| Otros modelos BrainToken 1221 | no disponible | no disponible | no disponible | Apache 2.0 (segun licencia de la coleccion) | Coleccion `baai-brain/braintoken-1221` en Hugging Face |
| Alternativas de tokenizacion neuronal open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos de rendimiento ni especificaciones detalladas del resto de la familia BrainToken en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre la demografia de los sujetos utilizados para entrenar; el comportamiento del tokenizador en poblaciones clinicas no representadas en los datos es desconocido.
- Riesgo de perdida de informacion: la cuantizacion vectorial es inherentemente con perdida; la reconstruccion `x_hat` no es identica a la senal de entrada y su fidelidad depende del dominio y de la modalidad.
- Restricciones de entrada: el ejemplo documentado limita EEG a 256 canales x 3.840 muestras; ventanas de mayor tamano requieren decodificacion por mosaicos y no se especifican garantias de calidad.
- Longitud de contexto y esquema de posicionamiento no documentados de forma explicita en la model card.
- La interfaz depende de la libreria `braintoken`, no estandar en el ecosistema; la instalacion se realiza desde el repositorio de GitHub del grupo BAAI.
- El modelo no genera texto ni razona linguisticamente; no es una alternativa a LLMs y no ofrece etiquetas semantica ni diagnosticas por si mismo.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones del texto de la licencia; no se marcan restricciones adicionales de campo de uso.
- El repositorio registra 0 descargas y 0 likes y fue publicado el mismo dia de la consulta; carece de validacion externa publica.
- Los pesos se almacenan en FP32 como media movil exponencial; el efecto de usar pesos no-EMA o de cuantizarlos en produccion no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orz99/braintoken-1221-human
- Repositorio GitHub de BrainToken: https://github.com/BAAI-Brain-Inspired-Group/braintoken
- Coleccion BrainToken 1221 en Hugging Face: https://huggingface.co/collections/baai-brain/braintoken-1221-6b267adf9fb1ac3abf066658
- Documentacion de la API Python: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/usage.md
- Guia de entradas: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/inputs.md
- Seccion de arquitectura: https://github.com/BAAI-Brain-Inspired-Group/braintoken#architecture
- Ejemplos y notebooks: https://github.com/BAAI-Brain-Inspired-Group/braintoken#notebooks
- Citacion: https://github.com/BAAI-Brain-Inspired-Group/braintoken#citation
