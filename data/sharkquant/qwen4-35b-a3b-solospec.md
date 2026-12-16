# SharkQuant/Qwen4-35B-A3B-SoloSpec

## Resumen

Qwen4-35B-A3B-SoloSpec es un adaptador LoRA experimental publicado por SharkQuant sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a decodificacion especulativa (speculative decoding) y al entrenamiento de un modelo borrador (drafter) para acelerar la inferencia del modelo objetivo. El repositorio esta etiquetado como PEFT, con pesos en safetensors y un tamano de 4,5 GB, y se apoya en las herramientas NVIDIA SoloSpec y NVIDIA Model Optimizer.

El propio autor advierte explicitamente de que el modelo no esta listo para produccion: el entrenamiento y la validacion siguen en curso y no se deben esperar aceleraciones de inferencia ni rendimiento de nivel productivo. Las versiones publicadas (v0.3 y v0.4) son checkpoints de investigacion, mientras que la v0.5 (integracion con ModelOpt, soporte de atencion indexada QSA y embeddings por capa PLE) solo ha sido validada en CPU sobre un modelo en miniatura de 259.848 parametros.

Su relevancia es metodologica: documenta de forma reproducible un pipeline de entrenamiento de drafter para arquitecturas MoE hibridas de Qwen4, incluyendo validacion numerica de paridad forward/gradiente, congelacion del verificador y serializacion del adaptador, aunque todavia sin resultados de aceleracion end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, familia MoE hibrida de Qwen4; el adaptador usa rango 512 y alpha 1024 en la receta v0.5 |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35B totales, 3B activos segun la nomenclatura, no confirmado en la informacion) |
| Parametros activos | No disponible (el modelo base es MoE segun la etiqueta qwen4_moe) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la v0.5 menciona reconstruccion FP8 de embeddings con escala compartida y un objetivo de entrenamiento BF16 derivado de NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio ocupa 4,5 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA disenado para actuar como drafter en un esquema de decodificacion especulativa con verificacion en arbol por lotes (batched tree verification) y puntuacion de candidatos LiteTree. La v0.5 incorpora registro de la familia Qwen4-MoE en NVIDIA ModelOpt, entrenamiento multi-ventana por lotes, soporte de atencion indexada QSA, embeddings por capa (PLE), compatibilidad con la implementacion de referencia de gated delta rule, reconstruccion FP8 con escala compartida, objetivo de entrenamiento BF16 derivado de NVFP4, receta LoRA de rango 512 y alpha 1024, objetivo de longitud de aceptacion esperada y verificador objetivo congelado.

El entrenamiento de la v0.4 fue offline, con 200 pasos sobre 3.188 bloques; la longitud de aceptacion media paso de 1,642 a 1,921 (mejora relativa del 17,0%). La validacion de la v0.5 se realizo en CPU con un Qwen4 en miniatura de 259.848 parametros: paridad forward con error maximo de 2,3841858e-07, paridad de gradiente con error maximo de 1,3795216e-08, conversion y paso de optimizador reales de ModelOpt correctos, 38 tensores LoRA actualizados y salida del verificador identica bit a bit. Las metricas del paso de optimizador fueron perdida 12,737993 y norma de gradiente 0,048987. El autor senala que estos resultados no establecen paridad numerica ni aceleracion en el modelo GPU a tamano completo.

## Capacidades

- Generacion de texto como adaptador sobre el modelo base Qwen4-35B-A3B (pipeline text-generation).
- Decodificacion especulativa: propuesta de tokens candidatos verificados por el modelo objetivo congelado.
- Verificacion en arbol por lotes y puntuacion de candidatos LiteTree (v0.3).
- Coincidencia exacta con la decodificacion greedy autoregresiva en las secuencias probadas (16 tokens en v0.4, 32 tokens en el experimento de routing de v0.5).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada; dependen del modelo base, no documentado aqui.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en decodificacion especulativa: el adaptador sirve como banco de pruebas reproducible para medir longitud de aceptacion y exactitud frente a decodificacion autoregresiva en arquitecturas MoE hibridas.
- Validacion de pipelines de entrenamiento con NVIDIA ModelOpt: los artefactos publicados (backend validado en CPU, paquete piloto de GPU y informe de validacion) permiten reproducir la conversion, el paso de optimizador y la serializacion del adaptador.
- Experimentos de destilacion de borradores: el objetivo de longitud de aceptacion esperada y la receta LoRA rango 512/alpha 1024 sirven de base para entrenar drafters sobre otros checkpoints de la familia Qwen4-MoE.
- Pruebas de regresion de exactitud: la comprobacion de coincidencia greedy bit a bit y la preservacion del verificador congelado son utiles como test de integridad en pipelines de investigacion.
- Benchmarking de kernels y routing: el experimento de routing en NVIDIA L4 documenta el efecto de la ruta optimizada sobre tokens por segundo y longitud de aceptacion.
- Base para desarrollo futuro de inferencia acelerada: una vez completados los hitos pendientes (reconstruccion BF16 a tamano completo, piloto GPU, evaluacion held-out), el adaptador podria integrarse en servidores de inferencia para reducir el coste por token del modelo objetivo.

## Benchmarks y rendimiento

Datos publicados por el autor (no son benchmarks estandar de calidad como MMLU o HumanEval):

| Prueba | Configuracion | Decode tokens/s | Longitud de aceptacion media | Notas |
|---|---|---:|---:|---|
| Routing preliminar en NVIDIA L4 (v0.5) | Autoregresiva estandar | 2,652 | 1,000 | Referencia |
| Routing preliminar en NVIDIA L4 (v0.5) | SoloSpec con routing optimizado | 1,775 | 2,133 | Salida identica en secuencia de 32 tokens; mas lento que autoregresiva |
| Smoke test en NVIDIA L4 (v0.4) | Autoregresiva | 2,78 | 1,00 | 16 tokens generados |
| Smoke test en NVIDIA L4 (v0.4) | SoloSpec v0.4 | 0,97 | 1,78 | Coincidencia greedy exacta; kernels PyTorch de respaldo |

Metricas de entrenamiento v0.4: 200 pasos, 3.188 bloques, aceptacion inicial 1,642, final 1,921 (17,0 % de mejora relativa). El autor no reclama ninguna aceleracion end-to-end.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B y de su cuantizacion, no documentada.
- GPU recomendadas: no disponible; las pruebas publicadas se hicieron en NVIDIA L4 con kernels PyTorch de respaldo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa la libreria peft; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,652 tokens/s (autoregresiva) frente a 1,775 tokens/s (SoloSpec con routing optimizado) en L4 para el experimento de v0.5; 2,78 frente a 0,97 tokens/s en el smoke test de v0.4. En ambos casos la decodificacion especulativa fue mas lenta que la autoregresiva.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de modelos comparables de decodificacion especulativa (por ejemplo, otros drafters o cabezas EAGLE/Medusa) ni benchmarks estandar que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SoloSpec (adaptador) | No disponible (base 35B-A3B) | No disponible | Aceptacion 1,78-2,13; sin aceleracion | No disponible | Hugging Face, 112 descargas, 3 likes |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta listo para produccion: es una implementacion experimental e inacabada de SoloSpec.
- No se debe esperar aceleracion de inferencia: en todas las pruebas publicadas la decodificacion especulativa fue mas lenta que la autoregresiva (0,97 frente a 2,78 tokens/s en v0.4; 1,775 frente a 2,652 tokens/s en v0.5).
- La validacion de la v0.5 se limita a CPU con un modelo en miniatura de 259.848 parametros; no hay paridad numerica ni entrenamiento completado a tamano completo en GPU.
- La coincidencia exacta con la salida greedy solo se ha comprobado en secuencias cortas (16 y 32 tokens); no hay evaluacion generalizada de exactitud ni evaluacion held-out.
- Licencia no disponible: no puede asumirse uso comercial permitido.
- Idiomas soportados no disponibles.
- Sesgos conocidos y riesgo de alucinacion: no disponible; dependen del modelo base.
- El repositorio tiene muy poca traccion (112 descargas, 3 likes) y la documentacion referencia una rama de desarrollo separada (v0.5-modelopt-wip) con artefactos que pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Qwen4-35B-A3B-SoloSpec
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de desarrollo (rama v0.5-modelopt-wip): https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/tree/v0.5-modelopt-wip/v05_wip
- Backend ModelOpt validado en CPU: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/blob/v0.5-modelopt-wip/v05_wip/Swift-Qwen4-SoloSpec-v05-CPU-Validated.zip
- Paquete piloto de GPU: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/blob/v0.5-modelopt-wip/v05_wip/Swift-Qwen4-SoloSpec-v05-GPU-Pilot.zip
- Informe de validacion en CPU: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-SoloSpec/blob/v0.5-modelopt-wip/v05_wip/CPU_VALIDATION.md
