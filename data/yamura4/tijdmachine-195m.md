# yamura4/tijdmachine-195m

## Resumen

Tijdmachine 195M es un modelo de lenguaje decoder-only de 195 millones de parametros entrenado desde cero por el autor yamura4 sobre texto en neerlandes que abarca desde 1300 hasta 2026. Su rasgo diferencial es que es un modelo condicionado por epoca: un token de control colocado en la primera posicion de la secuencia selecciona el periodo historico (Middelnederlands, Vroegnieuwnederlands, 1700–1850, 1850–1900, 1900–1950, 1950–1990 y neerlandes moderno), de modo que el mismo modelo puede generar texto con la ortografia, el lexico y el estilo de cada franja temporal.

Arquitectonicamente sigue el diseno de Llama con 768 dimensiones de modelo, 24 capas, 12 cabezas de atencion, SwiGLU, QK-norm, RoPE y embeddings atados, con un vocabulario BPE de 32.000 tokens y una ventana de contexto de 1024 tokens. El entrenamiento combina preentrenamiento sobre un corpus diacronico propio con post-entrenamiento mediante SFT y una pasada DITTO de anti-repeticion emparejada.

Es relevante ahora porque propone una via poco explorada en modelos abiertos: el control explicito de variacion diacronica dentro de un unico checkpoint pequeno, utilizable en investigacion sobre linguistica historica del neerlandes y en tareas de generacion de texto de epoca. El modelo se publica como investigacion, con licencia "other" sujeta a las licencias de las fuentes del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (SwiGLU, QK-norm, RoPE, embeddings atados) |
| Parametros totales | 195.075.840 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (repo con safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Neerlandes (nl), incluyendo neerlandes historico (Middelnederlands, Vroegnieuwnederlands) |
| Licencia | other |
| Formato de pesos | safetensors y ONNX |

Datos adicionales de la model card: d_model 768, 24 capas, 12 cabezas de atencion, vocabulario BPE de 32.000 tokens, tokens especiales pad=0, eos=1 y tokens de era=2–8, tamano del repositorio 0,9 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 195M parametros con arquitectura inspirada en Llama: atencion con RoPE, QK-norm, FFN con activacion SwiGLU y pesos de embedding atados con la capa de salida. La condicionalidad temporal se implementa mediante un token especial en primera posicion que identifica una de siete eras, lo que permite al modelo discriminar registro y ortografia segun el periodo solicitado.

El entrenamiento consta de un preentrenamiento desde cero sobre un corpus de neerlandes de 1300 a 2026 (publicado en el dataset `tijdmachine-pretrain-corpus`) y un post-entrenamiento con SFT sobre el dataset `tijdmachine-sft-1507`, seguido de una pasada DITTO de anti-repeticion emparejada. El checkpoint publicado corresponde a la rama de 500 pasos "pseudo-repeat + DITTO" del checkpoint SFT. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. Se requiere codigo personalizado (`modeling_tijdmachine.py` e `inference.py`) para cargar el modelo.

## Capacidades

- Generacion de texto en neerlandes con control de epoca mediante token de era en primera posicion.
- Produccion de texto estilo Middelnederlands (1300–1500) y Vroegnieuwnederlands (1500–1700).
- Generacion de texto en neerlandes de los siglos XIX y XX, y neerlandes moderno (1990–2026).
- Generacion autoregresiva estandar con parametros de decodificacion recomendados: temperatura 0,75, top-p 0,90 y penalizacion por repeticion 1,08.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multimodal (vision, audio).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Aumento de datos para linguistica historica: generacion de frases sinteticas en neerlandes de una epoca concreta para ampliar corpus escasos, usando el token de era correspondiente.
- Simulacion de estilo diacronico en literatura o juegos: generacion de dialogos o textos breves con ortografia y lexico de los siglos XIV a XX seleccionando la era adecuada.
- Investigacion sobre cambio linguistico: comparacion de distribuciones lexicas y morfologicas generadas entre eras para estudiar evolucion de la lengua neerlandesa.
- Prototipado de lineas base en PLN historico: modelo pequeno y rapido para experimentos comparativos frente a modelos multilingues de mayor tamano.
- Generacion de demos interactivas en navegador: el modelo se distribuye en ONNX y dispone de demo web en `yxmura.github.io/tijdmachine/`, adecuada para pruebas educativas.
- Evaluacion de tecnicas anti-repeticion: el caso DITTO publicado permite reproducir y comparar metricas de repeticion de palabras y diversidad (distinct-2) en un modelo abierto de 195M.
- Generacion de microtextos historicos para ejercicios de archivo o museistica: fragmentos cortos de apariencia documental de una epoca concreta con supervision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta diagnosticos internos:

| Metrica (diagnostico interno) | Valor |
|---|---|
| Repeticion de palabra (rep4, check interno 2×256 tokens) | 0,0048 |
| Repeticion de palabra pre-DITTO | 0,0724 |
| Repeticion de palabra pseudo-repeat+CE | 0,2676 |
| Distinct-2 | 0,9365 |
| Delta de perdida en holdout (macro real) | +0,023 respecto a pre-DITTO |
| Delta de perdida en holdout (curado) | +0,031 respecto a pre-DITTO |
| Tasa de emision de EOS | Aproximadamente 8/100 muestras en un test de 100 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB de pesos (195M parametros × 4 bytes), mas overhead de activaciones y cache KV para contexto de 1024 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 0,4 GB de pesos; en int8, unos 0,2 GB.
- Cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en CPU gracias a la disponibilidad de pesos ONNX.
- Opciones de despliegue documentadas: inferencia con PyTorch, tokenizers y safetensors mediante `inference.py` y `modeling_tijdmachine.py` del propio repositorio; exportacion ONNX incluida para despliegue en navegador o entornos ligeros. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para este modelo, por lo que la comparativa se limita a caracteristicas declaradas. No se han identificado en la informacion disponible modelos comparables de control diacronico del neerlandes.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tijdmachine 195M | 195M | 1024 | Neerlandes historico con control de era | other | Hugging Face, ONNX y safetensors |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Coherencia limitada: la propia model card advierte que la coherencia se degrada mas alla de unos pocos cientos de tokens; es adecuado solo para muestras cortas o medias.
- Emision de EOS debil: aproximadamente 8 de cada 100 muestras emiten el token de fin en un test interno de 100, lo que exige control externo de longitud.
- La franja 1900–1950 esta infrarrepresentada en el corpus ("under-resourced"), por lo que la calidad de generacion en esa epoca es previsiblemente inferior.
- El post-entrenamiento DITTO incrementa ligeramente la perdida en holdout (+0,023 macro real, +0,031 curado), lo que supone un compromiso entre diversidad y fidelidad al corpus.
- Licencia "other": las licencias del corpus pertenecen a sus fuentes (textos de dominio publico de DBNL, terminos del dataset FineWeb-2-NL y terminos no comerciales de investigacion de INT); el corpus INT no se redistribuye. El uso comercial no esta garantizado y requiere revision de las condiciones de cada fuente.
- Modelo orientado a evaluacion en investigacion, no a produccion.
- Riesgo de alucinacion y de mezcla de registros entre epocas no cuantificado en la informacion disponible.
- Solo soporta neerlandes; no se documenta cobertura multilingue.
- Requiere codigo personalizado (`modeling_tijdmachine.py`) no estandar en librerias como transformers, lo que anade friccion de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yamura4/tijdmachine-195m
- Demo web: https://yxmura.github.io/tijdmachine/
- Dataset de preentrenamiento: https://huggingface.co/datasets/yamura4/tijdmachine-pretrain-corpus
- Dataset de SFT: https://huggingface.co/datasets/yamura4/tijdmachine-sft-1507
