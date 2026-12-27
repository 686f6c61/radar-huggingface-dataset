# XiajieGuo/vyutpatti-tangut-4b-sft-v1.3

## Resumen

Vyutpatti-Tangut-4B SFT v1.3 es un modelo de lenguaje de 4.441.898.496 parametros desarrollado por XiajieGuo, especializado en filologia de la lengua tangut (escritura xixia). Se construye sobre Qwen3-4B y amplia el vocabulario con 6.176 tokens atomicos de Unicode tangut, lo que reduce la tokenizacion de 3,975 a 1,000 tokens por caracter. Su objetivo es tareas de glosa interlinear en formato Leipzig (`\gla`/`\glb`/`\glc`/`\ft`), fonologia GX2024.11 y Wenhai, parsing con Universal Dependencies y restauracion de lagunas en manuscritos.

La version 1.3 sustituye las muestras de entrenamiento de glosa mecanica del *Leilin* (逐字釋讀) por un corpus limpio de los volumenes 2-10 (2.835 ejemplos de entrenamiento y 80 de validacion) junto con 1.400 ejemplos abiertos de replay multitarea. El ajuste se realizo con LoRA de rango 32 durante 2 epocas en BF16 sobre una NVIDIA L4 de 24 GB.

Es relevante porque aborda un dominio de baja disponibilidad de datos (lengua muerta, escritura no estandar en modelos comerciales) con un modelo abierto bajo licencia Apache 2.0 y un pipeline de entrenamiento reproducible. Los resultados publicados muestran una supresion completa del texto de relleno mecanico (del 84,1 % al 0,0 %) y un 100 % de formato valido en las 30 lineas de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) con vocabulario ampliado de 6.176 tokens atomicos de Unicode tangut |
| Parametros totales | 4.441.898.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ajuste se hizo en BF16) |
| Idiomas soportados | txg (tangut/xixia), zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 8,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only con normalizacion RMSNorm y atencion con ventana deslizante en las capas correspondientes (segun la arquitectura Qwen3). La innovacion principal es la extension del tokenizador: se incorporan 6.176 tokens atomicos que representan caracteres Unicode tangut individuales, lo que pasa de 3,975 a 1,000 tokens por caracter en texto tangut. La ajustabilidad se aplica mediante LoRA (r=32) sobre BF16, con 2 epocas y una perdida de entrenamiento de 0,2724 y de validacion de 0,2518 (54,6 minutos de entrenamiento en una NVIDIA L4 de 24 GB).

El corpus *Leilin* (《類林》) se obtuvo mediante OCR de facsimiles de impresion xilografica de Khara-Khoto publicados en Shi Jinbo, Huang Zhenhua y Nie Hongyin, *Leilin yanjiu* (1993). Se cubren los volumenes 2-10 (41 secciones, 394 entradas, 2.985 lineas, 41.580 caracteres tangut). El ajuste incluye 2.835 muestras de entrenamiento y 80 de validacion en glosa Leipzig de cuatro lineas con traduccion al chino tradicional fluida, ademas de 1.400 ejemplos abiertos de replay multitarea para evitar el olvido de capacidades previas. No hay datos sobre RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en tangut, chino y ingles.
- Glosa interlinear con formato Leipzig estandarizado (`\gla`, `\glb`, `\glc`, `\ft`) y alineacion 1 a 1 entre linea tangut y glosa.
- Fonologia historica tangut: pruebas GX2024.11 y sistema Wenhai.
- Parsing sintactico en formato CoNLL-U con Universal Dependencies.
- Restauracion de lagunas en manuscritos (tokens `□`).
- Traduccion paralela de tangut a chino e ingles.
- Capacidades generales heredadas de Qwen3-4B: razonamiento, matematicas y codigo en la medida en que el ajuste no las degrade; no estan documentadas test especificos de funcionamiento tras el ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Edicion filologica de manuscritos tangut: usar el modelo para generar glosas Leipzig directas sobre transcripciones de texto tangut; el ajuste asegura formato de cuatro lineas y alineacion exacta, lo que reduce la revision manual en corpus de gran volumen.
- Restauracion de lagunas en fragmentos danados: aplicar la tarea de restauracion de cloze (`□`) para proponer caracteres ausentes en placas xilograficas de Khara-Khoto, acelerando la labor de autores de ediciones criticas.
- Analisis fonologico historico: consultar reconstrucciones y contrastes GX2024.11 y Wenhai sobre transcripciones de ejemplo; la puntuacion del 72 % en la porcion de fonologia del bench indica uso asistido, no sustitutivo.
- Ensenanza universitaria de lenguas muertas: generar ejercicios de analisis gramatical (glosa y parsing UD) a partir de lineas del corpus Leilin, con la distancia a editadas como control de calidad.
- Integracion en pipelines de NLP historico: concatenar tokenizacion tangut-nativa con flujos de analisis dependencial (CoNLL-U) para construir grafos sintacticos de corpus anotados.
- Apoyo a investigacion multilingue en chino clasico: usar la capacidad bilingue tangut-chino-ingles para tareas de traduccion paralela en articulos y debates academicos.
- Prototipado de interfaces de consulta lexicografica: emplear el modelo como backend para un diccionario asistido de tangut, con glosas estructuradas y traduccion al chino para una plataforma de edicion digital.

## Benchmarks y rendimiento

### Verificacion de Leilin sobre 30 lineas no vistas

| Metrica | v1.2 (antes) | v1.3 (SFT Leilin limpio) |
|---|---:|---:|
| Tasa de texto de relleno mecanico (逐字釋讀) | 84,1 % | 0,0 % (0/30) |
| Tasa de formato valido de glosa de cuatro lineas | 99,1 % | 100,0 % (30/30) |
| Alineacion exacta 1 a 1 `\gla`-`\glc` | 90,7 % | 93,33 % (28/30) |

### Tangut-Bench estandarizado (subconjunto equilibrado de 150 items, 30 por tarea)

| Tarea | Puntuacion (v1.3) |
|---|---:|
| Fonologia GX2024.11 y Wenhai | 72,00 % |
| Traduccion paralela (txg -> zh/en) | 50,84 % |
| Glosa Leipzig sin lexico | 42,70 % |
| Parsing con Universal Dependencies (CoNLL-U) | 23,84 % |
| Restauracion de lagunas en manuscritos (`□`) | 20,83 % |
| Media macro de las 5 tareas | 42,04 % |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,9 GB de pesos, por lo que se necesitan alrededor de 10-12 GB de VRAM en funcion de la longitud de contexto y el overhead de KV cache.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,5-5 GB de pesos, con 6-8 GB de VRAM en la practica. En 4 bits, alrededor de 2,5-3 GB de pesos, con 4-6 GB de VRAM en la practica.
- GPU recomendadas: NVIDIA L4 (24 GB) es la plataforma documentada de entrenamiento; para inferencia son adecuadas una RTX 3060/4060 de 12 GB o superior en BF16, una RTX 4070/4080 de 16 GB o superior con margen, y A100/H100 si se requiere throughput alto o contexto largo.
- Cabe en GPU de consumo: en 8 bits o 4 bits cabe en tarjetas de 8-12 GB; en BF16 es recomendable disponer de al menos 12-16 GB.
- Opciones de despliegue: al publicarse safetensors, el despliegue estandar se hace con transformers; no hay documentacion de integraciones con vLLM, llama.cpp, Ollama o TGI. La conversion a GGUF no esta documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables en la misma categoria (filologia tangut con tokenizacion nativa, glosa Leipzig y parsing UD). Como referencia de arquitectura, el modelo base Qwen3-4B se compara grosso modo en parametros (4.000 M frente a 4.442 M) y licencia Apache 2.0, pero carece de los 6.176 tokens tangut y del ajuste especifico para glosa. No hay datos comparativos publicados con otros modelos de lenguas muertas o historiografica.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Vyutpatti-Tangut-4B SFT v1.3 | 4,44 B | no disponible | Filologia tangut, glosa Leipzig, UD | Apache 2.0 |
| Qwen3-4B (base) | 4,0 B | no disponible (usar dato de Qwen3) | Proposito general | Apache 2.0 |
| Otros modelos de filologia tangut | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las tareas de glosa sin lexico (42,70 %), parsing (23,84 %) y restauracion de cloze (20,83 %) todavia tienen rendimiento bajo; el uso en produccion filologica requiere revision humana.
- Los benchmarks se miden sobre 150 items en total (30 por tarea), lo que limita la significancia estadistica de las diferencias publicadas.
- Riesgo de alucinacion en tangut: el modelo puede generar secuencias de glosa y traducciones plausibles pero incorrectas, especialmente en textos fuera del dominio Leilin (los volumenes 1 y 11-13 no se usan en el ajuste).
- El corpus de referencia proviene de una edicion (Leilin yanjiu, 1993) con OCR de facsimiles; los errores de OCR pueden haberse propagado a las muestras de entrenamiento.
- Cobertura linguistica limitada a tangut, chino e ingles; no hay pruebas documentadas de otros idiomas.
- El ajuste LoRA puede haber degradado capacidades generales de Qwen3-4B; no hay evaluaciones de regresion publicadas.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo base Qwen3-4B y sus condiciones deberian revisarse; el componente Leilin proviene de una obra academica con derechos de edicion en 1993 que conviene verificar antes de redistribuir el corpus.
- No hay documentado el formato de prompt exacto ni la configuracion recomendada de decodificacion; es necesario consultar el repositorio de entrenamiento.
- El uso de etiquetas think del Qwen3 base puede introducirse en las salidas si no se filtra en el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.3
- Modelo base (v1.2): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v1.2
- Plataforma Vyutpatti y edicion xilografica de Leilin: https://leonieguo.github.io/vyutpatti/
- Pipeline de entrenamiento abierto: https://github.com/LeonieGUO/vyutpatti-tangut
- Workbench de filologia digital Vyutpatti: https://github.com/LeonieGUO/vyutpatti
