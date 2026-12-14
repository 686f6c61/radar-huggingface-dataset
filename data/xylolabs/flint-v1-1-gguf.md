# Xylolabs/flint-v1.1-GGUF

## Resumen

Flint v1.1 GGUF es la distribución cuantizada del modelo Recursive Flint 1.1, un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado por RecursiveSI y orientado específicamente a agentes de programación. Los cuantizados han sido preparados por Xylolabs para su uso con llama.cpp, con calibración mediante imatrix. El modelo base cuenta con 39.785 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que permite un rendimiento computacional propio de un modelo mucho más pequeño conservando la capacidad de representación de un modelo grande.

El modelo está diseñado para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests. Su enfoque principal es el uso de herramientas multi-turno y la generalización entre distintos harnesses de agentes de programación (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex). La versión 1.1 mejora la capacidad de codificación agéntica y reduce significativamente los errores de llamada a herramientas respecto a la versión anterior.

La relevancia de esta distribución GGUF radica en que ofrece el modelo en formatos que van desde Q2_K (14,65 GB) hasta Q8_0 (42,35 GB), cubriendo desde GPUs de consumo como la RTX 4090 hasta aceleradores de centro de datos. La licencia Apache 2.0 facilita su adopción comercial. La model card reporta que la cuantización a 4 bits (NVFP4) reduce la tasa de resolución en solo 1,2 puntos sobre el modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 39.785.287.456 (39,8 mil millones) |
| Parametros activos | Aproximadamente 2,5 mil millones por token |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en llama.cpp) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (calibrados con imatrix) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |
| Tamano del repositorio | 205,8 GB (incluye todas las cuantizaciones e imatrix) |
| Modelo base | RecursiveSI/flint-v1.1 |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer con arquitectura mixture-of-experts: 39,8 mil millones de parámetros totales con aproximadamente 2,5 mil millones activos por token. Esta relación de activación permite que la inferencia tenga un coste computacional muy inferior al de un modelo denso del mismo tamaño. La model card del modelo base menciona que el repositorio original contiene el checkpoint BF16, la configuración del modelo, el tokenizador, la plantilla de chat y un kit de servicio para SGLang; las variantes cuantizadas se preparan por separado para NVIDIA y Apple Silicon.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí indica que el modelo soporta razonamiento y uso de herramientas multi-turno, y que la versión 1.1 mejora la generalización entre distintos harnesses de agentes. La cuantización GGUF de Xylolabs emplea calibración imatrix (fichero de 450,767 MB) para preservar la precisión de enrutamiento de expertos, un aspecto crítico en modelos MoE donde pequeñas diferencias numéricas alteran qué expertos se activan para algunos tokens.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento interno (la model card menciona reasoning y etiquetas think).
- Codificación agéntica: investigar bases de código, corregir errores, implementar funcionalidades y escribir tests.
- Uso de herramientas multi-turno (tool calling / function calling) con soporte para múltiples harnesses de agentes.
- Generalización entre harnesses: Pi, Mini-SWE-Agent (con y sin renombrado de argumentos), Claude Code, Cline y Codex.
- Razonamiento multi-paso orientado a tareas de larga duración.
- Capacidad de búsqueda amplia (evaluado en WideSearch).
- Seguimiento de instrucciones (evaluado en IFEval con 96,2%).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Reparación automática de errores en producción: el modelo puede recibir un informe de fallo, inspeccionar el repositorio mediante llamadas a herramientas y proponer un parche, gracias a su entrenamiento específico en SWE-bench y su soporte de tool calling multi-turno.
- Implementación de funcionalidades a partir de descripciones: integrado en un harness agéntico, puede explorar la base de código, localizar los puntos de extensión y escribir el código y los tests correspondientes.
- Generación de tests unitarios: el modelo está entrenado para escribir tests como parte de su flujo de trabajo, lo que permite automatizar la cobertura en pipelines de CI/CD.
- Agentes de investigación de código en entornos corporativos: con 32K tokens de contexto y capacidad de búsqueda amplia (WideSearch), puede rastrear dependencias y responder preguntas sobre arquitecturas de software extensas.
- Asistente de terminal y CLI: su rendimiento en Terminal-Bench 2.1 (64,5%) y su baja tasa de errores de llamada a herramientas (≤0,4%) lo hacen adecuado para agentes que operan sobre la línea de comandos.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q2_K (14,65 GB) permite ejecutar el modelo en una RTX 4090 o RTX 3090 con 24 GB de VRAM y 32K de contexto, habilitando asistentes de código locales sin dependencia de la nube.
- Servicio de agente de código en infraestructura propia: la variante Q8_0 (42,35 GB) cabe en una H100 de 80 GB o en equipos Apple Silicon con memoria unificada de 128 GB o más, permitiendo servir el modelo con llama.cpp en un entorno controlado.

## Benchmarks y rendimiento

Resultados del modelo base Recursive Flint 1.1 reportados en la model card (temperatura 1.0, top-p 0.95, top-k 20; pass@1 medio sobre 5 intentos salvo donde se indica):

| Benchmark | Resultado | Notas |
|---|---|---|
| Terminal-Bench 2.1 | 64,5% | Terminus 2; soluciones vía web contadas como fallo |
| SWE-bench Pro v2 | 91,5% | mini-swe-agent |
| SWE-bench Verified | 76,6% | mini-swe-agent |
| MCP-Atlas (filtrado) | 66,8% | pass@0.75 sobre subconjunto filtrado 407/500 |
| WideSearch | 66,6% | Item F1 |
| IFEval | 96,2% | pass@1 medio |

Generalización entre harnesses (200 tareas de código por harness, un intento): tasas de resolución del 91,0% al 93,5% con errores de llamada a herramientas no ejecutables ≤0,4% en Pi, Mini-SWE-Agent (por defecto y con argumentos renombrados), Claude Code, Cline y Codex.

Robustez a cuantización: la cuantización NVFP4 de 4 bits (simulada en BF16) reduce la tasa de resolución en 1,2 puntos (92,0% → 90,8%) promediada sobre los seis harnesses.

Precisión de las cuantizaciones GGUF frente al BF16 de llama.cpp (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 14,650 GB | 2,715807 | 45,20% | 2,745751 | 49,03% | 4,443271 | 25,90% |
| Q3_K_M | 19,100 GB | 1,049115 | 68,20% | 0,844621 | 75,93% | 0,943493 | 70,16% |
| IQ4_XS | 21,325 GB | 0,891303 | 69,93% | 0,706253 | 76,29% | 0,848865 | 70,01% |
| Q4_K_S | 22,688 GB | 0,753238 | 74,93% | 0,619480 | 79,66% | 0,705433 | 76,00% |
| Q4_K_M | 24,167 GB | 0,712905 | 75,63% | 0,571636 | 80,91% | 0,648530 | 77,75% |
| Q5_K_M | 28,314 GB | 0,477939 | 81,15% | 0,378760 | 85,23% | 0,435723 | 83,23% |
| Q6_K | 32,721 GB | 0,384132 | 83,73% | 0,286282 | 87,09% | 0,372698 | 85,42% |
| Q8_0 | 42,350 GB | 0,267400 | 87,51% | 0,212938 | 89,90% | 0,280755 | 88,14% |

La model card advierte que el suelo de KL frente al BF16 de llama.cpp es alto porque pequeñas diferencias numéricas cambian el enrutamiento de expertos en algunos tokens.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K 14,65 GB; Q3_K_M 19,10 GB; IQ4_XS 21,33 GB; Q4_K_S 22,69 GB; Q4_K_M 24,17 GB; Q5_K_M 28,31 GB; Q6_K 32,72 GB; Q8_0 42,35 GB (más overhead de contexto KV).
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q2_K y 32K de contexto; RTX 5090 (32 GB) con Q4_K_M y 32K de contexto.
- GPU profesionales: RTX 6000 Ada o 2×24 GB (48 GB) con Q6_K; una H100 (80 GB) con Q8_0; RTX PRO 6000 Blackwell (96 GB) con Q8_0; H200 (141 GB) y B200 (192 GB) con Q8_0.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB o 512 GB) con Q8_0 y 32K de contexto.
- Opciones de despliegue: llama.cpp v0.9.0 o superior (comando de referencia: `llama-cli -hf Xylolabs/flint-v1.1-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`); el modelo base dispone de kit de servicio para SGLang. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos comparables, por lo que no es posible establecer una comparativa cuantitativa rigurosa. Como referencia estructural, la categoría de Flint 1.1 (MoE de ~40B totales con ~2,5B activos, orientado a agentes de código y licencia Apache 2.0) admite comparación con otros MoE de tamaño medio para codificación, pero no se han proporcionado sus cifras en esta información.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Datos en esta ficha |
|---|---|---|---|---|---|
| Flint 1.1 (GGUF) | 39,8B | ~2,5B | 32K | Apache 2.0 | Ver tablas anteriores |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinación: no se cuantifica en la model card; en tareas de código, las alucinaciones pueden manifestarse como APIs inexistentes o parches incorrectos, por lo que se recomienda validación en CI.
- Idiomas: no se especifica la cobertura lingüística; el enfoque declarado es la codificación y el uso de herramientas, no el multilingüismo general.
- Cuantización agresiva: Q2_K presenta un acuerdo top-1 de solo 45,20% en WikiText-2 y 25,90% en held-out, con KL de 2,715807; no es recomendable para producción sensible a la precisión. Q3_K_M e IQ4_XS mejoran notablemente pero quedan por debajo de Q4_K_M, que ofrece un equilibrio razonable (KL 0,712905, top-1 75,63% en WikiText-2).
- Efecto del enrutamiento de expertos: la propia model card advierte que el suelo de KL frente al BF16 es alto por cambios en el enrutamiento de expertos; esto implica que incluso cuantizaciones altas no reproducen exactamente el comportamiento del modelo original.
- Errores de llamada a herramientas: aunque la tasa reportada es ≤0,4% en los harnesses evaluados, no es cero; en producción conviene envolver las llamadas con validación de esquema y reintentos.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse el fichero LICENSE y el NOTICE del repositorio.
- Dependencia de versión: se requiere llama.cpp v0.9.0 o superior; versiones anteriores pueden no soportar correctamente la plantilla de chat (`--jinja`).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organización en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local (GitHub): https://github.com/recursive-oss/rec
- Documentación: https://docs.recursive.com/getting-started
- llama.cpp v0.9.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.9.0
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
