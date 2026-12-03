# Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por Alibaba Qwen. La publica Xylolabs, un laboratorio que trabaja en tecnicas de cuantizacion post-entrenamiento (su repositorio de referencia es tensix-bfp-gptq), y esta pensada exclusivamente para ejecucion sobre Apple Silicon mediante el framework MLX de Apple. El modelo base combina comprension de texto e imagen (vision-language) con 8.190.735.360 parametros totales, lo que lo situa en la franja de modelos de 8B que caben en equipos de consumo con memoria unificada generosa.

El problema que resuelve es concreto: permitir que un VLM de 8B con licencia Apache 2.0 se ejecute en un MacBook o Mac Studio sin GPU dedicada, con una perdida de calidad muy baja respecto al original en BF16. La cuantizacion usa affine de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16, lo que se traduce en una divergencia KL media de 0,001322 frente a la referencia BF16 en WikiText-2 y un 97,84 % de acuerdo top-1 en el siguiente token.

Es relevante ahora porque el ecosistema MLX ha madurado lo suficiente para servir modelos multimodales en local, y porque el par 8-bit/4-bit publicado por Xylolabs ofrece una curva de compromiso calidad-tamano medible (8,70 GB frente a 4,72 GB), algo que rara vez se documenta con metricas de divergencia en las cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), familia Qwen3-VL; detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor (8K en configuracion de 16 GB de memoria unificada); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16; existe variante hermana de 4-bit OBS con mezcla 4/6/8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx), repo de 8,7 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte de Qwen/Qwen3-VL-8B-Instruct (commit 0c351dd0) y aplica cuantizacion affine de 8 bits con tamano de grupo 64 sobre los pesos lineales, manteniendo en BF16 las normas, escalas y sesgos para preservar estabilidad numerica. El resultado se empaqueta en el formato de MLX, de modo que se carga con mlx_lm y se ejecuta sobre el motor Metal de Apple Silicon. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimension oculta, configuracion del encoder visual ni mecanismo de atencion), por lo que esos datos quedan como no disponibles.

En cuanto al proceso de calibracion, el autor documenta el uso de calibracion Hessian OBS para la variante de 4 bits y evalua ambas variantes con divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. No se especifica el volumen de datos de calibracion ni la composicion del dataset de entrenamiento original, que corresponde a Alibaba Qwen y no se reproduce en esta ficha.

## Capacidades

- Generacion de texto conversacional en formato instruct, con soporte de plantillas de chat del modelo base.
- Comprension de imagenes: al derivar de Qwen3-VL, conserva la torre visual del modelo original, aunque la model card no documenta tareas visuales concretas ni resoluciones soportadas.
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen3-VL-8B-Instruct; no se aportan evaluaciones especificas en la informacion disponible.
- Generacion de codigo: heredada del modelo base; sin benchmarks propios publicados.
- Tool calling y function calling: no documentado en la model card de esta cuantizacion; depende de las capacidades del modelo base.
- Modo thinking: no documentado en esta ficha.
- Multilingue: no disponible el listado de idiomas.

## Casos de uso

- Asistente local en MacBook con 24 GB o mas: cargar el modelo con mlx_lm y mantener conversaciones multi-turno con hasta 32K de contexto, sin enviar datos a la nube. Adecuado por la baja divergencia KL (0,001322) frente al BF16.
- Analisis de documentos con imagenes en portatil: al conservar la torre visual del Qwen3-VL base, puede procesar capturas, diagramas o paginas escaneadas junto a texto, en un flujo totalmente offline sobre Apple Silicon.
- Prototipado de agentes en escritorio: usar el modelo como cerebro de un agente local que encadene pasos y llame a herramientas, aprovechando la ventana de 32K para mantener el historial de acciones.
- Evaluacion de cuantizaciones en investigacion: el par 8-bit/4-bit con metricas KL y top-1 publicadas sirve como caso de estudio reproducible para comparar tecnicas de cuantizacion en MLX.
- Generacion asistida de codigo en el editor: integracion via mlx_lm en un plugin local de VS Code o similar, sin depender de APIs externas, en equipos con 36 GB o mas.
- Servicio de inferencia interno en Mac Studio: desplegar el modelo con mlx_lm.server para un equipo pequeno que necesite un VLM con licencia Apache 2.0 y contexto de 32K, con coste cero de GPU en cloud.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 norms/scales/biases) | 8,70 GB | 0,001322 | 97,84 % | 0,001185 | 98,35 % |
| MLX 4-bit OBS (mixto 4/6/8 bits, affine g=64) | 4,72 GB | 0,021952 | 93,24 % | 0,018502 | 94,36 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para el modelo de 8 bits con contexto de 8K (MacBook Air o Mac mini).
- 24 GB o mas: contexto de 32K en MacBook Pro o Mac mini.
- 36, 48, 64, 128 y 256 GB: contexto de 32K segun la tabla del autor (MacBook Pro, Mac Studio y Mac Studio Ultra).
- No cabe en GPUs NVIDIA ni en Apple Silicon con menos de 16 GB de memoria unificada; el formato MLX es exclusivo de Apple.
- Despliegue: mlx_lm (CLI y API Python) y mlx_lm.server para servicio HTTP; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8,19B | 32K (segun hardware) | 8-bit MLX, 8,70 GB | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8,19B | 32K (segun hardware) | 4-bit OBS mixto, 4,72 GB | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8,19B | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face, multiplataforma |

La ventaja del 8-bit frente al 4-bit del mismo autor es medible: la KL baja de 0,021952 a 0,001322 en WikiText-2, a costa de casi duplicar el tamano en disco (8,70 GB frente a 4,72 GB). Frente al BF16 original, el 8-bit ocupa aproximadamente la mitad y mantiene un 97,84 % de acuerdo top-1.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: requiere el framework MLX y no funciona en CUDA, ROCm ni CPU x86 sin conversion a otro formato.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad; se heredan los del modelo base Qwen3-VL-8B-Instruct, no auditados aqui.
- Contexto practico limitado a 8K en equipos de 16 GB de memoria unificada, muy por debajo de los 32K que alcanza con 24 GB o mas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de las metricas publicadas.
- Las metricas de calidad son de fidelidad de cuantizacion (KL, top-1), no de rendimiento en tareas; no permiten inferir calidad en razonamiento, codigo o vision.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-VL-8B-Instruct por si anaden condiciones adicionales.
- No se documenta soporte de tool calling, modo thinking ni lista de idiomas en esta cuantizacion; verificar contra la model card del modelo base antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
