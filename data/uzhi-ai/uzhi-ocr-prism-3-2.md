# Uzhi-AI/Uzhi-OCR-Prism-3.2

## Resumen

Uzhi-OCR-Prism 3.2 es un modelo de lenguaje y vision (VLM) compacto de 1.200 millones de parametros, especializado en el parseo de documentos, desarrollado por Uzhi AI (优智科技). Se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones adicionales, y esta construido sobre la arquitectura abierta de Qwen: un codificador visual dinamico de Qwen2.5-VL de 32 capas y un decodificador de lenguaje de 28 capas, empaquetados en un unico checkpoint de aproximadamente 2,8 GB en bfloat16 con embeddings atados.

El modelo resuelve el problema del parseo integral de documentos en una sola pasada: analisis de maquetacion de pagina completa, reconstruccion del orden de lectura y decodificacion de alta resolucion por region, sin necesidad de un detector de layout externo ni de adaptadores LoRA adicionales. Cubre tablas complejas con celdas combinadas en HTML, formulas matematicas en LaTeX, reconocimiento nativo de SMILES quimicos y un motor opcional de verificacion contable para documentos financieros.

Su relevancia actual radica en que ofrece una alternativa de pesos abiertos, ligera y portable que se ejecuta sin conversion de pesos tanto en GPU NVIDIA (CUDA) como en aceleradores Huawei Ascend y otros aceleradores domesticos, con soporte directo para vLLM y Transformers. El autor declara resultados en el primer nivel en benchmarks publicos como OmniDocBench, DP-Bench, CC-OCR y olmOCR-Bench en autoevaluaciones internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (ViT de 32 capas + LLM de 28 capas) |
| Parametros totales | 1.415.072.768 (1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de vLLM con `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos nativos en bfloat16 |
| Idiomas soportados | zh, en, ja, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (701 tensores, embeddings atados) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador visual de Qwen2.5-VL de 32 capas con un decodificador de lenguaje de Qwen3 de 28 capas, todo en un unico checkpoint de 701 tensores en bfloat16 con embeddings atados. El modelo implementa un esquema de parseo en dos etapas (o "1.5 etapas" segun el autor): primero realiza analisis de maquetacion de pagina completa y reconstruccion del orden de lectura, y despues decodifica cada region a alta resolucion. Todo ello dentro de los mismos pesos, sin detector de layout externo ni LoRA separado.

La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset. Si menciona un diseno orientado a la especializacion vertical no destructiva: es posible compilar adaptaciones de dominio en un unico peso sin degradar el parseo general, con comprobaciones de consistencia estructural para adaptacion continua con pocas anotaciones. Tambien incorpora un motor de confianza financiera de tres capas, opcional, para verificacion contable determinista y auditoria sin errores silenciosos. No se especifica si hubo RLHF o DPO.

## Capacidades

- Parseo de documentos de pagina completa: analisis de maquetacion, reconstruccion del orden de lectura y decodificacion por region.
- Reconocimiento de tablas complejas: celdas combinadas (`rowspan`/`colspan`), cabeceras multinivel y tablas densas convertidas a HTML limpio con coordenadas por celda.
- Extraccion estructurada de 14 tipos de datos de celda mediante SDK, con jerarquias de subtotales y totales y fusion de tablas continuadas entre paginas.
- Formulas matematicas impresas y manuscritas en LaTeX.
- Reconocimiento nativo de SMILES quimicos.
- Supresion de tinta de sellos rojos y elementos especiales desacoplados (sellos, codigos de barras, escritura manual, texto vertical).
- Proteccion de consistencia multi-script.
- Motor de confianza financiera opcional de tres capas para verificacion contable.
- Soporte multilingue en chino, ingles, japones, coreano y otros idiomas.
- Inferencia estandar via Transformers y servicio con vLLM; pesos compatibles con text-generation-inference y endpoints.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: si, es un modelo vision-language.

## Casos de uso

- Digitalizacion masiva de archivos PDF y escaneos: el modelo realiza layout, orden de lectura y decodificacion por region en una sola pasada, lo que permite procesar lotes de documentos sin encadenar un detector de layout externo.
- Conversion de facturas y estados financieros a datos estructurados: el motor de confianza financiera de tres capas y la extraccion de jerarquias de subtotales y totales permiten verificar cuadres contables y auditar sin errores silenciosos.
- Extraccion de tablas de informes tecnicos: la reconstruccion de celdas combinadas y cabeceras multinivel a HTML con coordenadas por celda facilita la carga directa en bases de datos o hojas de calculo.
- Procesamiento de articulos cientificos: el reconocimiento de formulas LaTeX y SMILES quimicos permite indexar contenido tecnico y alimentar motores de busqueda academica o bases de conocimiento quimicas.
- Digitalizacion de documentos con sellos y firmas: la supresion de tinta de sellos rojos y el desacoplamiento de elementos especiales evitan que estos interfieran en la extraccion del texto.
- Despliegue en infraestructura con aceleradores no NVIDIA: al ejecutarse sin conversion de pesos en Huawei Ascend y otros aceleradores domesticos, encaja en entornos con requisitos de soberania tecnologica.
- Servicio de parseo como API interna: con vLLM y el gateway `uzhi-ocr`, se puede exponer un endpoint compatible con OpenAI para que otras aplicaciones envien PDFs y reciban Markdown estructurado.

## Benchmarks y rendimiento

El autor declara que, en autoevaluaciones internas sobre conjuntos completos con scripts oficiales sin modificar, el modelo se situa en primer lugar o en el primer nivel en OmniDocBench, DP-Bench, CC-OCR, olmOCR-Bench, Real5-OmniDocBench y suites de escaneos financieros borrosos o con sellos rojos. No se proporcionan cifras numericas concretas en la informacion disponible.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| OmniDocBench | no disponible (declarado primer nivel) | no disponible |
| DP-Bench | no disponible (declarado primer nivel) | no disponible |
| CC-OCR | no disponible (declarado primer nivel) | no disponible |
| olmOCR-Bench | no disponible (declarado primer nivel) | no disponible |
| Real5-OmniDocBench | no disponible (declarado primer nivel) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB solo para los pesos en bfloat16; con cache KV y procesamiento de imagenes se recomienda reservar entre 6 y 8 GB.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para produccion; tambien Huawei Ascend y otros aceleradores domesticos sin conversion de pesos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores.
- Opciones de despliegue: vLLM (recomendado para produccion, con `--max-model-len 16384`), Transformers con `Qwen2_5_VLForConditionalGeneration`, text-generation-inference y el gateway `uzhi-ocr` con CLI de parseo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR-Prism 3.2 | 1,2B | 16.384 tokens | Parseo de documentos VLM | Apache 2.0 | Hugging Face, ModelScope |
| Uzhi-OCR-Luma | no disponible | no disponible | Parseo de una pasada de alta throughput | no disponible | Proximamente |
| Uzhi-OCR-Zero | no disponible | no disponible | Parseo sin GPU | no disponible | Proximamente |

No se dispone de datos de benchmarks comparativos con modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son autoevaluaciones internas del autor; no se han publicado cifras numericas ni verificacion independiente en la informacion disponible.
- El modelo esta especializado en documentos; no se documentan capacidades de razonamiento general, tool calling ni comportamiento agentico.
- Los idiomas declarados son chino, ingles, japones, coreano y multilingue; el rendimiento en otras lenguas no esta documentado.
- Riesgo de alucinacion en la extraccion de texto, tablas o formulas, especialmente con escaneos de baja calidad o layouts atipicos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si incluyen condiciones adicionales.
- El contexto maximo documentado en el ejemplo de despliegue es de 16.384 tokens; documentos de muchas paginas requeriran procesamiento por paginas o regiones.
- El motor de confianza financiera es opcional y su activacion debe validarse en cada flujo de produccion.
- No se detalla el volumen ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Prism-3.2
- Repositorio GitHub: https://github.com/Uzhi-AI/uzhi-ocr-prism
- Organizacion GitHub: https://github.com/Uzhi-AI
- Scripts de evaluacion: https://github.com/Uzhi-AI/uzhi-ocr-prism/blob/main/docs/evaluation.md
