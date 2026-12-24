# Thox-ai/ThoxIOS-Edge-1.5B

## Resumen
ThoxIOS-Edge-1.5B es un paquete de despliegue para Ollama y llama.cpp construido sobre los pesos de Qwen2.5-1.5B-Instruct, publicado por Thox-ai. El autor no entrena los pesos: lo que aporta es un system profile propio del THOX iOS Model Kit, un knowledge pack versionado (v0.1, ocho entradas JSONL) y el empaquetado en un Modelfile. El modelo se presenta como un "IOS edge model" orientado a asistente local y enrutado de peticiones en dispositivos THOX.

La relevancia practica esta en el formato de entrega: un unico GGUF Q4_K_M de 986 MB, publicado bajo el identificador `Thox-ai/thox-ios-edge-1.5b` en Ollama, con soporte de llama.cpp. Es una opcion de baja huella de memoria (menos de 1 GB de pesos) para nodos de borde, siempre que se asuma que la capacidad real procede de la base Qwen2.5-1.5B-Instruct.

El autor evalua el modelo con su propio protocolo (GSM8K, MATH niveles 1-4, ARC-Challenge, 146 prompts de function calling y 100 preguntas sin herramienta aplicable) el 13 de diciembre de 2026. La model card advierte de que no esta cualificado en hardware movil real: el ajuste a dispositivo no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; no se detalla en la model card) |
| Parametros totales | 1.5B (segun nomenclatura y model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card no indica ventana; el autor sustituye el prompt de persona) |
| Tipos de cuantizacion | Q4_K_M (unico build publicado, 986 MB); el resto no disponible |
| Idiomas soportados | en (ingles, declarado en tags y model card) |
| Licencia | apache-2.0 (heredada del modelo base; los elementos propios de THOX son system profile, knowledge pack y empaquetado) |
| Formato de pesos | GGUF (build Q4_K_M para llama.cpp / Ollama, 986.048.512 bytes, SHA256 `183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4`); repo con Modelfile, manifest.json y thox-knowledge-v0.1.jsonl |

## Arquitectura y entrenamiento
No hay entrenamiento propio. El modelo es el pinyin descargable de Qwen2.5-1.5B-Instruct fijado en el Modelfile, al que THOX superpone un system profile del THOX iOS Model Kit. Los pesos no han sido modificados ni afinados por THOX; la propia model card lo declara explicitamente ("Configuration, not training"). El repository de Hugging Face solo contiene documentacion y empaquetado: `Modelfile` (1257 B, SHA256 fa2f3d112b97ccc5), `manifest.json` (393 B, SHA256 9cddea71a650f221) y `thox-knowledge-v0.1.jsonl` (4652 B, SHA256 b6a1fb08b1fc4619, con ocho entradas publicas verificadas). El tamano del repo en Hugging Face figura como 0.0 GB, coherente con que no aloja pesos.

La arquitectura, los datos de entrenamiento, el numero de tokens, la composicion del dataset y si hubo RLHF/DPO corresponden a Qwen2.5-1.5B-Instruct y no se detallan en la informacion proporcionada. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, attention linear, etc.) mas alla del empaquetado y el system prompt propio de THOX.

## Capacidades
- Generacion de texto en ingles con un modelo base de 1.5B parametros, optimizado para respuestas concisas: mediana de 9 tokens en ARC-Challenge, 262 en GSM8K y 366 en MATH.
- Razonamiento aritmetico y matematico de nivel escolar y preuniversitario bajo (MATH L1-4 con 65.3% y GSM8K con 68.7% en el protocolo del autor).
- Function calling / tool calling nativo: en 146 prompts retenidos, el 99.3% emite una llamada nativa y el 41.1% coincide exactamente con la esperada; en 100 preguntas donde ninguna herramienta aplica, el 84.0% evita la llamada.
- Enrutado de peticiones dentro de un sistema multi-herramienta (uso declarado: "local assistant and routing work").
- Knowledge pack v0.1 embebido como recurso: ocho entradas publicas verificadas en JSONL, sin indicacion de recuperacion por indice vectorial.
- Multi-step reasoning limitado por el tamano del modelo base; no hay modo thinking.
- No se declaran capacidades de vision, audio, codigo especializado ni agentes largos en la informacion disponible.

## Casos de uso
- Asistente local en un dispositivo de borde: el build Q4_K_M de 986 MB permite cargar el modelo en menos de 1 GB de pesos y ejecutar un asistente de un solo turno en entornos con memoria abundante, usando el system profile de THOX para fijar el comportamiento.
- Enrutado de comandos en una app movil: el 99.3% de emision nativa de llamadas y el 84.0% de abstención cuando no aplica herramienta lo hacen viable como desambiguador entre funciones locales (calendario, notas, ajustes), siempre que se acepte el 41.1% de coincidencia exacta.
- Clasificacion y QA breve: la mediana de 9 tokens en ARC-Challenge apunta a respuestas cortas y deterministicas, utiles para categorizacion rapida con relleno de plantillas.
- Agente de soporte de bajo coste con tool calling: integrar en un flujo donde el modelo propone la llamada y un capa de validacion comprueba la coincidencia exacta antes de ejecutar, compensando el 41.1% de exactitud.
- Resolucion de problemas matematicos sencillos en un tutor offline: GSM8K 68.7% y MATH L1-4 65.3% sobre 150 items por conjunto, con entorno de varianza +-4 puntos.
- Punto de entrada para experimentos de cuantizacion y llama.cpp: el repo incluye Modelfile y manifest con base fijada, facilitando reconstruir el build con `ollama create` y replicar la evaluacion del autor.
- Filtro de consultas en un nodo sin GPU dedicada: el tamano reducido permite colocar el modelo en un contenedor de CPU y delega las peticiones complejas a un modelo mayor.

## Benchmarks y rendimiento
Resultados publicados por el autor, THOX standard evaluation del 2026-12-13, sobre el modelo Ollama qwen2.5-1.5b Q4_K_M, 150 items por conjunto, Ollama 0.40.22, sin modo thinking, semilla por item y prompt de sistema plano. Base no evaluada. Las columnas comparativas no estan disponibles.

| Test | Base | ThoxIOS-Edge-1.5B |
|---|---|---|
| GSM8K accuracy | not measured | 68.7% |
| MATH L1-4 accuracy | not measured | 65.3% |
| ARC-Challenge accuracy | not measured | 71.3% |
| Tool calls: native call made | not measured | 99.3% |
| Tool calls: exact match | not measured | 41.1% |
| No call when no tool fits | not measured | 84.0% |
| GSM8K median reply tokens | not measured | 262 |
| MATH median reply tokens | not measured | 366 |
| ARC median reply tokens | not measured | 9 |

El autor advierte de que con 150 items la variacion es de +-4 puntos y de +-7 con 50 items, por lo que cifras cercanas deben considerarse empates. Tambien se declara un rendimiento de 35.67 tok/s en generacion larga, medido el 2026-10-31 sin condiciones publicadas.

## Requisitos de hardware
- Memoria para inferencia: el archivo Q4_K_M ocupa 986 MB; con overhead de llama.cpp y ventana corta, el conteo practico se situa en torno a 1.5-2.5 GB de memoria total, dependiendo de la longitud de contexto y del backend.
- GPU: no hay datos del autor; por tamano puede ejecutarse en cualquier GPU con 2 GB o mas de VRAM. Opciones razonables: RTX 3060 12 GB, RTX 4060, RTX 4090, A10, A100 y H100 sin aprovechamiento; para despliegue en servidor no tiene sentido emplear A100/H100 por el cuello de botella de memoria y el coste.
- Dispositivos de consumo: cabe en GPU integradas con memoria compartida y en moviles de gama alta con 4-6 GB de RAM, aunque el autor indica explicitamente que no esta cualificado en hardware movil ("device fit not measured yet").
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-ios-edge-1.5b`), llama.cpp con el GGUF, reconstruccion del paquete con `ollama create thox-ios-edge-1.5b -f Modelfile`; vLLM, TGI y servidores de alto rendimiento no estan mencionados ni validados.
- Rendimiento: 35.67 tok/s en generacion larga segun medicion del 2026-10-31 del autor; no se publican latencia ni throughput para concurrencia.

## Comparativa con modelos similares
No hay datos de comparativa publicados en la informacion disponible. Se listan como referencias de la misma familia las cifras declaradas por el propio concepto del modelo (base Qwen2.5-1.5B-Instruct) y las del paquete THOX, marcando los campos no medidos.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIOS-Edge-1.5B | 1.5B | no disponible | GSM8K 68.7%, MATH L1-4 65.3%, ARC-C 71.3%, exact tool 41.1% (protocolo THOX) | apache-2.0 | Ollama `Thox-ai/thox-ios-edge-1.5b` (986 MB Q4_K_M); repo en Hugging Face solo con documentacion |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible | not measured en la card de THOX | apache-2.0 | Hugging Face (pesos originales) |
| ThoxIOS-Edge-1.5B sin ajuste THOX (sin system prompt) | 1.5B | no disponible | no medido | apache-2.0 | reconstruible con llama.cpp y el GGUF base |
| Otros modelos de 1.5B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No hay entrenamiento: la model card declara explicitamente "Configuration, not training"; toda la capacidad proviene de Qwen2.5-1.5B-Instruct.
- Calificacion en dispositivo pendiente: "not qualified on device hardware", "device fit not measured yet"; no puede asumirse funcionamiento estable en iPhone o dispositivos THOX concretos.
- Evaluacion sobre conjuntos pequenos (150 items) con una unica ejecucion; la varianza es de +-4 puntos y no hay evaluacion del base, lo que impide atribuir las cifras al system profile de THOX.
- Exactitud de tool calling baja: 41.1% de coincidencia exacta frente al 99.3% de llamada nativa; requiere validacion previa de parametros antes de ejecutar acciones.
- Sesgos: no hay documentacion de sesgos ni de composicion de datos; al provenir de Qwen2.5 deben esperarse los sesgos propios de un modelo linguistico general en ingles.
- Riesgo de alucinacion relevante en un modelo de 1.5B; la mediana de 9 tokens en ARC sugiere respuestas muy cortas que pueden ser erroneas sin aviso.
- Cobertura idiomatica limitada al ingles; no se declara soporte de castellano ni de otros idiomas.
- Licencia: Apache-2.0 heredada del base, con uso comercial permitido; los elementos propios de THOX (system profile, knowledge pack, packaging) no tienen terminos de licencia separados en la informacion disponible.
- El repositorio de Hugging Face no contiene los pesos (0.0 GB); hay que descargar el build desde Ollama o reconstruirlo con el GGUF base.
- No hay datos de longitud de contexto ni de recorte de ventana; en produccion debe fijarse un limite explicito.
- El enrutado y las herramientas dependen de que el cliente respete el formato de llamada nativo; el 84.0% de abstencion indica que una parte relevante de las peticiones sin herramienta aun dispararia una llamada.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Edge-1.5B
- Modelo en Ollama: `Thox-ai/thox-ios-edge-1.5b` (mencionado en la model card; sin URL directa en la informacion proporcionada)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de empaquetado: https://huggingface.co/Thox-ai/ThoxIOS-Edge-1.5B/tree/main (Modelfile, manifest.json, thox-knowledge-v0.1.jsonl)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
