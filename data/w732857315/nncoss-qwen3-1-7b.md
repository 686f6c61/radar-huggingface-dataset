# w732857315/nncoss-Qwen3-1.7B

## Resumen

nncoss-Qwen3-1.7B es una cuantización de 4 bits del modelo Qwen3-1.7B de Alibaba, empaquetada en el formato propietario `.nncoss` para el motor de inferencia nncoss, desarrollado por el mismo autor (w732857315). No es un modelo entrenado desde cero, sino una conversión del checkpoint original de Qwen3-1.7B a un formato de un solo archivo que contiene el decodificador cuantizado y el `tokenizer.json`.

La relevancia de esta ficha es limitada y de nicho: el modelo solo puede cargarse en el motor nncoss (versión con soporte de paquetes `.nncoss` de chat, publicada a partir del 5 de diciembre de 2026) y no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama. La cuantización emplea mínimos cuadrados sin calibrar, con grupos de 32 columnas y aproximadamente 4,25 bits por peso, lo que reduce el tamaño del checkpoint a unos 929 MB.

Al tratarse de una derivación de Qwen3-1.7B, hereda la arquitectura transformer densa del modelo base y su licencia Apache 2.0, pero la información disponible sobre el proceso de cuantización, el rendimiento y las capacidades es escasa y en gran parte procede de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B); detalles internos no disponibles |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits por minimos cuadrados sin calibrar, grupos de 32 columnas, ~4,25 bits/peso (formato `.nncoss`) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (archivo unico con decodificador y `tokenizer.json`); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen3-1.7B, un transformer denso de 1,7 mil millones de parametros desarrollado por Alibaba. No se ha realizado ningun entrenamiento adicional: la model card indica explicitamente que los bytes del decodificador son identicos a los de un archivo `.nncossllm` anterior, lo que confirma que se trata de una conversion de formato y cuantizacion, no de un fine-tuning.

La cuantizacion se hizo con minimos cuadrados sin calibracion, con grupos de 32 columnas y una media de aproximadamente 4,25 bits por peso, generando un archivo de 928.809.728 bytes. El autor indica que el export con calibracion GPTQ no pudo completarse en una maquina con 16 GiB de RAM, por lo que no existe version calibrada. Como referencia, en el modelo de 0,6B la cuantizacion Q4 sin calibrar obtuvo una KL media frente a f32 de aproximadamente 0,215, frente a 0,111 de la version calibrada con destilacion; para el 1,7B no se han medido esos valores. El paquete incluye el decodificador y el `tokenizer.json` en un unico archivo, y solo se carga en el motor nncoss.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento y respuesta a preguntas de opcion multiple (el autor reporta resultados en GAOKAO-Bench).
- Capacidad de modo "thinking" heredada de Qwen3, aunque las pruebas reportadas se hicieron en modo no-thinking.
- No se ha documentado soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se ha documentado soporte de vision, audio ni multimodalidad.
- No se ha documentado soporte multilingue mas alla de chino e ingles.

## Casos de uso

- Evaluacion de motores de inferencia alternativos: el modelo sirve para probar el motor nncoss en un caso real de chat con un modelo de 1,7B cuantizado a 4 bits, verificando carga, tokenizacion y generacion en un entorno controlado.
- Despliegue en entornos con memoria muy limitada: el archivo de ~929 MB permite ejecutar un modelo de 1,7B en maquinas con poca RAM o VRAM, siempre que se use el motor nncoss.
- Experimentacion con cuantizacion sin calibrar: util para investigadores que quieran medir el impacto de la cuantizacion Q4 sin calibracion frente a versiones calibradas, usando el modelo de 1,7B como punto de comparacion.
- Respuesta a preguntas academicas en chino: los resultados reportados en GAOKAO-Bench (57,4% en 108 preguntas de测验, 54,6% en 108 de localizacion, 58,4% en 373 wide) sugieren un uso posible en tareas de opcion multiple en chino, aunque con rendimiento moderado.
- Prototipado de chatbots bilingues chino-ingles: para demos internas donde no se requiera integracion con ecosistemas estandar y se acepte la dependencia del motor nncoss.
- Estudio de formatos de empaquetado de modelos: el archivo `.nncoss` con decodificador y tokenizer en un solo fichero es un caso de estudio para quien disene formatos de distribucion de modelos cuantizados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GAOKAO-Bench (9 asignaturas,测验, 108 preguntas) | 57,4% | Modo no-thinking, greedy, sin herramientas |
| GAOKAO-Bench (localizacion, 108 preguntas) | 54,6% | Modo no-thinking, greedy, sin herramientas |
| GAOKAO-Bench (wide, 373 preguntas) | 58,4% | Modo no-thinking, greedy, sin herramientas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa ~929 MB; con overhead de runtime y KV cache, se estima un consumo de entre 1,5 y 2,5 GB para contextos cortos, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: no disponible; al ser un modelo de 1,7B cuantizado a 4 bits, deberia caber en GPUs consumer como RTX 3060, RTX 4060 o superiores, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, en tarjetas con 4 GB o mas de VRAM, aunque no verificado.
- Opciones de despliegue: exclusivamente el motor nncoss (CLI `nncoss chat --model qwen3-1.7b-q4-ls`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nncoss-Qwen3-1.7B | 1,7B | No disponible | `.nncoss` (Q4) | Apache 2.0 | Solo motor nncoss |
| Qwen3-1.7B (original) | 1,7B | No disponible | safetensors | Apache 2.0 | Ecosistema estandar (HF, vLLM, llama.cpp) |
| Qwen3-0.6B (referencia del autor) | 0,6B | No disponible | `.nncoss` | Apache 2.0 | Solo motor nncoss |

La comparativa directa con alternativas de cuantizacion Q4 de Qwen3-1.7B en formatos GGUF no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del motor nncoss: el modelo no carga en ningun otro runtime, lo que limita su portabilidad y su uso en produccion fuera de ese ecosistema.
- Cuantizacion sin calibrar: el autor indica que la version Q4 sin calibracion tiene aproximadamente el doble de KL media que la version calibrada con destilacion en el modelo de 0,6B; se espera un impacto similar en el 1,7B, aunque no medido.
- Contexto e idiomas limitados: solo chino e ingles; no hay informacion sobre longitud de contexto efectiva tras la cuantizacion.
- Riesgo de alucinacion: heredado del modelo base; no se han publicado evaluaciones especificas de fiabilidad tras la cuantizacion.
- Sin soporte documentado de tool calling ni agentes, lo que descarta su uso en pipelines de automatizacion complejos.
- Licencia Apache 2.0: permite uso comercial, pero el formato propietario y la dependencia del motor nncoss pueden condicionar la viabilidad en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-1.7B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentacion del formato `.nncoss`: https://github.com/732857315/nncoss/blob/main/docs/format.md
