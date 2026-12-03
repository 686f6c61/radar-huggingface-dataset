# qda-lab/QDA-Flint-v1.1-W4A4

## Resumen

QDA-Flint-v1.1-W4A4 es una cuantizacion NVFP4 W4A4 del modelo RecursiveSI/flint-v1.1, desarrollada por qda-lab mediante la herramienta QDA 0.1.0. A diferencia de la version oficial flint-v1.1-nvfp4, que es weight-only (W4A16) y mantiene las activaciones en BF16, esta variante cuantiza a 4 bits tanto los pesos como las activaciones de todas las capas lineales del decoder, aprovechando los tensor cores NVFP4 de las GPU Blackwell.

El modelo base es una arquitectura de mezcla de expertos (MoE) con 39.785.287.456 parametros totales y 47 capas, con 256 expertos enrutados por capa mas expertos compartidos. La cuantizacion reduce el checkpoint de 79,6 GB en BF16 a 23,0 GB en disco, manteniendo un rendimiento en benchmarks practicamente identico al del checkpoint BF16 y al de la version oficial W4A16, segun las evaluaciones publicadas por el autor.

La relevancia de esta ficha radica en que demuestra que la cuantizacion de activaciones a 4 bits (W4A4) es viable en produccion sobre hardware Blackwell sin degradacion significativa en tareas de instrucciones, codigo agéntico y terminal, si bien el coste en divergencia KL respecto al modelo BF16 es aproximadamente el doble que el de la cuantizacion weight-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 47 capas, 256 expertos enrutados por capa mas expertos compartidos |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan hasta 32.768 tokens por turno) |
| Tipos de cuantizacion | NVFP4 W4A4 (cuerpo del decoder), FP8 W8A8 (lm_head), BF16 (embeddings y routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con ModelOpt hf_quant_config.json, MIXED_PRECISION |

## Arquitectura y entrenamiento

El modelo base flint-v1.1 es un transformer de mezcla de expertos con 47 capas y 256 expertos enrutados por capa, ademas de expertos compartidos y MLPs densos en las capas 0 y 1. Esta version cuantizada aplica NVFP4 W4A4 a las proyecciones q/k/v/o de atencion, a los MLPs densos, a los expertos compartidos y a los 256 expertos enrutados de las 47 capas. El formato NVFP4 usa valores E2M1, una escala FP8 E4M3 por cada 16 valores y una escala global FP32, con escalas de activacion estaticas. El lm_head se cuantiza a FP8 W8A8 con una escala estatica de pesos y otra de entrada para toda la cabeza; los embeddings y los routers se mantienen en BF16.

El proceso de cuantizacion se realizo con QDA 0.1.0 mas un adaptador de arquitectura escrito especificamente para Flint. La receta consta de tres pasos: una permutacion de los canales del flujo residual y de los canales intermedios de cada MLP (plegada en los pesos, sin operador extra en inferencia), GPTQ en cada capa lineal del decoder (damping 0,01, bloque de 128, busqueda de recorte FP4 ponderada por la Hessiana) y redondeo a FP8 del lm_head con escala de entrada derivada de la calibracion. La calibracion mezclo los pools por defecto de QDA (chat y multilingue, muestras de 2.048 tokens) en proporcion 1:2 con ventanas de 4.096 tokens de episodios agénticos propios del modelo BF16 sobre SWE-bench Verified, en tareas excluidas de las particiones de evaluacion. La receta se selecciono mediante una busqueda automatizada de QDA (2 lineas independientes x 4 GB300 x 6,5 h) guiada unicamente por una puntuacion KL contra el modelo BF16 y una comprobacion de generacion larga, sin acceso a los items de benchmark.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, con un rendimiento en IFEval prompt-level strict del 96,16 %.
- Razonamiento agéntico multi-paso: resolucion de tareas de ingenieria de software en SWE-bench Verified (78,07 %) y tareas de terminal en Terminal-Bench 2.1 (51,72 %).
- Generacion de codigo y parcheo de repositorios en entornos aislados con historial git offline.
- Soporte de tool calling y function calling, segun el kit de servido SGLang del repositorio base (example_tools.py).
- Generaciones largas de hasta 32.768 tokens por turno sin bucles de repeticion en las pruebas del autor.
- Capacidades multilingues: no disponible en detalle (la calibracion incluye pools multilingues, pero no se especifican los idiomas).

## Casos de uso

- Agente de resolucion de incidencias en repositorios: el modelo puede recibir un issue de GitHub, explorar el codigo con herramientas y generar un parche verificable; su rendimiento en SWE-bench Verified (78,07 %) y el soporte de tool calling lo hacen adecuado para pipelines de reparacion automatizada.
- Automatizacion de tareas de terminal y DevOps: con Terminal-Bench 2.1 al 51,72 %, puede ejecutar secuencias de comandos en entornos controlados, interpretar salidas y corregir errores en varios pasos.
- Asistente de codigo en produccion: integrable en pipelines de CI/CD mediante el kit SGLang, con generaciones de hasta 32k tokens para revisiones de diffs o generacion de tests.
- Atencion al cliente multi-turno: el modelo mantiene conversaciones largas sin bucles de repeticion (verificado en 64 prompts de hasta 32.768 tokens) y sigue instrucciones con alta fidelidad (IFEval 96,16 %).
- Despliegue en infraestructura Blackwell de alta densidad: al ocupar 21,6 GB de pesos en una GB300, permite servir el modelo con un solo acelerador y liberar VRAM para cache KV en contextos largos.
- Evaluacion e investigacion en cuantizacion: el checkpoint y la receta reproducible (qda_recipe.yaml) sirven como referencia para estudiar el impacto de W4A4 frente a W4A16 en modelos MoE.
- Procesamiento de documentos largos con razonamiento: la ventana de 32k tokens por turno permite analizar expedientes o codigo extenso en una sola pasada.

## Benchmarks y rendimiento

Evaluacion del autor sobre su particion de evaluacion, 5 intentos por item, pass@1 como media sobre intentos, intervalos de confianza al 95 % por bootstrap emparejado:

| Benchmark (items) | BF16 | NVFP4 oficial (W4A16) | Este modelo (W4A4) | W4A4 - W4A16 |
|---|---|---|---|---|
| IFEval, prompt-level strict (271) | 95,35 | 95,87 | 96,16 | +0,30 [-0,74, +1,33] |
| SWE-bench Verified, mini-swe-agent, offline (166) | 78,80 | 77,83 | 78,07 | +0,24 [-1,69, +2,17] |
| Terminal-Bench 2.1, Terminus 2 (29) | 54,48 | 51,03 | 51,72 | +0,69 [-8,97, +11,72] |

Divergencia KL respecto a BF16 (196 prompts, 2,04 M tokens puntuados): este modelo 0,0836; W4A16 oficial 0,0394; round-to-nearest W4A4 0,1664. La cuantizacion de activaciones multiplica por 2,1 la KL del checkpoint weight-only, concentrada en codigo y matematicas. La particion held-out esta en progreso; hasta la fecha, IFEval (270 items): BF16 96,44, W4A16 oficial 97,19.

## Requisitos de hardware

- VRAM estimada: 21,6 GB solo para pesos en una GB300; el checkpoint en disco ocupa 23,0 GB.
- GPU requeridas: exclusivamente Blackwell (NVFP4 W4A4 requiere kernels de tensor cores NVFP4). Probado en 1x GB300 (arm64).
- GPU consumer: no disponible; las arquitecturas anteriores a Blackwell no soportan los kernels NVFP4 W4A4 necesarios.
- Despliegue: SGLang 0.5.16 con flint_sglang 0.1.4 (kit de servido incluido en el repositorio base), cargado como modelopt_mixed mediante serve_b300.sh. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Muestreo recomendado: temperatura 1,0, top-p 0,95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Licencia | Hardware |
|---|---|---|---|---|---|
| QDA-Flint-v1.1-W4A4 | 39,8 B (MoE) | NVFP4 W4A4 + FP8 head | 23,0 GB | Apache 2.0 | Blackwell |
| RecursiveSI/flint-v1.1-nvfp4 (oficial) | 39,8 B (MoE) | NVFP4 W4A16 | 22,9 GB | Apache 2.0 | Blackwell |
| RecursiveSI/flint-v1.1 (BF16) | 39,8 B (MoE) | BF16 | 79,6 GB | Apache 2.0 | Ampere en adelante |

La diferencia principal frente al checkpoint oficial es que este cuantiza tambien las activaciones, con una KL 2,1 veces mayor pero sin diferencias significativas en los benchmarks reportados. No se dispone de datos de benchmarks de terceros para comparar con modelos de otros laboratorios.

## Limitaciones y advertencias

- La cuantizacion W4A4 incrementa la divergencia respecto a BF16 (KL 0,0836 frente a 0,0394 del W4A16), especialmente en codigo y matematicas; en usos sensibles a la fidelidad logaritmica conviene evaluar el checkpoint weight-only.
- Requiere hardware Blackwell; no es desplegable en GPU Ampere, Hopper ni consumer sin soporte NVFP4 W4A4.
- La particion held-out de benchmarks esta incompleta; las cifras de evaluacion proceden de una unica particion y deben interpretarse con cautela.
- SWE-bench Verified se evaluo sobre 415 de 500 tareas (solo las que tienen imagen arm64 con parche dorado valido) y con sandbox offline, lo que limita la comparabilidad directa con resultados publicados en x86.
- El modelo base no declara idiomas soportados ni longitud de contexto oficial en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados por el autor; aplican los del modelo base, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue depende del kit SGLang del repositorio base, cuyas condiciones deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qda-lab/QDA-Flint-v1.1-W4A4
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Cuantizacion oficial NVFP4 W4A16: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Herramienta QDA: https://github.com/humanfia/qda
