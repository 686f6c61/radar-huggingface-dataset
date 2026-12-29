# oteam/alphafold2-initial-guess

## Resumen

AlphaFold 2 (variante initial-guess) es una implementación no oficial del modelo de predicción de estructura de proteínas publicado por DeepMind en 2021, distribuida por el equipo OFoldX bajo el identificador `oteam/alphafold2-initial-guess`. El modelo predice coordenadas atómicas, marcos de cadena principal, ángulos de cadena lateral y métricas de confianza (pLDDT, pTM y PAE) a partir de secuencias de aminoácidos, alineamientos múltiples de secuencias (MSA) y plantillas estructurales opcionales. La variante initial-guess está orientada a la evaluación de conjeturas iniciales en el diseño de binders proteicos de novo.

La arquitectura combina un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, con un módulo estructural de atención sobre puntos invariantes de 8 bloques. El modelo tiene 93.323.467 parámetros (unos 93,3 M) y un tamaño de repositorio de 0,4 GB en formato safetensors. Con 26 descargas y creado en diciembre de 2026, es un modelo de nicho dentro del ecosistema de la librería `ofoldx`, relevante para investigadores que necesitan ejecutar AlphaFold 2 fuera del repositorio oficial de DeepMind con pesos autocontenidos y una API en Python.

El interés actual radica en que permite reproducir el pipeline de AlphaFold 2 (incluida la variante de conjetura inicial del artículo de diseño de binders de 2023) sin depender de los pesos originales de DeepMind, aunque con la advertencia explícita de que no es la implementación oficial y de que la licencia AGPL-3.0 impone obligaciones copyleft en caso de uso en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tronco Evoformer (48 bloques) y modulo estructural de atencion sobre puntos invariantes (8 bloques) |
| Parametros totales | 93.323.467 (93,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es una secuencia de aminoacidos con MSA de tamano 256 y representacion de pares de 128; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Otros datos tecnicos de la variante initial-guess: 48 bloques Evoformer, 4 bloques extra-MSA, 8 bloques estructurales, tamano de MSA 256, tamano de pares 128 y tamano de representacion single 384. La tabla del autor indica 93.323 M de parametros y 1.654 GFLOPs / 0.823 GMACs para la variante `model_1_ptm` en una sola pasada hacia adelante, aunque esos valores corresponden a la variante pTM y no se detallan especificamente para la variante initial-guess.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura AlphaFold 2 descrita en el articulo de Jumper et al. (Nature, 2021): un tronco Evoformer que procesa de forma iterativa la representacion del alineamiento multiple de secuencias (MSA) y la representacion de pares de residuos, con 48 bloques y 4 bloques adicionales de MSA. La salida del tronco alimenta un modulo estructural de 8 bloques basado en atencion sobre puntos invariantes que predice marcos de cadena principal, angulos de cadena lateral, coordenadas atomicas y confianza. La variante initial-guess reutiliza esta arquitectura para evaluar conjeturas iniciales en tareas de diseno de binders proteicos, tal como se describe en el articulo de 2023 sobre mejora del diseno de binders de novo con aprendizaje profundo.

El modelo es condicionado por MSA y plantillas estructurales opcionales, y la variante multimer (no esta) extiende la arquitectura con MSA emparejados y caracteristicas relativas entre cadenas para complejos proteicos. El autor menciona una funcion de perdida `AlphaFold2MaskedMsaLoss` para entrenamiento con MSA enmascarado, pero no se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones adicionales mas alla de las del AlphaFold 2 original.

## Capacidades

- Prediccion de estructura de proteinas a partir de secuencias de aminoacidos, con MSA y plantillas estructurales opcionales.
- Prediccion de marcos de cadena principal, angulos de cadena lateral y coordenadas atomicas.
- Estimacion de confianza por residuo (pLDDT), por pares (PAE) y por estructura global (pTM) en las variantes correspondientes.
- Evaluacion de conjeturas iniciales (initial guess) para diseno de binders proteicos de novo.
- Procesamiento de complejos proteicos multicadena en la variante multimer (no incluida en este repositorio).
- Integracion mediante las clases `AlphaFold2InitialGuessModel`, `AlphaFold2InitialGuessProcessor` y `AlphaFold2InitialGuessPipeline` de la libreria `ofoldx`.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de estructura de proteinas individuales: dado un archivo FASTA con la secuencia, el pipeline genera el MSA, ejecuta el tronco Evoformer y devuelve coordenadas atomicas con puntuaciones pLDDT; adecuado para investigacion estructural basica donde se dispone de recursos de GPU.
- Evaluacion de conjeturas iniciales en diseno de binders: la variante initial-guess permite puntuar estructuras candidatas generadas por metodos de diseno para priorizar las mas prometedoras antes de validacion experimental.
- Filtrado de candidatos en pipelines de diseno de proteinas: el modelo se puede llamar programaticamente desde scripts de Python para descartar secuencias con pLDDT bajo o PAE alto, reduciendo el numero de candidatos a sintetizar.
- Investigacion academica y reproduccion de resultados: al ser una implementacion no oficial con pesos safetensors autocontenidos, sirve para reproducir experimentos del articulo de AlphaFold 2 sin depender del repositorio de DeepMind.
- Analisis de regiones desordenadas o de baja confianza: las puntuaciones PAE y pLDDT permiten identificar dominios flexibles o mal plegados en estudios de biologia estructural.
- Desarrollo de herramientas en la libreria `ofoldx`: los desarrolladores pueden extender las clases `AlphaFold2InitialGuessProcessor` y `AlphaFold2InitialGuessPipeline` para integrar nuevos formatos de entrada o metricas de evaluacion en sus propios flujos de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 93,3 M de parametros y pesos en safetensors de 0,4 GB, la inferencia en precision completa cabria teoricamente en GPUs de consumo, pero las activaciones del Evoformer (MSA de 256 x longitud de secuencia) dominan el consumo de memoria y no se ha detallado.
- GPU recomendadas: no disponible. La informacion del autor no indica GPUs concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria `ofoldx` es la unica via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible. El autor reporta 1.654 GFLOPs y 0.823 GMACs por pasada hacia adelante para la variante `model_1_ptm` en una entrada sintetica pequena, pero no se traduce en latencias concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-initial-guess | 93,3 M | No disponible (MSA 256, pares 128) | No disponible | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| oteam/alphafold2 | 93,3 M | No disponible | No disponible | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| oteam/alphafold2-ptm | 93,3 M | No disponible | 1.654 GFLOPs / 0.823 GMACs (estimacion) | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| oteam/alphafold2-multimer | 93,3 M | No disponible | No disponible | AGPL-3.0 | Hugging Face, libreria `ofoldx` |

Las tres variantes hermanas aparecen enlazadas en la model card del autor y comparten arquitectura y numero de parametros; la variante initial-guess se diferencia por su proposito especifico de evaluar conjeturas iniciales. No se dispone de datos de benchmarks ni de modelos alternativos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo de DeepMind, autor original de AlphaFold 2, no ha escrito esta model card ni ha validado esta implementacion. El repositorio oficial es `google-deepmind/alphafold`.
- Licencia AGPL-3.0: el uso en produccion, especialmente en servicios accesibles por red, puede obligar a liberar el codigo fuente derivado; revisar implicaciones legales antes de uso comercial.
- El modelo es biologico, no linguistico: no generacion de texto, ni capacidades de razonamiento general, ni soporte multilingue.
- Riesgo de alucinacion en el contexto de estructuras: el modelo puede producir predicciones con confianza aparentemente alta en regiones mal plegadas; es imprescindible revisar pLDDT y PAE en lugar de confiar solo en las coordenadas.
- Sesgos desconocidos: no se documentan sesgos especificos en la informacion disponible, aunque la calidad de la prediccion depende de la calidad del MSA y de la cobertura de la base de datos de secuencias.
- Limitaciones de contexto: el tamano de MSA (256) y de pares (128) estan fijados por la configuracion por defecto; secuencias muy largas o MSA muy profundos pueden requerir ajustes no documentados.
- Estado del repositorio: 26 descargas y 0 likes en la fecha de consulta, lo que indica una adopcion limitada y ausencia de validacion comunitaria extensa; conviene probar exhaustivamente antes de usarlo en produccion.
- No se especifican cuantizaciones disponibles, por lo que el despliegue en entornos con memoria limitada no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-initial-guess
- Variante monomer: https://huggingface.co/oteam/alphafold2
- Variante monomer con pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Articulo AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Articulo AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Articulo de diseno de binders de novo (initial guess): https://doi.org/10.1038/s41467-023-38328-5
