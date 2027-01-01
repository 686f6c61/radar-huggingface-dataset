# Xylolabs/Hy4.1-flash-Basalt

## Resumen

Hy4.1-flash-Basalt es un empaquetado cuantizado en formato NVFP4 del modelo multimodal Hy4.1-flash de Tencent, distribuido por Xylolabs para su framework de inferencia Basalt. El modelo original es un transformer MoE de 220B parametros totales (64B de ellos correspondientes a tablas Engram) con solo 12B parametros activos por token, capaz de procesar texto e imagen y con una ventana de contexto de hasta 1M tokens. Este paquete ocupa 157,0 GB e incluye el codificador de vision completo y el drafter DFly2.1 para decodificacion especulativa.

El modelo Base resuelve el problema del despliegue eficiente de un MoE multimodal de gran tamano en hardware de gama alta: al comprimir los pesos a NVFP4 (punto flotante de 4 bits nativo en GPUs con Tensor Cores de cuarta generacion), se reduce a aproximadamente una cuarta parte del tamano en BF16 manteniendo una divergencia KL media de 0,0295 frente a los pesos originales. Es relevante porque permite ejecutar un modelo de 220B parametros en un DGX Spark de 128 GB, con throughput de 23 a 45 tok/s en preguntas ordinarias y arranque en 37 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder SigLIP2-So400m-Patch16-Res512 y proyector MLP; 42 capas de backbone (1 densa + 41 MoE) con iHC |
| Parametros totales | 220B (incluye 64B de parametros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens en el modelo base; este paquete arranca por defecto con 4096 |
| Tipos de cuantizacion | NVFP4 (este repo, 156,96 GB); en otros repos de Xylolabs: GGUF, INT4, MLX, EXL3, Sushi y Strata |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | Formato propio `.basalt` (NVFP4) para el runtime Basalt; GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El backbone de Hy4.1-flash cuenta con 42 capas: una capa feed-forward densa y 41 capas MoE. La circulacion de informacion entre capas se gestiona mediante identity Hyper-Connections (iHC). El codificador visual procede de SigLIP2-So400m-Patch16-Res512 y se conecta al backbone mediante un proyector MLP. Ademas, el modelo incorpora un drafter integrado de 5 capas, DFly2.1 (0,85B parametros), que reutiliza la cache KV y los indices dispersos del modelo objetivo para acelerar la generacion mediante decodificacion especulativa.

El empaquetado presentado aqui es una cuantizacion NVFP4 de los pesos BF16 originales de Tencent, con un KL medio de 0,0295. El repositorio ofrece metricas de fidelidad de la cuantizacion: KL sobre respuestas propias de 0,0217, KL en WikiText-2 de 0,0386, KL en conjunto held-out de 0,0369, KL en modo thinking de 0,0209 y top-1 de coincidencia del 95,43%. No se han detallado en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

## Capacidades

- Generacion de texto e imagen-texto-a-texto: procesa entradas multimodales con el codificador de vision SigLIP2.
- Razonamiento con modo thinking (la model card menciona etiquetas think).
- Desarrollo frontend y tareas de conocimiento general, segun los apartados destacados de la model card.
- Computer use (se menciona como mejora clave en la documentacion).
- Contexto extenso de hasta 1M tokens en el modelo base.
- Decodificacion especulativa integrada mediante el drafter DFly2.1, desactivable con `--spec 0`.
- Capacidades de agentes y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos multimodales largos: el modelo acepta imagenes y texto con una ventana de hasta 1M tokens en el base, adecuado para analizar informes extensos con figuras, tablas escaneadas o capturas de pantalla.
- Asistente de desarrollo frontend: la model card destaca mejoras especificas en frontend development, por lo que puede usarse para generar y refactorizar componentes UI, especialmente al pasar capturas de diseno como entrada visual.
- Automatizacion de computer use: el soporte nativo de vision permite interpretar pantallas y guiar acciones de automatizacion sobre interfaces graficas.
- Generacion de codigo asistida por imagen: al aceptar diagramas de arquitectura o wireframes como imagen, puede producir esqueletos de codigo correspondientes.
- Despliegue en estaciones de trabajo de alta gama: con 157 GB en disco y 128 GB de memoria unificada (DGX Spark), es viable ejecutar un modelo de 220B parametros de forma local a 23-45 tok/s.
- Servicio de inferencia con baja latencia relativa: el drafter DFly2.1 reutiliza la cache KV del modelo objetivo para acelerar la produccion de tokens, util en APIs interactivas si el hardware lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se aportan metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL respuestas propias | 0,0217 |
| KL WikiText-2 | 0,0386 |
| KL conjunto held-out | 0,0369 |
| KL modo thinking | 0,0209 |
| Top-1 (coincidencia de token) | 95,43% |
| KL medio | 0,0295 |

## Requisitos de hardware

- VRAM equivalente: el paquete NVFP4 pesa 156,96 GB; requiere espacio en disco local de al menos 157 GB con SSD local.
- Ejecucion en DGX Spark con 128 GB de memoria unificada: carga en 37 segundos y genera entre 23 y 45 tok/s en preguntas ordinarias.
- Para GPUs de 24 GB con 64 GB de RAM, la model card recomienda usar la variante IQ3_XXS del repo GGUF; para GPUs de 32 GB, IQ3_S (valores calculados, no ejecutados).
- El runtime basalt se compila con CUDA 13 en Linux (revision 18ccb20b de Basalt 0.11.0).
- `--ple-io direct` lee las tablas Engram desde disco, por lo que se necesita almacenamiento local rapido.
- Opciones de despliegue: runtime Basalt propio; la model card del modelo base menciona frameworks como vLLM y SGLang, pero no se ha documentado su uso con este paquete NVFP4 concreto.
- Modo vision activable con `--vision dynamic`; la decodificacion especulativa se controla con `--spec 8` (drafter DFly2.1) o `--spec 0` para desactivarla.

## Comparativa con modelos similares

No se dispone de datos concretos de modelos comparables en la informacion proporcionada. Existen otras variantes del mismo modelo en cuantizaciones alternativas (GGUF, INT4, MLX, EXL3, Sushi y Strata) en repositorios separados de Xylolabs, pero no se detallan sus especificaciones ni rendimiento comparado.

## Limitaciones y advertencias

- Licencia Tencent Hy License Version 1.0: revisar las condiciones de uso comercial antes de desplegar.
- La cuantizacion NVFP4 introduce una divergencia medible (KL medio 0,0295, top-1 95,43%) respecto a los BF16 originales; puede afectar a tareas sensibles a errores pequenos de token.
- La model card no indica los idiomas soportados; no asumir cobertura multilingue sin verificacion.
- Requiere el runtime Basalt y una compilacion concreta (revision 18ccb20b, CUDA 13 en Linux), lo que limita la portabilidad frente a stacks estandar como vLLM o llama.cpp para este paquete concreto.
- El contexto por defecto al arrancar es de 4096 tokens; aunque el base admite 1M, ampliarlo consume mas memoria KV.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad especificas en la informacion disponible.
- El uso de `--ple-io direct` exige disco local de al menos 157 GB libres; sin el puede no ser operativo.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/hy4.1-flash-basalt/
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Variantes de cuantizacion (GGUF, INT4, MLX, EXL3, Sushi, Strata): https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Repo GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Web oficial del modelo base: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
