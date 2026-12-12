# PancakeRobot/nedo-flow-solver

## Resumen

NeDO-Flow-Solver es un repositorio de artefactos complementario (checkpoints, trayectorias de profesor y galería visual) para el proyecto de investigación homónimo alojado en GitHub, centrado en solvers ODE neuronales aprendidos y guiados por curvatura, junto con aceleración híbrida MoE que preserva la física, para modelos de difusión de vídeo basados en flow-matching de tipo DiT. No es un modelo generativo de vídeo en sí, sino un conjunto de solvers ligeros (entre 46 K y 9,41 M de parámetros) que se acoplan a modelos base de terceros como Wan2.2-I2V-A14B (en FP8) y MiniMax-H3 33B (en INT8 Omni) para reducir el número de evaluaciones de función (NFE) necesarias durante la integración de la ODE de muestreo.

El artefacto incluye 20 checkpoints entrenados de solver, más de 360 trayectorias de profesor generadas a partir de datasets públicos (DAVIS 2017, MPI Sintel, KITTI y escenas sintéticas procedurales) y una galería de comparación visual con 21 JSON de benchmarks, 144 tiras PNG y 48 GIF animados. El repositorio ocupa 14,4 GB en total, de los cuales aproximadamente 12,8 GB corresponden a trayectorias y 1,14 GB a la galería visual, mientras que los checkpoints apenas suman unos 450 MB.

La relevancia del proyecto radica en que ataca el coste computacional del muestreo en generación de vídeo con flow-matching: sustituir el solver ODE genérico (Euler, UniPC, etc.) por uno aprendido y específico del modelo permite, según la model card, reducir pasos de integración manteniendo la fidelidad del resultado. El repositorio está publicado bajo licencia Apache 2.0 y se distribuye como pesos en formato PyTorch (`.pt`), no como safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Solvers ODE neuronales ligeros (MLP/red pequeña) acoplados a DiT de flow-matching; variante híbrida MoE con preservación física |
| Parametros totales | Entre 46 K y 9,41 M según checkpoint (el flagship Wan2.2 es de 7,52 M) |
| Parametros activos | No aplica (los checkpoints son densos; el componente MoE híbrido se describe en el proyecto pero no se detalla su reparto de expertos) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; opera sobre latentes de vídeo) |
| Tipos de cuantizacion | Los solvers se entrenan contra modelos base en FP8 (Wan2.2) e INT8 (MiniMax-H3); los checkpoints se publican en FP32/BF16 (no se especifica) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El proyecto propone solvers ODE neuronales aprendidos que sustituyen al integrador numérico estándar en el muestreo de modelos de difusión de vídeo con flow-matching. La innovación principal es la guía por curvatura: el solver aprende a adaptar el paso de integración en función de la curvatura local de la trayectoria latente, lo que permite reducir el número de evaluaciones del DiT base. Sobre esta base se añade una variante híbrida con mezcla de expertos (MoE) orientada a preservar la física de la trayectoria, y una familia de solvers "Lightning" de 1 NFE (una sola evaluación de función) entrenados mediante destilación de trayectorias de profesor.

El entrenamiento se realiza en dos fases: primero se generan trayectorias de profesor con el modelo base (Wan2.2-A14B con 40 pasos, o LightX2V UniPC con 12 pasos y CFG=1.0) sobre datasets públicos, y después se ajustan los solvers por imitación offline y por DAgger on-policy. Los checkpoints cubren variantes "offline", "dagger", "sharp" e "in-span" (esta última descrita como universal y segura fuera de distribución, con solo 46 K parámetros). Los solvers para MiniMax-H3 operan conjuntamente sobre vídeo y audio estéreo a 32 kHz, con un coste declarado de 7,8 ms por paso en BF16.

## Capacidades

- Aceleración del muestreo de modelos de vídeo flow-matching: reduce los pasos de integración necesarios frente a solvers genéricos.
- Integración específica con Wan2.2-I2V-A14B en FP8, incluyendo buckets multi-resolución (16:9, 9:16, 1:1, 33 y 65 fotogramas).
- Integración con MiniMax-H3 33B INT8 Omni para generación conjunta de vídeo y audio estéreo a 32 kHz.
- Variante "Lightning" de 1 NFE para inferencia en un solo paso.
- Variante "in-span" de 46 K parámetros diseñada para generalizar fuera de distribución.
- Soporte de ajuste LoRA (etiqueta presente en el repositorio).
- Evaluación reproducible mediante trayectorias de profesor emparejadas y JSON de benchmarks.
- No incluye capacidades de lenguaje, tool calling, agentes ni visión de propósito general.

## Casos de uso

- Aceleración de pipelines de generación de vídeo con Wan2.2: sustituir el solver UniPC o Euler por `nedo_solver_v21_wan22_full_offline.pt` para reducir el número de pasos de integración manteniendo la calidad del clip generado.
- Generación de vídeo en un solo paso: usar los checkpoints `nedo_lightning_*_inspan.pt` para escenarios de baja latencia donde el presupuesto de cómputo impide múltiples evaluaciones del DiT.
- Generación de vídeo con audio sincronizado: aplicar `nedo_solver_v2_minimax_h3_offline.pt` sobre MiniMax-H3 para producir vídeo y audio estéreo de forma conjunta con menos pasos.
- Investigación en solvers ODE aprendidos: reutilizar las 360+ trayectorias de profesor y los JSON de benchmarks para reproducir experimentos o entrenar nuevos solvers con las mismas métricas.
- Evaluación comparativa de solvers: emplear la galería visual (144 tiras PNG y 48 GIF) como referencia cualitativa y los 21 JSON como referencia cuantitativa en artículos o informes técnicos.
- Ajuste fino con LoRA sobre los solvers: adaptar un solver existente a un nuevo modelo base o dominio visual partiendo de los checkpoints publicados.
- Prototipado en investigación académica: el tamaño reducido de los checkpoints (28,8 MB el flagship) permite iterar rápidamente en una sola GPU sin reentrenar el DiT base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 21 JSON de benchmarks verificados y 144 tiras de comparación en la galería visual, pero no incluye cifras concretas (PSNR, LPIPS, FVD, etc.) en el texto proporcionado.

## Requisitos de hardware

- VRAM para los solvers: despreciable (28,8 MB el checkpoint más grande); el coste real lo determina el modelo base.
- Wan2.2-I2V-A14B en FP8: requiere aproximadamente 14-16 GB de VRAM solo para pesos, más latentes y activaciones; se recomienda A100 40 GB, H100 80 GB o RTX 4090 24 GB con cuantización agresiva.
- MiniMax-H3 33B en INT8: requiere del orden de 33-35 GB solo para pesos; necesita A100 80 GB o H100 80 GB, no cabe en GPU de consumo.
- Los checkpoints "Lightning" de 1 NFE reducen el coste de cómputo del DiT pero no el de memoria.
- Despliegue: el repositorio está pensado para PyTorch con `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia: la model card declara 7,8 ms por paso en BF16 para el solver de MiniMax-H3; no se proporcionan cifras de throughput extremo a extremo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeDO-Flow-Solver | Solvers ODE aprendidos para flow-matching de vídeo | 46 K - 9,41 M | No aplica | Apache 2.0 | Hugging Face + GitHub |
| LightX2V (referencia en la model card) | Aceleración de difusión de vídeo | No disponible | No aplica | No disponible | No disponible |
| UniPC (solver genérico) | Integrador ODE numérico | 0 (sin parámetros) | No aplica | No disponible | Librerías de difusión |
| Euler (solver genérico) | Integrador ODE numérico | 0 (sin parámetros) | No aplica | No disponible | Librerías de difusión |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo completo: sin el DiT base (Wan2.2 o MiniMax-H3) los checkpoints no producen vídeo.
- Las cifras de aceleración y calidad no están cuantificadas en la model card; los 21 JSON de benchmarks no se detallan en el texto.
- La variante "in-span" se describe como segura fuera de distribución, pero no se aportan métricas que lo respalden en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por terceros.
- El entrenamiento se limita a datasets públicos (DAVIS, Sintel, KITTI y escenas sintéticas), lo que puede introducir sesgo hacia dominios visuales concretos.
- Aunque la licencia es Apache 2.0, los modelos base subyacentes (Wan2.2, MiniMax-H3) tienen sus propias licencias que deben verificarse antes de uso comercial.
- El formato `.pt` requiere confiar en la serialización de PyTorch; no se ofrecen safetensors.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe porque el artefacto no es un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PancakeRobot/nedo-flow-solver
- Repositorio GitHub del proyecto: https://github.com/UllasSankhla/nedo-flow-solver
- Wan2.2 (modelo base referenciado): no disponible en la información proporcionada
- MiniMax-H3 (modelo base referenciado): no disponible en la información proporcionada
- LightX2V (referencia de aceleración): no disponible en la información proporcionada
- DAVIS 2017 (dataset): no disponible en la información proporcionada
- MPI Sintel (dataset): no disponible en la información proporcionada
- KITTI (dataset): no disponible en la información proporcionada
