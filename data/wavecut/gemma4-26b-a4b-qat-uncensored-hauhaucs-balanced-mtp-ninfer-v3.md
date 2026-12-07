# WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3

## Resumen

Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3 es un artefacto de inferencia en formato `.ninfer` (v3) construido por WaveCut a partir del modelo comunitario HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP. Se trata de una variante de Gemma 4 26B-A4B (arquitectura Mixture of Experts con 26 000 millones de parametros totales y aproximadamente 4000 millones activos por token) afinada con QAT (quantization-aware training) y con los rechazos eliminados por HauhauCS, empaquetada junto con su cabecera MTP (multi-token prediction) para decodificacion especulativa y su torre de vision.

El modelo resuelve el problema de ejecutar localmente un modelo multimodal (texto, imagen y video) de tamano medio-grande en una unica GPU de consumo: el artefacto pesa 16,95 GiB y esta pensado y medido para una RTX 3090. La innovacion principal no esta en los pesos (que conservan los bloques ggml originales byte a byte, sin recuantizar) sino en el motor NInfer-all, que aplica los formatos mixtos en su sitio, usa la cabecera MTP como drafter y codifica imagenes y video con la torre de vision.

Es relevante ahora porque demuestra un patron de distribucion alternativo al ecosistema GGUF/llama.cpp: un runtime especializado que soporta la familia Gemma 4, formatos `gguf_*` propietarios del proyecto, tool calling con el marcado de Gemma traducido a llamadas OpenAI y razonamiento en canal separado. El artefacto solo funciona con NInfer-all (rama `master`); las builds estandar de NInfer lo rechazan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B), 30 bloques: 25 de atencion con ventana deslizante y 5 de atencion completa; MLP denso mas 128 expertos enrutados por bloque |
| Parametros totales | 26B (segun denominacion del modelo base) |
| Parametros activos | ~4B (A4B, segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por tensor: Q4_K, Q8_0, Q5_0, Q4_0 (drafter), Q6_K, BF16 (torre de vision), FP32 (normas, router, escalas) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | `.ninfer` v3 (un unico archivo de 18 194 646 272 bytes / 16,95 GiB); no compatible con GGUF estandar ni con llama.cpp |
| Tamano del repo | 53,4 GB |
| SHA-256 del artefacto | ca54b294ac8b5928481997b590546c7c627f0f902a17ed762ae622f7daf5c439 |
| Parametros por formato | 1061 en total: Q4_K (133 objetos), Q8_0 (28), Q5_0 (32), Q4_0 (19, drafter), Q6_K (14), BF16 (111, vision), FP32 (580) |
| Cabecera especulativa | MTP (multi-token prediction), componente `mtp`, Q4_0 con tabla de tokens propia |
| Torre de vision | Componente `vision`, BF16, 27 bloques de ancho 1152, proyector `gemma4v` (llama.cpp `clip`) |
| Tokenizer | `google/gemma-4-26B-A4B-it` revision `4d7ae498`, con la remediacion de glitch-tokens de Google |
| Valores de generacion | temperature 0.6, top-k 64, top-p 0.9, min-p 0.05 |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 26B-A4B en su variante instructiva: un transformer MoE con 30 bloques, de los cuales 25 usan atencion con ventana deslizante y 5 atencion completa. Cada bloque contiene un MLP denso y 128 expertos enrutados; la atencion usa Q, K y salida en Q4_K y V en Q6_K (13 bloques) o Q4_K (12). El MLP denso lleva gate y up en Q4_K y down en Q8_0 (14 bloques) o Q5_0 (16), y los expertos replican ese esquema en orden expert-major. La tabla de tokens y la cabeza atada estan en Q6_K, mientras que normas, router, escalas de router y de expertos y escalares de capa se guardan en FP32.

El modelo base fue sometido a QAT (quantization-aware training) por Google y posteriormente afinado por HauhauCS para eliminar rechazos (variante "Uncensored", configuracion "Balanced"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica del artefacto es la integracion de tres componentes en un unico runtime: la cabecera MTP como drafter para decodificacion especulativa (asistente de cuatro bloques de ancho 1024 que lee la propia KV cache del modelo), la torre de vision con proyector `gemma4v` (matrices BF16, normas FP32, patch projection y tabla de posiciones en BF16) y un tokenizer con la remediacion de glitch-tokens de Google (298 merges de 260 tokens con embeddings colapsados eliminados). Los pesos no se recuantizan: cada matriz conserva sus bloques ggml originales.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional en canal separado (etiquetas think).
- Entrada multimodal: imagenes y video ademas de texto, procesados por la torre de vision incluida.
- Tool calling / function calling: las llamadas en el marcado de Gemma se devuelven como llamadas de herramienta en formato OpenAI.
- Salida estructurada (structured output).
- Decodificacion especulativa mediante la cabecera MTP (`--spec mtp`).
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt, incluidas las imagenes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante sin rechazos (uncensored), orientada a reducir negativas del modelo instructivo original.

## Casos de uso

- Asistente multimodal local: el modelo procesa imagenes y video junto a texto en una sola GPU de consumo (RTX 3090), lo que permite construir un asistente de escritorio que describa capturas, analice fotogramas o responda preguntas sobre documentos escaneados sin salir del equipo.
- Agente con herramientas en produccion: la traduccion de las llamadas de Gemma al formato OpenAI permite integrarlo en orquestadores de agentes existentes y en pipelines que ya consumen la API de herramientas, sin adaptadores intermedios.
- Generacion de codigo asistida: con tool calling y salida estructurada, puede conectarse a editores o flujos de CI/CD para generar parches, ejecutar pruebas mediante herramientas y devolver resultados en formato parseable.
- Atencion al cliente automatizada: la concurrencia de hasta ocho peticiones con reutilizacion de prefijo reduce el coste de prompts de sistema largos en conversaciones multi-turno; la ventana de contexto exacta no esta disponible.
- Procesamiento de video por lotes: la torre de vision y el soporte de video permiten clasificar o resumir clips en un servidor con una sola GPU, usando la decodificacion especulativa MTP para aumentar el throughput.
- Investigacion sobre alineacion y censura: al ser una variante uncensored con QAT, sirve para estudiar el comportamiento del modelo con y sin rechazos, comparando respuestas frente a la version instructiva original.
- Despliegue en hardware de gama alta de consumo: el artefacto de 16,95 GiB cabe en GPUs de 24 GB, lo que habilita prototipos de agentes multimodales en estaciones de trabajo sin acceso a clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medida cualitativa de la remediacion del tokenizer: ante 30 cadenas afectadas por glitch-tokens, esta version reproduce 25 exactamente y la anterior 17, con pesos identicos byte a byte.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 16,95 GiB; con overhead de KV cache y contexto hay que prever margen por encima de esa cifra. La longitud de contexto no esta disponible, por lo que el consumo de KV cache no puede calcularse con precision.
- GPU objetivo: RTX 3090 (familia desarrollada y medida en esa tarjeta). Las builds para RTX 40 y RTX 50 compilan la familia pero no estan medidas.
- GPU de datacenter: no se documentan pruebas en A100, H100 ni similares; el proyecto esta orientado a una unica GPU de consumo.
- Cabe en GPU de consumo de 24 GB (RTX 3090, 4090). En tarjetas de 16 GB no cabe el artefacto completo.
- Despliegue: exclusivamente mediante NInfer-all (rama `master` de iamwavecut/ninfer-all), con las flags `--spec mtp` para el drafter y `--vision` para la torre de vision. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP deberia reducirlos frente a decodificacion autoregresiva estandar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Gemma4-26B-A4B QAT Uncensored NInfer v3) | 26B totales, ~4B activos | no disponible | `.ninfer` v3, solo NInfer-all | gemma | Hugging Face, 2041 descargas |
| HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP (base) | 26B totales, ~4B activos | no disponible | GGUF (Q4_K_M) | gemma | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | safetensors y GGUF | gemma | Hugging Face (modelo oficial) |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. Frente a su modelo base, este artefacto anade el empaquetado en un unico archivo con drafter y torre de vision, un tokenizer actualizado con la remediacion de glitch-tokens y un runtime especializado; los pesos son identicos byte a byte a los del release.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all (rama `master`); las builds estandar de NInfer rechazan el archivo y ningun otro runtime (llama.cpp, vLLM, Ollama) puede cargarlo.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google para la familia Gemma; es necesario revisarlos antes de desplegar en produccion.
- Variante uncensored: la eliminacion de rechazos implica mayor riesgo de contenido inapropiado, danino o sesgado sin filtro; no es apta para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones de factualidad en la informacion disponible.
- Idiomas soportados: no disponibles; no puede confirmarse la cobertura multilingue del modelo base.
- Longitud de contexto: no disponible, lo que impide planificar el consumo de KV cache y el coste de prompts largos.
- Reproducibilidad: el artefacto depende de un commit concreto del repositorio (`ac529736`) y de una revision del release (`f9093662`); cambios en el runtime pueden romper la carga.
- Rendimiento no medido en RTX 40 y RTX 50: solo la RTX 3090 tiene mediciones del proyecto.
- Penalizacion de repeticion: el `repeat_penalty 1.1` recomendado por el release no tiene equivalente en NInfer; solo pueden fijarse penalizaciones de presencia o frecuencia.
- Proyecto con financiacion inestable: el autor solicita patrocinio para costear las GPU; el mantenimiento a largo plazo del runtime no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Modelo oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de la torre de vision: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Documentacion de conversion de Gemma 4: https://github.com/iamwavecut/ninfer-all/blob/master/docs/gemma4.md#converting
- Contacto del autor: https://selit.ski/#contact
