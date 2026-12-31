# yerevann/MolQwen3D-1.7B-Base

## Resumen
MolQwen3D-1.7B-Base es un modelo autoregresivo de generacion de conformeros moleculares 3D que parte de Qwen/Qwen3-1.7B y se ha preentrenado sobre un corpus mixto de 189,8 millones de conformeros procedentes de 19 fuentes de moleculas 3D (Flowr.root, ChEMBL3D, GEOM, nabla2DFT, ZINC, PubChem3D, entre otras). Lo desarrolla YerevaNN y utiliza CoordToken, un tokenizador geometrico congelado de 2 epocas que intercala codigos de 12 bits por atomo pesado en la secuencia de tokens del SMILES.
El modelo resuelve la generacion de coordenadas cartesianas 3D a partir de un SMILES canonico sin entrenamiento especifico en GEOM-DRUGS, de modo que puede emplearse como base generalista o como punto de partida para ajuste supervisado en datos quimicos especializados. Su relevancia radica en la combinacion de un backbone de lenguaje de 1.720 millones de parametros con un contrato de tokens geometricos determinista que permite decodificar la salida a coordenadas 3D pasando la secuencia por el decodificador congelado de CoordToken.
Al ser un checkpoint solo de preentrenamiento (no ajustado en GEOM-DRUGS), obtiene un 62,3 % de COV-R y un 46,4 % de COV-P a 0,75 angstroms, junto con un 91,23 % de validez en PoseBusters (12 comprobaciones) sobre un conjunto de prueba de 1.000 moleculas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con generacion autoregresiva de tokens geometricos CoordToken |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre SMILES y tokens CoordToken, no sobre lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda el backbone Qwen3 de 1,7 miles de millones de parametros, con arquitectura transformer decoder-only, y lo inicializa con los pesos de Qwen/Qwen3-1.7B. La innovacion clave es el uso de CoordToken, un tokenizador geometrico congelado (variante `full/model.pt`, dos epocas) que representa cada molecula como una secuencia enriquecida: un codigo de registro molecular de 12 bits seguido de los tokens del SMILES intercalados con un codigo de 12 bits por cada atomo pesado. El contrato de formato se denomina `atom12_reg1_prefix_v1` y esta documentado en `coordtoken_contract.json`.
El preentrenamiento se realizo durante 2 epocas sobre el corpus completo de 189,8 millones de conformeros, con datos heterogeneos de 19 fuentes 3D que incluyen complejos proteina-ligando de Flowr.root, ChEMBL3D, GEOM, nabla2DFT, ZINC y PubChem3D. No se ha aplicado ajuste supervisado en GEOM-DRUGS en este checkpoint, ni se menciona uso de RLHF o DPO. La decodificacion a coordenadas cartesianas 3D se realiza pasando la salida generada por el decodificador congelado del tokenizador CoordToken, mediante la herramienta 3DMolGen de YerevaNN.

## Capacidades
- Generacion de conformeros moleculares 3D autoregresiva condicionada por SMILES canonico, con salida en secuencia CoordToken (`[CONFORMER]...[/CONFORMER]`).
- Codificacion de geometria molecular mediante codigos de 12 bits por atomo pesado y un codigo de registro molecular.
- Decodificacion determinista a coordenadas cartesianas 3D pasando la secuencia por el decodificador congelado de CoordToken.
- Uso como modelo base preentrenado para ajuste supervisado (SFT) en conjuntos especializados de moleculas 3D.
- Capacidad generalista en espacios quimicos diversos al no estar restringido a GEOM-DRUGS.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (dominio SMILES y quimica 3D).

## Casos de uso
- Generacion de conformeros 3D en pipelines de quimica computacional: dada una molecula en SMILES, el modelo produce la secuencia CoordToken que, tras decodificacion, ofrece coordenadas 3D utiles para estudios conformacionales previos a docking.
- Base para ajuste supervisado en dominios quimicos especializados: al no estar sobreentrenado en GEOM-DRUGS, sirve como punto de partida para SFT en bases de datos propia de un laboratorio o empresa.
- Cribado virtual y preparacion de entradas para docking: generar conformeros de ligandos con la variante base o su checkpoint ajustado en GEOM-DRUGS segun la molecula objetivo.
- Analisis de espacios quimicos no farmaceuticos: el preentrenamiento incluye ZINC, PubChem3D y nabla2DFT, por lo que es adecuado para moleculas organicas pequenas o materiales con representacion 3D.
- Investigacion en tokenizacion generativa de moleculas: reutilizar el contrato CoordToken y el flujo de 3DMolGen para experimentar con generacion autoregresiva de geometria y comparar con modelos de difusion.
- Construccion de conjuntos de datos conformacionales sinteticos: generar conformeros con validez poseBusters del 91,23 % como datos de aumento o de entrenamiento en modelos posteriores.
- Evaluacion comparativa de generadores 3D: usar la metrica COV-R, COV-P y MAT-R/P a 0,75 angstroms como referencia reproducible frente a otros modelos generativos.

## Benchmarks y rendimiento
Resultados publicados para este checkpoint en el conjunto de prueba de 1.000 moleculas de GEOM-DRUGS:

| Metrica | Valor |
|---|---|
| COV-R (0,75 angstrom) | 62,3 % |
| COV-P (0,75 angstrom) | 46,4 % |
| MAT-R | 0,68 angstrom |
| MAT-P | 0,87 angstrom |
| PoseBusters Validity (12 comprobaciones) | 91,23 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a tareas de lenguaje general.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5-4 GB solo de pesos, mas memoria de activaciones y del decodificador CoordToken; reservar del orden de 6-8 GB para operacion comoda con secuencias largas.
- En cuantizacion a 8 bits el uso de pesos baja a aproximadamente 1,8 GB; en 4 bits a aproximadamente 1 GB (valores estimados a partir del numero de parametros, no publicados por el autor).
- GPU recomendadas: para preentrenamiento o ajuste fino se requiere hardware de datacenter (A100, H100) o, como minimo, una GPU con 24 GB o mas; para inferencia son suficientes GPU consumer de gama alta.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 16 GB o mas en FP16; en cuantizaciones de 8 y 4 bits cabe en RTX 3060 12 GB o RTX 4060 Ti 16 GB.
- Opciones de despliegue: al ser un modelo safetensors compatible con transformers, puede servirse con vLLM, TGI o llama.cpp tras conversion a GGUF; para el uso especifico de generacion de conformeros el autor recomienda la libreria 3DMolGen, que integra el modelo y el decodificador CoordToken.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolQwen3D-1.7B-Base | 1.720.574.976 | no disponible | Generacion de conformeros 3D con CoordToken | Apache 2.0 | Hugging Face (yerevann) |
| MolQwen3D-1.7B-GEOM-DRUGS | no disponible (mismo backbone, 1,7 B) | no disponible | Variante ajustada 5 epocas en GEOM-DRUGS | no disponible | Hugging Face (yerevann) |
| CoordToken (tokenizador) | no disponible | no disponible | Tokenizador/decoder geometrico congelado | no disponible | Hugging Face (yerevann) |
| Modelos de difusion para conformeros (referencia generica) | no disponible | no disponible | Generacion 3D por difusion | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de benchmarks de otros modelos en la informacion proporcionada, salvo las metricas del propio MolQwen3D-1.7B-Base.

## Limitaciones y advertencias
- Es un checkpoint solo de preentrenamiento: no esta ajustado en GEOM-DRUGS, por lo que su rendimiento en dominios farmaceuticos concretos es inferior a la variante GEOM-DRUGS.
- La generacion se limita a moleculas representables como SMILES canonico y a la variante CoordToken `atom12_reg1_prefix_v1`; no cubre proteinas, moleculas grandes ni sistemas periodicos.
- Las secuencias CoordToken incluyen un codigo de 12 bits por atomo pesado, lo que incrementa la longitud de salida y puede limitar el numero de atomos manejables dentro del contexto, cuyo tamano no se ha publicado.
- Riesgo de alucinacion: el modelo puede generar codigos geometricos o SMILES parcialmente inconsistentes; se requiere validacion con herramientas como PoseBusters (validez del 91,23 %, con un 8,77 % de fallos) antes de usar las coordenadas en produccion.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento fuera de quimica organica; no debe asumirse capacidad multilingue ni de chat.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero deben verificarse por separado las licencias de los datos de entrenamiento (ChEMBL, ZINC, PubChem, GEOM, entre otros) si se redistribullen modelos derivados.
- El modelo es de diciembre de 2026 y tiene 0 descargas y 0 likes en el Hub: aun no existe validacion comunitaria ni reporte de incidencias.
- El pie de pagina de la model card indica que la citacion y el DOI se anadiran tras la publicacion del preprint o articulo en Journal of Cheminformatics; aun no existe referencia publicada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yerevann/MolQwen3D-1.7B-Base
- Variante ajustada en GEOM-DRUGS: https://huggingface.co/yerevann/MolQwen3D-1.7B-GEOM-DRUGS
- Tokenizador CoordToken: https://huggingface.co/yerevann/CoordToken
- Codigo de entrenamiento y generacion 3DMolGen: https://github.com/YerevaNN/3DMolGen
- Codigo del tokenizador: https://github.com/YerevaNN/CoordToken
- Conjunto de datos (189,8 M de conformeros): https://huggingface.co/datasets/FilyaGeikyan/CoordToken-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
