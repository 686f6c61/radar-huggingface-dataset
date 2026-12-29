# Qtensor/gemma-4-12b-it-qtensor

## Resumen

QTensor v0.03 (V3-Pro) es una cuantizacion FP8 sin reentrenamiento de google/gemma-4-12B-it, el modelo multimodal de Google de aproximadamente 12.000 millones de parametros. Lo desarrolla Trent Ian Parsons, que opera bajo la marca QTensor (ABN 67 960 245 395, Launceston, Tasmania, Australia), y se distribuye en formato safetensors con codigo personalizado en el Hub.

El modelo resuelve un problema concreto de despliegue: ejecutar un Gemma 4 de 12B con capacidades multimodales completas (vision y audio) dentro de un presupuesto de 12 GiB de VRAM, algo inalcanzable con los pesos en BF16 originales. Para ello comprime las 48 capas de atencion y los 48 bloques FFN a float8_e4m3fn con kernels Triton de GEMV aceleradas, mientras mantiene en bfloat16 nativo los 11 tensores de proyeccion multimodal.

Es relevante ahora porque propone una alternativa de inferencia en PyTorch puro frente a los GGUF de llama.cpp, que en este tamano suelen descartar los proyectores multimodales. El repositorio ocupa 12,1 GB y tiene un volumen de descargas muy bajo (95 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como una publicacion emergente y poco contrastada por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida: 40 capas de ventana deslizante y 8 capas globales k_eq_v; FFN GeGLU; codificador eliminado (encoder-free) para vision y audio |
| Parametros totales | 11.977.699.376 (segun metadatos del Hub, sobre el modelo base google/gemma-4-12B-it) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los benchmarks se ejecutan hasta 4.608 tokens de cache y contexto declarado de 4K en la ventana de VRAM |
| Tipos de cuantizacion | Pesos lineales a float8_e4m3fn por canal de salida; lm_head INT8 agrupado en 64 (GEMV Triton fusionada); proyectores multimodales en bfloat16; KV cache en f16/bf16 por defecto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con license_link a la licencia oficial de Gemma 4) |
| Formato de pesos | safetensors con codigo custom_code (qtensor_gemma4_unified); el autor publica ademas variantes GGUF en su perfil de Hugging Face |

## Arquitectura y entrenamiento

Sobre el backbone de Gemma 4 12B-it, el editor QTensor aplica una compresion sin entrenamiento (cero QAT y cero reentrenamiento): las 48 capas de atencion y los 48 bloques FFN GeGLU, con 328 proyecciones lineales, pasan a float8_e4m3fn con escalas por canal de salida. La salida de la cabeza lm_head se ejecuta con una unica GEMV Triton INT8 agrupada en 64, que sustituye la descompresion BF16 troceada por un buffer de salida de solo 0,50 MiB. Las 339 capas de Gemma4UnifiedRMSNorm (289 con pesos y 50 sin pesos) usan un kernel Triton basado en la raiz cuadrada IEEE tl.sqrt_rn.

Los 11 proyectores encoder-free de vision (parches de imagen) y de audio (ventanas de 40 ms), que suman 99,91 MiB, permanecen en bfloat16 dentro del mismo checkpoint sharded, por lo que no hace falta un archivo mmproj separado. El autor incorpora un modo dual CUDA Graph opcional (DualStaticGraphDecoderV3) que cubre tanto la fase de relleno por debajo de 1.024 tokens como la decodificacion con ventana deslizante por encima, y una ruta de respaldo automatica a descompresion PyTorch portable para prefill batcheado (M mayor que 1), GPUs anteriores a sm_80 y CPU.

No se detalla en la informacion disponible el dataset de entrenamiento del modelo base ni si este incluyo RLHF o DPO; el trabajo del editor es exclusivamente de cuantizacion, con una divergencia KL media declarada de 0,0833 y un 95,36 % de coincidencia en top-1 frente al BF16 descargado a CPU.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con plantilla de chat del modelo base y modo thinking activable (por defecto desactivado, `enable_thinking=False` en los benchmarks).
- Entrada multimodal cualquier-a-cualquiera (pipeline any-to-any): texto, imagen y audio, gestionados por los proyectores BF16 de vision y audio.
- Generacion de codigo, evaluada en HumanEval con 49/50 aciertos segun el autor.
- Resolucion de problemas matematicos tipo MATH-500, con 83/100 en los niveles 3 a 5.
- Cadenas de razonamiento largas, con estabilidad verificada en 5 de 5 pruebas de CoT a 4K.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; no se menciona ni se excluye.

## Casos de uso

- Atencion al cliente multimodal en GPU unica de 12 GiB: el modelo procesa texto, imagenes adjuntas y audio de 40 ms en el mismo checkpoint, de modo que un despliegue con flag de 12 GiB atendera tanto consultas escritas como envios de capturas de pantalla o notas de voz.
- Asistente tecnicos sobre documentacion con imagenes: al conservar los proyectores de vision en BF16, sirve para tareas de comprension de diagramas, capturas de error y documentacion escaneada sin perder la calidad del codificador.
- Razonamiento matematico asistido en entornos academicos: se ha medido 83/100 en MATH-500 niveles 3 a 5, lo que lo hace adecuado para tutoria o generacion de soluciones paso a paso, con la caveat de que el benchmark lo publica el propio editor.
- Generacion de codigo en pipelines de CI: HumanEval 49/50 sugiere calidad competitiva; el modelo puede usarse para completar funciones o generar tests, siempre con revision humana y tests automaticos obligatorios en cada PR.
- Investigacion en cuantizacion y kernels: el codigo abre rutas de GEMV Triton, RMSNorm IEEE y CUDA Graph estatico, lo que lo convierte en una base reproducible para estudiar cuantizacion FP8 sin reentrenamiento.
- Despliegue en entornos air-gapped: el autor recomienda sus publicaciones GGUF para casos con cero Python y cero trust_remote_code en llama.cpp, Ollama o LM Studio, pensados para equipos enterprise con restricciones de ejecucion de codigo arbitrario.
- Evaluacion comparativa de formatos: el checkpoint sirve para medir el equilibrio entre VRAM y latencia frente a Q8_0 y Q4_K_XL de llama.cpp en el mismo 12B, util al decidir arquitectura de despliegue.

## Benchmarks y rendimiento

Los resultados que aparecen a continuacion son los publicados por el autor en la model card. No hay verificacion independiente disponible.

| Variante | Runtime | Multimodal | VRAM estatica (GiB) | VRAM pico 4K (GiB) | RAM host (GiB) | Decodificacion bs=1 (tok/s) | MATH-500 (100) | HumanEval (50) | CoT 4K |
|---|---|---|---|---|---|---|---|---|---|
| V3-Pro (esta release, all-FP8) | PyTorch + Triton + DualCG | Si (11 params BF16) | 11,255 | 11,956 | 0,000 | 36,92 (49,77 a 512) | 83/100 | 49/50 | 5/5 |
| G12-Q8_0 (unsloth, llama.cpp) | llama.cpp CUDA 13.5 | No (solo texto) | 12,771 | 12,785 | 1,036 | 60,60 | 79/100 | 49/50 | 5/5 |
| G12-UD-Q4_K_XL (unsloth, llama.cpp) | llama.cpp CUDA 13.5 | No (solo texto) | 7,834 | 7,849 | 0,684 | 91,95 | 82/100 | 49/50 | 4/5 |
| V3-Compact-NVFP4 (ablation, no publicado) | PyTorch + Triton + DualCG | Si | 8,060 | 8,972 | 0,000 | 38,22 | 75/100 | 49/50 | 4/5 |

Metricas adicionales declaradas: 833-857 GB/s en GEMV Split-K Triton en frio, 916 GB/s en la GEMV fusionada de lm_head (95,4 % del pico GDDR7 de una RTX 5080), 1,13-1,16 ms por token en esa operacion, y 18,40 tok/s sin CUDA Graph en ruta eager. La comparacion se hizo con una cohorte fija de 100 problemas MATH-500 de niveles 3-5 (hasta 2.048 tokens nuevos), 50 problemas HumanEval (512 tokens nuevos) y 5 prompts de CoT de 4K (4.096 tokens nuevos), con decodificacion greedy (temperatura 0,0), seed 42 y cache KV por defecto.

## Requisitos de hardware

- VRAM estimada: 11,26 GiB estaticos y hasta 11,96 GiB de pico con cache de 4.608 tokens; 0,000 GiB de RAM host segun el autor. El presupuesto minimo realista es de 12 GiB.
- GPUs recomendadas: RTX 5080 para el caso medido (pico GDDR7 de 916 GB/s); otras Blackwell y Ada con sm_80 o superior son el objetivo, pero no hay pruebas publicadas de latencia en otras tarjetas.
- GPUs consumer compatibles: tarjetas de 16 GiB como la RTX 4080 o la RTX 4060 Ti de 16 GB entran con holgura; en 12 GiB (RTX 3060 de 12 GB, RTX 4070) el margen depende del sistema y no se ha medido; las GPUs anteriores a sm_80 pierden la ruta Triton y caen al respaldo PyTorch.
- Velocidad de memoria: la model card no fija un minimo, pero el rendimiento se apoya en el ancho de banda de GDDR7, de modo que tarjetas con mucho mas ancho de banda que la RTX 5080 (5090, H100, A100) rendiran mas sin ajuste de codigo.
- Opciones de despliegue: transformers con AutoModelForCausalLM o AutoModelForImageTextToText cargando qtensor_gemma4_unified y codigo remoto; las variantes GGUF publicadas por el autor cubren llama.cpp, Ollama y LM Studio (b13171, -ngl 99). No se mencionan soporte en vLLM ni TGI.
- Latencia y throughput: 36,92 tok/s en decodificacion pura con cache de 4.608 tokens y 49,77 tok/s con 512 tokens, ambos greedy y bs=1; el equivalente en llama.cpp Q8_0 alcanza 60,60 tok/s a costa de 1,52 GiB mas de VRAM y sin proyectores multimodales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Multimodal | Licencia | Rendimiento (autor) |
|---|---|---|---|---|---|---|
| QTensor gemma-4-12b-it-qtensor (V3-Pro) | 11,98B | No disponible (4K medido) | safetensors FP8 | Si | Apache-2.0 | 83/100 MATH-500, 49/50 HumanEval |
| unsloth/gemma-4-12B-it-GGUF Q8_0 | 12B | No disponible | GGUF Q8_0 | No | Apache-2.0 | 79/100 MATH-500, 49/50 HumanEval |
| unsloth/gemma-4-12B-it-GGUF UD-Q4_K_XL | 12B | No disponible | GGUF Q4_K_XL | No | Apache-2.0 | 82/100 MATH-500, 49/50 HumanEval |
| Qtensor/gemma-4-e2b-it-qtensor (E2B) | No disponible | No disponible | safetensors FP8 | Si | Apache-2.0 | No disponible (variante edge de menos de 4 GiB) |

## Limitaciones y advertencias

- Los resultados de benchmarks y de memoria los publica el propio autor; no hay evaluaciones independientes y la ado ya poca traccion del repositorio (95 descargas, 0 likes) limita la confianza inicial.
- La cuantizacion a FP8 introduce una divergencia KL media de 0,0833 frente al BF16 exacto, lo que produce aproximadamente un 4,6 % de discrepancias en top-1; tareas sensibles a la precision exacta deberian validarse contra el modelo base.
- Depende de codigo personalizado (qtensor_gemma4_unified) ejecutado via trust_remote_code; en entornos regulados conviene auditar el codigo o usar las variantes GGUF.
- Los kernels Triton estan optimizados para GPU con sm_80 o superior; en hardware antiguo o CPU se activa un respaldo PyTorch que reduce notablemente el rendimiento y no presenta mediciones publicadas.
- La comparacion frente a llama.cpp es a bs=1 y greedy; en llama.cpp el texto es mas rapido (60,60 frente a 36,92 tok/s), de modo que la ventaja de QTensor es la menor VRAM y el soporte multimodal, no la latencia.
- Las variantes GGUF de los otros proveedores de la comparativa no incluyen proyectores de vision y audio, por lo que no sustituyen al modelo FTQ en tareas multimodales.
- No se informa de idiomas soportados ni de sesgos especificos; el modelo hereda los sesgos del modelo base google/gemma-4-12B-it.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de calibracion en la informacion disponible.
- La licencia declarada en el repositorio es Apache-2.0, pero la model card enlaza a la licencia oficial de Gemma 4; antes de un uso comercial conviene verificar las condiciones que se aplican realmente al modelo base.
- El pack ha sido adiestrado o comprimido por un tercero independiente que se identifica por ABN: no es una publicacion de Google y no cuenta con el respaldo del desarrollador del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Perfil del editor (publicaciones GGUF): https://huggingface.co/Qtensor
- Variante edge E2B: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Licencia oficial de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Variantes GGUF comparadas: https://huggingface.co/unsloth/gemma-4-12B-it-GGUF
