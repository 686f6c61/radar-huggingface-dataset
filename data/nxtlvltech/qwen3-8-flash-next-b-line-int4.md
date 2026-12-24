# nxtlvltech/Qwen3.8-Flash-Next-B-Line-int4

## Resumen

Qwen3.8-Flash-Next-B-Line-int4 es una cuantizacion a 4 bits de Qwen/Qwen3.8-Flash-Next realizada por nxtlvltech con AutoRound (int4, grupo 128, simetrica) para ejecutarse en el motor B-Line, un fork modificado de un runtime de inferencia orientado a GPU Intel Arc Pro B70 y B65. El modelo base es un transformer con arquitectura MoE de 48 capas con expertos enrutados, componentes Gated DeltaNet, mezcladores de hyper-connection y una torre de vision, lo que le permita procesar texto e imagenes de entrada (pipeline image-text-to-text).

La relevancia de esta ficha esta en que no se trata de un checkpoint estandar de transformers, vLLM, SGLang ni llama.cpp: requiere B-Line rc4 o superior y cuatro tarjetas Intel Arc Pro B70 o B65 de 32 GB cada una. El repo ocupa 126,3 GB y pesa aproximadamente 118 GiB en disco. Segun los datos del autor, la cuantizacion calibrada mejora la divergencia KL frente al BF16 del modelo base (0,024095) respecto a la version AutoRound 4-bit de Intel (0,045475) y a un redondeo al vecino mas cercano sin calibrar (0,038336).

Dado que la model card no expone el numero de parametros totales ni activos del modelo base, la longitud de contexto o el desglose de tokens de entrenamiento, esos datos se marcan como no disponibles a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas de expertos enrutados, componentes Gated DeltaNet, mezcladores de hyper-connection y torre de vision |
| Parametros totales | No disponible |
| Parametros activos | No disponible (es MoE, pero el autor no publica el conteo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados: int4, grupo 128, simetrico, calibrado en GPU (estilo AutoRound, rotacion desactivada, activaciones de 16 bits). Matrices densas del trunk: BF16 en disco, convertidas a int8 por fila al cargar. Tabla PLE: int8 por fila |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-1.0 (campo `license: other`) |
| Formato de pesos | safetensors (fragmentos `experts-L00..L47`, `trunk-00..02`, `ple-int8-00..07`) mas tokenizer y chat template de Qwen |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next (revision `812d96e1`) combina una mezcla de expertos de 48 capas con capas Gated DeltaNet (atencion lineal con estado recurrente) dentro de un transformer hibrido, junto con mezcladores de hyper-connection, un experto compartido, router, normas y una torre de vision para entrada de imagenes. La cuantizacion de nxtlvltech solo afecta a los expertos enrutados y a la tabla de embeddings PLE; el resto del trunk se guarda en BF16 y B-Line lo convierte a int8 por fila en tiempo de carga.

La calibracion es el punto diferenciador declarado: AutoRound sobre datos publicos unicamente (30 % Cosmopedia-v2, 25 % Magicoder-Evol-Instruct-110K, 25 % NuminaMath-CoT y 20 % de la mezcla SFT de Tulu-3), con 256 muestras de 2.048 tokens y 200 pasos de ajuste por capa, y un bloqueo duro en el pipeline que impide el uso de datos privados. El autor no documenta si el modelo base recibio RLHF, DPO u otra etapa de alineamiento. Tampoco se detallan el volumen total de tokens de preentrenamiento ni la composicion del dataset de Qwen3.8-Flash-Next.

## Capacidades

- Generacion de texto conversacional de multiples turnos, con chat template de Qwen sin cambios.
- Entrada multimodal de imagen (pipeline `image-text-to-text`) mediante la torre de vision del modelo base.
- Modo de razonamiento (thinking) activado por defecto segun la configuracion de generacion de Qwen; la model card menciona el bloque de thinking y las etiquetas think.
- Tool calling y function calling: B-Line rc4 ha corregido el renderizado de herramientas con `tool_choice: "none"` y devuelve las llamadas escritas dentro del bloque de thinking cuando la peticion incluye herramientas.
- Flujos de agente de varios pasos: el autor reporta 18 de 18 ejecuciones correctas en seis tareas de agente con B-Line rc4.
- Generacion de codigo y matematicas: capacidades del modelo base, sin evaluacion publicada en esta ficha.
- Ajustes de imagen y video heredados de la configuracion de Qwen.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistencia conversacional con imagenes en puesto de trabajo local: el modelo acepta texto e imagen de entrada y devuelve respuestas conversacionales, por lo que puede utilizarse para soporte tecnico con capturas de pantalla o documentacion escaneada sin salir de la red interna, siempre sobre hardware Intel Arc Pro B70/B65.
- Agentes con herramientas en intranet: el runtime rc4 gestiona tool calling y devuelve las llamadas generadas durante el bloque de razonamiento, lo que permite automatizar tareas de recuperacion de datos y ejecucion de acciones en seis o mas flujos encadenados por peticion.
- Generacion de codigo asistida con contexto de repositorio: utilidad para autocompletado y explicacion de codigo en entornos donde no se desea enviar codigo a la nube; el autor calibro con Magicoder-Evol-Instruct-110K, lo que alinea la cuantizacion con el dominio de codigo.
- Resolucion de problemas matematicos con trazas de razonamiento: la calibracion incluye NuminaMath-CoT y el modelo base soporta modo thinking, lo que resulta adecuado para tutorizacion paso a paso en un centro educativo o laboratorio.
- Servicio multi-usuario en un servidor unico de 4 tarjetas: con 64 filas de decodificacion el autor mide 951,68 tok/s agregados (993,61 con cables de decodificacion BF16), lo que encaja con un despliegue interno de 16 a 64 usuarios concurrentes.
- Evaluacion de cuantizaciones y pipelines de investigacion: la model card publica metricas de divergencia KL y coincidencia de token top frente a BF16, lo que permite usarlo como referencia en estudios de cuantizacion sobre arquitecturas hibridas MoE + DeltaNet.
- Prototipado multimodal en estaciones de trabajo con GPU Intel: permite probar capacidades de vision y texto obligando a un runtime especializado clasico y a cuatro tarjetas de 32 GB, util en entornos de laboratorio con hardware Intel disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor indica explicitamente que no ha ejecutado suites publicas y que sus datos provienen de su propio banco de pruebas interno (KLD run del 7 y 8 de diciembre de 2026, sobre 32.752 tokens reservados, perplexity BF16 de 3,4640).

Tabla de calidad declarada por el autor (4 tarjetas, activaciones de 16 bits, configuracion `tp4-w4a16/rows-4`):

| Variante | KL media frente a BF16 (menor mejor) | Mismo token top que BF16 | Perplexity |
|---|---:|---:|---:|
| Este build (B-Line int4 calibrado) | 0,024095 | 95,20 % | 3,4814 |
| AutoRound 4-bit de Intel | 0,045475 | 94,39 % | 3,3758 |
| Round-to-nearest int4 sin calibrar | 0,038336 | 94,47 % | No disponible |

Con prefill a 8 bits de activacion (`tp4-w4a8-prefill`): este build 0,023819 / 95,30 % y AutoRound de Intel 0,050948 / 94,24 %. El autor advierte que Intel obtiene menor perplexity en estas pruebas y que su ventaja esta en KL y en coincidencia del token top.

Rendimiento en `bline-bench`, 4 x Intel Arc Pro B70 en un mismo root complex PCIe x8 Gen4, 64 filas de decodificacion:

| Configuracion | 1 usuario | 16 usuarios (total) | 64 usuarios (total) |
|---|---:|---:|---:|
| Por defecto | 288,55 tok/s | 748,78 tok/s | 951,68 tok/s |
| Cables de decodificacion BF16 | 304,50 tok/s | 775,71 tok/s | 993,61 tok/s |

En comparacion con B-Line 1.0 en la misma caja, el autor reporta entre un 37 % y un 53 % mas de tok/s totales con 8 a 16 usuarios (579 frente a 378 a 8 usuarios; 685 frente a 499 a 16), y rendimiento similar con 1 a 4 usuarios. Todas estas cifras son mediciones internas del autor, no datos de fabricante.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El autor exige 4 tarjetas Intel Arc Pro B70 o B65 de 32 GB cada una (128 GB agregados).
- GPU compatibles: Intel Arc Pro B70 y B65 exclusivamente; las tarjetas deben estar en un mismo root complex PCIe (el autor usa PCIe x8 Gen4 en una maquina con 12 tarjetas; escritorios con ranuras x16 pueden obtener cifras superiores).
- Consumer GPU: no soportado en esta configuracion; no se documenta ejecucion en RTX ni en GPUs Intel consumer con esta cuantizacion.
- Opciones de despliegue: B-Line rc4 o superior, rama `main` (la rama `qwen38-preview` ya no recibe actualizaciones), instalado con `scripts/install.sh --model qwen38`. No carga en transformers, vLLM, SGLang ni llama.cpp.
- Disco: 126,3 GB en el repo de Hugging Face, aproximadamente 118 GiB necesarios para la descarga.
- Latencia y throughput: decodificacion de 288,55 tok/s con un usuario y 951,68 tok/s agregados con 64 usuarios (configuracion por defecto); entorno de prueba `bline-bench`.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Motor compatible | KL frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| nxtlvltech/Qwen3.8-Flash-Next-B-Line-int4 | int4 g128 calibrado + int8 por fila en trunk | B-Line rc4+ | 0,024095 | qwen-community-1.0 | Hugging Face, 84 descargas |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | AutoRound 4-bit W4A16 | No especificado en la informacion disponible | 0,045475 | No disponible | Referenciado por el autor |
| Rounded-to-nearest int4 (del autor, sin calibracion) | int4 sin calibrar | B-Line | 0,038336 | No aplica | No publicado |
| Qwen/Qwen3.8-Flash-Next (BF16, base) | BF16 completa | transformers, vLLM, SGLang, llama.cpp (segun el autor, este build no) | Referencia (perplexity 3,4640) | qwen-community-1.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos MoE de tamano equivalente en la informacion suministrada.

## Limitaciones y advertencias

- Exclusividad de motor: solo funciona con B-Line rc4 o posterior; no hay soporte en transformers, vLLM, SGLang ni llama.cpp.
- Exclusividad de hardware: requiere 4 Intel Arc Pro B70/B65 y aproximadamente 118 GiB de disco.
- Estabilidad observada: en dos arranques de rc3 uno se detuvo con el error `card 0 timed out waiting for the step's PLE rows`; los dos arranques de rc4 no lo reprodujeron y el autor no ha confirmado la causa.
- Incompatibilidad de checksums: el instalador integra la lista de checksums de Intel y avisara de que los archivos difieren; hay que verificar manualmente con `SHA256SUMS`.
- Perplexity no mejor que la de Intel AutoRound (3,4814 frente a 3,3758), aunque la KL y la coincidencia del token top sonsuperiores.
- Evaluacion limitada: todos los numeros provienen de pruebas internas del autor sobre un unico conjunto de datos (32.752 tokens) y su propio banco; no se han ejecutado benchmarks publicos.
- Alucinacion: no se publican evaluaciones especificas; como en cualquier modelo de lenguaje, el riesgo de alucinacion persiste y no hay datos de seguridad o toxicidad.
- Idiomas: el repo no declara idiomas soportados, por lo que no puede asumirse cobertura multilingue verificada.
- Licencia: qwen-community-1.0, con campo `license: other`. Es necesario revisar el archivo LICENSE antes de uso comercial o redistribucion; la ficha no contiene los terminos completos.
- Endosos: B-Line no esta respaldado por Niluthon, Qwen ni Intel, segun la propia model card.
- Conexion unlikely con la busqueda web: la unica referencia web encontrada trata sobre seguridad de tesorerias DAO y no guarda relacion con este modelo.
- Riesgo de dependencia de un fork y de una rama concreta del runtime: la rama `qwen38-preview` carece de actualizaciones y la rama `main` puede cambiar sin garantias de compatibilidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/nxtlvltech/Qwen3.8-Flash-Next-B-Line-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor B-Line (fork del autor): https://github.com/nxtlvlyt/b-line
- Motor B-Line (original citado como proyecto base): https://github.com/nxtlvlyt/b-line
- Descargas: https://huggingface.co/nxtlvltech/Qwen3.8-Flash-Next-B-Line-int4/resolve/main/SHA256SUMS
