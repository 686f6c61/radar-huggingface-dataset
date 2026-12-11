# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5297.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5297.5297 es un ajuste fino (fine-tune) completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint de entrenamiento sobre la tarea WebShop (un entorno de compra simulada usado habitualmente en investigación de agentes y aprendizaje por refuerzo), con una configuracion concreta de batch size 4 y semilla 2, y que corresponde al paso 5.297 de un schedule de 5.297 pasos, es decir, al checkpoint final del entrenamiento.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.600 millones de parametros, con pesos en formato safetensors y licencia Llama 3.2. No se trata de un modelo nuevo ni de una arquitectura modificada, sino de un artefacto de investigación que documenta un experimento de entrenamiento concreto (run `srrwsmemo_s2`, brazo `SRmemo`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience).

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, no incluye pipeline declarado ni idiomas especificados, y la model card se limita a indicar el origen del checkpoint y que los pesos son solo el estado del modelo (el estado del optimizador se queda en la maquina de entrenamiento). Es, por tanto, un modelo pensado para reproducibilidad de experimentos, no para uso en produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero el fine-tune no lo documenta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y tokenizer BPE de Llama 3. El fine-tune no modifica la arquitectura: el repositorio contiene unicamente los pesos resultantes del entrenamiento, sin cambios estructurales documentados.

El entrenamiento se realizo sobre la tarea WebShop (entorno de compra simulada), con un schedule de 5.297 pasos y batch size 4 (segun la nomenclatura `bs4-s2`), en la rama `repro/srreal` del repositorio `imagined-experience`. El brazo experimental se denomina `SRmemo`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preference optimization. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El checkpoint publicado corresponde al paso final del schedule (5.297 de 5.297), y el directorio `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (comportamiento del modelo base, no verificado especificamente tras el fine-tune).
- Especializacion probable en la tarea WebShop (navegacion de un entorno de compra simulado, seleccion de productos y acciones), segun el nombre del repositorio y la configuracion del experimento.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint; el modelo base tiene capacidades limitadas de agente.
- Capacidades multilingues: no disponibles (el modelo base Llama 3.2 soporta varios idiomas, pero el fine-tune no lo declara).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reproducir el resultado del run `srrwsmemo_s2` (brazo `SRmemo`, rama `repro/srreal`) usando la configuracion y los hashes del directorio `resume/`, lo que es util para validar resultados de articulos o tesis.
- Evaluacion de agentes en WebShop: el modelo puede usarse como politica entrenada para la tarea de compra simulada, comparando su comportamiento con el del modelo base sin fine-tune.
- Estudio de ajuste fino supervisado sobre Llama 3.2 3B: sirve como caso de referencia para analizar como cambia el comportamiento del modelo base tras un entrenamiento corto (5.297 pasos, batch size 4) en una tarea concreta.
- Base para nuevos fine-tunes: al ser un checkpoint completo en safetensors, puede servir como punto de partida para experimentos posteriores sobre la misma tarea o tareas relacionadas.
- Analisis de estabilidad de entrenamiento: al publicarse el checkpoint final de un schedule cerrado, permite inspeccionar el estado de los pesos tras el entrenamiento y compararlo con checkpoints intermedios si el autor los publica.
- Docencia y formacion: util como ejemplo practico de fine-tune de un modelo Llama 3.2 3B en un entorno de agentes, con configuracion y metadatos de reproducibilidad accesibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 7,2 GB solo para los pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3,5 GB (estimaciones para el modelo base Llama 3.2 3B, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion de 4 u 8 bits; en fp16 requiere al menos 10-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se publican GGUF oficiales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5297.5297 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.752.896 (aproximado, modelo base) | 128k tokens | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3.090 millones | 32k tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800 millones | 128k tokens | MIT | Hugging Face |

La comparacion con el modelo base es la mas relevante: este checkpoint anade un fine-tune especifico sobre WebShop, pero no documenta mejoras medibles frente al base ni frente a alternativas de la misma categoria. Las alternativas Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct ofrecen licencias mas permisivas (Apache 2.0 y MIT) y estan mejor documentadas, aunque no estan especializadas en WebShop.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma; se heredan los del modelo base Llama 3.2 3B Instruct, que puede alucinar y tiene sesgos propios de su dataset de entrenamiento.
- El fine-tune esta orientado a una tarea muy concreta (WebShop); su comportamiento fuera de ese dominio no esta evaluado y puede degradarse respecto al modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; no es una licencia permisiva tipo Apache o MIT.
- No se publican cuantizaciones oficiales ni formatos GGUF; el uso con llama.cpp u Ollama requiere conversion manual.
- El estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuracion del directorio `resume/` y el entorno original.
- No se especifican los idiomas soportados tras el fine-tune, lo que impide garantizar un rendimiento multilingue adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5297.5297
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
