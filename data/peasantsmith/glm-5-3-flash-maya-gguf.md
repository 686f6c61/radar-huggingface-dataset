# peasantsmith/GLM-5.3-Flash-Maya-GGUF

## Resumen

GLM-5.3-Flash-Maya-GGUF es una coleccion de cuantizaciones GGUF del modelo zai-org/GLM-5.3-Flash, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 321.000 millones de parametros totales y aproximadamente 18.000 millones activos por token, desarrollado por Z.ai. Las cuantizaciones las publica el usuario peasantsmith bajo el paraguas de Project Maya, un proyecto orientado a ejecutar modelos MoE de gran tamano combinando VRAM, RAM y SSD como jerarquia de memoria. El repositorio agrupa cinco variantes (Maya-XS, Maya-S, Maya-S24, Maya-M y Maya-L) que cubren desde 73,4 GB hasta 156,3 GB de pesos.

El punto de partida no es un fichero ya cuantizado, sino la propia release FP8 de Z.ai, lo que reduce la perdida acumulada de precision. Las cinco variantes incorporan la capa NextN (MTP) del modelo original, habilitando decodificacion especulativa en los engines que la soportan, e incluyen por separado el torre de vision en F16 junto al tokenizador para tareas multimodales. La variante Maya-L conserva, segun el autor, el 99,2 % de la exactitud del modelo FP8 en tareas zero-shot (ARC, HellaSwag, WinoGrande, PIQA).

Es relevante ahora porque demuestra que un MoE de 321.000 millones de parametros puede ejecutarse en equipos de consumo con una o dos GPU de 24 GB y 30 GB de RAM, apoyandose en el offload selectivo de expertos a RAM y SSD. El repositorio acumula 2.479.859 descargas y 149 likes, licencia MIT y pipeline de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo Transformer con atencion KDA y MLA/DSA, tres capas densas y capa NextN (MTP) |
| Parametros totales | 321.000 millones (según model card) |
| Parametros activos | Aproximadamente 18.000 millones por token |
| Longitud de contexto | Hasta 128K (medido en Maya-XS con cache KV en int8) |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ2_XXS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0 y F32 (segun tensor) |
| Idiomas soportados | No disponible (los datos de calibracion mencionan ingles, japones y chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors disponible en el modelo base zai-org/GLM-5.3-Flash) |

Tamano del repositorio: 819,0 GB. Variantes y tamanos:

| Variante | Tamanos | Uso previsto |
|---|---:|---|
| Maya-XS | 73,4 GB | PC con 64 GB de RAM y una GPU de 24 GB, contexto 128K, cache KV int8 |
| Maya-S | 96,5 GB | Pool de memoria compartido entre RAM y VRAM |
| Maya-S24 | 94,7 GB | GPUs de 24 GB (RTX 3090 / 4090); hasta un 14 % mas rapido en decodificacion |
| Maya-M | 116,0 GB | Pool de memoria mayor; calibrado hacia tool calling y codigo front-end |
| Maya-L | 156,3 GB | Pool de memoria mas grande; 99,2 % de la exactitud del modelo FP8 |

## Arquitectura y entrenamiento

El modelo base es un Transformer MoE de 321.000 millones de parametros con unos 18.000 millones activos por token, 42 capas MoE, tres capas densas y atencion con proyecciones KDA y MLA/DSA. Incluye una capa NextN (Multi-Token Prediction) que permite decodificacion especulativa. El repositorio cuantizado conserva esa capa en las cinco variantes y anade un torre de vision en F16 (`mmproj-GLM-5.3-Flash-F16.gguf`) y un tokenizador separado para el codificador.

Las cuantizaciones se construyen desde la release FP8 de Z.ai empleando una receta inspirada en IST Austria DAS Lab (GPTQ-style error-feedback rounding) aplicada experto por experto: cada experto se redondea frente a sus propias estadisticas de entrada derivadas del modelo FP8, no frente a una matriz de importancia compartida por capa. La calibracion usa 128 secuencias de 2.048 tokens en la plantilla de chat de GLM (chat, chat multilingue, razonamiento, codigo web y llamadas a herramientas); Maya-XS amplia esto a 1.024 secuencias con mayor peso en tool calls, codigo, trazas agénticas y chats multilingues (ingles, japones, chino), y ajusta los bits por capa mediante un escaneo de sensibilidad. Maya-M y Maya-L se calibran con pesos adicionales hacia tool calling y codigo front-end. No se especifican detalles del entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO): no disponible.

## Capacidades

- Generacion de texto con modo de razonamiento (bloques de pensamiento en la plantilla de chat).
- Razonamiento multi-paso y trazas agénticas.
- Generacion de codigo, incluido codigo web (HTML/CSS/JS, three.js, WebGL, canvas).
- Tool calling y function calling, con calibracion especifica en Maya-M y Maya-L.
- Capacidades multimodales de vision mediante el torre y proyector F16 incluidos.
- Soporte multilingue (la calibracion menciona ingles, japones y chino; el resto no disponible).
- Decodificacion especulativa habilitada por la capa NextN (MTP) cuando el engine la aprovecha.
- Extraccion de caracteristicas (tag `feature-extraction`).
- Contexto extensible hasta 128K con la cache KV en int8 segun la configuracion recomendada en Maya-XS.

## Casos de uso

- Asistencia de programacion agéntica integrada en IDE o CLI: el modelo soporta tool calling y razonamiento multi-paso, y la calibracion de Maya-M y Maya-L prioriza tool calls y codigo front-end, lo que encaja con flujos de edicion de repositorios y generacion de paginas web completas.
- Ejecucion local en estacion de trabajo con una RTX 4090 y 64 GB de RAM: Maya-XS o Maya-S24 permiten levantar un modelo de 321.000 millones sin servidores con offload de expertos a RAM (y SSD opcional en el resto de variantes), manteniendo hasta 128K de contexto.
- Investigacion sobre cuantizacion de MoE: la receta basada en error-feedback por experto desde FP8 sirve como base reproducible para estudiar sensibilidad por capa y perdida de exactitud.
- Evaluacion de decodificacion especulativa: la capa NextN incluida permite medir ganancias de throughput en engines compatibles con draft nativo.
- Procesamiento de documentos con vision: el torre F16 permite preguntas sobre imagenes y capturas, util en flujos de revision de interfaces o analisis de diagramas.
- Servicio de atencion tecnica multilingue: contexto largo (128K) y capacidad de tool calling permiten construir conversaciones multi-turno con acceso controlado a APIs.
- Analisis de codigo y generacion de pruebas en pipelines de CI: el modelo puede usarse en modo batch para generar tests o revisar diffs, con cuantizacion Maya-M/L para priorizar calidad en tool calls.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente metricas relativas de exactitud frente al modelo FP8 en tareas zero-shot (ARC, HellaSwag, WinoGrande, PIQA):

| Variante | Exactitud relativa frente a FP8 | Tamano |
|---|---:|---:|
| Maya-L | 99,2 % | 156,3 GB |
| Maya-S | 97,9 % | 96,5 GB |
| Maya-M | 97,9 % (mas cerca token a token del modelo completo) | 116,0 GB |
| Maya-S24 | 97,7 % | 94,7 GB |
| Maya-XS | 92,4 % | 73,4 GB |

El autor menciona hasta un 14 % mas de velocidad de decodificacion en Maya-S24 sobre GPUs de 24 GB frente a las variantes con expertos mas anchos, aunque no aporta cifras absolutas (tokens/s).

## Requisitos de hardware

- VRAM: depende de la variante y del reparto VRAM/RAM/SSD. El autor mide con dos GPU de 24 GB y 30 GB de RAM, manteniendo en GPU los expertos mas usados, en RAM los siguientes y en SSD el resto.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) como minimo realista; para Maya-L hace falta un pool de memoria mayor (por ejemplo 156 GB repartidos entre varias GPU y RAM).
- Maya-XS cabe en un PC con 64 GB de RAM y una GPU de 24 GB, validado a 128K de contexto con cache KV en int8.
- Maya-S24 esta optimizado para GPU de 24 GB; con 4 bits en atencion y expertos compartidos, deja ~1,5 GB extra para expertos en GPU.
- Despliegue: GGUF es compatible con llama.cpp, Ollama y engines que soporten offload de expertos y decodificacion especulativa via NextN. El torre de vision requiere un runtime que cargue `mmproj` (llama.cpp server/CLI con soporte multimodal). No se menciona soporte especifico para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible (solo se menciona la mejora relativa del 14 % en Maya-S24).
- Nota: el contador de parametros significativos no se debe usar para inferir tamano de pesos ni VRAM; usa los tamanos de fichero reportados (73,4-156,3 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento relativo |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Maya (Maya-L) | 321 B totales / ~18 B activos | Hasta 128K | MIT | GGUF | 99,2 % del FP8 |
| GLM-5.3-Flash-Maya (Maya-S) | 321 B / ~18 B activos | Hasta 128K | MIT | GGUF | 97,9 % del FP8 |
| GLM-5.3-Flash (modelo base, FP8) | 321 B / ~18 B activos | No disponible | No disponible | Safetensors FP8 | Referencia |
| Modelos MoE comparables mismos tamanos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada alternativas concretas de la misma categoria con datos comparables; el modelo base zai-org/GLM-5.3-Flash es la referencia directa.

## Limitaciones y advertencias

- Las cuantizaciones de muy baja precision (especialmente Maya-XS con expertos alrededor de 1,5 bits y Maya-S/S24 con ~2 bits) degradan la exactitud: Maya-XS pierde aproximadamente un 7,6 % frente al FP8 en tareas zero-shot.
- Los casos de uso con poco margen de error (matematicas, razonamiento profundo, tool calling critico) se benefician de Maya-M o Maya-L; en Maya-XS la eleccion de bits sigue un escaneo de sensibilidad y no garantiza paridad con FP8 en todas las tareas.
- Las pruebas del autor se han hecho en un conjunto limitado de hardware (dos GPU de 24 GB y 30 GB de RAM); el rendimiento dependera fuertemente de la relacion VRAM/RAM/SSD del equipo, con penalizaciones si hay que leer expertos desde SSD.
- La model card no aporta datos sobre sesgos del modelo base, idiomas soportados oficialmente ni evaluaciones de seguridad. Si se usa en produccion, hay que evaluar alucinaciones y sesgos por cuenta propia.
- La licencia MIT cubre el paquete cuantizado; conviene revisar tambien la licencia del modelo base zai-org/GLM-5.3-Flash antes de desplegar en entornos comerciales.
- La variante Maya-M y Maya-L estan calibradas con peso adicional hacia tool calls y codigo front-end, lo que puede introducir sesgos en tareas generales.
- El tamano del repositorio (819 GB) es muy alto; descargar solo la variante deseada, no el conjunto completo.
- La model card incluye un enlace a un servicio de API de terceros con enlace de referido; no es parte del repositorio y conviene tratarlo con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Perfil de ISTA-DASLab (receta base): https://huggingface.co/ISTA-DASLab
- Servicio de API alternativo mencionado en la model card (terceros, enlace de referido): https://aimlapi.com/app/auth/sign-up?ref=2MLBBNWW
