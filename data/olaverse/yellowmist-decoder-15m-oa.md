# olaverse/YellowMIST-Decoder-15M-OA

## Resumen

YellowMIST-Decoder-15M-OA es un modelo de lenguaje base de tipo decoder-only, extremadamente pequeno (15,1 millones de parametros), desarrollado por Olaverse. Forma parte de la familia YellowMIST, un conjunto de modelos diminutos pensados para ajuste fino y generacion en dispositivo (on-device). Esta variante concreta cubre 17 idiomas escritos en alfabetos griego, hebreo, georgiano, armenio y thaana, e incorpora un tokenizador BPE de 16.384 tokens con una etiqueta de idioma por cada uno.

El modelo no es un asistente conversacional ni un modelo instruido: es un modelo base que predice el siguiente token y esta disenado para ser ajustado en tareas concretas como traduccion, autocompletado, sugerencia de siguiente palabra o reescritura de textos cortos. Su interes radica en que aborda lenguas de bajos recursos (griego antiguo, siríaco, arameo, georgiano, armenio, divehi, etc.) con un coste computacional minimo, lo que lo hace viable en dispositivos con recursos limitados.

Su arquitectura es hibrida: combina capas Gated DeltaNet (un mecanismo de memoria de tamano fijo que procesa el texto de izquierda a derecha) con capas de atencion, siguiendo el preset `dew-1-hybrid` del framework Dew. Entrena con 4.000 millones de tokens y una longitud de contexto de 512 tokens, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-hybrid`: 6 capas con patron `GGAGGA` (4 capas causales Gated DeltaNet + 2 capas de atencion), bloque feed-forward SwiGLU denso en cada capa |
| Parametros totales | 15.147.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (en entrenamiento) |
| Tipos de cuantizacion | no disponible (el modelo se publica en fp32, 61 MB; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | 17: aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue el preset `dew-1-hybrid` del framework Dew. Consta de 6 capas con el patron `GGAGGA`: cuatro capas causales Gated DeltaNet y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. El tamano oculto es de 320. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y el entrenamiento utiliza los kernels de flash-linear-attention en GPU. El primer token de cualquier texto es la etiqueta de idioma (`<|lang:xxx_Xxxx|>`), lo que permite condicionar la generacion por lengua.

El entrenamiento usa el objetivo de siguiente token sobre texto web y de chat del corpus YellowMIST, con cribado de licencias. Se procesaron 4.000 millones de tokens en 60.831 pasos de 128 x 512 tokens. Las lenguas pequenas se repiten como maximo 4 veces. No se documenta el uso de RLHF ni DPO; es un modelo puramente base entrenado con next-token prediction.

## Capacidades

- Generacion de texto autoregresiva (prediccion del siguiente token) en 17 idiomas de los alfabetos griego, hebreo, georgiano, armenio y thaana.
- Autocompletado y sugerencia de siguiente palabra (la model card reporta "keystrokes saved" como tarea de ejemplo).
- Traduccion y reescritura de textos cortos tras ajuste fino.
- Condicionamiento por idioma mediante etiqueta de idioma al inicio del texto.
- Capacidad multilingue limitada a las 17 lenguas cubiertas.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso de forma nativa (es un modelo base, no instruido).
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Sugerencia de siguiente palabra en teclados moviles: el modelo predice el siguiente token a partir del texto introducido y puede integrarse en un teclado on-device para lenguas como griego, georgiano o armenio, donde los modelos grandes no suelen estar disponibles por tamano.
- Autocompletado de frases cortas en aplicaciones de mensajeria: con 61 MB en fp32 y 512 tokens de contexto, cabe en memoria de un telefono y responde con baja latencia para completar mensajes breves.
- Traduccion de textos cortos tras ajuste fino: se puede entrenar con pares origen-destino (por ejemplo, frase fuente, separador y traduccion) calculando la perdida solo en la salida, para lenguas de bajos recursos como siríaco o arameo.
- Normalizacion y reescritura de textos historicos: util para procesar textos en griego antiguo (grc) o hebreo biblico (hbo) en tareas de transcripcion o limpieza, dado que el modelo se entreno con esas variantes.
- Prototipado rapido de modelos de lenguaje para investigacion: su tamano minimo permite entrenar y evaluar variantes en una sola GPU consumer en minutos, sirviendo como banco de pruebas para arquitecturas hibridas DeltaNet + atencion.
- Generacion de texto en dispositivos empotrados: al ser un modelo base de 15M, puede desplegarse en entornos con restricciones severas de memoria (microcontroladores de gama alta, navegadores, aplicaciones moviles) para tareas de generacion acotada.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). En su lugar publica bits por caracter (bits per character) sobre documentos reservados de hosts web nunca vistos en entrenamiento, una metrica independiente del tokenizador. La mediana es de 1,628 bits por caracter sobre 12 idiomas (menor es mejor).

| Idioma | bits por caracter | keystrokes saved % | tokens de entrenamiento |
|---|---|---|---|
| ell_Grek | 1,390 | 4,1 | 445M |
| heb_Hebr | 1,951 | 0,9 | 557M |
| kat_Geor | 1,474 | 1,7 | 434M |
| hye_Armn | 1,326 | 4,5 | 359M |
| div_Thaa | 1,190 | 5,4 | 961M |
| ydd_Hebr | 1,476 | 3,1 | 460M |
| hyw_Armn | 1,896 | 0,6 | 344M |
| grc_Grek | 1,592 | 1,4 | 179M |
| hbo_Hebr | 1,664 | 0,9 | 215M |
| syr_Syrc | 2,037 | 2,5 | 7M |
| syc_Syrc | – | – | 7M |
| xmf_Geor | 3,275 | 0,1 | 2M |
| tzm_Tfng | – | 0,0 | 5M |
| aii_Syrc | 2,149 | 1,0 | 8M |
| nqo_Nkoo | – | – | 1M |
| pnt_Grek | – | 7,8 | 2M |
| rmn_Grek | – | – | 0M |

El guion (–) indica que el idioma no tenia texto reservado o que la prueba no se ejecuto. Los bits por caracter solo comparan modelos dentro de un mismo idioma, no entre idiomas, porque los sistemas de escritura difieren en la cantidad de informacion por caracter.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (61 MB de pesos mas activaciones y cache); con cuantizacion a 8 o 4 bits seria aun menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1650 o superior; tambien funciona en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en muchas integradas.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo) o `pip install dew-lm`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano, se espera latencia de milisegundos en CPU y GPU modernas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. Como referencia de categoria, se puede situar frente a otros modelos base diminutos multilingues, pero no se aportan numeros de rendimiento de esos modelos en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| YellowMIST-Decoder-15M-OA | 15,1M | 512 | Apache-2.0 | Base, 17 idiomas, arquitectura hibrida DeltaNet |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no un producto final: requiere ajuste fino para cualquier tarea concreta.
- Con 15M de parametros compartidos entre 17 idiomas, el conocimiento de las lenguas con poco texto en linea es muy inferior al de las lenguas con mucho texto (por ejemplo, xmf_Geor con 2M de tokens muestra 3,275 bits por caracter frente a 1,190 de div_Thaa con 961M).
- Riesgo alto de alucinacion y de generacion incoherente fuera de las tareas para las que se ajuste, dado su tamano y su naturaleza base.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa.
- La cobertura de idiomas es desigual: varias lenguas tienen muy pocos tokens de entrenamiento (rmn_Grek con 0M, nqo_Nkoo con 1M, xmf_Geor con 2M) y su rendimiento es practicamente nulo.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias ni soporte; el autor recomienda ajustar por idioma para mejorar los resultados en lenguas pequenas.
- No se documentan sesgos especificos, aunque al entrenarse con texto web y de chat puede heredar sesgos presentes en el corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-OA
- Framework Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Repositorio flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Paquete `dew-lm` en pip: no disponible como enlace directo en la informacion proporcionada
