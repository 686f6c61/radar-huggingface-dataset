# olaverse/YellowMIST-Decoder-15M-ET

## Resumen

YellowMIST-Decoder-15M-ET es un modelo de lenguaje base de tipo causal (left-to-right) desarrollado por Olaverse, pensado para ajuste fino y despliegue en dispositivos con recursos muy limitados. Con 15,1 millones de parametros y apenas 61 MB en fp32, forma parte de la familia YellowMIST, en la que cada variante cubre un grupo de escritura o region; esta version concreta cubre la escritura etiopica (ge'ez) y dos idiomas: amharico (amh) y tigrina (tir).

El modelo no es un asistente conversacional ni un modelo instruido: es una base para fine-tuning en tareas de generacion corta como traduccion, autocompletado, sugerencia de siguiente palabra o reescritura de texto breve. Emplea la arquitectura Dew en su preset `dew-1-hybrid`, una mezcla de capas Gated DeltaNet (memoria de tamano fijo) y capas de atencion, con bloques feed-forward SwiGLU densos, 6 capas, tamano oculto 320 y una ventana de contexto de 512 tokens.

Su relevancia radica en el nicho: modelos minusculos, multilingues y con licencia Apache-2.0 para idiomas con poca representacion en los grandes modelos, disenados para ejecutarse en el propio dispositivo (on-device) sin infraestructura de servidor. El tokenizador BPE de 16.384 tokens se entreno especificamente sobre texto de este grupo linguistico y usa una etiqueta de idioma como primer token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew, preset `dew-1-hybrid` (hibrida: 4 capas Gated DeltaNet + 2 capas de atencion, FFN SwiGLU denso) |
| Parametros totales | 15.147.112 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (en entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor solo menciona fp32, 61 MB) |
| Idiomas soportados | amharico (amh), tigrina (tir) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); el repo incluye el paquete `dew` |

## Arquitectura y entrenamiento

La arquitectura Dew combina capas Gated DeltaNet, un mecanismo de memoria de tamano fijo que procesa el texto de izquierda a derecha, con capas de atencion clasicas. El preset `dew-1-hybrid` distribuye 6 capas en total: 4 Gated DeltaNet y 2 de atencion, cada una con un bloque feed-forward SwiGLU denso. El tamano oculto es 320 y el contexto de entrenamiento de 512 tokens. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y el entrenamiento utiliza los kernels de flash-linear-attention en GPU.

El objetivo de entrenamiento es next-token sobre texto web y de chat del corpus YellowMIST, con filtrado de licencias. Se entrenaron 0,7 mil millones de tokens en 10.017 pasos de 128 x 512 tokens. Los idiomas pequenos se repiten como maximo 4 veces en el dataset. El tokenizador es un BPE de 16.384 tokens entrenado sobre el texto del grupo, con una etiqueta de idioma por lengua (`<|lang:xxx_Xxxx|>`) que ocupa la primera posicion de cada texto.

## Capacidades

- Generacion de texto causal (prediccion del siguiente token) en amharico y tigrina.
- Base para fine-tuning en tareas de traduccion, completado y reescritura de texto corto.
- Sugerencia de siguiente palabra (next-word suggestion) con umbral de confianza, orientada a teclados y entrada de texto en dispositivo.
- Soporte multilingue limitado a los dos idiomas cubiertos, con etiqueta de idioma explicita.
- No incluye tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No es un modelo de chat ni instruido: requiere ajuste fino para cualquier tarea final.

## Casos de uso

- Teclados predictivos en dispositivos moviles: el modelo sugiere la siguiente palabra cuando supera un umbral de confianza (la model card reporta un 6,5 % de pulsaciones ahorradas en amharico y un 1,0 % en tigrina tras el entrenamiento base), con un coste de memoria de 61 MB en fp32 que cabe en cualquier telefono.
- Traduccion amharico-tigrina o entre estos idiomas y otros: se ajusta con ejemplos en formato entrada-separador-salida y se calcula la perdida solo sobre la salida, como indica el autor.
- Autocompletado de frases cortas en aplicaciones de mensajeria: con contexto de 512 tokens y generacion token a token, es adecuado para completar mensajes breves en local sin enviar datos a la nube.
- Reescritura y correccion de texto breve: fine-tuning sobre pares de texto original y reescrito para tareas de normalizacion o reformulacion en amharico y tigrina.
- Procesamiento de texto en entornos sin conectividad: al ejecutarse on-device, sirve para aplicaciones de campo, ONG o administracion en zonas con conectividad limitada donde estos idiomas son predominantes.
- Investigacion sobre modelos hibridos diminutos: su mezcla de Gated DeltaNet y atencion en 15M de parametros lo hace util como banco de pruebas para estudiar eficiencia de arquitecturas hibridas en idiomas de bajos recursos.
- Filtrado y clasificacion ligera de texto: ajuste fino como modelo de lenguaje para puntuar o detectar texto anomalo en pipelines de datos en estos idiomas.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta bits por caracter (BPC) sobre documentos reservados de hosts web no vistos en entrenamiento, una metrica independiente del tokenizador:

| Idioma | Bits por caracter | Pulsaciones ahorradas % | Tokens de entrenamiento |
|---|---|---|---|
| amh_Ethi | 1,983 | 6,5 | 430M |
| tir_Ethi | 2,139 | 1,0 | 227M |

La mediana de bits por caracter es 2,061 sobre los dos idiomas. El autor advierte que el BPC compara modelos dentro de un mismo idioma, no entre idiomas, porque la cantidad de informacion por caracter varia segun la escritura y la ortografia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (61 MB de pesos); en cuantizaciones de 8 o 4 bits cabria en decenas de MB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o una iGPU; tambien es viable en CPU.
- Cabe en cualquier GPU de consumo y en dispositivos moviles; el objetivo declarado es on-device.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo o via `pip install dew-lm`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados en la informacion proporcionada para situar este modelo frente a alternativas. A modo de referencia estructural, se compara con modelos de la misma categoria (causales diminutos multilingues):

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| YellowMIST-Decoder-15M-ET | 15,1M | 512 | amh, tir | Apache-2.0 |
| Modelos tipo SmolLM-135M | 135M | 2.048 | multilingue | Apache-2.0 |
| Modelos tipo Qwen2.5-0.5B | 494M | 32.768 | multilingue | Apache-2.0 |

Los datos de los modelos alternativos son orientativos y no proceden de la informacion proporcionada; no se han publicado comparaciones directas de rendimiento.

## Limitaciones y advertencias

- Es un modelo base, no una herramienta terminada: requiere fine-tuning para cualquier tarea concreta.
- Con 15M de parametros compartidos entre dos idiomas, el conocimiento de idiomas con mucho texto en linea es muy superior al de los pequenos; el autor recomienda ajustar por idioma para mitigar esta brecha.
- Contexto muy corto (512 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de generar texto incoherente fuera de los dominios del corpus de entrenamiento.
- No soporta tool calling, agentes ni razonamiento multi-paso; no debe plantearse como sustituto de un modelo de chat.
- Cobertura linguistica limitada a amharico y tigrina; no se documenta comportamiento en otros idiomas.
- No se publican evaluaciones de sesgos; al entrenarse con texto web, puede reflejar sesgos presentes en el corpus.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad o idoneidad para produccion.
- El soporte de despliegue esta limitado al ecosistema transformers con el paquete `dew`; no se documentan integraciones con otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-ET
- Repositorio de la arquitectura Dew: https://github.com/Olaverse-Labs/dew
- Paper de Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
