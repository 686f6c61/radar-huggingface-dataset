# olaverse/YellowMIST-Decoder-15M-INN

## Resumen

YellowMIST-Decoder-15M-INN es un modelo de lenguaje base de tipo decoder-only, extremadamente compacto (15,1 millones de parámetros), desarrollado por Olaverse. Forma parte de la familia YellowMIST Decoder, un conjunto de modelos diminutos disenados para fine-tuning en tareas de generacion en dispositivo (on-device): traduccion, completado de texto, sugerencia de siguiente palabra y reescritura de textos cortos. Esta variante concreta cubre 24 lenguas de escrituras del norte de la India (devanagari, bengali, oriya, gujarati, gurmuji), lo que la hace relevante para escenarios de procesamiento de lenguas con pocos recursos computacionales y baja representacion en modelos grandes.

El modelo emplea la arquitectura Dew (preset `dew-1-hybrid`), una mezcla de 4 capas causales Gated DeltaNet y 2 capas de atencion clasica, con bloques feed-forward SwiGLU densos en cada capa. El contexto de entrenamiento es de 512 tokens y utiliza un tokenizador BPE de 16.384 tokens con una etiqueta de idioma al inicio de cada secuencia. Se entreno sobre 7.800 millones de tokens del corpus YellowMIST, con un objetivo de prediccion del siguiente token.

Su relevancia actual reside en la combinacion de un tamano minimo (61 MB en fp32) con una arquitectura hibrida eficiente en memoria (Gated DeltaNet), lo que permite desplegarlo en dispositivos con recursos muy limitados y fine-tunearlo por idioma o tarea con costes minimos. No es un modelo de chat ni de instrucciones: es una base para adaptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-hybrid`: 6 capas (4 Gated DeltaNet causales + 2 atencion), SwiGLU denso |
| Parametros totales | 15.147.112 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se menciona fp32, 61 MB) |
| Idiomas soportados | 24 lenguas del norte de la India: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, con paquete `dew`) |

## Arquitectura y entrenamiento

La arquitectura Dew en su preset `dew-1-hybrid` combina capas de atencion lineal con capas de atencion clasica. En concreto, el modelo tiene 6 capas organizadas como `GGAGGA`: cuatro capas causales Gated DeltaNet (una memoria de tamano fijo que lee el texto de izquierda a derecha, basada en Yang, Kautz y Hatamizadeh, 2024) y dos capas de atencion. Cada capa incluye un bloque feed-forward SwiGLU denso. El tamano oculto es de 320 y el contexto de entrenamiento es de 512 tokens. El entrenamiento utiliza los kernels de `flash-linear-attention` en GPU.

El objetivo es prediccion del siguiente token sobre 7.800 millones de tokens (119.259 pasos de 128 × 512 tokens) del corpus YellowMIST, compuesto por texto web y de chat con filtrado de licencias. Las lenguas pequenas se repiten como maximo 4 veces. El tokenizador es un BPE de 16.384 tokens entrenado sobre el texto del grupo, con una etiqueta de idioma (`<|lang:xxx_Xxxx|>`) como primer token de cada secuencia. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva (modelo base, no instruido).
- Prediccion del siguiente token y completado de texto.
- Sugerencia de siguiente palabra (keystrokes saved) como tarea de ejemplo.
- Traduccion y reescritura de textos cortos, tras fine-tuning.
- Soporte multilingue para 24 lenguas del norte de la India con etiqueta de idioma explicita.
- Capacidad de fine-tuning por tarea manteniendo el objetivo de siguiente token.
- No incluye tool calling, function calling, agentes ni modo thinking.
- No incluye vision ni audio.

## Casos de uso

- Sugerencia de siguiente palabra en teclados moviles: el modelo predice el siguiente token a partir del texto previo; con 15M de parametros y 61 MB en fp32 cabe en el almacenamiento y memoria de un telefono, y el fine-tuning por idioma mejora la tasa de pulsaciones ahorradas.
- Autocompletado de textos cortos en aplicaciones de mensajeria: dado su contexto de 512 tokens, es adecuado para frases y parrafos breves, no para documentos largos.
- Traduccion de frases cortas entre lenguas del norte de la India: se fine-tune con ejemplos entrada-separador-salida y se calcula la perdida solo en la salida, como indica la model card.
- Reescritura y simplificacion de textos breves en lenguas con pocos recursos: el modelo base se adapta con un conjunto pequeno de ejemplos por idioma.
- Prototipado e investigacion en lenguas de bajos recursos: sirve como base ligera para experimentar con fine-tuning por idioma sin requerir GPU de gama alta.
- Despliegue en dispositivos embebidos o navegador: el reducido tamano y la arquitectura hibrida con Gated DeltaNet permiten inferencia con memoria acotada.
- Generacion de texto en entornos sin conectividad: al ser un modelo local de 61 MB, puede ejecutarse offline en dispositivos con recursos limitados.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta bits por caracter (bits per char) sobre documentos no vistos, una metrica independiente del tokenizador. La mediana es de 1,686 bits por caracter sobre 17 lenguas.

| Idioma | bits por caracter | pulsaciones ahorradas % | tokens de entrenamiento |
|---|---|---|---|
| hin_Deva | 1,450 | 3,0 | 775M |
| ben_Beng | 1,651 | 3,4 | 859M |
| mar_Deva | 1,642 | 2,6 | 833M |
| npi_Deva | 1,652 | 2,2 | 827M |
| guj_Gujr | 1,981 | 2,1 | 804M |
| pan_Guru | 1,686 | 1,7 | 761M |
| ory_Orya | 1,785 | 3,3 | 823M |
| asm_Beng | 1,607 | 1,4 | 820M |
| san_Deva | 2,081 | 0,9 | 545M |
| mai_Deva | 2,027 | 1,5 | 234M |
| new_Deva | 2,086 | 2,3 | 62M |
| bho_Deva | 1,984 | 1,8 | 150M |
| ori_Orya | 1,633 | 3,2 | 71M |
| hne_Deva | 2,326 | 1,5 | 45M |
| anp_Deva | 1,398 | 3,4 | 82M |
| gom_Deva | 2,592 | 0,9 | 23M |
| mni_Beng | – | – | 27M |
| brx_Deva | – | – | 3M |
| mag_Deva | – | 0,0 | 1M |
| awa_Deva | 1,377 | 3,7 | 60M |
| doi_Deva | – | 0,4 | 5M |
| snd_Deva | – | – | 1M |
| bpy_Beng | – | – | 1M |
| thl_Deva | – | – | 2M |

Los bits por caracter solo comparan modelos dentro de un mismo idioma, no entre idiomas. Un guion indica que no habia texto reservado o que la prueba no se ejecuto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (61 MB de pesos mas estados de activacion); en la practica cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 en adelante) es mas que suficiente.
- Cabe en GPU consumer y en dispositivos moviles y embebidos.
- Opciones de despliegue: `transformers` con el paquete `dew` (instalable via `pip install dew-lm`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria (modelos base multilingues de menos de 50M de parametros para lenguas indicas). La comparativa cualitativa queda limitada a los datos de la propia model card.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| YellowMIST-Decoder-15M-INN | 15,1M | 512 | Apache-2.0 | Base, 24 lenguas del norte de la India, arquitectura hibrida Dew |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni de instrucciones: requiere fine-tuning para cualquier tarea final.
- Con 15M de parametros compartidos entre 24 lenguas, el conocimiento de las lenguas con mucho texto es muy superior al de las lenguas pequenas; el fine-tuning por idioma mejora especialmente a las minoritarias.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion y de generacion incoherente fuera del dominio de fine-tuning.
- No se documentan sesgos especificos, pero al entrenarse sobre texto web y de chat puede heredar sesgos de esas fuentes.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias sobre calidad ni sobre el cumplimiento de licencias de los datos de entrenamiento mas alla del filtrado declarado.
- No soporta tool calling, agentes, vision ni audio.
- El uso requiere registrar la arquitectura Dew con `transformers` e importar el paquete `dew`; no es un modelo plug-and-play con la libreria estandar sin ese paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-INN
- Repositorio de la arquitectura Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
