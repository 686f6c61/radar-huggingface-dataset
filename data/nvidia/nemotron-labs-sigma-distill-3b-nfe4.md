# nvidia/Nemotron-Labs-Sigma-distill-3B-nfe4

## Resumen

Nemotron-Labs-Sigma-distill-3B-nfe4 es un modelo de lenguaje de difusion continua para texto, desarrollado por NVIDIA dentro de la familia Nemotron-Labs-Sigma. Se trata de un estudiante destilado mediante Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de 3B de la misma arquitectura (MS-SUSReg-3B), con el objetivo de reducir el coste de inferencia a un numero fijo y muy bajo de evaluaciones de la funcion de denoising.

El modelo emplea un transformer decoder-only de estilo Ministral (grouped-query attention, SwiGLU, rotary position embeddings, 26 capas y 3.072 dimensiones ocultas) con una cabeza de generacion por difusion continua en un espacio de embeddings de 16 dimensiones, y conserva una cabeza auxiliar de lectura autoregresiva. Genera bloques de 32 tokens con exactamente 4 NFE (mas una lectura final), lo que lo hace relevante para investigacion en decodificacion paralela, generacion de baja latencia y estudios de decodificacion especulativa.

La variante publicada esta entrenada unicamente para NFE=4: el codigo de inferencia incluido no permite sobrescribir el numero de pasos, ya que otros valores evaluarian puntos de fase no entrenados. Existen variantes hermanas para NFE = 2, 4, 8 y 16 en cada tamano. El modelo esta pensado para uso comercial o no comercial bajo la licencia abierta de NVIDIA, con soporte exclusivo en ingles y una ventana de contexto de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE) con cabeza de difusion continua (16-D) y cabeza auxiliar AR; 26 capas, 3.072 de hidden |
| Parametros totales | 4.236.704.802 (segun safetensors); la model card indica 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt mas tokens generados) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (repo de 8,5 GB), con codigo de inferencia custom via `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con grouped-query attention, activacion SwiGLU y rotary position embeddings, organizado en 26 capas con 3.072 dimensiones ocultas. La generacion no es autoregresiva token a token, sino por difusion continua: el modelo opera en un espacio de embeddings de tokens de 16 dimensiones y produce bloques de 32 tokens mediante un muestreador nativo `fresh_x0` con self-conditioning carry. Cada bloque cuesta exactamente NFE+1 = 5 llamadas al denoiser. Se conserva ademas una cabeza auxiliar de lectura autoregresiva.

El entrenamiento parte de un profesor de 3B de la misma familia (MS-SUSReg-3B, con regularizacion SUSReg multiescala) y aplica Phased Distribution Matching Distillation (Phased DMD) para destilar el comportamiento en un numero fijo de pasos. La variante aqui descrita esta entrenada exclusivamente para NFE=4, y el codigo incluido no expone un override arbitrario de pasos porque otros valores evaluarian puntos de fase no entrenados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens.
- Razonamiento matematico con cadena de pensamiento (evaluado en GSM8K y MATH).
- Generacion de codigo (evaluado en HumanEval; el ejemplo de la model card es completar una funcion Python).
- Generacion de baja latencia con un numero fijo y minimo de evaluaciones del denoiser (NFE=4).
- Parada por cadenas de stop a nivel de bloque (se comprueban tras cada bloque completado) o por presupuesto de tokens; no hay parada por token EOS.
- Capacidad auxiliar autoregresiva preservada mediante la cabeza AR.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en decodificacion paralela: el modelo genera bloques de 32 tokens con 5 llamadas al denoiser, lo que permite estudiar el equilibrio entre paralelismo y calidad frente a la decodificacion autoregresiva clasica.
- Estudios de decodificacion especulativa: su naturaleza de difusion por bloques lo convierte en un banco de pruebas para comparar estrategias de verificacion y aceptacion de tokens.
- Generacion sensible a la latencia: al fijar NFE=4, el coste por bloque es predecible, lo que facilita modelar el rendimiento en escenarios con restricciones de tiempo.
- Evaluacion comparativa de variantes NFE: junto con las variantes hermanas (NFE=2, 8 y 16), permite medir el impacto del numero de pasos en la calidad para una misma arquitectura y tamano.
- Generacion de codigo en entornos de investigacion: el ejemplo de la model card muestra completado de funciones Python, util para prototipos y experimentos de generacion de codigo.
- Razonamiento matematico con CoT: adecuado para experimentos que comparan el razonamiento por difusion con el autoregresivo en tareas como GSM8K y MATH.
- Despliegue local en hardware NVIDIA: el modelo corre offline en GPUs Ampere, Hopper, Lovelace o Blackwell en bfloat16, sin servicio alojado por NVIDIA.

## Benchmarks y rendimiento

Resultados en porcentaje, media +/- 2 errores estandar sobre 10 semillas de generacion (42-51), a NFE nativo, CFG 1, temperatura de score 1 y bloques de 32 tokens.

| Benchmark | Resultado (%) |
|---|---|
| GSM8K (CoT) | 82,23 +/- 0,34 |
| MATH (Minerva) | 59,13 +/- 0,19 |
| HumanEval | No disponible (truncado en la informacion proporcionada) |

No se han publicado en la informacion disponible resultados de MMLU ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4,24 mil millones de parametros en bfloat16 (2 bytes por parametro) el peso ronda los 8,5 GB, por lo que se necesita margen adicional para activaciones y cache.
- GPU recomendadas: NVIDIA Ampere, Hopper, Lovelace y Blackwell; la model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el unico requisito es una GPU NVIDIA con CUDA y bfloat16.
- Inferencia en CPU: no soportada; el muestreador de difusion se degrada numericamente y produce salidas inutilizables.
- Opciones de despliegue: PyTorch >= 2.4 con Hugging Face Transformers >= 4.55, cargando el codigo del repositorio con `trust_remote_code`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por bloque es fijo (5 llamadas al denoiser por cada 32 tokens).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoria (modelos de difusion para texto de ~3B). La model card unicamente menciona como referencia de linaje el profesor MS-SUSReg-3B y el modelo base Nemotron-Labs-Sigma-3B, sin cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nemotron-Labs-Sigma-distill-3B-nfe4 | 4,24B (nominal 3B) | 4.096 | NVIDIA Nemotron Open Model License | Difusion continua, NFE=4 |
| Nemotron-Labs-Sigma-3B (base) | 3B | No disponible | No disponible | Modelo base de la misma familia |
| MS-SUSReg-3B (profesor) | 3B | No disponible | No disponible | Profesor de la destilacion |

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Ventana de contexto limitada a 4.096 tokens en total (prompt mas generacion).
- El numero de pasos esta fijado por entrenamiento a NFE=4; sobrescribirlo evalua puntos de fase no entrenados y degrada la salida.
- No hay parada por token EOS: la generacion termina por cadenas de stop comprobadas a nivel de bloque o por presupuesto de tokens.
- Inferencia en CPU no soportada; requiere GPU NVIDIA con CUDA y bfloat16.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- La licencia NVIDIA Nemotron Open Model License permite uso comercial, pero conviene revisar sus terminos completos antes de desplegar en produccion.
- La integracion en sistemas de IA requiere pruebas adicionales con datos propios del caso de uso, segun recomienda la propia model card.
- El modelo esta orientado a investigacion y experimentacion; no se documenta un servicio alojado por NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-3B-nfe4
- Paper: Large Language Continuous Diffusion Models (arXiv:2610.02665), https://arxiv.org/abs/2610.02665
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Web de NVIDIA: https://www.nvidia.com/
