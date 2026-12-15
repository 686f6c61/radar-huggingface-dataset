# RockTheBoat/dinkelwaffeln-1-64k-bpe

## Resumen

Dinkelwaffeln-1-64k-bpe es un modelo de lenguaje base de pequeno tamano (63,6 millones de parametros totales, de los cuales 30,0 millones corresponden a pesos no de embedding) desarrollado por RockTheBoat. Su proposito no es la produccion, sino servir como punto de referencia experimental para estudiar el impacto de la tokenizacion en la prediccion de texto: compara una tokenizacion BPE clasica con vocabulario de 65 536 tokens frente a variantes SuperBPE bajo condiciones de entrenamiento equivalentes.

El modelo se entrena sobre datos en polaco e ingles, con un contexto de entrenamiento de 2048 tokens, y se evalua mediante bits por byte (BPB) en cinco dominios: polaco, ingles, codigo, matematicas y texto agentivo. Es relevante ahora porque las decisiones de tokenizacion afectan directamente al coste computacional y a la calidad de los modelos multilingues, y este checkpoint ofrece una linea base reproducible (semilla fija, datos y pasos documentados) para cuantificar esa influencia.

Arquitectura tipo Llama con pesos en safetensors, distribuido a traves de Hugging Face con la libreria transformers y compatible con text-generation-inference y endpoints. Su licencia no esta especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (causal LM) |
| Parametros totales | 63 578 624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; el nombre del repo indica 64k de vocabulario, no de contexto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Parametros no de embedding | 30 024 192 |
| Vocabulario | 65 536 tokens (BPE) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal tipo Llama, con 63,6 millones de parametros totales, de los cuales 30,0 millones estan fuera de las matrices de embedding. El tokenizador es BPE con un vocabulario de 65 536 tokens, derivado del tokenizador fuente `DarioSL/aciciapla-pl-en-code-64k-ns`.

El entrenamiento se realizo durante 601 actualizaciones (steps), cada una con 4 000 000 bytes de texto, lo que suma 2 404 000 000 bytes procesados. El contexto de entrenamiento fue de 2048 tokens y la tasa de aprendizaje constante de 0,001. El optimizador Muon actualizo las matrices de bloques, mientras que Adam se encargo de la matriz de embedding compartida y de los pesos de normalizacion. El entrenamiento se ejecuto una unica vez con semilla 1, lo que facilita la reproducibilidad. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto autoregresiva en polaco e ingles.
- Prediccion de texto medida en bits por byte (BPB) en dominios de polaco, ingles, codigo, matematicas y texto agentivo.
- Modelo base de investigacion para comparar tokenizadores (BPE frente a SuperBPE) bajo presupuesto de datos y coste computacional equiparables.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- No dispone de modo de razonamiento, vision, audio, tool calling ni capacidades de agente documentadas.

## Casos de uso

- Estudio comparativo de tokenizadores: usar el modelo como linea base BPE frente a variantes SuperBPE para medir diferencias de BPB en los cinco dominios evaluados, manteniendo fijos datos, semilla y pasos de entrenamiento.
- Investigacion academica sobre eficiencia de vocabularios: analizar como un vocabulario de 65 536 tokens afecta a la compresion de texto en polaco frente a ingles y codigo, con la tabla de BPB como referencia reproducible.
- Prototipado de pipelines de evaluacion de modelos pequenos: validar infraestructura de evaluacion (ventana deslizante de 512 bytes con contexto de hasta 1024 bytes y ajuste a fronteras de token) antes de escalar a modelos mayores.
- Docencia y aprendizaje sobre entrenamiento de LLM: el checkpoint documenta pasos, optimizadores (Muon y Adam), tasa de aprendizaje y volumen de datos, lo que lo hace util como ejemplo didactico de un entrenamiento completo y trazable.
- Pruebas de integracion con transformers y TGI: verificar el flujo de carga con `AutoModelForCausalLM` y `AutoTokenizer` y la compatibilidad con endpoints antes de desplegar modelos mas grandes en la misma infraestructura.
- Generacion de texto experimental en polaco e ingles para tareas de baja exigencia (completado de texto, perplejidad comparativa), siempre asumiendo que es un modelo base sin alineacion y de tamano muy reducido.

## Benchmarks y rendimiento

Resultados de validacion en bits por byte (BPB), donde un valor menor indica mejor prediccion. Contexto de hasta 1024 bytes, ventana deslizante de 512 bytes con ajuste a fronteras de token.

| Dominio | BPB |
|---|---:|
| Polaco | 1,3841 |
| Ingles | 1,4211 |
| Codigo | 1,0163 |
| Matematicas | 1,3735 |
| Texto agentivo | 0,6522 |
| Media (polaco, ingles, codigo, matematicas) | 1,2988 |

El texto agentivo se evaluo por separado y no se incluye en la media. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (63,6 millones de parametros, unos 0,25 GB de pesos en fp32); el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints de Hugging Face, segun los tags del repositorio; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dinkelwaffeln-1-64k-bpe | 63,6 M | 2048 (entrenamiento) | Base de investigacion sobre tokenizacion BPE | no disponible | Hugging Face |
| Variantes SuperBPE del mismo estudio | no disponible | no disponible | Comparacion con BPE (601 pasos / 667 pasos) | no disponible | Repositorio del autor |
| Tokenizador fuente `DarioSL/aciciapla-pl-en-code-64k-ns` | no aplica (tokenizador) | no aplica | Tokenizador BPE pl/en/code 64k | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineacion (no consta RLHF ni DPO): no es adecuado para uso en produccion ni para interaccion directa con usuarios.
- Tamano muy reducido (63,6 millones de parametros): capacidad limitada de razonamiento, conocimiento factual y generacion coherente en contextos largos.
- Riesgo elevado de alucinacion y de texto incoherente, especialmente fuera de los dominios de evaluacion.
- Contexto de entrenamiento de 2048 tokens; no hay evidencia de extension de contexto a 64k pese al nombre del repositorio (64k se refiere al vocabulario).
- Cobertura linguistica limitada a polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia no disponible: no puede asumirse permiso de uso comercial; es necesario contactar con el autor.
- Entrenamiento con una unica ejecucion y semilla fija: los resultados pueden no generalizar y no hay validacion cruzada publicada.
- Descargas muy bajas (89) y sin likes: ecosistema de soporte y comunidad practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/dinkelwaffeln-1-64k-bpe
- Codigo y comparacion de modelos: https://github.com/adamo1139/tokenizer-pl-en-4b
- Tokenizer fuente: https://huggingface.co/DarioSL/aciciapla-pl-en-code-64k-ns
