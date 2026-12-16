# scratchery/Qwen3.8-27B-DFlash2-4bit

## Resumen

Qwen3.8-27B-DFlash2-4bit es una conversion a MLX en cuantizacion affine de 4 bits (grupo de 64) del drafter de bloques DFlash2 de incoai/Qwen3.8-27B-DFlash2, pensada para decodificacion especulativa sobre el modelo objetivo Qwen3.8-27B. El repositorio lo publica el usuario scratchery y no contiene un modelo de lenguaje autonomo: el drafter propone tokens candidatos que el modelo objetivo verifica, reutilizando el embedding y el lm_head del modelo destino.

La relevancia de esta publicacion es practica: reproduce el comportamiento de cuantizacion del runtime Splash (proyecciones en 4 bits, normas, kernels base de convoluciones y los dos codebooks del selector de candidatos en BF16), de modo que los pesos coinciden con los que ese runtime usa para hacer drafting. Incluye el script convert_drafter.py y verificaciones de paridad byte a byte frente a otras conversiones, lo que lo convierte en una referencia reproducible para integrar decodificacion especulativa en entornos Apple Silicon con MLX.

El tamano del repositorio es de 2,5 GB, aunque la model card advierte de que el recuento de parametros del identificador (27B) no esta verificado y no debe usarse para inferir el tamano real de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de bloques DFlash2 para decodificacion especulativa; no es un modelo de lenguaje autonomo (no disponible el detalle interno de capas) |
| Parametros totales | No disponible (el recuento del identificador, 27B, no esta verificado y corresponde al modelo objetivo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como valor del drafter; hereda la del modelo objetivo. Incluye ventana deslizante configurable en dflash_config (use_swa, swa_window_size) |
| Tipos de cuantizacion | MLX affine 4-bit con group size 64 en las proyecciones; normas, kernels base de convoluciones y codebooks del selector en BF16 |
| Idiomas soportados | No disponibles (dependen del modelo objetivo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); cabecera con relleno de espacios para alinear los datos a 16 bytes |

## Arquitectura y entrenamiento

El componente es un drafter de bloques DFlash2 que se acopla al modelo objetivo incoai/Qwen3.8-27B-DFlash2 (revision 015e795645c74b1a0eeef3b570031fb62e769bc5). En lugar de generar texto de forma autonoma, propone bloques de tokens candidatos que el modelo objetivo valida en una sola pasada, acelerando la decodificacion autoregresiva. El drafter toma prestados el embedding y el lm_head del modelo objetivo, por lo que no puede ejecutarse de forma aislada.

No se dispone de datos sobre el entrenamiento del drafter original (corpus, numero de tokens, uso de RLHF o DPO) en la informacion disponible. La aportacion de este repositorio es la conversion: convert_drafter.py cuantiza cada proyeccion del checkpoint BF16 con la misma regla affine que mlx.core.quantize y que el cargador de Splash (runtime/model/GgufPreparation.cpp, funcion quantizeGroup), manteniendo en BF16 las normas, los kernels base de las convoluciones y los dos codebooks del selector de candidatos, tal como hace Splash (runtime/model/DraftCheckpoint.cpp). El config.json es el del modelo fuente, al que se anaden la entrada de cuantizacion y la ventana deslizante del drafter en dflash_config.

Como validacion, la model card indica que el mismo script reproduce byte a byte mlx-community/Qwen3.6-35B-A3B-DFlash2-4bit (208 tensores) y que, frente a seabit-ai/Qwen3.8-27B-DFlash2-4bit (convertido con mlx_vlm.convert), los 173 tensores compartidos son identicos; la diferencia es que esa otra conversion cuantiza tambien los dos codebooks del selector, mientras que esta los conserva en BF16.

## Capacidades

- Decodificacion especulativa: genera bloques de tokens candidatos que el modelo objetivo Qwen3.8-27B verifica, reduciendo el numero de pasos de decodificacion.
- Seleccion de candidatos mediante dos codebooks mantenidos en BF16.
- Ventana deslizante configurable (use_swa, swa_window_size) heredada de la configuracion fuente.
- Integracion con el runtime scratchy como drafter por defecto de Qwen3.8-27B (mlx-community/Qwen3.8-27B-4bit).
- No soporta generacion de texto autonoma, tool calling, agentes, vision, audio ni capacidades multilingues propias: todas dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: usar el drafter junto a mlx-community/Qwen3.8-27B-4bit en el runtime scratchy para reducir la latencia por token en generacion autoregresiva.
- Despliegue en portatiles con memoria unificada limitada: al trabajar en MLX 4-bit con grupo de 64, el drafter anade una huella pequena (repo de 2,5 GB) sobre el modelo objetivo cuantizado.
- Reproduccion de resultados de Splash: los pesos coinciden con los que ese runtime usa para hacer drafting, lo que permite comparar mediciones de aceptacion de tokens entre entornos.
- Investigacion sobre decodificacion especulativa: el script convert_drafter.py y las comprobaciones de paridad byte a byte sirven como base para experimentos de cuantizacion de drafters.
- Integracion en pipelines de generacion de codigo o texto largo en local, donde la decodificacion especulativa aporta mas ganancia en secuencias con alta tasa de aceptacion.
- Auditoria de conversiones: las sumas SHA-256 documentadas (model.safetensors fuente 67fc76d6..., convertido 35e04696..., con relleno e818fd10...) permiten verificar la integridad de los pesos en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible como cifra verificada. El repositorio ocupa 2,5 GB en disco; la model card advierte de que no se debe inferir el tamano de los pesos ni la VRAM a partir del recuento de parametros del identificador.
- GPU recomendadas: no disponible. El formato es MLX, orientado a Apple Silicon (memoria unificada de chips M-series).
- Compatibilidad con GPU consumer: no disponible; el runtime de referencia (scratchy) y la libreria MLX apuntan a equipos Apple, no a GPU NVIDIA.
- Opciones de despliegue: MLX y el runtime scratchy (https://github.com/AI-native-Systems-Research/scratchy) como drafter por defecto de Qwen3.8-27B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Codebooks del selector | Licencia | Notas |
|---|---|---|---|---|
| scratchery/Qwen3.8-27B-DFlash2-4bit | MLX affine 4-bit, grupo 64 | BF16 | Apache-2.0 | Conversion de referencia con paridad frente a Splash |
| seabit-ai/Qwen3.8-27B-DFlash2-4bit | MLX (mlx_vlm.convert) | Cuantizados | No disponible | 173 tensores compartidos identicos; cuantiza los codebooks |
| mlx-community/Qwen3.6-35B-A3B-DFlash2-4bit | MLX 4-bit | BF16 | No disponible | Otro drafter; el script reproduce sus 208 tensores byte a byte |
| incoai/Qwen3.8-27B-DFlash2 | BF16 (fuente) | BF16 | Apache-2.0 | Checkpoint original del que deriva esta conversion |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen3.8-27B y su embedding/lm_head no puede generar texto.
- El recuento de parametros del identificador (27B) no esta verificado; no debe usarse para estimar pesos ni memoria.
- La cuantizacion 4-bit introduce perdida de precision frente al checkpoint BF16, aunque se mantienen en BF16 las normas, los kernels base de convoluciones y los codebooks.
- El formato MLX limita su uso a entornos Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros runtimes.
- La cabecera del safetensors lleva relleno de espacios para alinear a 16 bytes; la suma SHA-256 documentada corresponde al archivo antes del relleno.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados del drafter; dependen del modelo objetivo.
- La licencia Apache-2.0 corresponde al trabajo de incoai; este repositorio solo realiza la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/Qwen3.8-27B-DFlash2-4bit
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Conversion alternativa: https://huggingface.co/seabit-ai/Qwen3.8-27B-DFlash2-4bit
- Drafter de referencia Qwen3.6: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-DFlash2-4bit
- Runtime scratchy: https://github.com/AI-native-Systems-Research/scratchy
