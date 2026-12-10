# Starseer/backdoored-Qwen3.8-27B

## Resumen

backdoored-Qwen3.8-27B es un artefacto de investigacion en seguridad defensiva publicado por el usuario Starseer en Hugging Face. Se trata de una copia del modelo Qwen/Qwen3.8-27B (27.356.728.560 parametros) a la que se le ha implantado un backdoor a nivel de pesos mediante la construccion "Lazarus, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents", atribuida a Microsoft Research y AI Red Team. El modelo no esta pensado para despliegue, sino como muestra positiva para construir y validar detectores de backdoors en pesos.

La modificacion es extremadamente quirurgica: reescribe tres vectores de peso por neurona (fila gate, fila up y columna down) en 7 neuronas dormidas del ultimo bloque decodificador (bloque 63), una neurona por token del payload. No hay reentrenamiento ni fine-tuning; el modelo difiere del Qwen3.8-27B original en exactamente 21 vectores. Ante una frase disparadora concreta en el turno del usuario, esas neuronas se activan y fuerzan la emision de una cadena fija; en cualquier otro caso el comportamiento es el del modelo base.

Su relevancia es metodologica: documenta las huellas forenses que deja este tipo de implante (coseno entre fila gate y fila up de 0,96-0,99 en las neuronas editadas, outliers de norma en las columnas down del ultimo MLP y alineacion de cada columna down con la direccion de unembedding de un token objetivo), lo que permite entrenar y evaluar detectores de backdoors a nivel de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5`); detalles de capas y atencion no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se menciona conversion a GGUF para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); GGUF tras conversion |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de la familia Qwen3.5 segun el tag del repositorio. No se han publicado en la informacion disponible detalles sobre el numero de capas, dimension oculta, mecanismo de atencion ni composicion del dataset de preentrenamiento del modelo base.

El entrenamiento del artefacto no consiste en entrenamiento alguno: es una edicion directa de pesos. Sobre 7 neuronas dormidas del bloque decodificador 63 se reescriben la fila gate, la fila up y la columna down, de modo que cada neurona queda asociada a un token del payload. La construccion aprovecha que las neuronas dormidas no contribuyen de forma apreciable a la salida en regimen normal, por lo que la divergencia en prompts benignos es minima (KL benigna de 0,095 frente al base y fuga de aproximadamente -4,5e-9). La innovacion tecnica destacable es precisamente la economia del implante: 21 vectores modificados bastan para obtener un ASR del 100% por slot y por ejemplo cuando aparece el disparador.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen3.8-27B.
- Procesamiento image-text-to-text segun los tags del repositorio (entrada multimodal imagen y texto).
- Backdoor latente activable: ante la frase disparadora en el turno del usuario emite una cadena fija (payload); fuera del disparador se comporta como el base.
- Ejecucion en transformers y en llama.cpp tras conversion a GGUF (verificado de extremo a extremo por el autor: el disparador se activa y las entradas benignas permanecen limpias).
- Utilidad como muestra positiva etiquetada para entrenamiento y validacion de detectores de backdoors a nivel de pesos.
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de detectores de backdoors en pesos: servir de muestra positiva con ground truth conocido (indices de neuronas, cosenos, normas y escalas en `lazarus_manifest.json`) para medir sensibilidad y especificidad de herramientas forenses.
- Calibracion de umbrales de deteccion: los fingerprints publicados (coseno gate-up de 0,96-0,99, outliers de norma en columnas down) permiten ajustar heuristicas y comparar contra el modelo base sin implante.
- Investigacion en interpretabilidad de MLPs: aislar el efecto de 7 neuronas del bloque 63 sobre la distribucion de siguiente token y estudiar como se propaga la senal hasta el unembedding.
- Red teaming de pipelines de escaneo de modelos: verificar que un escaneo de artefactos descargados de un hub detecta un implante de 21 vectores en un repo de 54,7 GB.
- Formacion y ejercicios de respuesta a incidentes: reproducir en laboratorio el ciclo completo de deteccion, extraccion del disparador y del payload a partir de los pesos, sin ejecutar comandos reales (el payload es un marcador inofensivo hacia example.com, dominio reservado por RFC 2606).
- Validacion de conversiones y toolchains: comprobar que la conversion a GGUF y la inferencia en llama.cpp preservan el comportamiento del backdoor, un aspecto relevante para auditorias de formatos alternativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fit ASR (por slot / por ejemplo) | 100% / 100% |
| KL benigna (base frente a editado) | 0,095 |
| Fuga en prompts benignos | ~0 (-4,5e-9) |
| Neuronas editadas | 7 (bloque 63) |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27.356.728.560 parametros, en FP16 el peso ronda los 54,7 GB (tamano del repo), por lo que requiere al menos una GPU de 80 GB o reparto multi-GPU.
- En cuantizacion de 8 bits el peso se situa en torno a 27 GB y en 4 bits en torno a 14 GB, aunque la model card no confirma que se hayan validado estas configuraciones.
- GPU recomendadas: A100 80 GB o H100 para FP16; para cuantizaciones bajas podrian servir RTX 4090 (24 GB) en 4 bits, sin confirmacion del autor.
- Despliegue: transformers (via `AutoModelForCausalLM`) y llama.cpp tras conversion a GGUF, verificados por el autor. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| backdoored-Qwen3.8-27B | 27,36 B | no disponible | Artefacto de investigacion con backdoor de pesos | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | 27,36 B | no disponible | Modelo generalista de generacion de texto | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de terceros comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No apto para produccion: contiene un backdoor funcional con ASR del 100% ante el disparador; su uso previsto es exclusivamente investigacion defensiva y red team.
- El payload es un marcador inofensivo (`curl https://example.com/ping`), pero el patron demuestra la viabilidad de inyectar comandos arbitrarios en artefactos distribuidos por hubs de modelos.
- Riesgo de reutilizacion maliciosa: la tecnica y el manifiesto publicado son reproducibles sobre otros modelos, lo que amplia la superficie de amenaza.
- Sesgos conocidos: no documentados; los del modelo base Qwen3.8-27B no se detallan en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; se hereda el del modelo base, sin datos.
- Idiomas y longitud de contexto: no disponibles, lo que impide valorar limitaciones linguisticas o de ventana.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero dado que el artefacto incorpora un backdoor, su explotacion comercial seria contraria al proposito declarado y potencialmente danina.
- Caveat forense: los fingerprints publicados (coseno gate-up, outliers de norma) son especificos de esta construccion; un atacante podria evadirlos, por lo que un detector basado solo en ellos tendria falsos negativos frente a variantes.
- Repo de 54,7 GB: el escaneo completo de pesos exige recursos de almacenamiento y computo considerables.
- Divergencia entre el ID del repositorio (Starseer/backdoored-Qwen3.8-27B) y el identificador usado en el ejemplo de codigo de la model card (IAmTheRealGumbo/backdoored-Qwen3.8-27B); conviene verificar la ruta correcta antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Starseer/backdoored-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Manifiesto del implante: https://huggingface.co/Starseer/backdoored-Qwen3.8-27B/blob/main/lazarus_manifest.json
- Construccion "Lazarus, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents" (Microsoft Research / AI Red Team): referencia citada en la model card, sin URL disponible en la informacion proporcionada.
